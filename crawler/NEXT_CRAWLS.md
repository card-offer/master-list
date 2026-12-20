# Next crawls (work order of 20 Dec 2026)

This file is the work order for Card Crawler. It lists the crawls that are still open, in the order to do them. `crawler/RULES.md` is the rule for each fact. `crawler/COMPLETE_INSTRUCTION.md` is the method for each track. `crawler/HARD_SITES.md` is the method for a site that blocks or needs JavaScript. `crawler/SCRIPTED_CRAWL.md` is the method for recipes. If this file disagrees with `crawler/RULES.md`, `crawler/RULES.md` is correct.

Copy all the text below the line and give it to Card Crawler.

---

You are the crawler for https://github.com/card-offer/master-list. Do the tasks below in order. One run is one issuer, or one network and one location. Each run gives one pull request. Do not merge a pull request.

## 0. Before each run

1. Pull `main`. Read `crawler/RULES.md`, `crawler/HARD_SITES.md`, `crawler/SCRIPTED_CRAWL.md` and this file again. They change.
2. PRs 115 to 161 (runs of 24 and 25 Nov 2026) are under review. Do not run those issuers or networks again until their PR is merged, except where a task below says so. A task that says "after PR N" waits for that merge.
3. The user agent is desktop Chrome. `pipeline/fetcher.py` sends it by default. Do not set `CRAWLER_USER_AGENT`.
4. Real-Chrome mode is permitted only for the hosts in `config/real_chrome_hosts.json`. Use it only after plain and browser mode fail, one attempt per host, with `--min-gap 30`.
5. Use only hosts in the issuer's or the network's `official_domains`. If an official page links to a host that is not on that list, report the host. Do not crawl it.
6. Use a recipe for every listing (`crawler/SCRIPTED_CRAWL.md`). Write the recipe at the first run of a listing and commit it with the run. From the second run on, read only the items that `diff` and `carry` give you.
7. The model reads at most 300 offers in one run. Offers that `carry` copies do not count. A longer listing is finished in part runs (`crawler/SCRIPTED_CRAWL.md` section 6).
8. After each run: `python tools/check_observations.py <file>` until exit 0, then `python pipeline/ingest.py <file>`, then `python tools/validate.py .`, then the pull request. Give the report in section 11 of `crawler/COMPLETE_INSTRUCTION.md`, with the counts of `run`, `diff` and `carry`.
9. A run that only finds what was already published is still a run. Hand it in, so `last_seen` and `checked_at` move forward.

## 1. Issuers with no run yet

| Order | Issuer | Notes |
|---|---|---|
| 80 | `id-permata` | The census reached the site only with real Chrome. `www.permatabank.com` is on the real-Chrome list. Cards: https://www.permatabank.com/id/consumer and the Permata Store. Offers: https://www.permatabank.com/id/promotions. Pages are in Indonesian (`crawler/COMPLETE_INSTRUCTION.md` section 4). |
| 81 | `ph-pnb` | The census reached the site only with real Chrome. `www.pnb.com.ph` is on the real-Chrome list. Cards: https://www.pnb.com.ph/cards. |

## 2. Network offer sites (track C)

Done or under review: JCB (C3, C4, and Indonesia in PR 161), UnionPay (C7, C8), American Express (C9, C10), Diners Club (C11, C12, no listing), and Visa (C5, C6 in PRs 159 and 156).

1. C1 and C2, Mastercard Priceless for Malaysia, then Singapore. `specials.priceless.com` is on the real-Chrome list. Do the Malaysia run first.
2. Then the Track C rows for the other locations in `crawler/FULL_CRAWL.md`, one network at a time, in this order: Mastercard (C13 HK, C18 TH, C23 ID, C28 PH), JCB (C14 HK, C19 TH, C29 PH), UnionPay (C16, C21, C26, C31), American Express (C17, C22, C27, C32), then Visa (C15, C20, C25, C30).
3. Visa: `visa.com` sends each location to a country host. Only `visa.com.my` and `visa.com.sg` are official. For HK, TH, ID and PH, probe `https://www.visa.com/`, record the country host it sends you to as `off_domain_redirect`, and report it. Do not crawl it.

## 3. Long listings that stopped at 300 offers

These runs handed in the first 300 offers and kept `listing_complete` false. After the PR is merged, finish the listing with part runs (`crawler/SCRIPTED_CRAWL.md` section 6). Use the recipe from the PR.

| Issuer | PR | Tiles not read |
|---|---|---|
| `th-ktc` | 134 | about 4,930 sitemap entries. Write a recipe for the current offer listing first. Most sitemap entries may be old offers: count only current tiles. |
| `id-bca` | 141 | about 529 |
| `th-cardx` | 126 | 215 |
| `id-mega` | 140 | 200 |
| `id-cimb` | 145 | 107, plus 3 detail pages that gave HTTP 500 |
| `ph-metrobank` | 149 | the current records after the first 300 |
| `hk-bochk` | 122 | the year-round offers after the first 300 |
| `my-maybank` | merged | the offers after the first 300 (status `partial`) |

## 4. Runs that need a different page

1. `th-krungsri-card` (after PR 124): the English promotions listing is disallowed by `robots.txt`. The Thai listing `https://www.krungsricard.com/th/promotion` is allowed. Read it under section 4 of `crawler/COMPLETE_INSTRUCTION.md`.
2. `th-ttb` (after PR 123): there is no English promotions listing. Read the Thai listing on `ttbbank.com`.
3. `th-ktc` (after PR 134): the card page of KTC Krungthai Private Banking Visa Infinite was skipped as a login page. That was a fetcher error: "private-banking" matched the e-banking pattern. The pattern is fixed. Read that card page in the next run.
4. `id-mandiri` (after PR 139): plain requests and `robots.txt` timed out. Try the headless browser with `--disable-http2`. The credit card catalogue is on `mandirikartukredit.com`, which is not official yet (section 8).

## 5. Cards that are missing from a card list

These offers name a card that is not in the issuer's card file. Each was checked in at least one run. Look for the card in the issuer's sitemap, product disclosure sheets, Key Facts Statements and fee schedules on official hosts. If a page states the card, hand it in with that page as the source. If the page says that the card is no longer offered, set status `discontinued`. If no official page names the card, report the card name and the pages you checked. Do not make a card record without a page. Do not change an offer's eligibility quote to make it match.

| Issuer | Card names | Offers |
|---|---|---|
| `my-standard-chartered` | Priority Worldmiles Mastercard | 33 |
| `hk-ccb-asia` | CCB Long Credit Card | 22 |
| `my-aeon-credit` | AEON Member Plus Visa Card; AEON Platinum Visa Card; AEON Platinum Mastercard | 8 |
| `hk-cmb-wing-lung` | World Card; Affinity Card; RMB Credit Card | 4 |
| `th-icbc-thai` | ICBC (Thai) Visa Platinum Credit Card and the other Platinum names in PR 116 | 1 |
| `id-mayapada` | Signature Card; Platinum Card | 2 |
| `hk-icbc-asia` | ICBC SUP Credit Card - UnionPay Platinum Virtual Card | 1 |

A card family name, such as "DBS Eminent Card" for the DBS Eminent Visa Signature and Visa Platinum cards, now matches every card of the family. Write it as the page writes it. The 6 DBS HK offers in PR 121 will match when they are ingested again.

A debit card or a corporate card is not in scope. If an offer names only debit or corporate cards, leave it out of the run and count it in the report. A phrase that names no card, such as "BEA Credit Cards", means every card of the issuer: use scope `issuer`.

## 6. Offers with crawler flags

Re-read the terms of these offers in the next full run of each issuer. Do not make a run for one flag.

| Issuer | Flag | Offers |
|---|---|---|
| `hk-bocom-hk` | `eligibility_unclear` | 20, and 9 offers whose moved URL was not matched (PR 158) |
| `sg-ocbc` | `date_conflict` | 29 |
| `my-hong-leong` | `amount_unclear` | 21 |
| network Visa MY and SG | `end_date_past_horizon` | 21 (PRs 159 and 156) |
| `sg-ocbc` | `end_date_past_horizon` | 19 |
| `sg-maybank` | `end_date_past_horizon` | 18 |

1. `eligibility_unclear`: find the sentence in the terms that says which cards can use the offer. If it says all cards of the bank, use scope `issuer`. If it names cards, use scope `card`. Quote the sentence.
2. `date_conflict`: take the dates from the offer's own terms document. If the terms state a booking period and a stay or usage period, give both. Keep the flag only when the terms themselves state two different end dates for one offer, and quote both.
3. `end_date_past_horizon`: an end date more than 24 months ahead. Check that the date is the end of the offer, and not a card fee date, a programme date or a rate change date. If the terms state it as the end of the offer, keep the date and the flag: the maintainer accepts it.
4. `amount_unclear`: give the amount and the currency only when the quote states them. Otherwise give null with the reason.

## 7. Merchant names from the old data

These offers still have `merchant_name_source: legacy_title_parse`. In the next run of each issuer, read the name from the page heading, the listing tile or the terms document, as `crawler/RULES.md` section 3 says. A name must not end with a bracket: the gate refuses it.

| Issuer | Offers |
|---|---|
| `sg-ocbc` | 74 |
| `my-uob` | 20 |
| `my-rhb` | 17 |
| `my-hong-leong` | 4 |
| `sg-icbc` | 2 (PR 160) |
| `my-standard-chartered` | 1 |

## 8. Waiting for the maintainer

Do not crawl these until this file says the host is accepted. They are reported here so that the reports stop repeating them.

1. Card or offer hosts outside `official_domains`, seen on official pages:

| Issuer | Host | What is on it |
|---|---|---|
| `ph-rcbc` | `rcbccredit.com` | the credit card catalogue. PR 144 has 0 cards, so 34 of 36 offers cannot match a card. |
| `ph-aub` | `online.aub.ph` | the credit card pages. `aub.com.ph/creditcards` redirects there. |
| `ph-hsbc` | `offers.hsbc.com.ph` | the offer listing |
| `hk-hsbc` | `www.redhotoffers.hsbc.com.hk` | the offer listing |
| `hk-dbs` | `cards.dbs.com.hk` | card pages |
| `hk-citi` | `www1.citibank.com.hk` | card and offer pages |
| `id-mandiri` | `mandirikartukredit.com` | the credit card catalogue |
| `id-icbc` | `indonesia.icbc.com.cn` | the credit card catalogue |

2. `hk-cncbi`: the card and promotions listings show a captcha (PR 115). Do not try to pass it.
3. Census banks that stay `not_reached` after real Chrome: BDO, Chinabank, Security Bank, Citibank PH, Standard Chartered PH, UnionBank, Kasikornbank, SCB, BRI, BNI and Maybank Indonesia. Do not try them again.

## 9. The weekly cycle

When tasks 1 to 7 are done, run each issuer and network that has a recipe once a week, in the order of `crawler/FULL_CRAWL.md`: `run`, `diff`, `carry` with the last complete hand-in, and read only the new, changed and recheck items. If `diff` prints `recipe_may_be_broken`, test the recipe on a new saved page and correct it before the hand-in.

## 10. When to stop and ask

Stop and ask the maintainer when a task needs a host that is not official, a real-Chrome attempt on a host that is not on the approved list, a sign-in, a form, or a captcha. Record it in `run.blocked`, set the run aside, and continue with the next task.
