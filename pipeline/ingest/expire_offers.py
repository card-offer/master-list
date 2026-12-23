#!/usr/bin/env python3
"""Move ended offers to the archive without a crawl.

    python pipeline/ingest/expire_offers.py            show how many offers would move
    python pipeline/ingest/expire_offers.py --write    move them

Ingest archives an offer only when its own issuer or network is run again. An issuer whose site does not
answer would keep ended offers as active. This step applies the same rule (placement in
pipeline/lib/transform.py) to every offers file, with the date of today in the time zone of the country.
It fetches nothing. An offer in needs_review stays, because its dates are not settled.
"""
import datetime
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

from pipeline.lib.calendar import local_date, stamp
from pipeline.lib.layout import write_collection, write_json
from pipeline.lib.merchants import Registry, load_merchant_rules
from pipeline.lib.readme import update_readme
from pipeline.lib.rules import load_rules
from pipeline.lib.transform import placement


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def header(data):
    return {key: value for key, value in data.items() if key not in ("items", "count")}


def expire(root=ROOT, now=None, write=False):
    """Return {offers file: [ids]} for the ended offers. With write, move them and rebuild the counts."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    retention, generated = load_rules()["archive_retention_days"], stamp(now)
    zones = {row["code"]: row["timezone"] for row in load(os.path.join(root, "countries.json"))["items"]}
    moved = {}
    for path in sorted(glob.glob(os.path.join(root, "??", "offers", "*.json"))):
        data = load(path)
        today = local_date(now, zones[data["country"]])
        ended = [o for o in data["items"] if o["status"] == "active" and placement("active", o.get("end_date"), today, retention) != "live"]
        if not ended:
            continue
        ids = {offer["id"] for offer in ended}
        moved[os.path.relpath(path, root)] = sorted(ids)
        if not write:
            continue
        folder = os.path.join(os.path.dirname(os.path.dirname(path)), "archive", "offers")
        archive_path = os.path.join(folder, os.path.basename(path))
        archived = load(archive_path)["items"] if os.path.exists(archive_path) else []
        # An offer that ended before the retention limit is kept too: this step never deletes a record.
        archived = [o for o in archived if o["id"] not in ids] + [dict(offer, status="expired") for offer in ended]
        os.makedirs(folder, exist_ok=True)
        head = dict(header(data), generated_at=generated)
        write_collection(archive_path, dict(head, archive=True), archived)
        write_collection(path, head, [offer for offer in data["items"] if offer["id"] not in ids])
    if write and moved:
        rebuild_counts(root, generated, moved)
    return moved


def rebuild_counts(root, generated, moved):
    for path in moved:
        country, name = path.split(os.sep)[0], os.path.basename(path)[:-5]
        if name.startswith("network-"):
            continue
        issuers_path = os.path.join(root, country, "issuers.json")
        issuers = load(issuers_path)
        for row in issuers["items"]:
            if row["id"] == f"{country}-{name}":
                row["offer_count"] = len(load(os.path.join(root, path))["items"])
        write_collection(issuers_path, header(issuers), issuers["items"])
    offers = []
    for pattern in ("offers", os.path.join("archive", "offers")):
        for path in sorted(glob.glob(os.path.join(root, "??", pattern, "*.json"))):
            offers += load(path)["items"]
    registry_path, index_path = os.path.join(root, "merchants", "registry.json"), os.path.join(root, "index.json")
    registry, index = load(registry_path), load(index_path)
    merchants = Registry(registry["items"], load_merchant_rules()).finish(offers, load_rules()["merchant_min_offers"])
    write_collection(registry_path, dict(header(registry), generated_at=generated), merchants)
    for code, entry in index["countries"].items():
        entry["offers"] = sum(len(load(path)["items"]) for path in glob.glob(os.path.join(root, code.lower(), "offers", "*.json")))
    index.update(merchants=len(merchants), generated_at=generated)
    write_json(index_path, index)
    update_readme(root)


def main(argv):
    write = "--write" in argv
    moved = expire(write=write)
    for path, ids in moved.items():
        print(f"{path}: {len(ids)}")
    print(f"{sum(map(len, moved.values()))} ended offers {'moved to the archive' if write else 'would move. Use --write to move them.'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
