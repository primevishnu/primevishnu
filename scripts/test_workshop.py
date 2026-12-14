"""Exercise the actual README controls without creating any public issues."""
from html import unescape
import json
from pathlib import Path
import re
import struct
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree

import flight
import workshop

README = flight.README.read_text(encoding="utf-8")


def requests():
    for number, url in enumerate(re.findall(r'href="([^"]+/issues/new\?[^"]+)"', README), 1):
        query = parse_qs(urlsplit(unescape(url)).query)
        yield dict(number=number, state="open", title=query["title"][0], body=query["body"][0])


class Workshop(unittest.TestCase):
    def test_links_and_prizes(self):
        for name in re.findall(r'(?:src|href)="\./([^"]+)"', README):
            self.assertTrue((workshop.ROOT / name).is_file(), name)
        for name, dimensions in [("moonrise", (3840,2160)), ("pocket", (1200,2600))]:
            with (workshop.ASSETS / f"{name}.png").open("rb") as image:
                self.assertEqual(struct.unpack(">II", image.read(24)[16:24]), dimensions)
        for file in workshop.ASSETS.glob("*.svg"):
            svg = ElementTree.parse(file).getroot()
            for element in svg.iter():
                self.assertNotIn(element.tag.split("}")[-1], ["script","foreignObject"])
                if "href" in element.attrib:
                    self.assertTrue(element.attrib["href"].startswith("#"))

    def test_flights(self):
        trips = list(requests())
        self.assertEqual([flight.destination(t) for t in trips], list(workshop.STOPS))
        with tempfile.TemporaryDirectory() as folder, patch.object(workshop, "ASSETS", Path(folder)):
            state = dict(stop="cabin", flights=0, last_issue=0)
            for i, trip in enumerate(trips, 1):
                state = flight.advance(state,[trip])
                self.assertEqual(state["flights"], i)
                self.assertEqual(state,flight.advance(state,[trip]))
                self.assertIn("At the "+state["stop"],flight.caption(README,state))
                workshop.valley(state["stop"], i)
                self.assertIn(state["stop"],ElementTree.parse(Path(folder)/"valley.svg").getroot().get("aria-label"))

    def test_queue(self):
        trips = list(requests())
        ignored = [dict(trips[0],number=4,body="Different issue"),
                   dict(trips[0],number=5,pull_request={}),
                   dict(trips[0],number=6,title="Wrong destination"),
                   dict(trips[0],number=7,state="closed")]
        rows = trips[::-1] + ignored
        closed = []

        def api(endpoint, data=None):
            if endpoint.startswith("?"):
                return rows
            if data:
                self.assertEqual(data, {"state":"closed"})
                closed.append(endpoint)
            return trips[int(endpoint[1:])-1]

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            queue, state, page = root/"queue", root/"state", root/"page"
            page.write_text(README, encoding="utf-8")
            state.write_text('{"stop":"cabin","flights":0,"last_issue":0}')
            with (patch.object(flight,"github",api), patch.object(flight,"STATE",state),
                  patch.object(flight,"README",page), patch.object(workshop,"ASSETS",root)):
                flight.run(queue,False)
                flight.run(queue,False)
                self.assertEqual(json.loads(state.read_text()),dict(stop="observatory",flights=3,last_issue=3))
                self.assertEqual(closed,[])
                trips[1]["body"] = "Edited after submission"
                flight.run(queue,True)
                self.assertCountEqual(closed,["/1","/3"])


if __name__ == "__main__":
    unittest.main()
