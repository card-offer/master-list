"""Write a full schema 0.3 tree. pipeline/publish/publish.py uses it."""
import os
import shutil

from pipeline.lib.layout import write_collection, write_json
from pipeline.lib.rules import load_countries


def _strip(record):
    return {key: value for key, value in record.items() if not key.startswith("_")}


def _by_issuer(records, country):
    grouped = {}
    for record in records:
        if record.get("country") != country:
            continue
        provider = record.get("provider")
        issuer = record.get("issuer_id") or (provider or {}).get("id")
        slug = issuer.split("-", 1)[1]
        grouped.setdefault(slug, []).append(_strip(record))
    return grouped


def write_tree(repo, tree):
    generated = tree["generated_at"]
    for country_code in sorted({card["country"] for card in tree["cards"]} | {offer["country"] for offer in tree["offers"]}):
        cc = country_code.lower()
        for kind, rows in (
            ("cards", [card for card in tree["cards"] if card["country"] == country_code]),
            ("offers", [offer for offer in tree["offers"] if offer["country"] == country_code and offer["_where"] == "live"]),
        ):
            folder = os.path.join(repo, cc, kind)
            if os.path.isdir(folder):
                shutil.rmtree(folder)
            os.makedirs(folder)
            for slug, items in sorted(_by_issuer(rows, country_code).items()):
                issuer_id = items[0].get("issuer_id") or items[0]["provider"]["id"]
                write_collection(
                    os.path.join(folder, slug + ".json"),
                    {
                        "schema_version": "0.3.0",
                        "country": country_code,
                        "issuer_id": issuer_id,
                        "generated_at": generated,
                    },
                    items,
                )
        archived = [offer for offer in tree["offers"] if offer["country"] == country_code and offer["_where"] == "archive"]
        archive_root = os.path.join(repo, cc, "archive", "offers")
        if os.path.isdir(os.path.join(repo, cc, "archive")):
            shutil.rmtree(os.path.join(repo, cc, "archive"))
        if archived:
            os.makedirs(archive_root)
            for slug, items in sorted(_by_issuer(archived, country_code).items()):
                for item in items:
                    item["status"] = "expired"
                write_collection(
                    os.path.join(archive_root, slug + ".json"),
                    {
                        "schema_version": "0.3.0",
                        "country": country_code,
                        "issuer_id": items[0]["provider"]["id"],
                        "generated_at": generated,
                        "archive": True,
                    },
                    items,
                )
        issuers = [issuer for issuer in tree["issuers"] if issuer["country"] == country_code]
        write_collection(
            os.path.join(repo, cc, "issuers.json"),
            {"schema_version": "0.3.0", "country": country_code, "generated_at": generated},
            issuers,
        )
        for obsolete in ("offers.json", "cards.json", "merchants.json"):
            path = os.path.join(repo, cc, obsolete)
            if os.path.exists(path):
                os.remove(path)
        index_dir = os.path.join(repo, cc, "index")
        if os.path.isdir(index_dir):
            shutil.rmtree(index_dir)

    global_dir = os.path.join(repo, "global")
    if os.path.isdir(global_dir):
        shutil.rmtree(global_dir)

    write_collection(
        os.path.join(repo, "merchants", "registry.json"),
        {"schema_version": "0.3.0", "generated_at": generated},
        tree["merchants"],
    )
    networks = dict(tree["networks"])
    networks["generated_at"] = generated
    write_json(os.path.join(repo, "networks.json"), networks)
    countries = {"schema_version": "0.3.0", "generated_at": generated, "items": load_countries()[0]}
    write_json(os.path.join(repo, "countries.json"), countries)

    summary = {}
    for code, meta in {item["code"]: item for item in load_countries()[0]}.items():
        cc = code.lower()
        offers = [offer for offer in tree["offers"] if offer["country"] == code and offer["_where"] == "live"]
        cards = [card for card in tree["cards"] if card["country"] == code]
        issuers = [issuer for issuer in tree["issuers"] if issuer["country"] == code]
        summary[code] = {
            "cards": len(cards),
            "offers": len(offers),
            "issuers": len(issuers),
            "timezone": meta["timezone"],
            "currency": meta["currency"],
            "path": f"/{cc}/",
        }
    manifest = {
        "schema_version": "0.3.0",
        "generated_at": generated,
        "name": "card-offer master list",
        "license": {
            "id": "CC-BY-4.0",
            "name": "Creative Commons Attribution 4.0 International",
            "url": "https://creativecommons.org/licenses/by/4.0/",
            "file": "LICENSE",
            "scope": "Compiled structured data only. Issuer terms belong to the issuers.",
        },
        "countries": summary,
        "merchants": len(tree["merchants"]),
        "networks": len(tree["networks"]["items"]),
        "layout": {
            "offers": "{cc}/offers/{issuer}.json",
            "cards": "{cc}/cards/{issuer}.json",
            "issuers": "{cc}/issuers.json",
            "archive": "{cc}/archive/offers/{issuer}.json",
            "merchants": "merchants/registry.json",
            "networks": "networks.json",
            "countries": "countries.json",
        },
        "indexes": "Built in CI and published to GitHub Pages. Not stored on the main branch.",
        "schemas": sorted(name for name in os.listdir(os.path.join(repo, "schema")) if name.endswith(".json")),
    }
    write_json(os.path.join(repo, "index.json"), manifest)
