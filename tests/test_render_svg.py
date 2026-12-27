"""Tests for scripts/render_svg.py (stdlib only)."""

import json
import os
import sys
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from render_svg import generate_svg, load_json  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestRenderSvg(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.colors = load_json(os.path.join(ROOT, "config", "colors.json"))

    def test_example_event_renders_valid_svg(self):
        event = load_json(os.path.join(ROOT, "examples", "ahmedabad_meetup.json"))
        svg = generate_svg(event, self.colors)
        ET.fromstring(svg)  # must be well-formed XML
        self.assertIn("Ahmedabad", svg)
        self.assertIn("REGISTER NOW", svg)

    def test_user_text_is_xml_escaped(self):
        event = {"title": "Search & AI <Live>", "venue": "A & B Hall",
                 "city": "Ahmedabad", "user_group": "EUG <Gujarat>"}
        svg = generate_svg(event, self.colors)
        ET.fromstring(svg)
        self.assertIn("Search &amp; AI", svg)
        self.assertNotIn("<Live>", svg)

    def test_defaults_when_fields_missing(self):
        svg = generate_svg({}, self.colors)
        ET.fromstring(svg)
        self.assertIn("Elastic Meetup", svg)

    def test_long_title_wraps_to_multiple_lines(self):
        event = {"title": "A very long meetup title about observability and search"}
        svg = generate_svg(event, self.colors)
        self.assertGreaterEqual(svg.count('font-size="96"'), 2)


if __name__ == "__main__":
    unittest.main()
