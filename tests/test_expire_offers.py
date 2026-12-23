import json
import os
import shutil
import tempfile
import unittest

from pipeline.ingest.expire_offers import expire
from pipeline.lib.calendar import parse_instant
from tests.test_model import ROOT
from tools.validate import validate


class ExpireOffersTests(unittest.TestCase):
    def setUp(self):
        parent = tempfile.mkdtemp(prefix="card-offer-expire-")
        self.addCleanup(shutil.rmtree, parent, True)
        self.tree = os.path.join(parent, "tree")
        shutil.copytree(ROOT, self.tree, ignore=shutil.ignore_patterns(".git", "dist", "__pycache__", "raw"))

    def items(self, *parts):
        path = os.path.join(self.tree, *parts)
        if not os.path.exists(path):
            return {}
        with open(path, encoding="utf-8") as fh:
            return {row["id"]: row for row in json.load(fh)["items"]}

    def test_only_ended_active_offers_move_and_no_record_is_lost(self):
        now = parse_instant("2027-02-01T12:00:00+08:00")
        live, archive = ("sg", "offers", "dbs.json"), ("sg", "archive", "offers", "dbs.json")
        before, before_archive = self.items(*live), self.items(*archive)
        ended = {key for key, row in before.items() if row["status"] == "active" and row["end_date"] < "2027-02-01"}
        self.assertTrue(ended)
        self.assertEqual(set(expire(self.tree, now)["sg/offers/dbs.json"]), ended)
        self.assertEqual(self.items(*live), before)  # no change without write
        expire(self.tree, now, write=True)
        after, after_archive = self.items(*live), self.items(*archive)
        self.assertEqual(set(after), set(before) - ended)
        self.assertEqual(set(after_archive), set(before_archive) | ended)
        for key in ended:
            self.assertEqual(after_archive[key], dict(before[key], status="expired"))
        self.assertEqual(expire(self.tree, now), {})
        errors, _warnings, _stats = validate(self.tree)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
