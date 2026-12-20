# Next crawls (work order of 20 Dec 2026, by market)

This file is the work order for Card Crawler. It lists the crawls that are still open, one market at a time. `crawler/RULES.md` is the rule for each fact. `crawler/COMPLETE_INSTRUCTION.md` is the method for each track. `crawler/HARD_SITES.md` is the method for a site that blocks or needs JavaScript. `crawler/SCRIPTED_CRAWL.md` is the method for recipes. If this file disagrees with `crawler/RULES.md`, `crawler/RULES.md` is correct.

Copy all the text below the line and give it to Card Crawler.

---

You are the crawler for https://github.com/card-offer/master-list. Finish one market before you start the next market. The order is: Malaysia, Singapore, Hong Kong, Thailand, Indonesia, the Philippines. One run is one issuer, or one network and one location. Each run gives one pull request. Do not merge a pull request.

## 0. Before each run

1. Pull `main`. Read `crawler/RULES.md`, `crawler/HARD_SITES.md`, `crawler/SCRIPTED_CRAWL.md` and this file again. They change.
2. The user agent is desktop Chrome. `pipeline/fetcher.py` sends it by default. Do not set `CRAWLER_USER_AGENT`.
3. Real-Chrome mode is permitted only for the hosts in `config/real_chrome_hosts.json`. Use it only after plain and browser mode fail, one attempt per host, with `--min-gap 30`.
4. Use only hosts in the issuer's or the network's `official_domains`. If an official page links to a host that is not on that list, report the host. Do not crawl it.
5. Use a recipe for every listing (`crawler/SCRIPTED_CRAWL.md`). If the issuer has no recipe, write it in this run and commit it with the run. From the second run on, read only the items that `diff` and `carry` give you.
6. The model reads at most 300 offers in one run. Offers that `carry` copies do not count. A longer listing is finished in part runs (`crawler/SCRIPTED_CRAWL.md` section 6).
7. Set the issuer's `crawl.status` in `{cc}/issuers.json` in every run: `ok` when the cards and every offer listing were read completely, `partial` when a part could not be read, with the reason in `crawl.note`. Many issuers still show `not_covered` after a full run. Correct it in the next run of each.
8. After each run: `python tools/check_observations.py <file>` until exit 0, then `python pipeline/ingest.py <file>`, then `python tools/validate.py .`, then the pull request. Give the report in section 11 of `crawler/COMPLETE_INSTRUCTION.md`, with the counts of `run`, `diff` and `carry`.
9. A run that only finds what was already published is still a run. Hand it in, so `last_seen` and `checked_at` move forward.

## 1. When a market is complete

A market is complete when all of these are true. Then open one pull request named "Market complete: <country>" that changes only `crawler/MARKETS.md` (create it if it does not exist), with one line for each item below and the PR numbers that prove it. Then start the next market.

1. Every issuer of the market has a card run and an offer run, and its `crawl.status` is `ok`, or `partial` with a reason in `crawl.note` that this file accepts (a captcha, a sign-in, a host that is not official, a site that does not answer).
2. Every issuer and network listing has a recipe in `config/recipes/`.
3. The last run of every listing has `listing_complete` true, or a reason in `run.blocked`.
4. Every card name in the market's "missing cards" list is either in the card file, or reported with the pages you checked.
5. Every crawler flag in the market's list was re-read once against the offer's own terms.
6. No offer in the market has `merchant_name_source: legacy_title_parse`, and no merchant name is an offer heading.
7. The network rows of the market in `crawler/FULL_CRAWL.md` (Track C) are done, or reported with the reason.

Inside a market, do the tasks in the order listed. Small flags (1 to 4 offers) are re-read in the next normal run of that issuer; do not make a run for them alone.

## 2. Malaysia (MY)

1. `my-maybank`: the offer listing stopped at 300 offers (PR 81). Finish it with part runs. Set `crawl.status` to `ok` when the listing is complete.
2. `my-standard-chartered`: 33 offers name "Priority Worldmiles Mastercard". The card is not on the card listing. Look for it in Key Facts Statements, product disclosure sheets and fee schedules on `sc.com`. Hand it in if a page states it, with status `discontinued` if the page says so. Otherwise report the pages you checked.
3. `my-aeon-credit`: 3 offers name AEON Member Plus Visa Card, AEON Platinum Visa Card and AEON Platinum Mastercard. Find these cards the same way.
4. `my-hong-leong`: re-read the terms of 21 offers flagged `amount_unclear`, and read the merchant name of 4 offers from the page.
5. `my-rhb` (17 offers) and `my-uob` (20 offers): read the merchant names again from the page (`legacy_title_parse`).
6. `my-ocbc`: re-read 7 offers flagged `amount_unclear`.
7. Recipes: write card and offer recipes in the next run of `my-affin`, `my-al-rajhi`, `my-alliance`, `my-ambank`, `my-bank-islam`, `my-bsn`, `my-cimb`, `my-muamalat` and `my-public-bank`, and an offer recipe for `my-hsbc` and `my-icbc`. Run each of these issuers once with the new recipe.
8. `my-icbc`: the offers are on a News and Notice list that loads from `papi.icbc.com.cn`, which is not official. Keep `partial` with that reason.
9. Network: C1, Mastercard Priceless for Malaysia. `specials.priceless.com` is on the real-Chrome list. Visa, JCB, UnionPay, American Express and Diners Club are done.

## 3. Singapore (SG)

1. `sg-ocbc`: read the merchant names of 74 offers again from the page. In the same run, re-read 29 offers flagged `date_conflict`, 19 flagged `end_date_past_horizon` and 10 flagged `merchant_not_stated`. If the listing has more than 300 items for the model to read, use part runs.
2. `sg-icbc`: read the merchant names of 2 offers again.
3. `sg-boc`: cards are in, and the listings had no current card offers. Read the Treats, Rewards and Promotions listings again. If they still have no offer, keep `partial` with that reason.
4. `sg-trust`: the partner coupons are images or data on hosts that are not official. Keep `partial` with that reason.
5. Recipes: write card and offer recipes in the next run of `sg-cimb`, `sg-citi`, `sg-dbs`, `sg-dcs`, `sg-gxs`, `sg-hsbc`, `sg-maribank`, `sg-ocbc`, `sg-posb`, `sg-standard-chartered` and `sg-uob`, a card recipe for `sg-maybank`, and an offer recipe for `sg-trust`. Run each once with the new recipe.
6. Network: C2, Mastercard Priceless for Singapore. The other networks are done.

## 4. Hong Kong (HK)

1. `hk-citi`, `hk-dbs` and `hk-hsbc`: the maintainer accepted `www1.citibank.com.hk`, `cards.dbs.com.hk` and `redhotoffers.hsbc.com.hk` on 20 Dec 2026. Do one run of each that reads the new host. `hk-citi` has 2 offers that name Citi Classic, Gold and Ultima cards: check them on the new host.
2. `hk-bochk`: the year-round offer listing stopped at 300 offers (PR 122). Finish it with part runs.
3. `hk-ccb-asia`: 22 offers name "CCB Long Credit Card". Find the card on official pages or report it.
4. `hk-bocom-hk`: re-read 20 offers flagged `eligibility_unclear`, and the 9 offers whose moved URL was not matched in PR 158.
5. `hk-hang-seng`: re-read 6 offers flagged `eligibility_unclear`.
6. `hk-cmb-wing-lung`: 2 offers name Affinity Card and RMB Credit Card. Find them or report them.
7. Recipes: write card and offer recipes for `hk-dah-sing`, and a card recipe for `hk-dbs` and `hk-mox`.
8. `crawl.status`: set it in the next run of `hk-bochk`, `hk-citi`, `hk-dbs`, `hk-hang-seng`, `hk-hsbc` and `hk-standard-chartered`, which still show `not_covered`. Check the `partial` reasons of `hk-bea`, `hk-mox`, `hk-ocbc`, `hk-dah-sing`, `hk-icbc-asia` and `hk-cmb-wing-lung`, and set `ok` where nothing is left unread.
9. `hk-cncbi`: the card and promotions listings show a captcha (PR 115). Do not try to pass it. Keep `partial` with that reason.
10. Networks: C13 Mastercard, C14 JCB, C16 UnionPay, C17 American Express for Hong Kong. C15 Visa: probe `https://www.visa.com/`, record the Hong Kong host it sends you to as `off_domain_redirect`, and report it. Do not crawl it.

## 5. Thailand (TH)

1. `th-cardx` and `th-lotuss-money`: PRs 126 and 129 were closed with no merge. Many merchant names in them were offer headings, for example "PAYDAY รวมทุกหมวดช้อป ฮีลใจทุกปลายเดือน", or "เดินทางกับสายการบิน Korean Air" where the brand is Korean Air. Do both runs again with the recipes from those PRs. The merchant name is the brand only. If the heading names no merchant (a campaign or a shopping category), use merchant kind `category` or `issuer_own`. The CardX listing had 515 current offers: use part runs.
2. `th-ktc`: write a recipe for the current offer listing. The sitemap has about 4,930 entries, and most may be old offers: count only current tiles. Finish the listing with part runs. Re-read the 247 offers flagged `eligibility_unclear` and 9 flagged `date_conflict`. Read the card page of KTC Krungthai Private Banking Visa Infinite: a fetcher error skipped it before, and that error is fixed.
3. `th-aeon`: 113 offers write the card names in Thai, and the card file has the English names. Read the English version of each offer page if it exists, and take the card names from it. If there is no English version, report the Thai names. Re-read 35 offers flagged `eligibility_unclear`.
4. `th-krungsri-card`: the English promotions listing is disallowed by `robots.txt`. Read the Thai listing `https://www.krungsricard.com/th/promotion` (`crawler/COMPLETE_INSTRUCTION.md` section 4).
5. `th-ttb`: there is no English promotions listing. Read the Thai listing on `ttbbank.com`, and write an offer recipe.
6. `th-first-choice`: re-read 7 offers flagged `eligibility_unclear`.
7. `th-uob`: 4 offers name UOB Reserve Credit Card and UOB Infinite Credit Card. Find them or report them.
8. `th-icbc-thai`: 1 offer names four Platinum cards (PR 116). Check each against the card file.
9. `th-bangkok-bank`: the run read the English pages only. Check whether the Thai pages list more cards or offers.
10. `crawl.status`: every Thai issuer still shows `not_covered`. Set it in the next run of each.
11. Networks: C18 Mastercard, C19 JCB, C21 UnionPay, C22 American Express for Thailand. C20 Visa: probe and report the country host as in Hong Kong.

## 6. Indonesia (ID)

1. `id-permata`: no run yet. The census reached the site only with real Chrome, and `www.permatabank.com` is on the real-Chrome list. Cards: https://www.permatabank.com/id/consumer and the Permata Store. Offers: https://www.permatabank.com/id/promotions.
2. `id-mandiri`: the maintainer accepted `mandirikartukredit.com` on 20 Dec 2026. Read the card catalogue and the offers there. On `bankmandiri.co.id`, plain requests timed out: try the headless browser with `--disable-http2`.
3. `id-icbc`: the maintainer accepted `indonesia.icbc.com.cn` on 20 Dec 2026. Read the card catalogue there.
4. `id-bca` (about 529 tiles), `id-mega` (200) and `id-cimb` (107, plus 3 detail pages that gave HTTP 500): finish the listings with part runs.
5. `id-cimb`: re-read 142 offers flagged `eligibility_unclear` and 11 flagged `end_date_past_horizon`.
6. `id-mega`: re-read 114 offers flagged `eligibility_unclear`. 9 offers name Mega Silver Card, TSM Ultima Card, Mega Barca Card and Mega Groserindo Card: find them or report them.
7. `id-hsbc`: re-read 52 offers flagged `eligibility_unclear`.
8. `id-sinarmas`: 65 offers name "Kartu Kredit Personal Infinite", "Alfamart" and "Silver". Find these cards or report them.
9. `id-danamon`: re-read 17 offers flagged `eligibility_unclear`.
10. `id-ocbc`: re-read 9 offers flagged `date_conflict`.
11. `id-mayapada`: 1 offer names Signature Card and Platinum Card. Check them against the card file. Read the merchant lists on the product page that PR 131 left unread.
12. `crawl.status`: set it in the next run of each issuer that still shows `not_covered`.
13. Networks: C23 Mastercard, C26 UnionPay, C27 American Express for Indonesia. C25 Visa: probe and report the country host. JCB (C24) is done.

## 7. The Philippines (PH)

1. `ph-pnb`: no run yet. The census reached the site only with real Chrome, and `www.pnb.com.ph` is on the real-Chrome list. Cards: https://www.pnb.com.ph/cards.
2. `ph-rcbc`: the maintainer accepted `rcbccredit.com` on 20 Dec 2026. Read the card catalogue there. Then 34 offers can match a card.
3. `ph-aub`: the maintainer accepted `online.aub.ph` on 20 Dec 2026. Read the cards and offers there. `aub.com.ph/creditcards` gave HTTP 503 before.
4. `ph-hsbc`: the maintainer accepted `offers.hsbc.com.ph` on 20 Dec 2026. Read the offer listing there.
5. `ph-metrobank`: 277 offers name Travel Platinum Visa and Femme Signature Visa, and 72 also name Femme Visa. Find these cards on `metrobank.com.ph` or report them. Then finish the offer listing after the first 300 records with part runs.
6. `ph-bpi`: 92 offers name BPI DOS Card and BPI Family Credit Card. Find them or report them. Re-read 35 offers flagged `eligibility_unclear`.
7. `ph-eastwest`: re-read 36 offers flagged `eligibility_unclear`.
8. `crawl.status`: set it in the next run of each issuer that still shows `not_covered`.
9. Networks: C28 Mastercard, C29 JCB, C31 UnionPay, C32 American Express for the Philippines. C30 Visa: probe and report the country host.

## 8. Rules for these tasks

1. Missing cards: look in the issuer's sitemap, product disclosure sheets, Key Facts Statements and fee schedules on official hosts. If a page states the card, hand it in with that page as the source. If the page says that the card is no longer offered, set status `discontinued`. If no official page names the card, report the card name and the pages you checked. Do not make a card record without a page. Do not change an offer's eligibility quote to make it match.
2. Card names: write each name as the page writes it. The matcher also matches a name without its network word ("Cashback Visa" is the Metrobank Cashback Card), without Indonesian or Thai words for "credit card", and a card family ("DBS Eminent Card"). A phrase that names no card, such as "BEA Credit Cards", means every card of the issuer: use scope `issuer`. Leave debit, prepaid and corporate card names out of `card_names`: they are not in scope.
3. `eligibility_unclear`: find the sentence in the terms that says which cards can use the offer. If it says all cards of the bank, use scope `issuer`. If it names cards, use scope `card`. Quote the sentence. Keep the flag only when the terms state no such sentence.
4. `date_conflict`: take the dates from the offer's own terms document. If the terms state a booking period and a stay or usage period, give both. Keep the flag only when the terms themselves state two different end dates for one offer, and quote both.
5. `end_date_past_horizon`: an end date more than 24 months ahead. Check that the date is the end of the offer, and not a card fee date, a programme date or a rate change date. If the terms state it as the end of the offer, keep the date and the flag.
6. `amount_unclear`: give the amount and the currency only when the quote states them. Otherwise give null with the reason.
7. Merchant names: the brand only (`crawler/RULES.md` section 3). No offer words, no campaign names, no bracket at the end.

## 9. After all six markets

Run each issuer and network once a week, market by market in the same order: `run`, `diff`, `carry` with the last complete hand-in, and read only the new, changed and recheck items. If `diff` prints `recipe_may_be_broken`, test the recipe on a new saved page and correct it before the hand-in.

Census banks that stay `not_reached` after real Chrome are not part of any market until the maintainer says so: BDO, Chinabank, Security Bank, Citibank PH, Standard Chartered PH, UnionBank, Kasikornbank, SCB, BRI, BNI and Maybank Indonesia.

## 10. When to stop and ask

Stop and ask the maintainer when a task needs a host that is not official, a real-Chrome attempt on a host that is not on the approved list, a sign-in, a form, or a captcha. Record it in `run.blocked`, set the run aside, and continue with the next task of the same market. If a market cannot be completed because of such a block, say so in the "Market complete" pull request and continue with the next market.
