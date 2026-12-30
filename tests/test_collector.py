import sqlite3
import tempfile
import unittest
import argparse
import json
from unittest.mock import patch
from pathlib import Path
from aiopt.collector import normalize_url,evidence,init_db,store_items,export_csv,HEADERS,domain_blocked

class CollectorTests(unittest.TestCase):
    def test_url_tracking_and_legitimate_params(self):
        self.assertEqual(normalize_url("https://EXAMPLE.com/a/?utm_source=x&si=abc&ref=legal#frag"),"https://example.com/a?ref=legal&si=abc")
    def test_reject_non_http(self):
        with self.assertRaises(ValueError): normalize_url("javascript:alert(1)")
    def test_evidence_is_heuristic(self):
        tier,score,signals=evidence("LLM benchmark","TTFT 120ms","https://arxiv.org/abs/1234")
        self.assertLessEqual(tier,2); self.assertGreater(score,0); self.assertIn("metric/benchmark phrase",signals)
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
if __name__=="__main__": unittest.main()
