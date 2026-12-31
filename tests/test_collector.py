import sqlite3
import tempfile
import unittest
import json
import datetime as dt
import email.utils
import sys
from unittest.mock import patch
from pathlib import Path
from aiopt.collector import normalize_url,evidence,init_db,store_items,export_csv,HEADERS,domain_blocked,parse_feed,main,collect,write_digest,retry_delay,request

class CollectorTests(unittest.TestCase):
    def test_url_tracking_and_legitimate_params(self):
        self.assertEqual(normalize_url("https://EXAMPLE.com/a/?utm_source=x&si=abc&ref=legal#frag"),"https://example.com/a?ref=legal&si=abc")
    def test_reject_non_http(self):
        with self.assertRaises(ValueError): normalize_url("javascript:alert(1)")
    def test_computer_vision_research_passes_relevance_filter(self):
        item={"batch":"Batch 6: Computer Vision","format":"Repo","lane":"GitHub","source":"test","title":"Object detection and instance segmentation","url":"https://github.com/example/cv","summary":"Computer vision model benchmark"}
        with tempfile.TemporaryDirectory() as d:
            with sqlite3.connect(Path(d)/"db.sqlite") as conn:
                init_db(conn)
                self.assertEqual(store_items(conn,[item],3,{"require_ai_relevance":True,"blocked_domains":[]}),1)

    def test_evidence_is_heuristic(self):
        tier,score,signals=evidence("LLM benchmark","TTFT 120ms","https://arxiv.org/abs/1234")
        self.assertLessEqual(tier,2); self.assertGreater(score,0); self.assertIn("metric/benchmark phrase",signals)
    def test_retry_delay_is_bounded_and_defensive(self):
        self.assertEqual(retry_delay(0, "12"), 12)
        self.assertEqual(retry_delay(0, "999"), 30)
        self.assertEqual(retry_delay(0, "-9"), 0)
        self.assertEqual(retry_delay(2, "not-a-number"), 4)
        self.assertEqual(retry_delay(99, None), 30)

    def test_request_rejects_invalid_retry_and_timeout_values(self):
        with self.assertRaises(ValueError):
            request("https://example.com", retries=0)
        with self.assertRaises(ValueError):
            request("https://example.com", retries=-1)
        with self.assertRaises(ValueError):
            request("https://example.com", timeout=0)

    def test_retry_delay_accepts_http_date(self):
        future = email.utils.format_datetime(
            dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=12), usegmt=True
        )
        delay = retry_delay(0, future)
        self.assertGreaterEqual(delay, 0)
        self.assertLessEqual(delay, 30)
        self.assertGreater(delay, 0)

    def test_request_rejects_oversized_response(self):
        class FakeResponse:
            def __enter__(self): return self
            def __exit__(self, *args): return False
            def read(self, size=-1):
                self.asserted_size = size
                return b"12345"
        fake = FakeResponse()
        with patch("urllib.request.urlopen", return_value=fake):
            with self.assertRaisesRegex(ValueError, "exceeds configured"):
                request("https://example.com", max_response_bytes=4)
        self.assertEqual(fake.asserted_size, 5)

    def test_feed_skips_invalid_url_without_aborting_valid_items(self):
        xml = b'''<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">
        <entry><title>Bad URL LLM benchmark</title><link href="javascript:alert(1)"/></entry>
        <entry><title>Valid LLM benchmark</title><link href="https://example.com/good"/></entry>
        </feed>'''
        rows = parse_feed(xml, "Example", "Batch X")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["url"], "https://example.com/good")

    def test_feed_sanitizes_bare_ampersands_and_control_bytes(self):
        xml = b'<?xml version="1.0"?><rss><channel><item><title>AI R&D benchmark</title><link>https://example.com/a</link><description>Latency 10ms\x01 & throughput</description></item></channel></rss>'
        rows = parse_feed(xml, "Malformed Example", "Batch X")
        self.assertEqual(len(rows), 1)
        self.assertIn("R&D", rows[0]["title"])
        self.assertIn("throughput", rows[0]["summary"])

    def test_domain_boundary(self):
        self.assertTrue(domain_blocked("https://news.example.com/a",["example.com"]))
        self.assertFalse(domain_blocked("https://notexample.com/a",["example.com"]))
    def test_sqlite_dedup_and_export(self):
        item={"batch":"Batch 1","format":"Article","lane":"RSS","source":"test","title":"LLM benchmark","url":"https://example.com/post","summary":"Measured latency"}
        with tempfile.TemporaryDirectory() as d:
            with sqlite3.connect(Path(d)/"db.sqlite") as conn:
                init_db(conn); self.assertEqual(store_items(conn,[item,item],3,{"require_ai_relevance":True,"blocked_domains":[]}),1)
                p=Path(d)/"out.csv"; export_csv(conn,p); lines=p.read_text().splitlines()
                self.assertEqual(len(lines),2); self.assertEqual(len(HEADERS),len(lines[0].split(",")))

    def test_atom_feed_parsing_and_limit(self):
        xml = b'<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom"><entry><title>LLM benchmark A</title><link href="https://example.com/a"/><summary>Latency</summary></entry><entry><title>LLM benchmark B</title><link href="https://example.com/b"/></entry></feed>'
        rows = parse_feed(xml, "Example", "Batch X", limit=1)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["batch"], "Batch X")
        self.assertEqual(rows[0]["url"], "https://example.com/a")

    def test_dry_run_does_not_create_output_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = {"output": {"sqlite_path": str(Path(tmp)/"db.sqlite"), "csv_path": str(Path(tmp)/"out.csv")}}
            config_path = Path(tmp)/"config.json"
            config_path.write_text(json.dumps(config), encoding="utf-8")
            with patch.object(sys, "argv", ["aiopt-collect", "--config", str(config_path), "--dry-run"]), patch("aiopt.collector.collect", return_value=[]):
                self.assertEqual(main(), 0)
            self.assertFalse((Path(tmp)/"db.sqlite").exists())
            self.assertFalse((Path(tmp)/"out.csv").exists())

    def test_github_config_splits_qualifier_or_query(self):
        config_path = Path(__file__).resolve().parents[1] / "config.json"
        config = json.loads(config_path.read_text(encoding="utf-8"))
        queries = config["github"]["queries_by_batch"]["Batch 1: Agentic & Context"]
        self.assertEqual(queries, ["topic:ai-agents", "topic:langgraph", '"context engineering"'])
        all_queries = [query for batch in config["github"]["queries_by_batch"].values() for query in batch]
        self.assertFalse(any(" OR " in query for query in all_queries))

    def test_arxiv_and_github_adapters_use_public_responses(self):
        atom = b'<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom"><entry><title>LLM retrieval benchmark</title><link href="https://arxiv.org/abs/2601.00001"/><summary>Latency benchmark</summary></entry></feed>'
        github = json.dumps({"items": [{"full_name": "example/llm-agent", "html_url": "https://github.com/example/llm-agent", "description": "LLM agent benchmark"}]}).encode()
        config = {
            "blogs": {"enabled": False},
            "arxiv": {"enabled": True, "max_results_per_query": 1, "request_delay_seconds": 0,
                      "queries_by_batch": {"Batch A": ["LLM benchmark"]}},
            "github": {"enabled": True, "per_query_limit": 1, "request_delay_seconds": 0,
                       "queries_by_batch": {"Batch B": ["topic:llm"]}},
        }
        with patch("aiopt.collector.request", side_effect=[atom, github]) as mocked, patch("aiopt.collector.time.sleep"):
            items = collect(config, token="test-token")
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["source"], "arXiv")
        self.assertEqual(items[1]["summary"], "LLM agent benchmark")
        self.assertEqual(items[1]["source"], "example/llm-agent [query: topic:llm]")
        self.assertEqual(mocked.call_count, 2)
        self.assertEqual(mocked.call_args_list[1].kwargs["token"], "test-token")


    def test_digest_marks_scores_as_heuristic(self):
        item={"batch":"Batch 1","format":"Article","lane":"RSS","source":"test","title":"LLM benchmark",
              "url":"https://example.com/post","summary":"Measured latency"}
        with tempfile.TemporaryDirectory() as tmp:
            with sqlite3.connect(Path(tmp)/"db.sqlite") as conn:
                init_db(conn)
                store_items(conn,[item],3,{"require_ai_relevance":True})
                path=Path(tmp)/"digest.md"
                write_digest(conn,path,1)
                content=path.read_text(encoding="utf-8")
                self.assertIn("heuristic triage signals",content)
                self.assertIn("LLM benchmark",content)

if __name__=="__main__": unittest.main()
