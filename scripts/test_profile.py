"""Offline checks for the profile and its generated activity charts."""
from datetime import date
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import update_stats as stats


class TestProfile(unittest.TestCase):
    def test_links(self):
        page = stats.README.read_text(encoding="utf-8")
        anchors = set(re.findall(r'<a id="([^"]+)"', page))
        for anchor in re.findall(r'href="#([^"]+)"', page):
            self.assertIn(anchor, anchors)
        for path in re.findall(r'(?:src|href)="\./([^"]+)"', page):
            self.assertTrue((stats.ROOT / path).is_file(), path)
        for path in re.findall(r'/main/(assets/mobile/[^"]+)"', page):
            self.assertTrue((stats.ROOT / path).is_file(), path)

    def test_svg(self):
        for file in (stats.ROOT / "assets").rglob("*.svg"):
            root = ElementTree.parse(file).getroot()
            self.assertIn("viewBox", root.attrib)
            ids = {node.get("id") for node in root.iter()}
            for node in root.iter():
                self.assertNotIn(node.tag.split("}")[-1], ("script", "foreignObject"))
                if "href" in node.attrib:
                    self.assertIn(node.get("href").removeprefix("#"), ids)

    def test_week_boundaries(self):
        project = dict(name="player", full_name="demo/player", pushed_at="2026-12-14",
                       fork=False, private=False)
        projects = [project, dict(project, fork=True), dict(project, private=True),
                    dict(project, name="demo")]
        dates = ["09-21", "09-22", "09-28", "09-29", "12-14", "12-15"]
        entries = [{"commit": {"committer": {"date": f"2026-{d}T00:00:00Z"}}} for d in dates]
        with patch.object(stats, "github", side_effect=[
            dict(created_at="2020", followers=0), projects, {"C++": 3, "HTML": 1}, entries
        ]):
            data = stats.fetch_profile_data("demo", date(2026, 12, 14))
        self.assertEqual(data["weeks"], [2, 1] + [0]*9 + [1])
        self.assertEqual(data["repos"], [project])
        self.assertEqual(data["languages"][0], ("C++", 75.0))
        ElementTree.fromstring(stats.render_telemetry_svg(data))
        data.update(weeks=[0]*12, languages=[], repos=[])
        ElementTree.fromstring(stats.render_telemetry_svg(data))


if __name__ == "__main__":
    unittest.main()
