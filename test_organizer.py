import unittest
from organizer import organize_markdown, slugify


class TestMarkdownOrganizer(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Market Positioning & Strategy!"), "market-positioning-strategy")

    def test_organize_markdown(self):
        sample = "# Intro\nSome text about strategy.\nTODO: Finish draft.\n"
        result = organize_markdown(sample)
        self.assertIn("## Table of Contents", result)
        self.assertIn("- [Intro](#intro)", result)
        self.assertIn("- [ ] TODO: Finish draft.", result)


if __name__ == "__main__":
    unittest.main()
