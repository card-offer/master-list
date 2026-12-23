#!/usr/bin/env python3
"""Write the country table and the known-issue counts in README.md.

    python tools/build_readme.py           write README.md
    python tools/build_readme.py --check   exit 1 if the counts are out of date

pipeline/ingest/ingest.py and pipeline/ingest/expire_offers.py do this too, after they change the data.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from pipeline.lib.readme import render, update_readme  # noqa: E402


def main(argv):
    if "--check" not in argv:
        print("README.md updated" if update_readme(ROOT) else "README.md is up to date")
        return 0
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
        text = fh.read()
    if render(ROOT, text) == text:
        print("README.md is up to date")
        return 0
    print("README.md counts are out of date. Run python tools/build_readme.py.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
