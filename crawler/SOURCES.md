# Crawl sources

This file describes the canonical list of sites to crawl. The list itself is [`crawler/sources.json`](sources.json). Do not crawl a host that is not on the list.

Issuer rows are built by `tools/build_sources.py` from `{cc}/issuers.json` official domains and entry URLs, and from `pipeline/offers_config.json` seeds. Network and regulator rows are kept as they are in `crawler/sources.json`. A host also has to be in the issuer's or the network's `official_domains`, except for the regulator sites used in a census.

## How to read a row

| Field | Meaning |
|---|---|
| `site` | The issuer, network or regulator name. |
| `host` | The official host, without a leading `www.` |
| `country` | ISO 3166-1 alpha-2 code. |
| `type` | `issuer`, `network` or `regulator`. |
| `purpose` | `cards` or `offers` for crawl pages, and `census` for the regulator lists. |
| `entry_urls` | Known listing or start URLs from the repository. An empty list means the host is official but no start URL is recorded yet. |
| `status` | Fetcher class from repository evidence only: `ok`, `js_shell`, `bot_wall`, `network_unreachable`, or `untested` when the repository has no such evidence. Do not invent a status. |
| `full_crawl_order` | The order in `crawler/CRAWL_ORDER.md`: an integer for an issuer in that table, `after-34` for a phase 1 issuer not yet given a number, `C1` and following for network offer sites, and `phase-1` for regulators. |
| `suggested_by` | The GitHub issue that proposed the site, or `null` when the row came from the repository itself. |

## Suggesting a site

Contributors can propose a site with the "Suggest a site to crawl" issue form. The triage is in `CONTRIBUTING.md`. A maintainer checks that the site is official, probes it with `pipeline/crawl/fetcher.py`, and opens a pull request that adds a row here. Suggestions that are not official bank, network, merchant or regulator pages are declined.

## The list

There are 272 rows in `crawler/sources.json`. Counts by country: HK 52, ID 38, MY 59, PH 29, SG 61, TH 33. Counts by type: issuer 212, network 52, regulator 8.

| Order | Country | Type | Purpose | Site | Host | Status | Entry URLs |
|---|---|---|---|---|---|---|---|
| phase-1 | HK | regulator | census | Hong Kong Monetary Authority | `hkma.gov.hk` | ok | https://www.hkma.gov.hk/eng/key-functions/banking/banking-regulatory-and-supervisory-regime/the-three-tier-banking-system/, https://www.hkma.gov.hk/eng/key-functions/banking/banking-regulatory-and-supervisory-regime/digital-banks/ |
| phase-1 | HK | regulator | census | Hong Kong Monetary Authority | `vpr.hkma.gov.hk` | untested |  |
| phase-1 | ID | regulator | census | Bank Indonesia | `bi.go.id` | untested | https://www.bi.go.id/id/layanan/informasi-perizinan/sistem-pembayaran/default.aspx |
| phase-1 | ID | regulator | census | Otoritas Jasa Keuangan | `ojk.go.id` | untested | https://www.ojk.go.id/id/kanal/perbankan/data-dan-statistik/Documents/Pages/Daftar-Alamat-Kantor-Pusat-Bank-Umum-Dan-Syariah/Daftar%20Alamat%20Kantor%20Pusat%20Bank%20Umum%20Dan%20Syariah%20-%20Juni%202026.xlsx, https://www.ojk.go.id/id/kanal/iknb/data-dan-statistik/direktori/lembaga-pembiayaan/Documents/Direktori%20Lembaga%20Pembiayaan%20dan%20PMV%20Juli%202026.pdf |
| phase-1 | MY | regulator | census | Bank Negara Malaysia | `bnm.gov.my` | untested |  |
| phase-1 | PH | regulator | census | Bangko Sentral ng Pilipinas | `bsp.gov.ph` | untested | https://www.bsp.gov.ph/SitePages/financialstability/Directories.aspx, https://www.bsp.gov.ph/SitePages/FinancialStability/DirBanksFIList.aspx |
| phase-1 | SG | regulator | census | Monetary Authority of Singapore | `eservices.mas.gov.sg` | untested |  |
| phase-1 | TH | regulator | census | Bank of Thailand | `bot.or.th` | untested | https://www.bot.or.th/th/fi-list.html |
| 1 | SG | issuer | cards | CIMB Singapore | `cimb.com.sg` | untested | https://www.cimb.com.sg/en/personal/banking-with-us/cards/credit-cards.html |
| 1 | SG | issuer | offers | CIMB Singapore | `cimb.com.sg` | untested | https://www.cimb.com.sg/en/personal/promotions/latest-promotions.html, https://www.cimb.com.sg/en/personal/promotions/latest-promotions/_jcr_content/root/responsivegrid/promo_listing.list, https://www.cimb.com.sg/en/personal/promotions.html |
| 1 | SG | issuer | cards | CIMB Singapore | `deals.cimb.com` | untested |  |
| 1 | SG | issuer | offers | CIMB Singapore | `deals.cimb.com` | untested | https://deals.cimb.com/sg |
| 2 | SG | issuer | cards | GXS Bank | `cdn.prod.website-files.com` | untested |  |
| 2 | SG | issuer | offers | GXS Bank | `cdn.prod.website-files.com` | untested |  |
| 2 | SG | issuer | cards | GXS Bank | `gxs.com.sg` | untested | https://www.gxs.com.sg/creditcard, https://www.gxs.com.sg/flexicard |
| 2 | SG | issuer | offers | GXS Bank | `gxs.com.sg` | untested | https://www.gxs.com.sg/promotions, https://www.gxs.com.sg/flexicard, https://www.gxs.com.sg/creditcard, https://www.gxs.com.sg/flexicard-jb-weekend |
| 3 | SG | issuer | cards | MariBank | `banking-aka-storage.maribank.com.sg` | untested |  |
| 3 | SG | issuer | offers | MariBank | `banking-aka-storage.maribank.com.sg` | untested |  |
| 3 | SG | issuer | cards | MariBank | `maribank.sg` | untested | https://www.maribank.sg/product/mari-credit-card |
| 3 | SG | issuer | offers | MariBank | `maribank.sg` | untested | https://www.maribank.sg/promo, https://www.maribank.sg/product/mari-credit-card |
| 4 | SG | issuer | cards | Trust Bank | `trustbank.sg` | untested | https://trustbank.sg/credit-card/ |
| 4 | SG | issuer | offers | Trust Bank | `trustbank.sg` | untested | https://trustbank.sg/freedom-credit-card/stockback/, https://trustbank.sg/freedom-credit-card/, https://trustbank.sg/partner-offers/, https://trustbank.sg/partner-offers/deals/ |
| 5 | SG | issuer | cards | ICBC Singapore | `icbc.com.sg` | untested | https://www.icbc.com.sg/en/column/1438058489829539941.html |
| 5 | SG | issuer | offers | ICBC Singapore | `icbc.com.sg` | untested | https://www.icbc.com.sg/en/column/799319390964264961.html, https://www.icbc.com.sg/en/column/799319530601488385.html, https://www.icbc.com.sg/en/column/799319589879054337.html, https://www.icbc.com.sg/en/column/799319643138326529.html, https://www.icbc.com.sg/en/column/678757812016021504.html, https://www.icbc.com.sg/en/column/1438058791228030995.html |
| 6 | SG | issuer | cards | Bank of China Singapore | `bankofchina.com` | untested | https://www.bankofchina.com/sg/bcservice/bc1/ |
| 6 | SG | issuer | offers | Bank of China Singapore | `bankofchina.com` | untested | https://www.bankofchina.com/sg/bcservice/bc4/, https://www.bankofchina.com/sg/bcservice/bc3/, https://www.bankofchina.com/sg/bocinfo/bi2/ |
| 7 | SG | issuer | cards | American Express Singapore | `americanexpress.com` | untested | https://www.americanexpress.com/sg/credit-cards/all-cards/, https://www.americanexpress.com/en-sg/credit-cards/ |
| 7 | SG | issuer | offers | American Express Singapore | `americanexpress.com` | untested | https://www.americanexpress.com/en-sg/benefits/promotions/index.html, https://www.americanexpress.com/sg/benefits/promotions/chillax/, https://www.americanexpress.com/en-sg/campaigns/the-platinum-card/ |
| 8 | SG | issuer | cards | Citibank Singapore | `citibank.com.sg` | untested | https://www.citibank.com.sg/credit-cards/ |
| 8 | SG | issuer | offers | Citibank Singapore | `citibank.com.sg` | untested | https://www.citibank.com.sg/credit-cards/ |
| 9 | SG | issuer | cards | HSBC Singapore | `cardpromotions.hsbc.com.sg` | untested |  |
| 9 | SG | issuer | offers | HSBC Singapore | `cardpromotions.hsbc.com.sg` | untested |  |
| 9 | SG | issuer | cards | HSBC Singapore | `hsbc.com.sg` | untested | https://www.hsbc.com.sg/credit-cards/ |
| 9 | SG | issuer | offers | HSBC Singapore | `hsbc.com.sg` | untested | https://www.hsbc.com.sg/card-promotions/, https://www.hsbc.com.sg/card-promotions/dining/, https://www.hsbc.com.sg/card-promotions/travel-leisure/, https://www.hsbc.com.sg/card-promotions/lifestyle-shopping/, https://www.hsbc.com.sg/card-promotions/daily-spend/, https://www.hsbc.com.sg/card-promotions/dempsey/, https://www.hsbc.com.sg/promotions/credit-cards/ |
| 10 | SG | issuer | cards | DCS Card Centre | `cards.dcscc.com` | untested | https://cards.dcscc.com/products |
| 10 | SG | issuer | offers | DCS Card Centre | `cards.dcscc.com` | untested |  |
| 10 | SG | issuer | cards | DCS Card Centre | `dcscc.com` | untested |  |
| 10 | SG | issuer | offers | DCS Card Centre | `dcscc.com` | untested | https://dcscc.com/merchant-deals, https://dcscc.com/campaigns |
| 10 | SG | issuer | cards | DCS Card Centre | `static.dcscc.com` | untested |  |
| 10 | SG | issuer | offers | DCS Card Centre | `static.dcscc.com` | untested |  |
| 11 | SG | issuer | cards | UOB | `uob.com.sg` | untested | https://www.uob.com.sg/personal/cards/index.page, https://www.uob.com.sg/personal/cards/compare.page |
| 11 | SG | issuer | offers | UOB | `uob.com.sg` | untested | https://www.uob.com.sg/personal/promotions/cards/deals/index.page, https://www.uob.com.sg/personal/promotions/cards/jbdeals/index.page, https://www.uob.com.sg/personal/cards/rewards/ladys-card/featured-promotions.page, https://www.uob.com.sg/personal/cards/rewards/ladys-card/index.page, https://www.uob.com.sg/personal/cards/cashback/absolute-cashback-card.page, https://www.uob.com.sg/personal/cards/cashback/evol-card/index.page, https://www.uob.com.sg/personal/cards/cashback/unionpay-card.page, https://www.uob.com.sg/personal/cards/travel/krisflyer-card.page, https://www.uob.com.sg/personal/cards/travel/prvi-miles-card.page, https://www.uob.com.sg/personal/cards/privilege/visa-infinite-metal-card.page, https://www.uob.com.sg/personal/cards/privilege/ladys-solitaire-metal-card.page, https://www.uob.com.sg/personal/cards/cashback/one-card.page, https://www.uob.com.sg/personal/cards/cashback/lazada-uob-card.page, https://www.uob.com.sg/personal/cards/cashback/singtel-card.page, https://www.uob.com.sg/personal/promotions/index.page |
| 12 | SG | issuer | cards | POSB | `dbs.com.sg` | untested |  |
| 12 | SG | issuer | offers | POSB | `dbs.com.sg` | untested |  |
| 12 | SG | issuer | cards | POSB | `posb.com.sg` | untested | https://www.posb.com.sg/personal/cards/cards-comparator.page |
| 12 | SG | issuer | offers | POSB | `posb.com.sg` | untested | https://www.posb.com.sg/personal/cards/offers/default.page |
| 13 | SG | issuer | cards | DBS Bank | `dbs.com.sg` | untested | https://www.dbs.com.sg/personal/cards/cards-comparator.page, https://www.dbs.com.sg/personal/cards/default.page |
| 13 | SG | issuer | offers | DBS Bank | `dbs.com.sg` | untested | https://www.dbs.com.sg/personal/cards/offers/default.page, https://www.dbs.com.sg/personal/cards/offers/1-for-1, https://www.dbs.com.sg/personal/cards/offers/buy-now-pay-later, https://www.dbs.com.sg/personal/cards/offers/travel, https://www.dbs.com.sg/personal/cards/offers/shop, https://www.dbs.com.sg/personal/cards/offers/dine, https://www.dbs.com.sg/personal/cards/offers/daily-essentials, https://www.dbs.com.sg/personal/cards/offers/overseas-deals, https://www.dbs.com.sg/personal/cards/offers/play, https://www.dbs.com.sg/personal/cards/offers/online-deals, https://www.dbs.com.sg/personal/cards/offers/service, https://www.dbs.com.sg/personal/cards/offers/home-and-living, https://www.dbs.com.sg/personal/cards/offers/jb-malaysia-deals, https://www.dbs.com.sg/personal/cards/offers/festive, https://www.dbs.com.sg/personal/cards/promotions/default.page |
| 14 | SG | issuer | cards | Maybank Singapore | `cardspromo.maybank2u.com.sg` | untested |  |
| 14 | SG | issuer | offers | Maybank Singapore | `cardspromo.maybank2u.com.sg` | untested |  |
| 14 | SG | issuer | cards | Maybank Singapore | `maybank2u.com.sg` | untested | https://www.maybank2u.com.sg/en/personal/cards/credit-cards/index.page |
| 14 | SG | issuer | offers | Maybank Singapore | `maybank2u.com.sg` | untested |  |
| 15 | SG | issuer | cards | Standard Chartered Singapore | `av.sc.com` | untested |  |
| 15 | SG | issuer | offers | Standard Chartered Singapore | `av.sc.com` | untested |  |
| 15 | SG | issuer | cards | Standard Chartered Singapore | `sc.com` | untested | https://www.sc.com/sg/credit-cards/ |
| 15 | SG | issuer | offers | Standard Chartered Singapore | `sc.com` | untested | https://www.sc.com/sg/promotions/, https://www.sc.com/sg/promotions/the-good-life-privileges/, https://www.sc.com/sg/data/tgl/offers.json, https://www.sc.com/sg/promotions/caltex/, https://www.sc.com/sg/shopandearn/ |
| 16 | SG | issuer | cards | OCBC | `ocbc.com` | untested | https://www.ocbc.com/personal-banking/cards/credit-card, https://www.ocbc.com/personal-banking/cards |
| 16 | SG | issuer | offers | OCBC | `ocbc.com` | untested | https://www.ocbc.com/personal-banking/cards/card-promotion, https://www.ocbc.com/personal-banking/cards/card-promotion.page |
| 17 | MY | issuer | cards | Al Rajhi Bank Malaysia | `alrajhibank.com.my` | untested | https://www.alrajhibank.com.my/news/alrajhi-bank-malaysia-expands-retail-banking-business-with-new-visa-credit-cards/ |
| 17 | MY | issuer | offers | Al Rajhi Bank Malaysia | `alrajhibank.com.my` | untested | https://www.alrajhibank.com.my/ |
| 18 | MY | issuer | cards | BSN | `bsn.com.my` | untested | https://www.bsn.com.my/PersonalBanking/Cards/cards, https://www.bsn.com.my/page/site-map |
| 18 | MY | issuer | offers | BSN | `bsn.com.my` | untested |  |
| 19 | MY | issuer | cards | Bank Rakyat | `bankrakyat.com.my` | untested | https://www.bankrakyat.com.my/ |
| 19 | MY | issuer | offers | Bank Rakyat | `bankrakyat.com.my` | untested | https://www.bankrakyat.com.my/ |
| 20 | MY | issuer | cards | OCBC Malaysia | `ocbc.com.my` | untested | https://www.ocbc.com.my/personal-banking/cards/credit-cards |
| 20 | MY | issuer | offers | OCBC Malaysia | `ocbc.com.my` | untested | https://www.ocbc.com.my/personal-banking/promotion, https://www.ocbc.com.my/iwov-resources/my/ocbc/personal/data/promotions-v1.json, https://www.ocbc.com.my/iwov-resources/my/ocbc/personal/data/promotions-v1-extra.json |
| 21 | MY | issuer | cards | AEON Credit Service | `myaeoncredit.com.my` | untested | https://myaeoncredit.com.my/cards/credit-cards/ |
| 21 | MY | issuer | offers | AEON Credit Service | `myaeoncredit.com.my` | untested | https://myaeoncredit.com.my/promotions/ |
| 22 | MY | issuer | cards | Alliance Bank | `alliancebank.com.my` | untested | https://www.alliancebank.com.my/personal/cards/credit-cards |
| 22 | MY | issuer | offers | Alliance Bank | `alliancebank.com.my` | untested | https://www.alliancebank.com.my/promotions |
| 23 | MY | issuer | cards | Bank Islam | `bankislam.com` | untested | https://www.bankislam.com/personal-banking/bank-islam-cards/bank-islam-credit-card-i/, https://www.bankislam.com/personal-banking/bank-islam-cards/ |
| 23 | MY | issuer | offers | Bank Islam | `bankislam.com` | untested | https://www.bankislam.com/promotions/ |
| 24 | MY | issuer | cards | Bank Muamalat | `muamalat.com.my` | untested | https://www.muamalat.com.my/card/personal/credit-card-i/ |
| 24 | MY | issuer | offers | Bank Muamalat | `muamalat.com.my` | untested | https://www.muamalat.com.my/promotions/, https://www.muamalat.com.my/promotions/card/ |
| 25 | MY | issuer | cards | Hong Leong Bank | `hlb.com.my` | untested | https://www.hlb.com.my/en/personal-banking/credit-cards.html |
| 25 | MY | issuer | offers | Hong Leong Bank | `hlb.com.my` | untested | https://www.hlb.com.my/en/personal-banking/promotions.html |
| 26 | MY | issuer | cards | Affin Bank | `affinalways.com` | untested | https://www.affinalways.com/en/my-cards, https://www.affinalways.com/en/affin-duo, https://www.affinalways.com/en/affin-visa-mastercard-gold |
| 26 | MY | issuer | offers | Affin Bank | `affinalways.com` | untested |  |
| 27 | MY | issuer | cards | CIMB Bank | `cimb.com.my` | untested | https://www.cimb.com.my/en/personal/day-to-day-banking/cards/credit-card.html |
| 27 | MY | issuer | offers | CIMB Bank | `cimb.com.my` | untested | https://www.cimb.com.my/en/personal/promotions/latest-promotions.html |
| 28 | MY | issuer | cards | Public Bank | `pbebank.com` | untested | https://www.pbebank.com/en/cards/our-cards/, https://www.pbebank.com/en/cards/credit-cards/ |
| 28 | MY | issuer | offers | Public Bank | `pbebank.com` | untested | https://www.pbebank.com/en/promotions/latest-promotions/, https://www.pbebank.com/en/promotions/credit-cards-promotions/, https://www.pbebank.com/en/promotions/credit-debit-cards-promotions/, https://www.pbebank.com/en/promotions/ |
| 29 | MY | issuer | cards | UOB Malaysia | `uob.com.my` | untested | https://www.uob.com.my/personal/cards/all-cards.page, https://www.uob.com.my/personal/cards/index.page |
| 29 | MY | issuer | offers | UOB Malaysia | `uob.com.my` | untested | https://www.uob.com.my/personal/promotions/index.page |
| 30 | MY | issuer | cards | HSBC Malaysia | `hsbc.com.my` | untested | https://www.hsbc.com.my/credit-cards/ |
| 30 | MY | issuer | offers | HSBC Malaysia | `hsbc.com.my` | untested | https://www.hsbc.com.my/offers/, https://www.hsbc.com.my/credit-cards/ |
| 30 | MY | issuer | cards | HSBC Malaysia | `hsbcamanah.com.my` | untested | https://www.hsbcamanah.com.my/credit-cards/ |
| 30 | MY | issuer | offers | HSBC Malaysia | `hsbcamanah.com.my` | untested |  |
| 30 | MY | issuer | cards | HSBC Malaysia | `sp.hsbc.com.my` | untested |  |
| 30 | MY | issuer | offers | HSBC Malaysia | `sp.hsbc.com.my` | untested | https://sp.hsbc.com.my/category/all |
| 31 | MY | issuer | cards | AmBank | `ambank.com.my` | untested | https://www.ambank.com.my/cards/credit-cards |
| 31 | MY | issuer | offers | AmBank | `ambank.com.my` | untested | https://www.ambank.com.my/promotions |
| 32 | MY | issuer | cards | Standard Chartered Malaysia | `av.sc.com` | untested |  |
| 32 | MY | issuer | offers | Standard Chartered Malaysia | `av.sc.com` | untested |  |
| 32 | MY | issuer | cards | Standard Chartered Malaysia | `sc.com` | untested | https://www.sc.com/my/credit-cards/ |
| 32 | MY | issuer | offers | Standard Chartered Malaysia | `sc.com` | untested | https://www.sc.com/my/promotions/ |
| 33 | MY | issuer | cards | RHB Bank | `rhbgroup.com` | untested | https://www.rhbgroup.com/personal/cards/credit-cards/overview/index.html |
| 33 | MY | issuer | offers | RHB Bank | `rhbgroup.com` | untested |  |
| 34 | MY | issuer | cards | Maybank | `maybank.com` | untested | https://www.maybank.com/islamic/en/cards/islamic_cards_listing.page |
| 34 | MY | issuer | offers | Maybank | `maybank.com` | untested |  |
| 34 | MY | issuer | cards | Maybank | `maybank2u.com.my` | untested | https://www.maybank2u.com.my/maybank2u/malaysia/en/personal/cards/credit_cards_listing.page, https://www.maybank2u.com.my/maybank2u/malaysia/en/personal/cards/charge_card_listing.page |
| 34 | MY | issuer | offers | Maybank | `maybank2u.com.my` | untested | https://www.maybank2u.com.my/maybank2u/malaysia/en/personal/promotions/maybank_cards.page |
| 35 | HK | issuer | cards | Mox Bank | `mox.com` | untested | https://mox.com/features/mox-credit/ |
| 35 | HK | issuer | offers | Mox Bank | `mox.com` | untested | https://mox.com/promotions/, https://mox.com/promotions/year-round-offers/, https://mox.com/page-data/promotions/page-data.json, https://mox.com/page-data/promotions/year-round-offers/page-data.json |
| 36 | HK | issuer | cards | Fubon Bank (Hong Kong) | `fubonbank.com.hk` | untested | https://www.fubonbank.com.hk/en/cards/credit-card-products/home.html |
| 36 | HK | issuer | offers | Fubon Bank (Hong Kong) | `fubonbank.com.hk` | untested | https://www.fubonbank.com.hk/en/cards/monthly-special-offers/home.html, https://www.fubonbank.com.hk/en/cards/oversea-offers/home.html, https://www.fubonbank.com.hk/en/cards/bonus-points-program/home.html, https://www.fubonbank.com.hk/en/home.html |
| 37 | HK | issuer | cards | Chong Hing Bank | `chbank.com` | untested | https://www.chbank.com/en/personal/banking-services/credit-cards/index.shtml, https://www.chbank.com/en/personal/banking-services/credit-cards/personal-credit-cards/index.shtml, https://www.chbank.com/en/personal/banking-services/card/credit-cards/personal-credit-cards/chong-hing-credit-card/chong-hing-platinum/index.shtml, https://www.chbank.com/en/personal/banking-services/card/credit-cards/personal-credit-cards/chong-hing-credit-card/chong-hing/index.shtml, https://www.chbank.com/en/personal/banking-services/card/credit-cards/personal-credit-cards/chong-hing-credit-card/man/index.shtml, https://www.chbank.com/en/personal/banking-services/card/credit-cards/personal-credit-cards/chong-hing-credit-card/chong-hing-unionpay-dual-currency/index.shtml, https://www.chbank.com/en/personal/banking-services/credit-cards/personal-credit-cards/students/index.shtml, https://www.chbank.com/en/personal/banking-services/credit-cards/co-branded-credit-card/wah-yan-one-family/index.shtml, https://www.chbank.com/en/personal/banking-services/credit-cards/co-branded-credit-card/chiu-chow-chamber/index.shtml, https://www.chbank.com/data/media/document/key_fact_statement.pdf |
| 37 | HK | issuer | offers | Chong Hing Bank | `chbank.com` | untested | https://www.chbank.com/en/personal/banking-services/credit-cards/credit-cards-benefits/index.shtml, https://www.chbank.com/en/personal/banking-services/credit-cards/credit-cards-benefits/visa.shtml, https://www.chbank.com/en/personal/banking-services/credit-cards/credit-cards-benefits/master.shtml, https://www.chbank.com/en/personal/banking-services/credit-cards/credit-cards-benefits/unionpay.shtml, https://www.chbank.com/en/personal/banking-services/credit-cards/credit-cards-benefits/index2.shtml, https://www.chbank.com/en/personal/banking-services/credit-cards/credit-cards-benefits/point-to-gift-redemption/index.shtml |
| 38 | HK | issuer | cards | CMB Wing Lung Bank | `cmbwinglungbank.com` | untested | https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/credit-card-products/index.html, https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/credit-card-products/wlb-affinity-card/index.html |
| 38 | HK | issuer | offers | CMB Wing Lung Bank | `cmbwinglungbank.com` | untested | https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/promotional-offers/index.html, https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/promotional-offers/spending-program/index.html, https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/other-privileges-and-information/wing-lung-bank-credit-card-special-banking-offers.html, https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/other-privileges-and-information/cash-rebate-program.html, https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/credit-card-instalment-products/index.html, https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/credit-card-instalment-products/credit-to-cash-program.html, https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/credit-card-instalment-products/merchant-interest-free-instalment-loan-program.html, https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/credit-card-products/CMBWLBWorldMastercard.html, https://www.cmbwinglungbank.com/wlb_corporate/en/personal/credit-card/credit-card-products/luxe-visa-infinite-card/index.html |
| 39 | HK | issuer | cards | Dah Sing Bank | `dahsing.com` | untested | https://www.dahsing.com/html/en/credit_card/index.html, https://www.dahsing.com/html/en/credit_card/card_products/generic/private_banking_visa_infinite_card.html, https://www.dahsing.com/html/en/credit_card/card_products/generic/visa_infinite_card.html |
| 39 | HK | issuer | offers | Dah Sing Bank | `dahsing.com` | untested | https://www.dahsing.com/html/en/credit_card/latest_offers/index.html, https://www.dahsing.com/html/en/credit_card/year_round_offer/year_round_offer_listing.html |
| 40 | HK | issuer | cards | Bank of Communications (Hong Kong) | `hk.bankcomm.com` | untested | https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2005615/list.shtml?channelId=2005575 |
| 40 | HK | issuer | offers | Bank of Communications (Hong Kong) | `hk.bankcomm.com` | untested | https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2602299/list.shtml?channelId=2005575, https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2602299/5005217/list.shtml?channelId=2005575, https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2602299/5005217/7046371.shtml?channelId=2005575, https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2602299/5005217/7046373.shtml?channelId=2005575, https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2602299/5005217/7046376.shtml?channelId=2005575, https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2602299/5005217/7046378.shtml?channelId=2005575, https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2602299/5005217/7052927.shtml?channelId=2005575, https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2602299/5005217/7056441.shtml?channelId=2005575, https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2602299/5005323/list.shtml?channelId=2005575, https://www.hk.bankcomm.com/hk/shtml/hk/en/2005575/2005601/2602299/5005201/list.shtml?channelId=2005575 |
| 41 | HK | issuer | cards | CCB Asia | `asia.ccb.com` | untested | https://www.asia.ccb.com/hongkong/personal/credit_cards/card_list.html |
| 41 | HK | issuer | offers | CCB Asia | `asia.ccb.com` | untested | https://www.asia.ccb.com/hongkong/personal/credit_cards/year_round_and_latest_promotions.html, https://www.asia.ccb.com/hongkong/personal/credit_cards/year_round_promotions.html, https://www.asia.ccb.com/hongkong/personal/credit_cards/yearroundoffers/index.html |
| 42 | HK | issuer | cards | ICBC Asia | `icbcasia.com` | untested | https://www.icbcasia.com/hk/en/personal/credit-cards/type-of-cards/default.html |
| 42 | HK | issuer | offers | ICBC Asia | `icbcasia.com` | untested | https://www.icbcasia.com/hk/en/personal/credit-cards/latest-promotions/default.html |
| 43 | HK | issuer | cards | OCBC Bank (Hong Kong) | `ocbc.com.hk` | untested | https://www.ocbc.com.hk/personal-banking/cards/credit-cards, https://www.ocbc.com.hk/premier-banking/our-solutions/cards/premier-voyage-card, https://www.ocbc.com.hk/premier-banking/our-solutions/cards/premier-credit-card, https://www.ocbc.com.hk/personal-banking/cards/ocbc-credit-card |
| 43 | HK | issuer | offers | OCBC Bank (Hong Kong) | `ocbc.com.hk` | untested | https://www.ocbc.com.hk/personal-banking/cards/card-promotions, https://www.ocbc.com.hk/iwov-resources/hk/ocbc/personal/data/card-promotions.json, https://www.ocbc.com.hk/personal-banking/campaign/sem-promotion, https://www.ocbc.com.hk/personal-banking/cards/flexi-money-interest-free-instalment-plan, https://www.ocbc.com.hk/personal-banking/cards/easy-spending-interest-free-instalment-plan |
| 44 | HK | issuer | cards | Bank of East Asia | `hkbea.com` | untested | https://www.hkbea.com/html/en/bea-credit-card-choose-your-card.html, https://www.hkbea.com/html/en/bea-goal-credit-card.html, https://www.hkbea.com/html/en/bea-credit-card-platinum-card.html, https://www.hkbea.com/html/en/bea-i-titanium-card.html, https://www.hkbea.com/html/en/visa-signature.html, https://www.hkbea.com/html/en/bea-unionpay-dual-currency-platinum-card.html, https://www.hkbea.com/html/en/bea-credit-card-world-elite.html, https://www.hkbea.com/html/en/bea-credit-card-world-mc.html, https://www.hkbea.com/html/en/bea-credit-card-world-mastercard.html, https://www.hkbea.com/html/en/bea-unionpay-dual-currency-diamond-card.html, https://www.hkbea.com/html/en/bea-credit-card-welcome-offer-diamond-student-card.html, https://www.hkbea.com/html/en/bea-credit-card-welcome-offer-goal-student-card.html, https://www.hkbea.com/html/en/bea-credit-card-welcome-offer-jcb-card.html, https://www.hkbea.com/html/en/bea-aia-credit-card.html, https://www.hkbea.com/html/en/bea-personal-banking-key-facts-statement.html |
| 44 | HK | issuer | offers | Bank of East Asia | `hkbea.com` | untested | https://www.hkbea.com/html/en/bea-credit-card-hot-promotions.html, https://www.hkbea.com/html/en/bea-credit-card-dining-offer-yro.html, https://www.hkbea.com/html/en/bea-credit-card-shopping-offer-yro.html, https://www.hkbea.com/html/en/suppcard.html, https://www.hkbea.com/html/en/bea-credit-card-welcome-offer-bea-dual-card.html, https://www.hkbea.com/html/en/bea-credit-card-pay-my-way-auto-instalment.html |
| 45 | HK | issuer | cards | Citibank (Hong Kong) | `citibank.com.hk` | untested | https://www.citibank.com.hk/en/credit-cards/index.html, https://www.citibank.com.hk/en/credit-cards/premiermiles-card/index.html, https://www.citibank.com.hk/en/credit-cards/cashback-card/index.html, https://www.citibank.com.hk/english/credit-cards/rewards-card/index.html, https://www.citibank.com.hk/english/credit-cards/hktvmall-card/, https://www.citibank.com.hk/english/credit-cards/citi-the-club-card/, https://www.citibank.com.hk/english/credit-cards/clear, https://www.citibank.com.hk/english/credit-cards/pdf/fee-schedule.pdf |
| 45 | HK | issuer | offers | Citibank (Hong Kong) | `citibank.com.hk` | untested | https://www.citibank.com.hk/english/credit-cards/promotions/latest-promotions/, https://www.citibank.com.hk/english/credit-cards/welcome-offers/tnc/, https://www.citibank.com.hk/english/credit-cards/promotions/student-cards/, https://www.citibank.com.hk/global_docs/english/credit-cards/mgm/promotion-mgm-referrer.html, https://www.citibank.com.hk/english/credit-cards/megadraw/index.html, https://www.citibank.com.hk/english/credit-cards/promotions/priority-booking/, https://www.citibank.com.hk/english/credit-cards/promotions/shopping/smartone/, https://www.citibank.com.hk/english/credit-cards/tnc/index.html, https://www.citibank.com.hk/english/credit-cards/pdf/promotions/citi-plus-one-sell-card/tnc.pdf, https://www.citibank.com.hk/english/credit-cards/citi-the-club-card/, https://www.citibank.com.hk/english/credit-cards/rewards-card/index.html, https://www.citibank.com.hk/en/credit-cards/premiermiles-card/index.html, https://www.citibank.com.hk/en/credit-cards/cashback-card/index.html |
| 45 | HK | issuer | cards | Citibank (Hong Kong) | `www1.citibank.com.hk` | untested | https://www1.citibank.com.hk/english/credit-cards/prestige-card, https://www1.citibank.com.hk/english/credit-cards/octopus-cards, https://www1.citibank.com.hk/english/credit-cards/citi-plus-card |
| 45 | HK | issuer | offers | Citibank (Hong Kong) | `www1.citibank.com.hk` | untested | https://www1.citibank.com.hk/english/credit-cards/promotions/cashrebate, https://www1.citibank.com.hk/english/credit-cards/octopus-cards |
| 46 | HK | issuer | cards | China CITIC Bank International | `cncbinternational.com` | untested | https://www.cncbinternational.com/home/en/index.jsp, https://www.cncbinternational.com/personal/credit-cards/en/index.jsp |
| 46 | HK | issuer | offers | China CITIC Bank International | `cncbinternational.com` | untested | https://www.cncbinternational.com/personal/promotions/en/index.jsp |
| 47 | HK | issuer | cards | Standard Chartered Hong Kong | `sc.com` | untested | https://www.sc.com/hk/credit-cards/, https://www.sc.com/hk/credit-cards/compare/, https://www.sc.com/hk/credit-cards/compare/_jcr_content/root/container-top/container-top/container/container_03b9da99-ded5-41da-bc8e-659a9944f53a/offer_listing_produc.products.json, https://www.sc.com/hk/credit-cards/credit-card-all-benefits/, https://www.sc.com/hk/sitemap/ |
| 47 | HK | issuer | offers | Standard Chartered Hong Kong | `sc.com` | untested | https://www.sc.com/hk/credit-cards/offers/, https://www.sc.com/hk/promotions/the-good-life-year-round-offers/, https://www.sc.com/hk/data/tgl/offers.json |
| 48 | HK | issuer | cards | Hang Seng Bank | `hangseng.com` | untested | https://www.hangseng.com/en-hk/personal/cards/overview/, https://www.hangseng.com/en-hk/personal/cards/products/platinum-card/, https://www.hangseng.com/en-hk/personal/cards/products/university-affinity/, https://www.hangseng.com/en-hk/personal/cards/card-directory/ |
| 48 | HK | issuer | offers | Hang Seng Bank | `hangseng.com` | untested | https://www.hangseng.com/en-hk/personal/cards/fun-dollars-merchant-list/, https://www.hangseng.com/en-hk/personal/cards/spending-privileges/offers-of-the-month-all/month-creditcard/, https://www.hangseng.com/en-hk/personal/cards/spending-privileges/year-round-offers/ |
| 49 | HK | issuer | cards | DBS Hong Kong | `cards.dbs.com.hk` | untested |  |
| 49 | HK | issuer | offers | DBS Hong Kong | `cards.dbs.com.hk` | untested |  |
| 49 | HK | issuer | cards | DBS Hong Kong | `dbs.com.hk` | untested | https://www.dbs.com.hk/personal/credit-cards/credit-cards/default.page |
| 49 | HK | issuer | offers | DBS Hong Kong | `dbs.com.hk` | untested | https://www.dbs.com.hk/personal/credit-cards/promotions/default.page, https://www.dbs.com.hk/personal/YRO/YROOfferList.xml |
| 50 | HK | issuer | cards | HSBC Hong Kong | `hsbc.com.hk` | untested | https://www.hsbc.com.hk/credit-cards/ |
| 50 | HK | issuer | offers | HSBC Hong Kong | `hsbc.com.hk` | untested | https://www.hsbc.com.hk/offers/ |
| 50 | HK | issuer | cards | HSBC Hong Kong | `redhotoffers.hsbc.com.hk` | untested |  |
| 50 | HK | issuer | offers | HSBC Hong Kong | `redhotoffers.hsbc.com.hk` | untested | https://www.redhotoffers.hsbc.com.hk/en/offer/, https://www.redhotoffers.hsbc.com.hk/api/offer-listing?offerCategory=latest-offers&page=1, https://www.redhotoffers.hsbc.com.hk/api/filterResult?page=1&countPerPage=100 |
| 51 | HK | issuer | cards | Bank of China (Hong Kong) | `bochk.com` | untested | https://www.bochk.com/en/creditcard.html, https://www.bochk.com/dam/boccreditcard/cardproductlisting/eng/index.html |
| 51 | HK | issuer | offers | Bank of China (Hong Kong) | `bochk.com` | untested | https://www.bochk.com/en/creditcard/promotions/offers.html, https://www.bochk.com/creditcard/promo/offer_yro/hk/eng/?category=dining, https://www.bochk.com/creditcard/promo/offer_yro/hk/eng/shopping/, https://www.bochk.com/creditcard/promo/offer_yro/hk/eng/beauty/, https://www.bochk.com/creditcard/promo/offer_yro/hk/eng/lifestyle/, https://www.bochk.com/creditcard/promo/offer_yro/hk/eng/online/, https://www.bochk.com/creditcard/promo/offer_yro/hk/eng/pet/, https://www.bochk.com/creditcard/promo/offer_yro/mc/eng/?category=dining, https://www.bochk.com/creditcard/promo/offer_yro/mc/eng/hotel/, https://www.bochk.com/creditcard/promo/offer_yro/mc/eng/shopping/ |
| 51 | HK | issuer | cards | Bank of China (Hong Kong) | `boci.com.hk` | untested |  |
| 51 | HK | issuer | offers | Bank of China (Hong Kong) | `boci.com.hk` | untested |  |
| 52 | TH | issuer | cards | Lotus's Money | `lotussmoney.com` | untested | https://www.lotussmoney.com/credit-card |
| 52 | TH | issuer | offers | Lotus's Money | `lotussmoney.com` | untested | https://www.lotussmoney.com/promotion/credit-card |
| 53 | TH | issuer | cards | Krungsri First Choice | `firstchoice.co.th` | untested | https://www.firstchoice.co.th/cards |
| 53 | TH | issuer | offers | Krungsri First Choice | `firstchoice.co.th` | untested | https://www.firstchoice.co.th/promotion/credit-card |
| 54 | TH | issuer | cards | ICBC Thai | `icbcthai.com` | untested | https://www.icbcthai.com/th/column/1438059017405874179.html |
| 54 | TH | issuer | offers | ICBC Thai | `icbcthai.com` | untested | https://www.icbcthai.com/th/column/1438059017535897643.html |
| 55 | TH | issuer | cards | Government Savings Bank | `gsb.or.th` | untested | https://www.gsb.or.th/personal/credit-cash/ |
| 55 | TH | issuer | offers | Government Savings Bank | `gsb.or.th` | untested | https://www.gsb.or.th/promotion/shopping/, https://www.gsb.or.th/promotion/restaurant/, https://www.gsb.or.th/promotion/travel/, https://www.gsb.or.th/promotion/health/, https://www.gsb.or.th/promotion/home-decor/, https://www.gsb.or.th/promotion/automotive/, https://www.gsb.or.th/promotion/lifestyle/, https://www.gsb.or.th/promotion/reward-point/, https://www.gsb.or.th/promotion/installments0per/, https://www.gsb.or.th/promotion/etc/, https://www.gsb.or.th/promotion/rgtc/ |
| 56 | TH | issuer | cards | American Express (Thai) | `americanexpress.com` | untested | https://www.americanexpress.com/en-th/credit-cards/compare-credit-cards/index.html, https://www.americanexpress.com/th/en/compare-credit-cards/ |
| 56 | TH | issuer | offers | American Express (Thai) | `americanexpress.com` | untested | https://www.americanexpress.com/en-th/benefits/promotions/dining.html, https://www.americanexpress.com/en-th/benefits/promotions/travel.html, https://www.americanexpress.com/en-th/benefits/promotions/lifestyle.html, https://www.americanexpress.com/en-th/benefits/promotions/explore-asia.html, https://www.americanexpress.com/th/en/campaigns/platinum-card/bonus-rewards.html, https://www.americanexpress.com/th/en/campaigns/thai-platinum-credit-card/bonus-rewards.html, https://www.americanexpress.com/th/en/benefits/platinum-card/ |
| 57 | TH | issuer | cards | ttb | `ttbbank.com` | untested | https://www.ttbbank.com/en/personal/credit-cards |
| 57 | TH | issuer | offers | ttb | `ttbbank.com` | untested | https://www.ttbbank.com/en/personal/credit-cards/card-type/ttb-disney-credit-cards |
| 58 | TH | issuer | cards | CardX | `cardx.co.th` | untested | https://www.cardx.co.th/th-TH/credit-card/catalog |
| 58 | TH | issuer | offers | CardX | `cardx.co.th` | untested | https://www.cardx.co.th/th-TH/credit-card/promotion |
| 59 | TH | issuer | cards | AEON Thana Sinsap | `aeon.co.th` | untested | https://www.aeon.co.th/aeon/cards/?language_id=1 |
| 59 | TH | issuer | offers | AEON Thana Sinsap | `aeon.co.th` | untested | https://www.aeon.co.th/aeon/promotions/?language_id=1, https://www.aeon.co.th/aeon/promotions/credit-card?language_id=1 |
| 60 | TH | issuer | cards | KTC | `ktc.co.th` | untested | https://www.ktc.co.th/en/credit-card |
| 60 | TH | issuer | offers | KTC | `ktc.co.th` | untested | https://www.ktc.co.th/en/promotion |
| 61 | TH | issuer | cards | Krungsri Card | `krungsricard.com` | untested | https://www.krungsricard.com/en/product |
| 61 | TH | issuer | offers | Krungsri Card | `krungsricard.com` | untested | https://www.krungsricard.com/en/promotion |
| 62 | TH | issuer | cards | UOB Thailand | `uob.co.th` | untested | https://www.uob.co.th/personal-en/credit-cards.page, https://www.uob.co.th/personal-en/credit-cards/compare.page, https://www.uob.co.th/personal-en/credit-cards/cash-back/uob-tmrw-credit-card.page |
| 62 | TH | issuer | offers | UOB Thailand | `uob.co.th` | untested | https://www.uob.co.th/personal-en/credit-cards/promotions.page, https://www.uob.co.th/personal-en/credit-cards/welcome-offers.page |
| 63 | ID | issuer | cards | Bank Mayapada | `bankmayapada.com` | untested | https://www.bankmayapada.com/en/product/loan/mycreditcard |
| 63 | ID | issuer | offers | Bank Mayapada | `bankmayapada.com` | untested | https://www.bankmayapada.com/en/product/loan/mycreditcard, https://www.bankmayapada.com/en/our-program/ |
| 64 | ID | issuer | cards | ICBC Indonesia | `icbc.co.id` | untested | https://www.icbc.co.id/en/column/1438058791093813429.html |
| 64 | ID | issuer | offers | ICBC Indonesia | `icbc.co.id` | untested | https://www.icbc.co.id/en/column/893542908433969153.html |
| 64 | ID | issuer | cards | ICBC Indonesia | `indonesia.icbc.com.cn` | untested |  |
| 64 | ID | issuer | offers | ICBC Indonesia | `indonesia.icbc.com.cn` | untested |  |
| 65 | ID | issuer | cards | HSBC Indonesia | `hsbc.co.id` | untested | https://www.hsbc.co.id/en-id/credit-cards/, https://www.hsbc.co.id/en-id/credit-cards/products/live-plus/, https://www.hsbc.co.id/en-id/credit-cards/products/premier-mastercard/, https://www.hsbc.co.id/en-id/credit-cards/products/visa-signature/, https://www.hsbc.co.id/en-id/credit-cards/products/visa-platinum/, https://www.hsbc.co.id/en-id/credit-cards/rates-and-fees/ |
| 65 | ID | issuer | offers | HSBC Indonesia | `hsbc.co.id` | untested | https://www.hsbc.co.id/en-id/credit-cards/offers/, https://www.hsbc.co.id/en-id/credit-cards/rewards/ |
| 66 | ID | issuer | cards | Bank Sinarmas | `banksinarmas.com` | untested | https://www.banksinarmas.com/id/personal/produk/kartukredit |
| 66 | ID | issuer | offers | Bank Sinarmas | `banksinarmas.com` | untested | https://www.banksinarmas.com/id/personal/produk/kartukredit/promo |
| 67 | ID | issuer | cards | OCBC Indonesia | `ocbc.id` | untested | https://www.ocbc.id/en/individu/kartu-transaksi/kartu-kredit, https://www.ocbc.id/en/individu/kartu-transaksi/kartu-partnership |
| 67 | ID | issuer | offers | OCBC Indonesia | `ocbc.id` | untested | https://www.ocbc.id/en/promo |
| 68 | ID | issuer | cards | CIMB Niaga | `cimbniaga.co.id` | untested | https://www.cimbniaga.co.id/id/personal/kartu-kredit |
| 68 | ID | issuer | offers | CIMB Niaga | `cimbniaga.co.id` | untested | https://www.cimbniaga.co.id/id/personal/promo/index |
| 69 | ID | issuer | cards | Bank Danamon | `danamon.co.id` | untested | https://www.danamon.co.id/en/Personal/KartuTransaksi/Kartu-Kredit |
| 69 | ID | issuer | offers | Bank Danamon | `danamon.co.id` | untested | https://www.danamon.co.id/en/promo |
| 70 | ID | issuer | cards | Bank Mega | `bankmega.com` | untested | https://bankmega.com/id/personal/kartu-kredit/ |
| 70 | ID | issuer | offers | Bank Mega | `bankmega.com` | untested | https://bankmega.com/id/promo/ |
| 71 | ID | issuer | cards | Bank Mandiri | `bankmandiri.co.id` | untested |  |
| 71 | ID | issuer | offers | Bank Mandiri | `bankmandiri.co.id` | untested | https://www.bankmandiri.co.id/en/promo-mandiri |
| 71 | ID | issuer | cards | Bank Mandiri | `mandirikartukredit.com` | untested |  |
| 71 | ID | issuer | offers | Bank Mandiri | `mandirikartukredit.com` | untested |  |
| 72 | ID | issuer | cards | BCA | `bca.co.id` | untested | https://www.bca.co.id/en/Individu/produk/Kartu-Kredit, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/pilihan-kartu, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Everyday-Card, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Card-Platinum, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/kartu-kredit-indonesia, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Sq-Visa-Signature, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Sq-Visa-infinite, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Singapore-Airlines-PPS-Club-Visa-Infinite-Card, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Visa-Batman, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Visa-Black-Signature, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Mastercard-Black, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/bca-blibli-tiket-mastercard, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Mastercard-Platinum, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Mastercard-World, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/JCB-Black, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/Union-Pay, https://www.bca.co.id/en/Individu/produk/Kartu-Kredit/American-Express |
| 72 | ID | issuer | offers | BCA | `bca.co.id` | untested |  |
| 72 | ID | issuer | cards | BCA | `promo.bca.co.id` | untested |  |
| 72 | ID | issuer | offers | BCA | `promo.bca.co.id` | untested | https://promo.bca.co.id/en/all?productType=kartu-kredit |
| 73 | PH | issuer | cards | Asia United Bank | `aub.com.ph` | untested | https://www.aub.com.ph/, https://www.aub.com.ph/creditcards/ |
| 73 | PH | issuer | offers | Asia United Bank | `aub.com.ph` | untested | https://www.aub.com.ph/announce |
| 73 | PH | issuer | cards | Asia United Bank | `online.aub.ph` | untested |  |
| 73 | PH | issuer | offers | Asia United Bank | `online.aub.ph` | untested |  |
| 74 | PH | issuer | cards | RCBC | `rcbc.com` | untested | https://www.rcbc.com/ |
| 74 | PH | issuer | offers | RCBC | `rcbc.com` | untested | https://www.rcbc.com/promos, https://www.rcbc.com/mastercard-debit-deals |
| 74 | PH | issuer | cards | RCBC | `rcbccredit.com` | untested |  |
| 74 | PH | issuer | offers | RCBC | `rcbccredit.com` | untested |  |
| 75 | PH | issuer | cards | Metrobank | `metrobank.com.ph` | untested | https://www.metrobank.com.ph/personal/cards/credit-cards, https://www.metrobank.com.ph/personal/cards/credit-cards/comparison-page |
| 75 | PH | issuer | offers | Metrobank | `metrobank.com.ph` | untested | https://www.metrobank.com.ph/promos, https://www.metrobank.com.ph/personal/cards/credit-cards/rewards-offers, https://www.metrobank.com.ph/personal/cards/credit-cards/zero-percent-installment-partners |
| 76 | PH | issuer | cards | HSBC Philippines | `hsbc.com.ph` | untested | https://www.hsbc.com.ph/credit-cards/products/, https://www.hsbc.com.ph/credit-cards/compare/, https://www.hsbc.com.ph/credit-cards/products/other-cards/, https://www.hsbc.com.ph/credit-cards/products/liveplus/, https://www.hsbc.com.ph/credit-cards/products/red-mastercard/, https://www.hsbc.com.ph/credit-cards/products/premier-travel/, https://www.hsbc.com.ph/credit-cards/products/premier/ |
| 76 | PH | issuer | offers | HSBC Philippines | `hsbc.com.ph` | untested | https://www.hsbc.com.ph/credit-cards/offers/latest/, https://www.hsbc.com.ph/credit-cards/offers/, https://www.hsbc.com.ph/credit-cards/offers/premier/, https://www.hsbc.com.ph/credit-cards/offers/red-hot-deals/, https://www.hsbc.com.ph/credit-cards/offers/visa/, https://www.hsbc.com.ph/credit-cards/offers/rewards-redemption/, https://www.hsbc.com.ph/credit-cards/features/caltex-rebate/, https://www.hsbc.com.ph/premier/rewards-and-offers/ |
| 76 | PH | issuer | cards | HSBC Philippines | `offers.hsbc.com.ph` | untested |  |
| 76 | PH | issuer | offers | HSBC Philippines | `offers.hsbc.com.ph` | untested |  |
| 77 | PH | issuer | cards | EastWest Bank | `eastwestbanker.com` | untested | https://www.eastwestbanker.com/cards/creditcards |
| 77 | PH | issuer | offers | EastWest Bank | `eastwestbanker.com` | untested | https://www.eastwestbanker.com/promos |
| 78 | PH | issuer | cards | Bank of the Philippine Islands | `bpi.com.ph` | untested | https://www.bpi.com.ph/personal/cards, https://www.bpi.com.ph/personal/cards/credit-cards |
| 78 | PH | issuer | offers | Bank of the Philippine Islands | `bpi.com.ph` | untested | https://www.bpi.com.ph/personal/rewards-and-promotions, https://www.bpi.com.ph/personal/rewards-and-promotions/promos |
| 79 | TH | issuer | cards | Bangkok Bank | `bangkokbank.com` | untested | https://www.bangkokbank.com/en/personal/cards/credit-cards |
| 79 | TH | issuer | offers | Bangkok Bank | `bangkokbank.com` | untested | https://www.bangkokbank.com/en/personal/cards/credit-cards/promotions, https://www.bangkokbank.com/apiaem/content/bangkokbank/en/personal/cards/credit-cards/promotions.allpromo.json |
| 80 | ID | issuer | cards | Permata Bank | `permatabank.com` | untested | https://www.permatabank.com/id/consumer, https://www.permatabank.com/id/permatastore/ |
| 80 | ID | issuer | offers | Permata Bank | `permatabank.com` | untested | https://www.permatabank.com/id/promotions |
| 81 | PH | issuer | cards | PNB | `pnb.com.ph` | untested | https://www.pnb.com.ph/cards |
| 81 | PH | issuer | offers | PNB | `pnb.com.ph` | untested | https://www.pnb.com.ph/promos |
| after-34 | MY | issuer | cards | ICBC Malaysia | `icbcmy.com` | untested | https://www.icbcmy.com/en/column/1438058793715253368.html |
| after-34 | MY | issuer | offers | ICBC Malaysia | `icbcmy.com` | untested | https://www.icbcmy.com/en/column/1438058489762431140.html, https://www.icbcmy.com/en/column/1438058492186738902.html |
| after-34 | MY | issuer | cards | ICBC Malaysia | `v.icbc.com.cn` | untested |  |
| after-34 | MY | issuer | offers | ICBC Malaysia | `v.icbc.com.cn` | untested |  |
| C1 | MY | network | offers | Mastercard | `mastercard.com` | untested |  |
| C1 | MY | network | offers | Mastercard | `priceless.com` | untested |  |
| C1 | MY | network | offers | Mastercard | `specials.priceless.com` | untested | https://specials.priceless.com/ |
| C2 | SG | network | offers | Mastercard | `mastercard.com` | untested |  |
| C2 | SG | network | offers | Mastercard | `priceless.com` | untested |  |
| C2 | SG | network | offers | Mastercard | `specials.priceless.com` | untested | https://specials.priceless.com/ |
| C3 | MY | network | offers | JCB | `jcb.co.jp` | untested |  |
| C3 | MY | network | offers | JCB | `specialoffers.jcb` | untested | https://www.specialoffers.jcb/, https://www.specialoffers.jcb/en/campaign/d/southeast-and-south-asia/malaysia/, https://www.specialoffers.jcb/en/offers/d/southeast-and-south-asia/malaysia/ |
| C4 | SG | network | offers | JCB | `jcb.co.jp` | untested |  |
| C4 | SG | network | offers | JCB | `specialoffers.jcb` | untested | https://www.specialoffers.jcb/, https://www.specialoffers.jcb/en/campaign/d/southeast-and-south-asia/singapore/, https://www.specialoffers.jcb/en/offers/d/southeast-and-south-asia/singapore/ |
| C5 | MY | network | offers | Visa | `visa.com` | untested |  |
| C5 | MY | network | offers | Visa | `visa.com.my` | untested | https://www.visa.com.my/ |
| C6 | SG | network | offers | Visa | `visa.com` | untested |  |
| C6 | SG | network | offers | Visa | `visa.com.sg` | untested | https://www.visa.com.sg/ |
| C7 | MY | network | offers | UnionPay | `unionpayintl.com` | untested | https://www.unionpayintl.com/my/ |
| C8 | SG | network | offers | UnionPay | `unionpayintl.com` | untested | https://www.unionpayintl.com/sg/ |
| C9 | MY | network | offers | American Express | `americanexpress.com` | untested |  |
| C10 | SG | network | offers | American Express | `americanexpress.com` | untested |  |
| C11 | MY | network | offers | Diners Club | `dinersclub.com` | untested |  |
| C12 | SG | network | offers | Diners Club | `dinersclub.com` | untested |  |
| C13 | HK | network | offers | Mastercard | `mastercard.com` | untested |  |
| C13 | HK | network | offers | Mastercard | `priceless.com` | untested |  |
| C13 | HK | network | offers | Mastercard | `specials.priceless.com` | untested | https://specials.priceless.com/ |
| C14 | HK | network | offers | JCB | `jcb.co.jp` | untested |  |
| C14 | HK | network | offers | JCB | `specialoffers.jcb` | untested | https://www.specialoffers.jcb/, https://www.specialoffers.jcb/en/campaign/d/east-asia/hong-kong/, https://www.specialoffers.jcb/en/offers/d/east-asia/hong-kong/ |
| C15 | HK | network | offers | Visa | `visa.com` | untested |  |
| C16 | HK | network | offers | UnionPay | `unionpayintl.com` | untested | https://www.unionpayintl.com/hk/ |
| C17 | HK | network | offers | American Express | `americanexpress.com` | untested |  |
| C18 | TH | network | offers | Mastercard | `mastercard.com` | untested |  |
| C18 | TH | network | offers | Mastercard | `priceless.com` | untested |  |
| C18 | TH | network | offers | Mastercard | `specials.priceless.com` | untested | https://specials.priceless.com/ |
| C19 | TH | network | offers | JCB | `jcb.co.jp` | untested |  |
| C19 | TH | network | offers | JCB | `specialoffers.jcb` | untested | https://www.specialoffers.jcb/ |
| C20 | TH | network | offers | Visa | `visa.com` | untested |  |
| C21 | TH | network | offers | UnionPay | `unionpayintl.com` | untested |  |
| C22 | TH | network | offers | American Express | `americanexpress.com` | untested |  |
| C23 | ID | network | offers | Mastercard | `mastercard.com` | untested |  |
| C23 | ID | network | offers | Mastercard | `priceless.com` | untested |  |
| C23 | ID | network | offers | Mastercard | `specials.priceless.com` | untested | https://specials.priceless.com/ |
| C24 | ID | network | offers | JCB | `jcb.co.jp` | untested |  |
| C24 | ID | network | offers | JCB | `specialoffers.jcb` | untested | https://www.specialoffers.jcb/ |
| C25 | ID | network | offers | Visa | `visa.com` | untested |  |
| C26 | ID | network | offers | UnionPay | `unionpayintl.com` | untested |  |
| C27 | ID | network | offers | American Express | `americanexpress.com` | untested |  |
| C28 | PH | network | offers | Mastercard | `mastercard.com` | untested |  |
| C28 | PH | network | offers | Mastercard | `priceless.com` | untested |  |
| C28 | PH | network | offers | Mastercard | `specials.priceless.com` | untested | https://specials.priceless.com/ |
| C29 | PH | network | offers | JCB | `jcb.co.jp` | untested |  |
| C29 | PH | network | offers | JCB | `specialoffers.jcb` | untested |  |
| C30 | PH | network | offers | Visa | `visa.com` | untested |  |
| C31 | PH | network | offers | UnionPay | `unionpayintl.com` | untested |  |
| C32 | PH | network | offers | American Express | `americanexpress.com` | untested |  |
