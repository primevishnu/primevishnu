"""Offline checks for the profile and its generated activity charts."""
from datetime import date
import re
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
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
            dict(created_at="2020", followers=0), projects, {"C++": 3, "HTML": 1}, entries,
            HTTPError("demo/player", 404, "No release", {}, None)
        ]):
            data = stats.fetch_profile_data("demo", date(2026, 12, 14))
        self.assertEqual(data["weeks"], [2, 1] + [0]*9 + [1])
        self.assertEqual(data["repos"], [project])
        self.assertIsNone(data["releases"]["player"])
        self.assertEqual(data["languages"][0], ("C++", 75.0))
        ElementTree.fromstring(stats.render_telemetry_svg(data))
        data.update(weeks=[0]*12, languages=[], repos=[])
        ElementTree.fromstring(stats.render_telemetry_svg(data))

    def test_release_links_and_unreleased_projects(self):
        names = ["BookForge", "RoadThrash", "Local-Playlist-Length-Calculator-player",
                 "wayfarer", "mirrorcall", "ARRAYSORT"]
        repos = [dict(name=name, html_url=f"https://github.com/primevishnu/{name}") for name in names]
        releases = dict.fromkeys(names)
        releases["BookForge"] = "v1.0.3"
        block = stats.render_activity_block(dict(repos=repos, releases=releases))
        self.assertIn("BookForge/releases/tag/v1.0.3", block)
        self.assertIn("[Web app]", block)
        self.assertIn("[ArraySort]", block)
        self.assertNotIn("RoadThrash/releases", block)
        with patch.object(stats, "github", side_effect=HTTPError("test", 503, "Offline", {}, None)):
            with self.assertRaises(HTTPError):
                stats.latest_release({"full_name": "demo/test"})


if __name__ == "__main__":
    unittest.main()
