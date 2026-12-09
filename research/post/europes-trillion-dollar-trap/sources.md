# Source register

Keys are used in `assumptions.json`, `models/accounting.py` and the claim ledger. Article reference numbers are in brackets.
Status: **P** primary/official statistic · **I** institutional research · **A** peer-reviewed or academic · **C** consultancy · **S** secondary report · **M** author's model.

| Key | Status | Source | Date | What is used | Article ref |
|---|---|---|---|---|---|
| `EUROSTAT_CHINA` | P | Eurostat, Trade in goods with China in 2025, https://ec.europa.eu/eurostat/de/web/products-eurostat-news/w/ddn-20260410-2 | 2026-04-10 | Deficit €359.8bn; imports €559.4bn; exports €199.6bn | [1] |
| `EUROSTAT_ENERGY` | P | Eurostat, EU imports of energy products decreased again in 2025, https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260325-3 | 2026-03-25 | €336.7bn; −51.4% from €693.4bn (2022) | [2] |
| `ASTERES` | C | Asterès for Cigref, Technological dependence on American software and cloud services, https://www.cigref.fr/wp/wp-content/uploads/2025/05/TECHNOLOGICAL-DEPENDENCE-ON-AMERICAN-SOFTWARE-AND-CLOUD-SERVICES-AN-ASSESSMENT-OF-THE-ECONOMIC-CONSEQUENCES.pdf | 2025-04 | €264bn; interview-based | [3] |
| `EP_SOFTWARE` | I | European Parliament ITRE at-a-glance, https://www.europarl.europa.eu/RegData/etudes/ATAG/2025/780413/ECTI_ATA(2025)780413_EN.pdf | 2025 | Cites €264bn ≈ 1.5% of EU GDP; digital trade deficit > €100bn | [4] |
| `EUROSTAT_TRADE_TOTAL` | P | Eurostat news, https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260326-4 | 2026-03-26 | EU goods surplus €128bn | [5] |
| `ECB_BOP` | P | ECB, Euro area BoP Q4 2025, https://www.ecb.europa.eu/press/stats/bop/2026/html/ecb.bq260409~16fc82b973.en.html | 2026-04-09 | Euro-area CA surplus €276bn (1.7% of GDP) | [6] |
| `EUROSTAT_GDP` | P | Eurostat nama_10_gdp API (data/raw/eurostat_eu_gdp.json) | retrieved 2026-12-08 | EU27 2025 GDP €18,885.19bn | [7] |
| `IMF_WEO` | P | IMF WEO DataMapper API: NGDPD, NGDP_RPCH, LP (data/raw/imf_*.json) | retrieved 2026-12-08 | Country GDP, growth history and projections | [8] |
| `ECB_EXR` | P | ECB EXR.A.USD.EUR.SP00.A (data/raw/ecb_eurusd_annual.csv) | retrieved 2026-12-08 | 2025 average 1.12998 | [9] |
| `NATO_HAGUE` | P | NATO, The Hague Summit Declaration | 2025-06-25 | 5% by 2035; ≥3.5% core; up to 1.5% wider | [10] |
| `NATO_5PCT` | P | NATO, Defence investment and NATO's 5% commitment | updated 2026-06-29 | 2.3% for European Allies and Canada, 2025 | [11] |
| `NATO_SGAR25` | P | NATO Secretary General Annual Report 2025 | 2026-03 | $574bn (2021 prices) | [12] |
| `ECB_BLOG_2025` | I | Bouabdallah et al., ECB Blog, Time to be strategic | 2025-07-25 | €1.2tn (from €800bn); public €510bn; defence €320bn; gap ≥€106bn; EU27, 2025-31 avg | [13] |
| `DRAGHI` | I | The Future of European Competitiveness | 2024-09 | €750-800bn = 4.4-4.7% of 2023 GDP. Sector split not verified | [14] |
| `AEAP` | I | European Commission, COM(2025) 79 and announcement | 2025-02-26 | €45bn 2025, €130bn 2030, €260bn 2040. EUR-Lex text rate-limited; figures from Commission news page | [15] |
| `ECB_TOT_2023` | I | Battistini, Bobasu, Gareis, ECB EB 2/2023 box | 2023-03-27 | 2.4pp; 1.7 income; 0.7 expenditure; −0.6/−0.9/−1.5% | [16] |
| `IFO_2017` | A | Felbermayr, Aichele, Gröschl, ifo Forschungsbericht 79 | 2017 | Russia +3%, €235; Germany +0.2%, €91 | [17] |
| `IFO_BST_2016` | A | Bertelsmann Stiftung focus paper (ifo model), Tables 1, 2, 5 | 2016 | Exports +32%/+60%/+59%; real income by country; shallow vs deep | [18] |
| `ESM_2026` | I | ESM, Euro Area Stability Watch 2026, ch. 2 | 2026-06-24 | 25c / up to 53c; multipliers; budget composition; 1.6%→1.1% | [19] |
| `PEPS_2024` | A | Stamegna, Bonaiuti, Maranzano, Pianta, PEPS 30(4) | 2024-10-22 | Jobs per €1bn; output multipliers; Greenpeace origin | [20] |
| `KIEL_GUNS` | I | Ilzetzki, Kiel Report No. 2 | 2025-02 | GDP +0.9-1.5%; ~80% procurement non-EU | [21] |
| `EPRS_2024` | I | EPRS Cost of Non-Europe mapping | 2024-02-21 | Up to €3tn a year (18% of GDP) | [22] |
| `EPRS_2022` | I | EPRS Digital transformation Cost of Non-Europe | 2022-01-27 | €315bn (2021) to €1.3tn by 2033 | [23] |
| `MGI_2026` | C | McKinsey Global Institute, Agents, robots, and us | 2026-05-12 | $1.1tn / $1.9tn; 58% = 44% + 14% | [24] |
| `IMF_AI_2025` | I | Misch, Park, Pizzinelli, Sher, IMF WP/25/67 | 2025-04-04 | ~1% TFP over 5 years; regulation −30%+ | [25] |
| `AI_INDEX_2026` | I | Stanford AI Index 2026 | 2026-04 | $285.9bn / $20.9bn / $12.4bn; 50 / 30 notable models | [26] |
| `IFR_2025` | I | IFR World Robotics 2025 press releases | 2025-09-25 | China 295,000; EU 67,800; Americas 50,100, US 68% | [27] |
| `SIPRI_2025` | I | SIPRI Trends in International Arms Transfers 2024 | 2025-03 | US 64% of European NATO major-arms imports 2020-24 | [39] |
| `AGEING_2024` | I | European Commission, 2024 Ageing Report | 2024-04-18 | EU potential growth avg 1.3%, euro area 1.2%, 2022-70 | [43] |
| `ECB_AGEING_BOX` | I | ECB EB 5/2024 box | 2024 | Euro-area potential ~0.8% early 2030s | [44] |
| `ORKUSTOFNUN` | P | Orkustofnun electricity data | latest | Hydro 14,195 GWh; geothermal 5,916 GWh | [45] |
| `SSB_2025` | P | Statistics Norway | 2026 | 161.8 TWh; hydro 145.5 TWh; net export 22.8 TWh | [46] |
| `EDF_2025` | P | EDF 2025 annual results | 2026-02-20 | Nuclear 373 TWh; net export 92.3 TWh | [47] |
| `STATCAN` | P | Statistics Canada | 2025-10-22 | 622.2 TWh; hydro 343.5 TWh | [48] |
| `RUSSIA_SO` | S | Enerdata citing Russian System Operator | 2026-01-14 | UES generation 1,166 TWh in 2025 | [49] |
| `GREENLAND_HYDRO` | S | Benzinga citing Government of Greenland tender documents | 2026 | Two sites > 9,500 GWh/yr | [50] |
| `AUTHOR` | M | Author's illustrative assumptions in this package | 2026-12 | Labelled `illustrative` wherever used | [54] |
| `EUROSTAT_RUSSIA_2021` | P | Eurostat, EU trade with Russia 2021, https://ec.europa.eu/eurostat/en/web/products-eurostat-news/-/ddn-20220307-1 ; services: DG Trade, https://policy.trade.ec.europa.eu/eu-trade-relationships-country-and-region/countries-and-regions/russia_en | 2022-03-07 | Goods exports €89bn (2021); services exports €20.5bn (2020) | [55] [56] |
