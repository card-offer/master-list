# Pipeline

These scripts crawl official issuer, network and merchant pages and publish schema 0.3. Run them from the repository root.

| Folder | What it does |
|---|---|
| `crawl/` | `fetcher.py` makes every request to a crawl host. `recipe.py` runs the saved selectors in `config/recipes/`. |
| `ingest/` | `ingest.py` publishes one checked crawler hand-in. `expire_offers.py` moves ended offers to the archive. |
| `publish/` | The older route from raw build files to the published tree. |
| `lib/` | Shared code: dates, file layout, merchants, rules, README counts, and the record rules in `transform.py`. |

The scripts read `config/rules.json` for the end-date horizon, the evergreen `review_by` interval, archive retention, and the merchant minimum. They do not embed those numbers, and they do not use a fixed "today" date. `generated_at` is the clock at build time. `checked_at` comes from `pipeline/fetch_metadata.json` or from the fetch that just ran.

## The current route: crawl and ingest

`crawler/RULES.md` is the rule for the crawler. The crawler writes one private file for each issuer and run under `raw/observations/`. `python tools/check_observations.py <file>` is the gate. `python pipeline/ingest/ingest.py <file>` publishes a file that passes: it keeps or makes ids, links merchants to the registry, sets lifecycle dates, moves expired offers to the archive, adds the fetches to `pipeline/fetch_metadata.json` and updates the counts in `README.md`.

`python pipeline/ingest/expire_offers.py` shows how many offers have ended. Add `--write` to move them to the archive.

## The older route: publish

`python pipeline/publish/publish.py` writes the tree when `raw/offers_built.json` and `raw/cards_built.json` exist. The other scripts in `publish/` make those files, for the Malaysia and Singapore issuers in `issuers_config.json` and `offers_config.json`.

Warning: `publish.py` replaces the card, offer, archive and issuer files of each country in the raw build, and the merchant registry. It would remove records that `ingest.py` published. Do not run it on the current data.

Derived indexes are built by `python tools/build_indexes.py` and are not committed.
