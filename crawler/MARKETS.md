# Markets

## Malaysia (MY)

Status: every task was done or reported on 20 Dec 2026. Not complete: 10 of 19 issuers and Mastercard could not be read in full (checked against the data on 22 Dec 2026).

Not read in December: `my-affin`, `my-alliance`, `my-bank-islam`, `my-public-bank`, `my-aeon-credit`, `my-hong-leong` and `my-maybank`. Their 869 live offers come from November and were not checked again.

1. **Every issuer has a card run, an offer run, and `crawl.status` (`ok` or `partial` with accepted reason):**
   - `ok`: `my-standard-chartered` (#165), `my-al-rajhi` (#167), `my-rhb` (#168), `my-ocbc` (#171), `my-uob` (#172), `my-muamalat` (#177), `my-bsn` (#178), `my-hsbc` (#179, #180), plus `my-bank-rakyat` (prior PRs on `main`).
   - `partial` with accepted reason in `crawl.note`: `my-affin` (#166, HTTP 403 Cloudflare), `my-alliance` (#169, HTTP 403 maintenance page), `my-bank-islam` (#170, HTTP 403), `my-ambank` (#173, dining/wellness deals on unofficial `ambankspot.com`), `my-cimb` (#174, `/apply` refused and CIMB Deals redirects to unofficial `deals.cimb.com`), `my-public-bank` (#175, `www.pbebank.com` closed connection twice 10 minutes apart), `my-icbc` (#176, News and Notice lists load from unofficial `papi.icbc.com.cn`).
   - Blocked (set aside per `crawler/NEXT_CRAWLS.md` section 10, awaiting maintainer decision): `my-maybank` part 2 (`www.maybank2u.com.my` timed out on plain, `ERR_ABORTED` on headless, 150s timeout on single real-Chrome attempt), `my-aeon-credit` (HTTP 403 Akamai on plain and headless; host not on real-Chrome list), `my-hong-leong` (Tencent EdgeOne JS captcha `gcaptcha.eo.gtimg.com`).
2. **Every issuer and network listing has a recipe in `config/recipes/`:**
   - Added in PRs #166 (`my-affin`), #167 (`my-al-rajhi`), #169 (`my-alliance`), #170 (`my-bank-islam`), #172 (`my-uob` 13 recipes), #173 (`my-ambank`), #174 (`my-cimb`), #175 (`my-public-bank`), #176 (`my-icbc` offers), #177 (`my-muamalat`), #178 (`my-bsn`), #179 (`my-hsbc` cards, hub, SmartPrivileges API). All other MY issuers already had recipes on `main`.
3. **Last run of every listing has `listing_complete: true` or a reason in `run.blocked`:**
   - Complete (`listing_complete: true`): #165, #167, #168, #171, #172, #177, #178, #180.
   - Blocked with reason in `run.blocked`: #166, #169, #170, #173, #174, #175, #176, #179 (part 1, completed by #180; offer 2755 HTTP 500), plus blocked runs set aside (`my-maybank`, `my-aeon-credit`, `my-hong-leong`, C1 Mastercard Priceless MY).
4. **Every card name in the market's missing-cards list is in the card file or reported with checked pages:**
   - `my-standard-chartered` ("Priority Worldmiles Mastercard"): not found on live official `sc.com/my` pages; checked pages reported in #165.
   - `my-aeon-credit` (AEON Member Plus Visa Card, AEON Platinum Visa Card, AEON Platinum Mastercard): blocked by HTTP 403 Akamai on plain and headless; host not on `config/real_chrome_hosts.json` (set aside per section 10).
5. **Every crawler flag in the market's list was re-read once against the offer's own terms:**
   - `my-ocbc` (7 `amount_unclear`): all 7 resolved in #171.
   - `my-hong-leong` (21 `amount_unclear`, 4 merchant names): blocked by Tencent EdgeOne JS captcha (`gcaptcha.eo.gtimg.com`, set aside per section 10).
6. **No offer in the market has `merchant_name_source: legacy_title_parse`, and no merchant name is an offer heading:**
   - `my-rhb` (17 legacy merchant names): all 17 resolved in #168.
   - `my-uob` (20 legacy merchant names): all 20 resolved in #172.
   - `my-hong-leong` (4 legacy merchant names): still open, blocked by the captcha.
7. **Network rows of the market in `crawler/CRAWL_ORDER.md` (Track C) are done or reported with reason:**
   - Visa, JCB, UnionPay, American Express, and Diners Club: already done on `main`.
   - C1 Mastercard Priceless MY (`specials.priceless.com`): blocked; real-Chrome attempt with `--min-gap 30` hit 60s XHR timeout leaving "0 Offers" (set aside per section 10, awaiting maintainer decision).

## Singapore (SG)

Status: complete, except 2 blocked items (20 Dec 2026, checked against the data on 22 Dec 2026).

Not read in December: `sg-amex` (54 offers from November), and the merchant deals of `sg-cimb` (Cloudflare challenge) and `cardpromotions.hsbc.com.sg` (no answer).

1. **Every issuer has a card run, an offer run, and `crawl.status` (`ok` or `partial` with accepted reason):**
   - `ok`: `sg-ocbc` (#187), `sg-standard-chartered` (#193), plus `sg-amex` (already `ok` on `main`).
   - `partial` with accepted reason in `crawl.note`: `sg-icbc` (#183), `sg-boc` (#184), `sg-trust` (#185), `sg-cimb` (#186), `sg-citi` (#188), `sg-gxs` (#189), `sg-dcs` (#190), `sg-maribank` (#191), `sg-posb` (#192), `sg-uob` (#194), `sg-hsbc` (#195), `sg-maybank` (#196), `sg-dbs` (#197, #198).
2. **Every issuer and network listing has a recipe in `config/recipes/`:**
   - Added in PRs #185 (`sg-trust-offers.json`), #186 (`sg-cimb`), #187 (`sg-ocbc`), #188 (`sg-citi`), #189 (`sg-gxs`), #190 (`sg-dcs`), #191 (`sg-maribank`), #192 (`sg-posb`), #193 (`sg-standard-chartered`), #194 (`sg-uob`), #195 (`sg-hsbc`), #197 (`sg-dbs`).
   - Already on `main`: `sg-amex`, `sg-boc`, `sg-icbc`, `sg-maybank-offers`, `sg-trust-cards`.
   - Blocked (set aside per `crawler/NEXT_CRAWLS.md` section 10, awaiting maintainer decision): `sg-maybank-cards.json` (`www.maybank2u.com.sg` HTTP 403 / `ERR_ABORTED` / timeout; host not on `config/real_chrome_hosts.json`; reported in #196).
3. **Last run of every listing has `listing_complete: true` or a reason in `run.blocked`:**
   - PRs #183-#198. `sg-ocbc` finished 560 offers in #187, `sg-maybank` finished 459 offers in #196, and `sg-dbs` finished 406 offers across #197 and #198. Partial and blocked reasons are recorded in `run.blocked` and `crawl.note`.
4. **Every card name in the market's missing-cards list is in the card file or reported with checked pages:**
   - Covered in PRs #183-#198.
   - `sg-dcs`: one Gain City DCS Mastercard added in #190. Three DeCard cards are on unofficial `www.thedecard.com` and were reported in #190.
   - `sg-maybank`: card listing blocked by `www.maybank2u.com.sg` and reported in #196.
5. **Every crawler flag in the market's list was re-read once against the offer's own terms:**
   - Re-read in PRs #183-#198.
   - `sg-ocbc`: `needs_review` went from 55 to 17 in #187.
   - Flagged review items are recorded in #192, #194, #195, and #198.
6. **No offer in the market has `merchant_name_source: legacy_title_parse`, and no merchant name is an offer heading:**
   - `sg-icbc` (2 legacy merchant names): 2/2 resolved in #183.
   - `sg-ocbc` (74 legacy merchant names): 74/74 resolved in #187.
7. **Network rows of the market in `crawler/CRAWL_ORDER.md` (Track C) are done or reported with reason:**
   - Visa, JCB, UnionPay, American Express, and Diners Club: already done on `main`.
   - C2 Mastercard Priceless SG (`specials.priceless.com/en-sg/homepage`): blocked. HTTP 403 `bot_wall` on plain and headless. A single real-Chrome attempt with `--min-gap 30` hit a 150s timeout (set aside per section 10, awaiting maintainer decision).

### Blocked items (set aside per section 10)

1. `C2 Mastercard Priceless SG` (`specials.priceless.com/en-sg/homepage` HTTP 403 `bot_wall` on plain and headless; 150s timeout on a single real-Chrome attempt with `--min-gap 30`).
2. `sg-maybank-cards.json` (`www.maybank2u.com.sg` blocked the card listing via HTTP 403 / `ERR_ABORTED` / timeout; host not on `config/real_chrome_hosts.json`; documented in PR #196).
