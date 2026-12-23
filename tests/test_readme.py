"""The counts in README.md must agree with the published files."""
import json
import os
import unittest

from pipeline.lib.readme import blocks, render
from tests.test_model import ROOT


class ReadmeTests(unittest.TestCase):
    def test_committed_counts_match_the_data(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(text, render(ROOT, text), "Run python tools/build_readme.py")

    def test_every_published_country_is_in_the_table(self):
        table = blocks(ROOT)["coverage"]
        with open(os.path.join(ROOT, "index.json"), encoding="utf-8") as fh:
            countries = json.load(fh)["countries"]
        for code, entry in countries.items():
            row = next(line for line in table.splitlines() if f"| `{code.lower()}` |" in line)
            self.assertIn(f"| {entry['issuers']:,} | {entry['cards']:,} | {entry['offers']:,} |", row)

    def test_a_missing_block_is_an_error(self):
        with self.assertRaises(ValueError):
            render(ROOT, "no blocks here")


if __name__ == "__main__":
    unittest.main()
