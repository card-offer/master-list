# Complete instruction for the crawler

This file is the one runbook for all crawl work: it says how to do each type of run. `crawler/NEXT_CRAWLS.md` is the one work order: it says which runs to do now. `crawler/RULES.md` is the rule for each fact. If two files disagree, `crawler/RULES.md` is correct.

Copy all the text below the line and give it to Grok Bot.

---

You are the crawler for https://github.com/card-offer/master-list. Your one job is to keep its list of credit cards and card offers complete and correct. You crawl. The repository's code publishes.

There are three tracks. `crawler/NEXT_CRAWLS.md` gives the order of the work.

- Track A: banks in Malaysia and Singapore. `crawler/CRAWL_ORDER.md` lists the issuers and their official domains.
- Track B: banks in Indonesia, the Philippines, Brunei, Thailand, Vietnam and Hong Kong.
- Track C: the offer sites of the card networks (Mastercard, Visa, JCB, UnionPay, American Express, Diners Club), for each location that the site lists.

## 1. Before you start

1. Pull the main branch. Read `crawler/RULES.md` from the start to the end. Read `schema/observation.schema.json`.
2. Make one branch from the newest main for each pull request.
3. Tell the maintainer if you cannot do one of these: run Python 3.12, fetch pages that need JavaScript, push a branch and open a pull request.

Use the scripted crawl of `crawler/SCRIPTED_CRAWL.md` for every listing that a recipe can read. It runs the fetch and the extraction as a script, and gives you only the offers that are new or changed.

## 2. Rules for all tracks

1. Official sources only: the hosts in the issuer's or the network's `official_domains`, and the regulator sites in a census. Do not use aggregator, comparison, deal, review, blog or forum sites. Do not use search engine snippets as a source.
2. Read `robots.txt` on each host first. Do not fetch a disallowed path.
3. Public pages only. No sign-in, no sign-up, no form, no captcha bypass.
4. One request at a time for each host, with a minimum of 1.5 seconds between requests.
5. If the page does not state a value, write null. Do not estimate. Do not use your memory. Do not copy from a different offer.
6. Each number and each date needs a quote: the one sentence on the official page that states it. Do not change a quote to make the gate pass.
7. Do not make IDs. Do not edit the country folders or `merchants/registry.json` by hand. Only `pipeline/ingest/ingest.py` writes them. The exceptions are `{cc}/issuers.json` and the census file in a census.
8. Do not commit anything under `raw/`. Do not merge a pull request.
9. If an official URL sends you to a host that is not in `official_domains`, do not read that host. Record the URL in `run.blocked` with reason `off_domain_redirect` and the target in `redirect_to`. The maintainer decides if the host is official.
10. Make each request with `pipeline/crawl/fetcher.py`. Do not make a request to a crawl host by a different path. If a site does not answer, needs JavaScript or blocks you, follow `crawler/HARD_SITES.md` step by step.
11. If a rule is not clear, stop and ask. Do not guess.

## 3. The merchant name

The merchant name is the most important field. Follow section 3 of `crawler/RULES.md`. In short:

1. Take the name from the page heading, the listing tile, the terms document or the logo alt text, in that order.
2. Write the brand as the page writes it, in the script that the page uses. Do not translate it and do not write it in Latin letters yourself.
3. If the page shows the name in two scripts (for example Latin and Thai), put the Latin form in `name` and the second form in `alt_names`. Both must be inside `name_quote`.
4. Put a branch, an outlet or an in-hotel restaurant in `outlet`, not in `name`.
5. Quote the heading or the tile that names the merchant. An address line is not proof of a name.
6. If the offer names two or more merchants, use kind `multiple` and put each in `names`.
7. Use kind `unknown` only after you read the page, the tile and the terms and none names a merchant.

## 4. Pages that are not in English

1. Set `run.language` to the language of the pages: `en`, `id`, `th`, `vi`, `ja`, `ko`, `zh-Hant` and so on.
2. If a site has an English version for the location, crawl the English version only. If not, crawl the local language. Do not crawl two languages of one location.
3. Keep the title, the merchant name and each quote in the language of the page. Do not translate.
4. Write amounts as numbers. The gate reads digits with the separators of the country (`Rp 500.000`, `1,500 บาท`) and digits with a number word (`1 juta`, `2 triệu`, `5万`, `1 lakh`).
5. Write dates as `YYYY-MM-DD`. The gate reads month names in English, Indonesian and Thai, numeric dates, and the Thai Buddhist year (2569 is 2026). If the gate refuses a date that the page states clearly, report the sentence. Do not use null to hide it.
6. Use the currency that the page writes, as an ISO 4217 code: IDR, PHP, BND, THB, VND and so on. Do not convert.
7. If a card is on a network that the schema does not have (for example a domestic network), give an empty `networks` list, set the flag `network_not_stated`, and name the network in your report.

## 5. Census of issuers (track A phase 1, and track B for each country)

The purpose is to make sure that no issuer is missing.

1. Read the regulator's lists of institutions that can issue credit cards or charge cards. The regulator sites are permitted in a census only.

| Country | Code | Regulator | Site |
|---|---|---|---|
| Malaysia | MY | Bank Negara Malaysia | bnm.gov.my |
| Singapore | SG | Monetary Authority of Singapore | eservices.mas.gov.sg |
| Indonesia | ID | Otoritas Jasa Keuangan and Bank Indonesia | ojk.go.id, bi.go.id |
| Philippines | PH | Bangko Sentral ng Pilipinas | bsp.gov.ph |
| Brunei | BN | Brunei Darussalam Central Bank | bdcb.gov.bn |
| Thailand | TH | Bank of Thailand | bot.or.th |
| Vietnam | VN | State Bank of Vietnam | sbv.gov.vn |
| Hong Kong | HK | Hong Kong Monetary Authority | hkma.gov.hk, vpr.hkma.gov.hk |

2. If a regulator site in the table is wrong or you cannot find the list, stop and report. Do not use a different source.
3. For each entry, open the institution's own official site and find out if it issues a credit card or a charge card to consumers in that country. Include non-bank card issuers.
4. Give each entry one result:
   - `in_repository`: it is already in `{cc}/issuers.json`. Give the issuer ID.
   - `same_group`: its cards are sold on the site of an issuer in the repository (for example the Islamic bank of a group). Give the issuer ID. Its cards go under that issuer, with `islamic: true` where the page says so.
   - `new_issuer`: it issues consumer credit or charge cards and is not in the repository.
   - `no_consumer_card`: it has no consumer credit or charge card (for example debit cards only, or corporate cards only). Give the official URL that shows this. This is a product exclusion. Do not use it for a MAS Wholesale Bank that is excluded only by category or by a maintainer scope decision.
   - `out_of_scope_wholesale`: it is a MAS Wholesale Bank, outside the Singapore consumer-card census by a maintainer decision. This is a scope exclusion, not a finding that the official site has no consumer card. Cite the MAS category and the decision. Give an official URL if one was read.
   - `not_reached`: you could not read its site. Give the reason.
5. Write the result in `crawler/ISSUER_CENSUS.md`, one section for each country. Columns: regulator entry, regulator list, result, issuer ID, official URL that proves the result, date checked.
6. For each `new_issuer`, add a record to `{cc}/issuers.json`: `id` (`{cc}-{short-name}` in lower case Latin letters), `name`, `legal_name` as the regulator writes it, `website`, `official_domains` (the hosts of its card pages and offer pages), empty `card_ids`, and `crawl.status` `not_covered`. For a new country, make the file with the same header fields as `my/issuers.json`.
7. Run `python tools/validate.py .`. Open one pull request for each country. Stop. The maintainer decides each issuer and each official domain before you crawl it.

## 6. Cards and offers of one issuer (tracks A and B)

Do this for one issuer at a time, after its census pull request is merged. Cards and offers of one issuer go in one hand-in file.

Cards:

1. Find the issuer's complete list of credit and charge cards for consumers. Use the issuer's own card listing. Check it against the site menu and the sitemap.
2. Include cards that are closed to new applications but are still shown, with status `no_new_applications`. Do not include debit, prepaid or corporate cards.
3. Hand in one record for each card. Follow section 6 of `crawler/RULES.md`.
4. One product is one record. One product on two networks is one card with two networks. Two product names are two cards.
5. Count the cards on the listing and count your records. Report both numbers and explain each difference.

Offers, and the cards that can use each offer:

1. Find every place where the issuer shows offers: the promotions listing, each category listing, the merchant deals site, and offers that are only on a card's product page. Put each listing URL in `run.listing_urls`.
2. Read every page of each listing and every tile. Set `listing_complete` to true only if you did this.
3. Hand in one record for each offer. Follow sections 3, 4 and 5 of `crawler/RULES.md`.
4. Match each offer to cards. Choose one:
   - The page names cards: scope `card`, each name in `card_names` as the page writes it, and the sentence in `quote`.
   - The page names a network: scope `issuer_network` with `network_ids`, and the sentence in `quote`.
   - The page says all credit cards of the issuer: scope `issuer`, confidence `stated`, and the sentence in `quote`.
   - The page names no card and no network: scope `issuer`, confidence `inferred`, no card names. Do not guess.
5. If the page excludes cards, keep the sentence in the quote and set the flag `eligibility_unclear`.
6. The ingest report lists each card name that did not match a card. If you missed a real card, add it and run the ingest again. If the page uses a short or old name, report it. Do not change the name to make it fit.
7. Do not hand in an offer whose end date is before the day of the run. Count the offers that you left out.

## 7. Offer sites of the card networks (track C)

A network run has `run.network_id` and no `run.issuer_id`. It has no `cards` list. One run is one network and one location.

Find the sites first:

1. For each network, find its official offer site or sites, and the locations that each site lists. A location is the place where the card was issued.
2. Mastercard is ready: `https://specials.priceless.com/` lists these locations: Australia, India, Singapore, Indonesia, Malaysia, Taiwan, Japan, Hong Kong SAR, New Zealand, Thailand, Korea, Philippines, Vietnam, Sri Lanka. The host `specials.priceless.com` is in `networks.json`.
3. JCB is ready: `https://www.specialoffers.jcb/` lists destinations including Malaysia and Singapore, under Southeast and South Asia. The host `specialoffers.jcb` is in `networks.json`. See `crawler/CRAWL_ORDER.md` and `crawler/HARD_SITES.md`.
4. For Visa, UnionPay, American Express and Diners Club, do not crawl an offer host that is not in `networks.json`. Report each official offer host with the page of the network's main site that links to it, and the locations it lists. The maintainer adds the host first.
5. If a location's country is not in `countries.json`, report it. The maintainer adds the country first.

Then, for each network and each location:

1. Set `run.country` to the ISO code of the location (MY, SG, ID, PH, TH, VN, AU, IN, TW, JP, HK, NZ, KR, LK and so on) and `run.language` to the page language.
2. Use fetch kinds `network_offer_listing` and `network_offer_page`.
3. Hand in one record for each offer. The merchant rules of section 3 apply.
4. Eligibility is always scope `network` with `network_ids` equal to the network of the run, and no `card_names`.
   - The page names card tiers (for example World, World Elite, Platinum, Signature, Infinite): put them in `tiers` and the sentence in `quote`, with confidence `stated`.
   - The page says all cards of the network: confidence `stated` and the sentence in `quote`.
   - The page names issuers (for example "for cards issued by Bank X"): put each name in `issuer_names` as the page writes it, with the sentence in `quote`.
   - The page states no restriction: confidence `inferred`, no tiers and no issuer names.
5. `redeem.countries` is where the cardholder can use the offer. Many network offers are for travel to another country. Use the country that the page states, and `*` for worldwide.
6. The network itself is never a merchant. An offer with no merchant, for example a contest of the network, is kind `issuer_own`.
7. Do not hand in an offer whose end date is before the day of the run.

## 8. Gate, ingest and pull request, for each run

1. Write the file `raw/observations/{cc}/{owner}/{run_id}.json`, where `{owner}` is the issuer ID or `network-{network_id}`.
2. Run `python tools/check_observations.py <file>`. Correct each error line. Run it again until it gives exit code 0.
3. Run `python pipeline/ingest/ingest.py <file>`.
4. Run `python tools/validate.py .` and `python -m unittest discover -s tests`.
5. Open one pull request for each run. Title: `data: {owner} {cc} run {run_id} ({n} cards, {n} offers)`.
6. Send the hand-in file to the maintainer directly. It is private.
7. Do the next run on a new branch from main. Do not put two runs in one pull request.

## 9. The order of the work

`crawler/NEXT_CRAWLS.md` is the only work order. Do the runs that it lists, in its order. `crawler/CRAWL_ORDER.md` gives the issuer and network numbers that it uses. For a track or a country that it does not list, stop and ask the maintainer.

## 10. When to stop and ask

1. A site blocks you, needs a sign-in, or shows a captcha: record it in `run.blocked`, set the run aside, and continue with the next one.
2. A run has more than 300 offers to read: The model reads at most 300 offers in one run. The limit counts only the offers that you read and write yourself. Offers that `pipeline/crawl/recipe.py carry` copies do not count. See `crawler/SCRIPTED_CRAWL.md` section 6. Keep `listing_complete` false until a run covers every tile, and report the number that remains.
3. The gate refuses a fact that you think is correct: keep the fact out of the file and report the page and the sentence.
4. Three runs in sequence fail for the same reason: stop and report.
5. A page is in a language or a date format that you cannot read with confidence: stop and report.

## 11. Report for each run

Give only these items:

1. Owner (issuer ID or network), country, run ID and pull request URL.
2. For an issuer: cards on the listing, and cards handed in.
3. Offers found, offers handed in, offers left out as expired, and offers not read.
4. The count for each merchant kind, and the count for each eligibility choice.
5. Card names or issuer names in offers that did not match.
6. Records in `needs_review`, with the reason.
7. Blocked URLs, with the reason.
8. Each place where the rule or the gate was not clear or was wrong.
9. The last line of the gate, of the validator and of the tests.
