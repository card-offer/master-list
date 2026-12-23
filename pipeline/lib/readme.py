"""Write the counts in README.md from the published files.

The text between `<!-- generated:NAME -->` and `<!-- /generated:NAME -->` is generated. Do not edit it by hand.
"""
import glob
import json
import os
import re

RAW = "https://raw.githubusercontent.com/card-offer/master-list/main"


def _load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def _items(pattern):
    return [item for path in sorted(glob.glob(pattern)) for item in _load(path)["items"]]


def blocks(root):
    """Return {block name: Markdown text} for every generated block."""
    rows, unknown, legacy = [], 0, 0
    for country in _load(os.path.join(root, "countries.json"))["items"]:
        cc = country["code"].lower()
        issuers_path = os.path.join(root, cc, "issuers.json")
        if not os.path.exists(issuers_path):
            continue
        offers = _items(os.path.join(root, cc, "offers", "*.json"))
        unknown += sum(offer["merchant_kind"] == "unknown" for offer in offers)
        legacy += sum(offer["merchant_name_source"] == "legacy_title_parse" for offer in offers)
        rows.append((
            f"[{country['name']}]({RAW}/{cc}/issuers.json)", f"`{cc}`",
            len(_load(issuers_path)["items"]),
            len(_items(os.path.join(root, cc, "cards", "*.json"))),
            len(offers),
            sum(offer["status"] == "needs_review" for offer in offers),
        ))
    rows.append(("All", "", *(sum(row[column] for row in rows) for column in range(2, 6))))
    table = ["| Country and issuer list | Folder | Issuers | Cards | Live offers | Offers that need review |", "|---|---|---:|---:|---:|---:|"]
    table += ["| " + " | ".join(f"{cell:,}" if isinstance(cell, int) else cell for cell in row) + " |" for row in rows]
    return {
        "coverage": "\n".join(table),
        "merchant-gaps": f"- {unknown:,} live offers have `merchant_kind` `unknown`, and {legacy:,} merchant names are `legacy_title_parse`. "
                         "The next crawl under `crawler/RULES.md` replaces them.",
    }


def render(root, text):
    for name, body in blocks(root).items():
        pattern = re.compile(rf"(<!-- generated:{name} -->\n).*?(\n<!-- /generated:{name} -->)", re.S)
        text, found = pattern.subn(lambda match: match.group(1) + body + match.group(2), text)
        if found != 1:
            raise ValueError(f"README.md must have one generated block named {name}, found {found}")
    return text


def update_readme(root):
    """Write README.md if a count changed. Return True if the file changed."""
    path = os.path.join(root, "README.md")
    with open(path, encoding="utf-8") as fh:
        old = fh.read()
    new = render(root, old)
    if new != old:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(new)
    return new != old
