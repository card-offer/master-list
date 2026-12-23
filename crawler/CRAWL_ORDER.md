# Crawl order

This file gives each issuer, regulator site and network offer site its order number and its official hosts. `tools/build_sources.py` reads the issuer numbers from the tables below and writes them to `crawler/sources.json` as `full_crawl_order`. `crawler/NEXT_CRAWLS.md` says which crawls are open now.

The notes come from the issuer census of November 2026. They tell you how to read the site. They do not give the current coverage: `crawl.status` and `crawl.note` in `{cc}/issuers.json` do that.

Give a new issuer the next free number, after the maintainer accepts it.

## Issuers

### Singapore

| Order | Issuer ID | Name | Official domains | Note |
|---|---|---|---|---|
| 1 | `sg-cimb` | CIMB Singapore | cimb.com.sg, deals.cimb.com |  |
| 2 | `sg-gxs` | GXS Bank | cdn.prod.website-files.com, gxs.com.sg |  |
| 3 | `sg-maribank` | MariBank | banking-aka-storage.maribank.com.sg, maribank.sg |  |
| 4 | `sg-trust` | Trust Bank | trustbank.sg |  |
| 5 | `sg-icbc` | ICBC Singapore | icbc.com.sg |  |
| 6 | `sg-boc` | Bank of China Singapore | bankofchina.com | No offers were found before. |
| 7 | `sg-amex` | American Express Singapore | americanexpress.com | Singapore pages only. |
| 8 | `sg-citi` | Citibank Singapore | citibank.com.sg | Some offers are in the app only. Record them as blocked. |
| 9 | `sg-hsbc` | HSBC Singapore | cardpromotions.hsbc.com.sg, hsbc.com.sg |  |
| 10 | `sg-dcs` | DCS Card Centre | cards.dcscc.com, dcscc.com, static.dcscc.com |  |
| 11 | `sg-uob` | UOB | uob.com.sg | Coverage was thin before. |
| 12 | `sg-posb` | POSB | dbs.com.sg, posb.com.sg | POSB cards only. DBS cards go under `sg-dbs`. |
| 13 | `sg-dbs` | DBS Bank | dbs.com.sg |  |
| 14 | `sg-maybank` | Maybank Singapore | cardspromo.maybank2u.com.sg, maybank2u.com.sg |  |
| 15 | `sg-standard-chartered` | Standard Chartered Singapore | av.sc.com, sc.com | Singapore pages only (sc.com/sg). |
| 16 | `sg-ocbc` | OCBC | ocbc.com | Terms are in popups on the listing. Use terms scope `listing_popup` and hash the full popup text. |

### Malaysia

| Order | Issuer ID | Name | Official domains | Note |
|---|---|---|---|---|
| 17 | `my-al-rajhi` | Al Rajhi Bank Malaysia | alrajhibank.com.my |  |
| 18 | `my-bsn` | BSN | bsn.com.my |  |
| 19 | `my-bank-rakyat` | Bank Rakyat | bankrakyat.com.my |  |
| 20 | `my-ocbc` | OCBC Malaysia | ocbc.com.my |  |
| 21 | `my-aeon-credit` | AEON Credit Service | myaeoncredit.com.my |  |
| 22 | `my-alliance` | Alliance Bank | alliancebank.com.my |  |
| 23 | `my-bank-islam` | Bank Islam | bankislam.com |  |
| 24 | `my-muamalat` | Bank Muamalat | muamalat.com.my |  |
| 25 | `my-hong-leong` | Hong Leong Bank | hlb.com.my |  |
| 26 | `my-affin` | Affin Bank | affinalways.com |  |
| 27 | `my-cimb` | CIMB Bank | cimb.com.my | If the deals are on deals.cimb.com, report it. The host is not in this issuer's domains. |
| 28 | `my-public-bank` | Public Bank | pbebank.com |  |
| 29 | `my-uob` | UOB Malaysia | uob.com.my |  |
| 30 | `my-hsbc` | HSBC Malaysia | hsbc.com.my, sp.hsbc.com.my, hsbcamanah.com.my |  |
| 31 | `my-ambank` | AmBank | ambank.com.my | 35 cards is high. Check for the same card under two names. |
| 32 | `my-standard-chartered` | Standard Chartered Malaysia | av.sc.com, sc.com | Malaysia pages only (sc.com/my). |
| 33 | `my-rhb` | RHB Bank | rhbgroup.com |  |
| 34 | `my-maybank` | Maybank | maybank2u.com.my, maybank.com | The site did not answer before. If it fails, record it and continue. |


### Hong Kong

These are new issuers from the 2026-11-13 phase 1 census. The maintainer accepted each issuer and each official domain on 20 Nov 2026. The order: digital issuers and the smaller local catalogues first, then the larger catalogues.

| Order | Issuer ID | Name | Official domains | Note |
|---|---|---|---|---|
| 35 | `hk-mox` | Mox Bank | mox.com | Digital bank. Homepage states Mox Credit Card. |
| 36 | `hk-fubon` | Fubon Bank (Hong Kong) | fubonbank.com.hk | Use the English homepage as the entry until the products page returns a full listing. |
| 37 | `hk-chong-hing` | Chong Hing Bank | chbank.com | Use the English homepage as the entry until a product URL returns a full listing. |
| 38 | `hk-cmb-wing-lung` | CMB Wing Lung Bank | cmbwinglungbank.com |  |
| 39 | `hk-dah-sing` | Dah Sing Bank | dahsing.com |  |
| 40 | `hk-bocom-hk` | Bank of Communications (Hong Kong) | hk.bankcomm.com | Traditional Chinese card listing. No English listing was found. |
| 41 | `hk-ccb-asia` | CCB Asia | asia.ccb.com |  |
| 42 | `hk-icbc-asia` | ICBC Asia | icbcasia.com |  |
| 43 | `hk-ocbc` | OCBC Bank (Hong Kong) | ocbc.com.hk | Hong Kong pages only (ocbc.com.hk), not ocbc.com. |
| 44 | `hk-bea` | Bank of East Asia | hkbea.com |  |
| 45 | `hk-citi` | Citibank (Hong Kong) | citibank.com.hk, www1.citibank.com.hk | CITIBANK, N.A. shares the official website; its consumer cards go under this issuer. |
| 46 | `hk-cncbi` | China CITIC Bank International | cncbinternational.com | Ordinary browser mode. robots.txt was 403 (robots_unreadable). Plain HTTP was bot_wall. |
| 47 | `hk-standard-chartered` | Standard Chartered Hong Kong | sc.com | Hong Kong pages only (sc.com/hk). |
| 48 | `hk-hang-seng` | Hang Seng Bank | hangseng.com |  |
| 49 | `hk-dbs` | DBS Hong Kong | dbs.com.hk, cards.dbs.com.hk | Hong Kong pages only (dbs.com.hk), not dbs.com.sg. |
| 50 | `hk-hsbc` | HSBC Hong Kong | hsbc.com.hk, redhotoffers.hsbc.com.hk |  |
| 51 | `hk-bochk` | Bank of China (Hong Kong) | bochk.com, boci.com.hk | Chiyu Bank credit cards are issued by BOC Credit Card (International) Limited and go under this issuer. |

### Thailand

These are new issuers from the 2026-11-13 phase 1 census in `crawler/ISSUER_CENSUS.md`. The maintainer accepted each issuer and each official domain on 20 Nov 2026.

| Order | Issuer ID | Name | Official domains | Note |
|---|---|---|---|---|
| 52 | `th-lotuss-money` | Lotus's Money | lotussmoney.com | Catalogue https://www.lotussmoney.com/credit-card |
| 53 | `th-first-choice` | Krungsri First Choice | firstchoice.co.th | Legal name บริษัท อยุธยา แคปปิตอล เซอร์วิสเซส. Catalogue https://www.firstchoice.co.th/cards |
| 54 | `th-icbc-thai` | ICBC Thai | icbcthai.com | Catalogue https://www.icbcthai.com/th/column/1438059017405874179.html |
| 55 | `th-gsb` | Government Savings Bank | gsb.or.th | Cards category https://www.gsb.or.th/personal/card/ |
| 56 | `th-amex` | American Express (Thai) | americanexpress.com | Thailand pages only. Compare https://www.americanexpress.com/th/th/compare-credit-cards/ |
| 57 | `th-ttb` | ttb | ttbbank.com | Credit card promotions were found; no product catalogue URL yet. |
| 58 | `th-cardx` | CardX | cardx.co.th | Catalogue https://www.cardx.co.th/th-TH/credit-card/catalog. Ordinary browser. A linked host info.cardx.co.th is not in official_domains. |
| 59 | `th-aeon` | AEON Thana Sinsap | aeon.co.th | Catalogue https://www.aeon.co.th/aeon/cards/ |
| 60 | `th-ktc` | KTC | ktc.co.th | Catalogue https://www.ktc.co.th/credit-card |
| 61 | `th-krungsri-card` | Krungsri Card | krungsricard.com | Catalogue https://www.krungsricard.com/th/product |
| 62 | `th-uob` | UOB Thailand | uob.co.th | Ordinary browser. Listing https://www.uob.co.th/personal/credit-cards.page |
| 79 | `th-bangkok-bank` | Bangkok Bank | bangkokbank.com | Census recheck 2026-11-20. Ordinary browser read the catalogue after plain requests timed out. |

### Indonesia

These are new issuers from the 2026-11-13 phase 1 census in `crawler/ISSUER_CENSUS.md`. The maintainer accepted each issuer and each official domain on 20 Nov 2026.

| Order | Issuer ID | Name | Official domains | Note |
|---|---|---|---|---|
| 63 | `id-mayapada` | Bank Mayapada | bankmayapada.com | Catalogue: https://www.bankmayapada.com/id/produk/pinjaman/mycreditcard |
| 64 | `id-icbc` | ICBC Indonesia | icbc.co.id, indonesia.icbc.com.cn | Catalogue: https://indonesia.icbc.com.cn/ (host accepted on 20 Dec 2026). |
| 65 | `id-hsbc` | HSBC Indonesia | hsbc.co.id | Catalogue: https://www.hsbc.co.id/en-id/credit-cards/ |
| 66 | `id-sinarmas` | Bank Sinarmas | banksinarmas.com | Catalogue: https://www.banksinarmas.com/id/personal/produk/kartukredit |
| 67 | `id-ocbc` | OCBC Indonesia | ocbc.id | Catalogue: https://www.ocbc.id/id/individu/kartu-transaksi/kartu-kredit |
| 68 | `id-cimb` | CIMB Niaga | cimbniaga.co.id | Catalogue: https://www.cimbniaga.co.id/id/personal/kartu-kredit |
| 69 | `id-danamon` | Bank Danamon | danamon.co.id | Catalogue: https://www.danamon.co.id/Personal/KartuTransaksi/Kartu-Kredit |
| 70 | `id-mega` | Bank Mega | bankmega.com | Catalogue: https://bankmega.com/id/personal/kartu-kredit/. applykartukredit.bankmega.com was seen and was not added. |
| 71 | `id-mandiri` | Bank Mandiri | bankmandiri.co.id, mandirikartukredit.com | Catalogue: mandirikartukredit.com (host accepted on 20 Dec 2026). |
| 72 | `id-bca` | BCA | bca.co.id, promo.bca.co.id | Catalogue: https://www.bca.co.id/id/individu/produk/kartu-kredit. promo.bca.co.id was added from links on that page. |
| 80 | `id-permata` | Permata Bank | permatabank.com | Census recheck 2026-11-20. Real-Chrome mode only; plain and browser were bot_wall. |

### Philippines

These are new issuers from the 2026-11-13 phase 1 census in `crawler/ISSUER_CENSUS.md`. The maintainer accepted each issuer and each official domain on 20 Nov 2026.

| Order | Issuer ID | Name | Official domains | Note |
|---|---|---|---|---|
| 73 | `ph-aub` | Asia United Bank | aub.com.ph, online.aub.ph |  |
| 74 | `ph-rcbc` | RCBC | rcbc.com, rcbccredit.com |  |
| 75 | `ph-metrobank` | Metrobank | metrobank.com.ph | The homepage links apply.metrobank.com.ph for credit card applications. That host is not in official_domains. |
| 76 | `ph-hsbc` | HSBC Philippines | hsbc.com.ph, offers.hsbc.com.ph |  |
| 77 | `ph-eastwest` | EastWest Bank | eastwestbanker.com | Credit card listing and promos are on this host. |
| 78 | `ph-bpi` | Bank of the Philippine Islands | bpi.com.ph | Credit card listing and rewards pages are on this host. Application links go to www2.bpi.com.ph. BPI Direct BanKO is same_group on this site. |
| 81 | `ph-pnb` | PNB | pnb.com.ph | Census recheck 2026-11-20. Real-Chrome mode only; plain and browser were bot_wall. |

## Regulator sites

These sites are permitted only in a census, to find issuers (`crawler/COMPLETE_INSTRUCTION.md` section 5). Do not use them as a source for a card or an offer.

| Order | Country | Regulator | Host | Note |
|---|---|---|---|---|
| phase-1 | MY | Bank Negara Malaysia | bnm.gov.my | The lists of credit card issuers (banks and non-banks) and charge card issuers. |
| phase-1 | SG | Monetary Authority of Singapore | eservices.mas.gov.sg | The Financial Institutions Directory. Read the categories Local Bank, Qualifying Full Bank, Full Bank, Digital Full Bank, Wholesale Bank, and Credit and Charge Card Licensee. |
| phase-1 | HK | Hong Kong Monetary Authority | hkma.gov.hk | The lists of Licensed Banks, Restricted Licence Banks, Deposit-taking Companies and Digital Banks, and the official Excel contact list (addr.xls). The interactive register is also on vpr.hkma.gov.hk. |
| phase-1 | TH | Bank of Thailand | bot.or.th | The list of financial institutions and non-banks, including licensed non-bank credit card operators (license 0700). |
| phase-1 | ID | Otoritas Jasa Keuangan | ojk.go.id | Bank-address list (Juni 2026) and finance-company directory (Juli 2026). |
| phase-1 | ID | Bank Indonesia | bi.go.id | PJP licensee directory. The public filter and Unduh control are forms and were not submitted in the 2026-11-13 census. |
| phase-1 | PH | Bangko Sentral ng Pilipinas | bsp.gov.ph | Directory of Banks and Non-Bank Financial Institutions: All Banks, Digital Banks, and Credit Card Company. |

These redirect destinations are also permitted in a census only. They are not in any issuer's `official_domains`.

| Official starting URL | Permitted destination host | Country limit |
|---|---|---|
| https://www.mbsbbank.com/ | `www.mbsb.com` | Malaysia product check. |
| https://www.hdfcbank.com/ | `www.hdfc.bank.in` | India products do not prove that the bank issues consumer cards in Singapore. |
| https://www.icicibank.com/ | `www.icici.bank.in` | India products do not prove that the bank issues consumer cards in Singapore. |

## Network offer sites (Track C)

One run is one network and one location. The method is in `crawler/COMPLETE_INSTRUCTION.md` section 7. Crawl only hosts that are already in `config/networks.json`. If a country offer host is not in `official_domains`, report it. Do not crawl it.

| Order | Network ID | Location | Official offer host | Entry URLs | Note |
|---|---|---|---|---|---|
| C1 | `mastercard` | MY | specials.priceless.com | https://specials.priceless.com/ | Also official: mastercard.com, priceless.com. |
| C2 | `mastercard` | SG | specials.priceless.com | https://specials.priceless.com/ | Same host. The site lists Singapore as a location. |
| C3 | `jcb` | MY | specialoffers.jcb | https://www.specialoffers.jcb/ , https://www.specialoffers.jcb/en/campaign/d/southeast-and-south-asia/malaysia/ , https://www.specialoffers.jcb/en/offers/d/southeast-and-south-asia/malaysia/ | JCB Special Offers. Also official: jcb.co.jp. See `crawler/HARD_SITES.md`. |
| C4 | `jcb` | SG | specialoffers.jcb | https://www.specialoffers.jcb/ , https://www.specialoffers.jcb/en/campaign/d/southeast-and-south-asia/singapore/ , https://www.specialoffers.jcb/en/offers/d/southeast-and-south-asia/singapore/ | Same host. |
| C5 | `visa` | MY | visa.com.my | https://www.visa.com.my/ | visa.com redirects here. visa.com.my is in the Visa official_domains. |
| C6 | `visa` | SG | visa.com.sg | https://www.visa.com.sg/ | visa.com.sg is in the Visa official_domains. |
| C7 | `unionpay` | MY | unionpayintl.com | https://www.unionpayintl.com/my/ |  |
| C8 | `unionpay` | SG | unionpayintl.com | https://www.unionpayintl.com/sg/ |  |
| C9 | `amex` | MY | americanexpress.com |  | Network offer pages on this host, not the Singapore issuer catalogue. |
| C10 | `amex` | SG | americanexpress.com |  | Same host as `sg-amex`. Keep network offers in a network run. |
| C11 | `diners` | MY | dinersclub.com |  |  |
| C12 | `diners` | SG | dinersclub.com |  |  |
| C13 | `mastercard` | HK | specials.priceless.com | https://specials.priceless.com/ | Same host. The site lists Hong Kong SAR as a location. Also official: mastercard.com, priceless.com. |
| C14 | `jcb` | HK | specialoffers.jcb | https://www.specialoffers.jcb/ , https://www.specialoffers.jcb/en/campaign/d/east-asia/hong-kong/ , https://www.specialoffers.jcb/en/offers/d/east-asia/hong-kong/ | JCB Special Offers, East Asia / Hong Kong. Also official: jcb.co.jp. |
| C15 | `visa` | HK | visa.com |  | The host is official. A country offer host that is not in `official_domains` must be reported, not crawled. |
| C16 | `unionpay` | HK | unionpayintl.com | https://www.unionpayintl.com/hk/ | Official home links Hong Kong SAR at /hk/. |
| C17 | `amex` | HK | americanexpress.com |  | Network offer pages on this host, not an issuer catalogue. |
| C18 | `mastercard` | TH | specials.priceless.com | https://specials.priceless.com/ | Also official: mastercard.com, priceless.com.  |
| C19 | `jcb` | TH | specialoffers.jcb | https://www.specialoffers.jcb/ | Also official: jcb.co.jp. No Thailand path was confirmed in this census, so only the host root is listed. |
| C20 | `visa` | TH | visa.com |  | The host is official. A country offer host that is not in official_domains must be reported, not crawled. |
| C21 | `unionpay` | TH | unionpayintl.com |  | No Thailand path was confirmed in this census. |
| C22 | `amex` | TH | americanexpress.com |  | Network offer pages on this host, not the Thailand issuer catalogue. |
| C23 | `mastercard` | ID | specials.priceless.com | https://specials.priceless.com/ | Same official hosts as C1 and C2: mastercard.com, priceless.com, specials.priceless.com. An Indonesia path that is not already in `official_domains` must be reported, not crawled. |
| C24 | `jcb` | ID | specialoffers.jcb | https://www.specialoffers.jcb/ | Same official hosts as C3 and C4: specialoffers.jcb, jcb.co.jp. No Indonesia campaign path is listed until it is confirmed on the official site. |
| C25 | `visa` | ID | visa.com |  | The host is official. A country offer host that is not in `official_domains` must be reported, not crawled. |
| C26 | `unionpay` | ID | unionpayintl.com |  | The host is official. Do not invent a /id/ path. A country path that is not in `official_domains` must be reported, not crawled. |
| C27 | `amex` | ID | americanexpress.com |  | Network offer pages on this host, not an issuer catalogue. |
| C28 | `mastercard` | PH | specials.priceless.com | https://specials.priceless.com/ | The site lists the Philippines as a location. Also official: mastercard.com, priceless.com. |
| C29 | `jcb` | PH | specialoffers.jcb |  | Also official: jcb.co.jp. A Philippines entry URL was not recorded in this census. |
| C30 | `visa` | PH | visa.com |  | The host is official. A country offer host that is not in official_domains must be reported, not crawled. |
| C31 | `unionpay` | PH | unionpayintl.com |  | |
| C32 | `amex` | PH | americanexpress.com |  | Network offer pages on this host. |
