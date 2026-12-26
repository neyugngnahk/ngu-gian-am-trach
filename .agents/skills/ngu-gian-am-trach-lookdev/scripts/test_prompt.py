"""Validate generated prompts, anchors and available project renders."""

import json
import unittest
from pathlib import Path

from prompt import ENTRIES, HOME_PREFIX, PAST, SKILL, STUDIO, build, storyboard_prompts


class LookdevTest(unittest.TestCase):
    def test_references(self):
        chars = {f"{n:02}" for n in range(1, 15)}
        houses = {f"{n:02}" for n in range(1, 12)} | {"04b"}
        self.assertEqual(set(ENTRIES), {("character", c) for c in chars} |
                         {("house", h) for h in houses})
        seen, anchors = set(), set()
        for kind, code in ENTRIES:
            item = build(kind, code)
            style = SKILL / item["style"]
            with style.open("rb") as fp:
                self.assertEqual(fp.read(3), b"\xff\xd8\xff")
            self.assertNotIn("Style Anchor]", item["prompt"])
            self.assertTrue(item["structure"].split("/")[-1].startswith(
                ("Solo_" if kind == "character" else "") + code + "_"))
            seen.add(item["structure"])
            anchors.add(item["style"])
        self.assertEqual(len(seen), 26)
        self.assertEqual(len(anchors), 5)

    def test_period(self):
        for kind, key in ENTRIES:
            if kind == "house":
                recent = build(kind, key)["prompt"]
                past = build(kind, key, year="1906")["prompt"]
                self.assertTrue(recent.startswith(HOME_PREFIX))
                self.assertNotIn(PAST, recent)
                self.assertTrue(past.endswith(PAST))

    def test_identity_and_pose(self):
        for key, scene in storyboard_prompts().items():
            portrait = build("character", key)["prompt"]
            self.assertTrue(portrait.startswith(STUDIO))
            self.assertNotIn("studio void", scene)
            self.assertNotIn("exact full-body pose", scene)
            for prompt in (portrait, scene):
                positive, negative = prompt.split("Negative prompt: ")
                self.assertEqual("anatomical left nape" in positive,
                                 key in {"01", "04", "05", "09"})
                self.assertEqual("#5E1017" in positive, key == "08")
                if key in {"05", "11"}:
                    self.assertIn("unharmed", positive)
                    self.assertIn("violence", negative)
        act = build("character", "10", action="Nghiêng gương")
        self.assertIn("Lookdev_05_", act["style"])
        self.assertIn("Nghiêng gương", act["prompt"].split("Negative prompt: ")[0])
        self.assertIn("left hand naturally gripping", act["prompt"])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            build("house", "01", action="step")
        with self.assertRaises(ValueError):
            build("character", "08", year="2026")
        with self.assertRaises(ValueError):
            build("character", "15")

    @unittest.skipUnless(Path("renders_characters").is_dir(), "Run from project for PNG audit")
    def test_repo(self):
        for kind, code in ENTRIES:
            image = Path(build(kind, code)["structure"])
            with image.open("rb") as fp:
                self.assertEqual(fp.read(8), b"\x89PNG\r\n\x1a\n")
        catalog = Path("storyboard/prompts.json")
        if catalog.exists():
            self.assertEqual(json.loads(catalog.read_text(encoding="utf-8")), storyboard_prompts())


if __name__ == "__main__":
    unittest.main()
