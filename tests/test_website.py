"""Static regression checks for the public field-guide site.

These checks intentionally use only the Python standard library so they run
in the repository's existing CI without extra dependencies.
"""
from __future__ import annotations

import csv
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "website"


class _DocumentParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.local_assets: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        element_id = values.get("id")
        if element_id:
            self.ids.append(element_id)

        asset = values.get("src") if tag == "script" else None
        if tag == "link" and values.get("rel") == "stylesheet":
            asset = values.get("href")
        if asset and not asset.startswith(("https://", "http://", "//", "data:")):
            self.local_assets.append(asset)


class WebsiteStaticTests(unittest.TestCase):
    def test_site_entrypoint_and_local_assets_exist(self) -> None:
        html_path = SITE / "index.html"
        self.assertTrue(html_path.is_file(), "website/index.html is missing")

        parser = _DocumentParser()
        parser.feed(html_path.read_text(encoding="utf-8"))
        for asset in parser.local_assets:
            asset_path = (SITE / asset.lstrip("/")).resolve()
            self.assertTrue(
                asset_path.is_relative_to(SITE.resolve()) and asset_path.is_file(),
                f"Missing or unsafe local website asset: {asset}",
            )

    def test_javascript_dom_references_exist_and_ids_are_unique(self) -> None:
        html = (SITE / "field-guide.html").read_text(encoding="utf-8")
        script = (SITE / "app.js").read_text(encoding="utf-8")
        parser = _DocumentParser()
        parser.feed(html)

        duplicates = sorted({value for value in parser.ids if parser.ids.count(value) > 1})
        self.assertEqual(duplicates, [], f"Duplicate HTML ids: {duplicates}")

        referenced_ids = set(
            re.findall(r"""getElementById\(["']([^"']+)["']\)""", script)
        )
        referenced_ids.update(
            re.findall(r'''(?:\$|\$\$)\(["']#([A-Za-z][\w-]*)''', script)
        )
        missing = sorted(referenced_ids - set(parser.ids))
        self.assertEqual(missing, [], f"JavaScript references missing HTML ids: {missing}")


    def test_quickstart_paths_are_present_and_link_to_existing_sections(self) -> None:
        html = (SITE / "field-guide.html").read_text(encoding="utf-8")
        self.assertIn('id="quickstart"', html)
        self.assertEqual(html.count('class="quickstart-card"'), 4)
        for target in ("architecture", "workflows", "research", "docs"):
            self.assertIn(f'href="#{target}"', html)

    def test_mobile_navigation_uses_query_all_for_link_iteration(self) -> None:
        script = (SITE / "app.js").read_text(encoding="utf-8")
        self.assertIn('$("a",nav).forEach', script)
        self.assertIn('const sectionLinks=$$(".nav a, .mobile-nav a")', script)
        self.assertIn('href.startsWith("#")', script)

    def test_mobile_overflow_and_long_path_wrapping_are_guarded(self) -> None:
        home_css = (SITE / "home.css").read_text(encoding="utf-8")
        observatory_css = (SITE / "observatory.css").read_text(encoding="utf-8")
        self.assertIn(".home main{overflow-x:clip}", home_css)
        self.assertIn(".card p{overflow-wrap:anywhere}", observatory_css)

    def test_legacy_portal_brand_name_uses_visible_text(self) -> None:
        html = (SITE / "field-guide.html").read_text(encoding="utf-8")
        self.assertNotIn('aria-label="Workflow portal home"', html)

    def test_secondary_label_contrast_overrides_are_present(self) -> None:
        css = (SITE / "styles.css").read_text(encoding="utf-8")
        self.assertIn(".layer-button small{color:#aeb4d5}", css)
        self.assertIn(".resource-filters button span{color:#b7b8d6}", css)

    def test_mobile_navigation_has_escape_and_active_section_support(self) -> None:
        script = (SITE / "app.js").read_text(encoding="utf-8")
        self.assertIn('event.key==="Escape"', script)
        self.assertIn('aria-current","location"', script)

    def test_portal_data_asset_is_loaded_before_application(self) -> None:
        html = (SITE / "field-guide.html").read_text(encoding="utf-8")
        self.assertTrue((SITE / "portal-data.js").is_file(), "Portal data asset is missing")
        data_position = html.find('src="/portal-data.js"')
        app_position = html.find('src="/app.js"')
        self.assertGreaterEqual(data_position, 0, "Portal data script is not loaded")
        self.assertGreater(app_position, data_position, "App script must load after portal data")


    def test_nova_mission_control_homepage_has_dashboard_visual_system(self) -> None:
        html = (SITE / "index.html").read_text(encoding="utf-8")
        css = (SITE / "home.css").read_text(encoding="utf-8")
        self.assertIn("Cosmic Command Center", html)
        self.assertIn('class="home-universe"', html)
        self.assertIn('class="home-hero command-hero shell"', html)
        self.assertIn('class="home-grid dashboard-grid shell"', html)
        for panel in ("fleet-card", "mission-card", "scan-card", "timeline-card", "workstream-card"):
            self.assertIn(panel, html)
        self.assertIn('href="/field-guide.html"', html)
        self.assertIn("/home.css", html)
        self.assertIn(".home-hero", css)
        self.assertIn(".earth{", css)
        self.assertIn(".mission-timeline", css)

    def test_previous_detailed_portal_is_preserved_separately(self) -> None:
        html = (SITE / "field-guide.html").read_text(encoding="utf-8")
        self.assertIn('id="ask"', html)
        self.assertIn('src="/portal-data.js"', html)
        self.assertIn('src="/app.js"', html)

    def test_source_ledger_csv_has_consistent_schema(self) -> None:
        ledger = ROOT / "data" / "research" / "source_verification_ledger.csv"
        with ledger.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.reader(stream))

        self.assertGreater(len(rows), 1, "Source verification ledger has no data rows")
        expected_columns = len(rows[0])
        self.assertEqual(expected_columns, 7, "Unexpected source ledger header width")
        for line_number, row in enumerate(rows[1:], start=2):
            self.assertEqual(
                len(row),
                expected_columns,
                f"Malformed source ledger row at line {line_number}",
            )

        ids = [row[0] for row in rows[1:]]
        self.assertEqual(len(ids), len(set(ids)), "Duplicate source ledger IDs")

    def test_vercel_security_headers_are_present(self) -> None:
        import json

        config = json.loads((SITE / "vercel.json").read_text(encoding="utf-8"))
        headers = {
            item["key"].lower(): item["value"]
            for group in config.get("headers", [])
            for item in group.get("headers", [])
        }
        self.assertEqual(headers.get("x-content-type-options"), "nosniff")
        self.assertEqual(headers.get("referrer-policy"), "strict-origin-when-cross-origin")
        self.assertIn("camera=()", headers.get("permissions-policy", ""))


    def test_mission_control_theme_uses_loaded_font_and_matching_browser_color(self) -> None:
        html = (SITE / "index.html").read_text(encoding="utf-8")
        css = (SITE / "home.css").read_text(encoding="utf-8")
        self.assertIn("family=Space+Grotesk", html)
        self.assertIn('content="#070b18"', html)
        self.assertIn("Space Grotesk", css)
        self.assertIn("background:#05070d", css)

    def test_computer_vision_app_is_separate_from_this_repository(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        cv_guide = (ROOT / "docs" / "computer-vision" / "COMPUTER_VISION_WORKFLOW.md").read_text(encoding="utf-8")
        self.assertIn("maintained in a separate application repository", readme)
        self.assertIn("Do not copy, merge or maintain application source here", cv_guide)

if __name__ == "__main__":
    unittest.main()
