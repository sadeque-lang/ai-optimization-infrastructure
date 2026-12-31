"""Standard-library-first AI research collector core.

Evidence scores are discovery heuristics, never independent verification.
"""
from __future__ import annotations
import argparse
import csv
import datetime as dt
import email.utils
import json
import logging
import os
import re
import sqlite3
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HEADERS = ["Date_Collected","Batch","Format","Discovery_Lane","Evidence_Tier","Evidence_Score","Source_Name","Title","URL","Summary_Snippet","Evidence_Signals"]
TRACKING = {"fbclid","gclid","dclid","mc_cid","mc_eid","igshid"}
AI_RE = re.compile(r"\b(llm|agent|rag|retrieval|inference|transformer|embedding|fine.?tun|quantiz|vllm|sglang|dspy|mcp|prompt|evaluation|machine learning|artificial intelligence|computer vision|vision-language|image classification|object detection|instance segmentation|semantic segmentation|keypoint detection|pose estimation|visual tracking|object tracking|optical flow|depth estimation|ocr|image recognition|video analytics)\b", re.I)
METRIC_RE = re.compile(r"\b(\d+(\.\d+)?\s*(%|x|ms|s|tok/s|gb|mb)|ttft|p95|p99|f1|benchmark|throughput|latency)\b", re.I)

def normalize_url(raw: str) -> str:
    p=urllib.parse.urlsplit(raw.strip())
    if p.scheme not in {"http","https"} or not p.netloc: raise ValueError(f"Unsupported URL: {raw!r}")
    host=(p.hostname or "").lower()
    if not host: raise ValueError(f"Invalid URL: {raw!r}")
    port=f":{p.port}" if p.port and p.port not in (80,443) else ""
    path=re.sub(r"/{2,}","/",p.path or "/")
    if path!="/": path=path.rstrip("/")
    query=urllib.parse.urlencode(sorted((k,v) for k,v in urllib.parse.parse_qsl(p.query,keep_blank_values=True) if not k.lower().startswith("utm_") and k.lower() not in TRACKING))
    return urllib.parse.urlunsplit((p.scheme.lower(),host+port,path,query,""))

def evidence(title: str, summary: str, url: str) -> tuple[int,int,str]:
    text=f"{title} {summary} {url}"; score=0; signals=[]
    if AI_RE.search(text): score+=1; signals.append("AI relevance phrase")
    if METRIC_RE.search(text): score+=2; signals.append("metric/benchmark phrase")
    if "arxiv.org" in url.lower(): score+=1; signals.append("paper host")
    if "github.com" in url.lower(): score+=1; signals.append("repository host")
    return (1 if score>=4 else 2 if score>=2 else 3,score,"; ".join(signals) or "no strong heuristic signals")

def domain_blocked(url: str, blocked: list[str]) -> bool:
    host=(urllib.parse.urlsplit(url).hostname or "").lower()
    return any(host==d.lower() or host.endswith("."+d.lower()) for d in blocked)

def retry_delay(attempt: int, retry_after: str|None=None) -> int:
    """Return a bounded retry delay; malformed headers fall back to backoff."""
    if retry_after is not None:
        try:
            return max(0, min(int(retry_after.strip()), 30))
        except (ValueError, AttributeError):
            try:
                retry_at = email.utils.parsedate_to_datetime(retry_after)
                if retry_at.tzinfo is None:
                    retry_at = retry_at.replace(tzinfo=dt.timezone.utc)
                seconds = int((retry_at - dt.datetime.now(dt.timezone.utc)).total_seconds())
                return max(0, min(seconds, 30))
            except (TypeError, ValueError, OverflowError):
                pass
    return min(2 ** max(0, attempt), 30)


def request(url: str, token: str|None=None, timeout: float=10, retries: int=2,
            max_response_bytes: int=5 * 1024 * 1024) -> bytes:
    if timeout <= 0:
        raise ValueError("timeout must be greater than zero")
    if retries < 1:
        raise ValueError("retries must be at least one (total attempts)")
    if max_response_bytes < 1:
        raise ValueError("max_response_bytes must be greater than zero")
    headers={"User-Agent":"AI-Optimization-Research-Collector/3.2","Accept":"application/atom+xml, application/rss+xml, application/json"}
    if token: headers["Authorization"]="Bearer "+token
    last=None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=timeout) as r:
                data = r.read(max_response_bytes + 1)
                if len(data) > max_response_bytes:
                    raise ValueError(f"Response exceeds configured {max_response_bytes}-byte limit")
                return data
        except (urllib.error.URLError,TimeoutError,urllib.error.HTTPError) as e:
            last=e
            if isinstance(e,urllib.error.HTTPError) and e.code not in (403,408,429,500,502,503,504):
                body = e.read(2048).decode("utf-8", errors="replace")
                raise RuntimeError(f"HTTP {e.code} for {url}: {body[:1000]}") from e
            if attempt<retries-1:
                retry=e.headers.get("Retry-After") if isinstance(e,urllib.error.HTTPError) and e.headers else None
                time.sleep(retry_delay(attempt, retry))
    raise RuntimeError(f"Request failed after {retries} attempt(s): {last}")

def parse_feed(data: bytes, name: str, batch: str, limit: int|None=None) -> list[dict]:
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        # RSS publishers sometimes emit bare ampersands or illegal XML control bytes.
        # Repair only those well-known lexical errors; structural XML errors still fail.
        text = data.decode("utf-8-sig", errors="replace")
        text = "".join(ch for ch in text if ord(ch) >= 0x20 or ch in "\t\n\r")
        text = re.sub(r"&(?!#\d+;|#x[0-9a-fA-F]+;|amp;|lt;|gt;|quot;|apos;)", "&amp;", text)
        root = ET.fromstring(text)
        logging.warning("Feed %s contained malformed XML entities/control bytes; sanitized before parsing", name)
    out=[]
    for node in root.findall(".//item")+root.findall(".//{http://www.w3.org/2005/Atom}entry"):
        title=(node.findtext("title") or node.findtext("{http://www.w3.org/2005/Atom}title") or "").strip()
        link=node.findtext("link") or ""
        if not link:
            el=node.find("{http://www.w3.org/2005/Atom}link"); link=el.attrib.get("href","") if el is not None else ""
        summary=(node.findtext("description") or node.findtext("{http://www.w3.org/2005/Atom}summary") or "").strip()
        if title and link:
            try:
                url = normalize_url(link)
            except ValueError:
                logging.warning("Skipping feed item with invalid URL from %s: %r", name, link[:200])
                continue
            out.append(dict(batch=batch,format="Article",lane="RSS/Atom",source=name,title=title,url=url,summary=re.sub(r"<[^>]+>"," ",summary)[:1200]))
    return out[:limit] if limit is not None else out

def init_db(conn):
    conn.execute("""CREATE TABLE IF NOT EXISTS items(url TEXT PRIMARY KEY,date_collected TEXT NOT NULL,batch TEXT,format TEXT,lane TEXT,tier INTEGER,score INTEGER,source TEXT,title TEXT,summary TEXT,signals TEXT)""")
    conn.commit()

def store_items(conn,items,min_tier=3,filters=None):
    filters=filters or {}; today=dt.datetime.now(dt.timezone.utc).date().isoformat(); count=0
    with conn:
        for item in items:
            url=normalize_url(item["url"])
            if domain_blocked(url,filters.get("blocked_domains",[])): continue
            if filters.get("require_ai_relevance",True) and not AI_RE.search(item["title"]+" "+item.get("summary","")): continue
            tier,score,signals=evidence(item["title"],item.get("summary",""),url)
            if tier>min_tier: continue
            cur=conn.execute("INSERT OR IGNORE INTO items VALUES(?,?,?,?,?,?,?,?,?,?,?)",(url,today,item.get("batch",""),item.get("format","Article"),item.get("lane",""),tier,score,item.get("source",""),item["title"],item.get("summary",""),signals))
            count+=cur.rowcount
    return count

def export_csv(conn,path: Path):
    path.parent.mkdir(parents=True,exist_ok=True)
    rows=conn.execute("SELECT date_collected,batch,format,lane,tier,score,source,title,url,summary,signals FROM items ORDER BY date_collected DESC,title").fetchall()
    fd,tmp=tempfile.mkstemp(dir=path.parent,prefix=path.name+".",suffix=".tmp")
    try:
        with os.fdopen(fd,"w",encoding="utf-8",newline="") as f:
            w=csv.writer(f); w.writerow(HEADERS); w.writerows(rows); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)


def write_digest(conn,path: Path,days: int=1):
    since=(dt.datetime.now(dt.timezone.utc).date()-dt.timedelta(days=days-1)).isoformat()
    rows=conn.execute("SELECT date_collected,batch,format,lane,tier,score,source,title,url,summary,signals FROM items WHERE date_collected>=? ORDER BY tier,score DESC,title",(since,)).fetchall()
    path.parent.mkdir(parents=True,exist_ok=True)
    lines=[f"# AI optimization research digest ({days} day(s))","","> Discovery scores are heuristic triage signals, not verified evidence grades.","",f"Items: {len(rows)}",""]
    for date,batch,fmt,lane,tier,score,source,title,url,summary,signals in rows:
        lines.extend([f"## {title}",f"- Date: {date}",f"- Batch: {batch}",f"- Type: {fmt} / {lane}",f"- Discovery tier: {tier}; score: {score}",f"- Signals: {signals}",f"- Source: {source}",f"- URL: {url}",f"- Summary: {summary[:500]}",""])
    path.write_text("\n".join(lines),encoding="utf-8")

def collect(cfg, token=None, stats=None):
    found=[]
    if stats is not None:
        stats.update({"github_queries_attempted": 0, "github_queries_succeeded": 0, "github_queries_failed": 0})
    network=cfg.get("network",{})
    timeout=float(network.get("timeout_seconds",10))
    retries=int(network.get("max_retries",2))
    max_response_bytes=int(network.get("max_response_bytes",5 * 1024 * 1024))
    blogs=cfg.get("blogs",{})
    for feed in blogs.get("feeds",[]) if blogs.get("enabled") else []:
        try:
            found.extend(parse_feed(request(feed["url"],timeout=timeout,retries=retries,max_response_bytes=max_response_bytes),feed["name"],feed.get("batch","Batch 5"),
                                    blogs.get("max_posts_per_feed")))
        except Exception as e: logging.warning("Feed %s failed: %s",feed.get("name"),e)
    arxiv=cfg.get("arxiv",{})
    if arxiv.get("enabled"):
        for batch,queries in arxiv.get("queries_by_batch",{}).items():
            for query in queries:
                params=urllib.parse.urlencode({"search_query":query,"start":0,"max_results":arxiv.get("max_results_per_query",8)})
                try: found.extend(parse_feed(request("https://export.arxiv.org/api/query?"+params,timeout=timeout,retries=retries,max_response_bytes=max_response_bytes),"arXiv",batch))
                except Exception as e: logging.warning("arXiv query failed (%s): %s",batch,e)
                time.sleep(float(arxiv.get("request_delay_seconds",1)))
    github=cfg.get("github",{})
    if github.get("enabled"):
        for batch,queries in github.get("queries_by_batch",{}).items():
            for query in queries:
                params=urllib.parse.urlencode({"q":query,"sort":"updated","order":"desc","per_page":github.get("per_query_limit",8)})
                if stats is not None:
                    stats["github_queries_attempted"] += 1
                try:
                    payload=json.loads(request("https://api.github.com/search/repositories?"+params,token=token,timeout=timeout,retries=retries,max_response_bytes=max_response_bytes))
                    if stats is not None:
                        stats["github_queries_succeeded"] += 1
                    for repo in payload.get("items",[]):
                        url=normalize_url(repo.get("html_url",""))
                        found.append({"batch":batch,"format":"Repo","lane":"GitHub Search","source":repo.get("full_name","GitHub"),
                                      "title":repo.get("full_name",""),"url":url,"summary":(f"GitHub query: {query}; " + (repo.get("description") or ""))[:1200]})
                except Exception as e:
                    if stats is not None:
                        stats["github_queries_failed"] += 1
                    logging.warning("GitHub query failed (%s): %s",batch,e)
                time.sleep(float(github.get("request_delay_seconds",2)))
    return found

def main(argv=None):
    p=argparse.ArgumentParser(); p.add_argument("--config",default="config.json"); p.add_argument("--dry-run",action="store_true"); p.add_argument("--min-tier",type=int,choices=(1,2,3),default=None); p.add_argument("--version",action="version",version="aiopt-collect 3.2.0"); p.add_argument("--verbose",action="store_true"); p.add_argument("--weekly",action="store_true")
    a=p.parse_args(argv); logging.basicConfig(level=logging.INFO if a.verbose else logging.WARNING,format="%(levelname)s %(message)s"); cfg=json.loads(Path(a.config).read_text(encoding="utf-8")); items=collect(cfg,os.getenv("GITHUB_TOKEN"))
    if a.dry_run:
        print(f"Dry run: discovered {len(items)}; no files modified"); return 0
    out=cfg.get("output",{}); db=Path(out.get("sqlite_path","data/research.sqlite3")); db.parent.mkdir(parents=True,exist_ok=True)
    with sqlite3.connect(db) as conn:
        init_db(conn); inserted=store_items(conn,items,a.min_tier if a.min_tier is not None else cfg.get("filters",{}).get("min_evidence_tier",3),cfg.get("filters",{}))
        export_csv(conn,Path(out.get("csv_path","data/research.csv")))
        write_digest(conn,Path(out.get("nightly_digest_path","reports/nightly_digest.md")),1)
        if a.weekly: write_digest(conn,Path(out.get("weekly_digest_path","reports/weekly_digest.md")),7)
    print(f"Discovered {len(items)}; inserted {inserted}"); return 0

if __name__=="__main__": raise SystemExit(main())
