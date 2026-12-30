# Indonesia nickel: is "Indonesia's hold on nickel" investable from Hooman's accounts?

**Prepared:** 2026-12-30 (PST) by a research sub-agent. This is research only, not a trade instruction. Everything in §6 is a **PROPOSAL and has not been confirmed**. No trades were placed and no sheets were edited.
**Question (Hooman):** "Do some research on Indonesia. I'm very bullish on the country's hold on nickel. Is there a way to get exposure to their nickel mining sector using my accounts?"
**Builds on:** `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/macro_supercycle_metals.md` §3 (July 2026, nickel 3.5/10) and `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/analyst_tracking/data/dixon_notes.md` §4.2 (the approved ~1% Western critical-minerals position: REMX / NEO.TO / GLNCY or VALE).

## Table of contents

1. [Bottom line](#bottom-line)
2. [Confidence legend](#confidence-legend)
3. [§1 What has changed since July 2026](#1-what-has-changed-since-july-2026)
4. [§2 Thesis check: what "Indonesia's hold" is, and who captures the value](#2-thesis-check-what-indonesias-hold-is-and-who-captures-the-value)
   - [2.1 Market share](#21-market-share)
   - [2.2 The policy levers used in 2026](#22-the-policy-levers-used-in-2026)
   - [2.3 Who profits](#23-who-profits)
   - [2.4 Bull case for 2027](#24-bull-case-for-2027)
   - [2.5 Bear case for 2027](#25-bear-case-for-2027)
   - [2.6 Key risks](#26-key-risks)
5. [§3 Investable universe (verified tickers and liquidity)](#3-investable-universe-verified-tickers-and-liquidity)
6. [§4 Account access matrix](#4-account-access-matrix)
7. [§5 Prices and valuation (yfinance)](#5-prices-and-valuation-yfinance)
8. [§6 Recommendation (PROPOSAL)](#6-recommendation-proposal)
   - [6.1 Vehicles](#61-vehicles)
   - [6.2 Size and fit inside the critical-minerals cap](#62-size-and-fit-inside-the-critical-minerals-cap)
   - [6.3 Entry gates (staged thirds, price only)](#63-entry-gates-staged-thirds-price-only)
   - [6.4 Account placement and tax](#64-account-placement-and-tax)
   - [6.5 Invalidation and exit triggers](#65-invalidation-and-exit-triggers)
   - [6.6 How this interacts with the REMX / NEO / GLNCY-or-VALE plan](#66-how-this-interacts-with-the-remx--neo--glncy-or-vale-plan)
   - [6.7 Red team: the strongest case against](#67-red-team-the-strongest-case-against)
9. [Open questions for Hooman](#open-questions-for-hooman)
10. [Limitations](#limitations)
11. [Sources](#sources)

---

## Bottom line

- **The thesis is real, but Indonesia's "hold" mostly pays the Indonesian state and Chinese smelter owners, not minority shareholders.** Indonesia mines about **63–65% of the world's nickel** and produces about **47–49% of primary (refined) nickel** (INSG, VERIFIED). In 2026 it used the hold harder than ever: it cut ore quotas by about 30%, raised the ore benchmark price, routed some exports through a state trading entity and made exporters keep 100% of export FX proceeds onshore. Even so, **LME nickel is $14,625/t (Dec 29), roughly where it started the year**, INSG now forecasts **surpluses of 19kt in 2026 and 70kt in 2027** (the July "−32kt deficit" has gone), and the Indonesian nickel equities are **down 45–60% from their 52-week highs**. Updated thesis score: **4/10** (up from 3.5 because valuations are much cheaper; held down because policy now squeezes miners' volumes and country risk has jumped).
- **Country risk has risen sharply.** The Jakarta index is **−41.5% YTD**. On 2026-10-16 MSCI proposed moving Indonesia from Emerging to **"standalone"** status (final decision **end of June 2027**), citing opaque ownership and possible coordinated trading. The rupiah is at **~18,458/USD**, weaker than June's record low of 18,190 (VERIFIED).
- **There is no clean, liquid vehicle that you can reach cheaply.** Questrade trades **only Canadian and US markets** (SECONDARY). It allows OTC stocks in the cash account but **not in the RRSP or TFSA** (VERIFIED, Questrade). The direct US ADRs are effectively dead: **PTNDY** (PT Vale Indonesia) traded about **105 shares a day**, with zero volume on Dec 24–29, and **PAEKY** (Antam) traded **zero**. Schwab can reach **ASX online** through a Schwab Global Account (A$32 per trade). **IDX is phone-desk only** at Schwab (SECONDARY), and OTC foreign ordinaries cost **$50 per trade**.
- **Best practical proxy: NIKL (Sprott Nickel Miners ETF).** About **49% of it is in companies with Indonesian operations** (Antam 14.8%, Nickel Industries 10.9%, MBMA 10.6%, Vale Indonesia 5.4%, NCKL 4.5%, plus small names). It is US-domiciled, so there is no PFIC issue, and it can be held in any account. The catch: it is **tiny (AUM ~$32.7M)** and thinly traded (~$0.4M a day), costs 0.75% a year and could be closed. Optional second line, for quality: a **PTNDY limit order at Schwab**, accepting that it may never fill. **EIDO is not a nickel vehicle:** about 50% is four banks and nickel is only about 3–5%. **VALE is not an Indonesia proxy either:** Indonesia is only about **1.5% of Vale's market cap** on a look-through basis.
- **Proposed size: 0.25% (~$1.5k) in NIKL, fitted inside the existing ~2% industrial-metals / critical-minerals cap** by moving 0.25pp out of the REMX slot. Going to 0.5% would need a **separate decision**. Buy in thirds at **$9.25 / $8.50 / $7.75**. Hold in **Schwab taxable** (or QT RRSP). Invalidate if the 2027 quota is topped up above ~300Mt, LME stays below $13k, or NIKL is closed.

## Confidence legend

| Label | Meaning |
|---|---|
| **VERIFIED** | Confirmed by a primary source (INSG, company filings, broker or regulator pages), by two independent outlets, or by a reproducible yfinance pull on 2026-12-30. |
| **SECONDARY** | A single secondary source, aggregator or broker-review site. Plausible, but the primary document was not checked. |
| **ASSUMED** | My judgment, inference, arithmetic on cited inputs, or a sizing or gate proposal. |
| **UNVERIFIED** | Recalled or implied, and not checked this session. |

All web sources were retrieved on **2026-12-30**. 40 web calls were used.

---

## §1 What has changed since July 2026

| Item | July 2026 (prior work) | Now (Dec 2026) | Label |
|---|---|---|---|
| INSG balance | 2026f **−32kt deficit** | Oct-2026 meetings: **+19kt surplus 2026**, **+70kt surplus 2027**. Jan–Oct 2026 actual surplus **109kt** | VERIFIED (INSG; S&P Global) |
| LME nickel | $16,337/t (Jul 7) | **$14,625/t** official cash (Dec 29). November settlement averaged $15,720 | VERIFIED (meltvalue + cnmn.com.cn; S&P/INSG) |
| 2026 ore quota | 260–270Mt cut; considering ~360Mt top-up | Revised to **~290Mt** in mid-Oct. Output estimated at **290–295Mt** vs **379Mt** in 2025. Ore imports **+64% to 14.0Mt** (Jan–Aug, mostly Philippines) | VERIFIED (INSG) |
| 2027 ore quota | "proposed cut" | Ministry says **225–250Mt** (Dec 1) and caps approvals at **~250Mt** (Dec 11). About 400 miners applied for **~700Mt**. Initial quotas are expected to be conservative and **reviewed mid-year** | VERIFIED (CNBC Indonesia; HydroMetInsight; INSG) |
| Price the government is targeting | — | Officials hope for **$18–19k**. The ministry warned prices could fall towards **$12k** if output runs too high | SECONDARY (HydroMetInsight citing Indonesian media) |
| Indonesian equities | — | JKSE **−41.5% YTD** (5,120.6). MSCI proposed "standalone" status on Oct 16; decision due end-June 2027 | VERIFIED (yfinance; Straits Times; CNBC Indonesia) |
| IDR | — | **18,458/USD** (Dec 30), weaker by 10.7% YTD and below June's record low of 18,190 | VERIFIED (yfinance; Straits Times) |
| NIKL | AUM ~$69M | **AUM ~$32.7M** | VERIFIED (yfinance; StockAnalysis) |

---

## §2 Thesis check: what "Indonesia's hold" is, and who captures the value

### 2.1 Market share

- **Mine production:** Indonesia had **65.0% of world mine output in 2025** (4.16Mt world). INSG forecasts **62.6% in 2026** (2.45Mt, −9.3%) and **~63% in 2027** (2.60Mt). Indonesia accounts for about three-quarters of the expected 2027 increase in world mine supply. [VERIFIED — INSG Oct 2026 outlook]
- **Primary (refined) nickel**, which covers NPI, ferronickel, matte, MHP-derived products and class-1: Indonesia had **48.6% in 2025** and is forecast at **47.2% in 2026** (1.825Mt) and **47.9% in 2027** (1.95Mt). China's own refined output is rising and offsets Indonesia's 2026 dip. [VERIFIED — INSG]
- **Reading:** the hold is strongest at the **ore** stage. In refined nickel, Indonesia and China together dominate, and much of the Indonesian refining capacity is Chinese-owned (§2.3). [ASSUMED interpretation]

### 2.2 The policy levers used in 2026

| Lever | What happened | Label |
|---|---|---|
| Ore export ban | Raw nickel-ore exports have been banned since 2020-01-01. This forces smelting onshore | SECONDARY (ESI policy brief) |
| RKAB quota | 379Mt (2025) → 260–270Mt initial / ~290Mt revised (2026) → **225–250Mt proposed for 2027**. Approvals moved to an **annual** cycle, and miners must use ≥80% of their quota or face cuts | VERIFIED (INSG; CNBC Indonesia) |
| Mine-level cuts | Weda Bay (Tsingshan / Eramet / Antam) went from **42Mt to 12Mt (−71%)**. Production was **halted from late May** once the quota ran out | SECONDARY (IMA/Reuters-based; RiskSI; Discovery Alert) |
| HPM ore benchmark | Apr 15: the correction factor went from 17% to 30%, and cobalt, iron and chromium were added to the formula. The benchmark for 1.2% HPAL ore rose about 132%, from $17.33 to $40.13 per wet tonne. After protests, **Sep 15** cut the limonite factors (26%→14% Ni, 30%→17% Co). Royalties are still charged on the HPM | VERIFIED (INSG) + SECONDARY (RiskSI) |
| Royalties | PP 19/2025 (effective 2025-04-26) set ore royalties at **14–19%** progressive (previously 10%). Product rates: NPI 5–7%, FeNi 4–6%, matte 3.5–5.5% (+1% windfall above $21k), **MHP 2%**, Ni metal 1.5%. A new royalty scheme was **suspended on 2026-05-11** | SECONDARY (ESI; RiskSI) |
| State export channel | PP 24/2026: certain strategic exports go through the **state export entity (DSI)** from 2026-06-01. The first batch was coal, CPO and ferroalloys incl. ferronickel; **NPI was excluded**. DSI becomes a principal trader in **January 2027** | SECONDARY (RiskSI) |
| FX retention | PP 21/2026: **100% of export FX proceeds** must be held in state banks for at least 12 months (non-oil-and-gas exports) | SECONDARY (RiskSI) |
| State ownership | MIND ID (the state mining holding) became the **largest holder of PT Vale Indonesia at 34.00%** (Vale Canada 33.88%, Sumitomo Metal Mining 11.48%). Danantara's CEO is publicly backing the HPAL build-out | SECONDARY (Pluang citing the shareholder register; Mining Frontier) |

**Reading [ASSUMED]:** 2026 shows Indonesia acting like a **sovereign price-setter with a fiscal motive**. The tax-revenue shortfall, a deficit near the 3% legal cap and a weak rupiah are the drivers (RiskSI, SECONDARY). Policy moves only in one direction: more control over volume, price, channel and money. That supports nickel *prices* over time. It is also **hostile to the margins and volumes of the companies that do the mining.**

### 2.3 Who profits

| Channel | Beneficiary | Evidence | Investable for Hooman? |
|---|---|---|---|
| Royalties, HPM base, DSI margin, FX retention | **The Indonesian state** (and MIND ID / Danantara as owners) | §2.2 | Only indirectly, through state-controlled listed SOEs (Antam; INCO via MIND ID's 34%) |
| Smelting margin (NPI, matte, MHP) | **Chinese owners.** C4ADS: Chinese firms controlled **~75%** of Indonesian smelting capacity (2023), and **Tsingshan + Jiangsu Delong >70%**. Chinese investment exceeded **$14.2B**, and Chinese companies say **all-in operating costs doubled** in 2026 | SECONDARY (Yahoo/Reuters; Mongabay; RiskSI) | **No.** Tsingshan and Delong are private. Huayou (603799.SS) is a China A-share, and Schwab is sell-only for China (SECONDARY) |
| Ore price | **Indonesian ore miners** (Antam, MBMA's SCM mine, NCKL, INCO's Bahodopi/Pomalaa blocks). MBMA reported "improved nickel ore pricing following the adoption of the new HPM" | VERIFIED (MBMA 2Q26 release) | Partly, but quotas **cap their volumes** (INCO got only ~30% of requested volume at Pomalaa and Bahodopi, SECONDARY) |
| Higher LME price | **Non-Indonesian producers** that face no quota risk: Vale Base Metals (Canada, Brazil), Sumitomo Metal Mining, Nickel Asia (Philippines ore exporter, which benefits from Indonesia's +64% ore imports), and BHP if Nickel West restarts | INSG import data VERIFIED; interpretation ASSUMED | Yes (VALE, SMMYY), but nickel is a small share of each |

**Key insight [ASSUMED]:** being bullish on "Indonesia's hold" is really two different bets:
- **(a)** the **nickel price** rises because Indonesia restrains supply. This is best played through producers *outside* the quota regime.
- **(b)** **Indonesian miners' equity** re-rates. This needs price up **and** volume not cut **and** no new state take **and** a stable IDR / MSCI status.

Bet (b) has many more ways to fail.

### 2.4 Bull case for 2027

1. **The quota tightens again.** The 2027 RKAB would be **225–250Mt**, against ~290Mt realised in 2026 (−14% to −22%). Applications total ~700Mt, so the state has both the means and the stated intent (VERIFIED). The ministry has named its target price range ($18–19k) (SECONDARY).
2. **Indonesian domestic demand** grows **+9.8% in 2027** (450kt), with stainless steel growth absorbing local supply (INSG, VERIFIED).
3. **Trough valuations.** NCKL trades at P/E 3.5 with an 11% trailing yield. Antam is at P/E 6.7 with ROE 29% and net cash. EIDO is at P/E 7.6, and the Indonesian names are 50–60% below their highs (VERIFIED yfinance; §5).
4. **Volume growth at the better operators.** PT Vale Indonesia's **Pomalaa HPAL (120ktpa)** is scheduled for inauguration in mid-December 2026, and **Bahodopi HPAL (60ktpa)** targets mechanical completion in Mar–Apr 2027. Management targets **~73kt of matte in 2027 and about double the revenue**, subject to RKAB approval (SECONDARY, Binaartha research; VERIFIED Q3 operating data).
5. **A weak IDR helps USD earners.** INCO, MBMA and MDKA report in USD (yfinance `financialCurrency`), while their local costs are partly in IDR (ASSUMED).

### 2.5 Bear case for 2027

1. **The hold has not lifted prices.** Despite the steepest cuts on record, LME is **$14,625** (Dec 29), compared with "just above $14,000" in mid-December 2025 (SECONDARY CommodityLens citing Benchmark). INSG expects surpluses in both 2026 and 2027 (VERIFIED). Exchange stocks are about **480kt (~50 days)** per Discovery Alert, while Indonesian officials cite **~750kt** including China (SECONDARY; the definitions differ). Either figure is large.
2. **Quotas leak.** The initial 2026 quota of 260–270Mt became ~290Mt of output, Philippine ore imports jumped 64%, and the 2027 quotas will be **reviewed mid-year**. INSG flags "uncertainty … regarding Indonesia's underlying production levels" (VERIFIED).
3. **Demand is structurally capped.** LFP batteries held about 79% of Chinese EV batteries in 2025, and sodium-ion is a further cap (prior work: LFP VERIFIED, sodium-ion ASSUMED). The World Bank sees nickel at about **$17,250/t in 2027, flat** (SECONDARY, CommodityLens). BMI forecasts ~$16.5k and Fastmarkets $16.75–18.75k (SECONDARY, Discovery Alert).
4. **The state takes the upside.** Progressive royalties (higher at higher prices), the HPM base, the DSI margin and FX retention all mean a rising price is shared heavily with the state (ASSUMED from §2.2).
5. **Country and market structure.** MSCI standalone status would force passive EM funds to sell. The rupiah is at a record low. MSCI's own complaint concerns opaque free float and coordinated trading, which is a governance red flag for a quality-first investor (VERIFIED).

### 2.6 Key risks

| Risk | Severity for Indonesian nickel equities | Note |
|---|---|---|
| Resource nationalism (quota cuts at mine level, DSI, FX retention, forced divestment) | **High** | Weda Bay −71%. MIND ID is now the largest holder of INCO (forced divestment from Vale/SMM) |
| Royalty or HPM hikes | High | Two HPM revisions in 2026; royalties raised in 2025 |
| Quota top-ups (bearish for price) | High | 2026 precedent (+~25Mt mid-year) |
| LFP / sodium-ion demand substitution | Medium–high | Long-run cap on battery-nickel demand |
| Chinese oversupply (China's refined output rising, Chinese-owned Indonesian capacity) | High | INSG: China's growth offset Indonesia's 2026 dip |
| ESG / deforestation | Medium (headline and offtake risk) | Weda Bay concession is 45,065 ha, 86% high-carbon forest. 3,528 ha cleared in 2019–25. River sediment nickel 42× threshold (El País citing Climate Rights International / Nusantara Atlas / Nexus3). Raja Ampat licences revoked in 2025 (Greenpeace). SECONDARY |
| IDR currency | High | −10.7% YTD; FX retention rule |
| Governance / free float / MSCI | **High** | Decision due end-June 2027 |
| Leverage at specific names | Name-specific | Nickel Industries net debt ~$982M (Jun-2026). Eramet needed a **€500M rights issue at €14.49** (Dec 2026) for covenant compliance (VERIFIED company releases) |

---

## §3 Investable universe (verified tickers and liquidity)

US-dollar ADV = 60-day average volume × last price, converted at today's FX (yfinance, VERIFIED; arithmetic ASSUMED).

| Vehicle | Ticker(s) verified | What it is | Nickel / Indonesia purity | Liquidity | Verdict |
|---|---|---|---|---|---|
| PT Vale Indonesia | **INCO.JK**; ADR **PTNDY** (unsponsored, BoNY/Citi, **50 ord : 1 ADR**, VERIFIED Citi DR); ordinary **PTNDF** | Sorowako matte producer plus HPAL growth (Pomalaa, Bahodopi). Net cash. 9M26 EBITDA $300M, net profit $147M | High (pure Indonesian nickel) | INCO.JK ~$2.6M/day. **PTNDY ~105 sh/day (~$1k), 0 volume Dec 24–29**. PTNDF ~$30/day | Best-quality pure play, but the US line is barely tradable |
| Aneka Tambang (Antam) | **ANTM.JK**; ADR **PAEKY** (**0 volume over 60 days**, stale price). PAEKF/ANTMY: no data | State miner. **Gold is 77% of sales**, but nickel ore/FeNi is the main EBIT driver. Holds a 10% stake in Weda Bay (SECONDARY) | Medium | ANTM.JK ~$9.4M/day. ADR untradeable | Good numbers (ROE 29%, net cash), but only reachable on IDX |
| Merdeka Battery Materials | **MBMA.JK** (no US line found: MBMAF has no data) | SCM mine, NPI/RKEF, HPAL JVs | High | ~$2.7M/day | IDX only |
| Trimegah Bangun Persada (Harita Nickel) | **NCKL.JK** (TBPRF has no data) | Integrated ore + RKEF + HPAL. Chinese partner Lygend (UNVERIFIED) | High | ~$1.3M/day | Cheapest (P/E 3.5), IDX only |
| Merdeka Copper Gold | **MDKA.JK** | Gold/copper plus a controlling stake in MBMA (stake % UNVERIFIED) | Medium | ~$3.7M/day | IDX only |
| Smaller IDX nickel | DKFT.JK, NICL.JK, IFSH.JK, HRUM.JK (Harum, coal→nickel) | Small or micro caps | High | $0.2–0.3M/day | Too small (fails the quality/small-cap exception) |
| Nickel Industries | **NIC.AX**; OTC **NICMF** (~$276/day) | ASX-listed, all operations in Indonesia (80% of the RKEFs, 46% of the ENC HPAL), Tsingshan partner. Net debt ~$982M | High | NIC.AX ~A$4.7M/day | Reachable at ASX via a Schwab Global Account. Levered; ROE ~0.3% fails the quality screen |
| Eramet | **ERA.PA**; ADR **ERMAY** (~$8.6k/day); **ERMAF** (~$260/day) | French; Weda Bay JV with Tsingshan, plus Gabon manganese and lithium. French state now the reference holder after the rights issue | Low–medium | ERA.PA ~€2.2M/day | Distressed and diluted. Avoid |
| Vale SA | **VALE** (NYSE) | Iron ore major. Vale Base Metals (Manara owns 10%) holds Vale Canada's **33.88%** of PT Vale Indonesia, **deconsolidated since 3Q24**, plus an 80% offtake of its matte | **Low: look-through ≈ 0.9 × 33.88% × $2.02B ≈ $0.62B ≈ 1.5% of Vale's $40.5B market cap** (ASSUMED arithmetic on VERIFIED inputs) | ~$300M/day | **Not an Indonesia proxy.** It is a "higher-LME" beneficiary through Canada and Brazil |
| Sumitomo Metal Mining | **5713.T**; ADR **SMMYY** (~$3.2M/day) | Japanese refiner/miner. Owns **11.48% of INCO**. Philippine HPALs | Low | Liquid ADR | Context only |
| Huayou Cobalt | 603799.SS | Chinese HPAL operator in Indonesia | Medium | Liquid in China | **Not accessible** (A-share) |
| Tsingshan / Jiangsu Delong | — | Private | — | — | Not investable |
| **iShares MSCI Indonesia** | **EIDO** (ER 0.53%, AUM ~$489M) | Country fund. **Top-4 banks = 50.1%**. INCO 1.22%, MDKA 1.86%; Antam is not in the top 25 | **~3–5% nickel-linked** (ASSUMED from the top-25 list) | ~$20M/day | A bet on Indonesian banks and the IDR, not nickel |
| VanEck Indonesia | **IDX** (still listed) | Country fund | Low | ~$0.4M/day | Same issue, less liquid |
| **Sprott Nickel Miners** | **NIKL** (Nasdaq; ER 0.75%; AUM ~$32.7M; 24 holdings) | Global nickel miners | **~49% Indonesian operations**: ANTM 14.84 + NIC 10.89 + MBMA 10.62 + INCO 5.43 + NCKL 4.51 + DKFT 2.14 + NICL 0.92. The rest is Philippines 7.2%, juniors in Canada/Australia, Lifezone 5.5%, Xinxin 4.3%, **Sherritt 2.23%** | ~$0.4M/day (~42k sh) | **Best reachable proxy**, with closure risk |
| Nickel ETNs | NINI, JJN/JJU | — | — | **Delisted** (prior work, VERIFIED Jul 2026) | None |

Note on NIKL: it holds **Sherritt (2.23%)**, the Cuba-linked name that dixon_notes.md flagged for a possible US-person / CACR question. An indirect holding of 2% inside a fund is very likely a non-issue, but it is worth knowing (ASSUMED; not legal advice).

---

## §4 Account access matrix

**Broker facts:**
- **Questrade** trades **only Canadian and US markets**: no ASX and no IDX (SECONDARY, forexbrokerlisting review 2026).
- OTC stocks can be traded in non-registered accounts. OTC fee: $0.01/share, min $4.95, max $9.95 (SECONDARY, BrokerChooser; confirm on the order ticket).
- **OTC stocks are "generally not available" in RRSP/TFSA/FHSA** because they are not on a designated exchange. An exception may be possible if the stock is cross-listed on a designated exchange (VERIFIED, Questrade learning page).
- **Schwab** charges a **$50 foreign transaction fee** on online trades in foreign ordinary shares on the US OTC market (VERIFIED, Schwab page). ADRs (Y-suffix) normally carry no such fee (ASSUMED; check the ticket preview).
- **Schwab Global Account:** online trading in 12 markets, **including Australia** (A$32 per online trade) but **not Indonesia**. Individual or joint accounts only (VERIFIED, Schwab snippet). US residents only (SECONDARY).
- **Indonesia** is in Schwab's 30-market Global Investing Services list, which is **phone/broker-assisted** (SECONDARY). Fee is roughly the "greater of $100 or 0.75%" for local-market broker trades (SECONDARY; check for Indonesia).

| Vehicle | QT Cash (non-reg) | QT RRSP | QT TFSA | Schwab (ex-TDA) taxable | Schwab Global Account | Tax notes |
|---|---|---|---|---|---|---|
| **NIKL** | ✅ US-listed ETF | ✅ | ✅ in terms of Canada; but a TFSA isn't sheltered for US tax (ASSUMED) | ✅ ~$0 commission (ASSUMED) | n/a | US-domiciled, so **no PFIC**. Foreign WHT is paid at fund level; FTC pass-through possible (ASSUMED) |
| EIDO / IDX | ✅ | ✅ | ✅ (see TFSA note) | ✅ | n/a | No PFIC |
| VALE | ✅ NYSE | ✅ | ✅ | ✅ | n/a | Brazilian dividend/JCP withholding (prior work); not a PFIC (ASSUMED) |
| **PTNDY** (INCO ADR) | ⚠️ OTC allowed, but illiquid | ❌ OTC not RRSP-eligible (Questrade) | ❌ | ⚠️ Allowed; ADR so no $50 fee (ASSUMED); **may not fill** | n/a | Indonesian dividend WHT: domestic **20%** for non-residents (UNVERIFIED). **US–Indonesia treaty portfolio rate 15%** (SECONDARY), often hard to claim through an unsponsored ADR (ASSUMED). Unsponsored ADR pass-through custody fees (ASSUMED ~$0.01–0.05/ADR). Not a PFIC (ASSUMED: net-cash operating company) |
| PTNDF / NICMF / ERMAF (foreign ordinaries) | ⚠️ allowed, but near-zero volume | ❌ | ❌ | ⚠️ **$50 per trade**, near-zero volume | n/a | Avoid |
| PAEKY (Antam ADR) | ❌ no trading (0 volume) | ❌ | ❌ | ❌ in practice | n/a | — |
| **NIC.AX** | ❌ | ❌ | ❌ | ❌ (NICMF only, $50) | ✅ **A$32 online** | Australian operating company, not a PFIC (ASSUMED). No dividend currently. Requires opening a Global Account and converting currency (FX spread) |
| ANTM.JK / INCO.JK / NCKL.JK / MBMA.JK / MDKA.JK | ❌ | ❌ | ❌ | ❌ online | ⚠️ **phone desk only** (SECONDARY), ~$100 minimum | Indonesian WHT as for PTNDY. IDR exposure. Higher cost; settles in Jakarta |
| ERA.PA | ❌ | ❌ | ❌ | ⚠️ ERMAY OTC ADR, thin | ✅ France online | French WHT; not recommended |
| SMMYY | ✅ (OTC) | ❌ OTC | ❌ | ✅ ADR | ✅ Japan online | Japanese WHT |
| 603799.SS (Huayou) | ❌ | ❌ | ❌ | ❌ | ❌ (China sell-only, SECONDARY) | — |

**Cross-check flag for the other agent's plan (ASSUMED, high-confidence inference from the Questrade rule):** **GLNCY trades on OTC Pink** (yfinance exchange = PNK). It therefore **cannot go into the Questrade RRSP or TFSA**. Hold it at Schwab or in QT Cash only. VALE (NYSE) has no such restriction.

**Tax framing (ASSUMED; confirm with a cross-border adviser):**
- Foreign operating miners are normally **not PFICs**. US-domiciled ETFs avoid PFIC entirely.
- In the **RRSP**, Indonesian or Australian withholding is a permanent cost: no foreign tax credit, and the Canada–US treaty relief applies only to US-source dividends.
- In the **TFSA**, any income is currently taxable for US purposes, so prefer Schwab taxable or the RRSP.
- The Canada–Indonesia treaty dividend rate was not checked (UNVERIFIED).

---

## §5 Prices and valuation (yfinance)

Pulled 2026-12-30 with `uv run -q --with yfinance`.
- **IDX closes are as of 2026-12-29**; no Dec 30 bar had printed when pulled.
- US ETF and VALE prices are **intraday Dec 30**.
- FX: IDR 18,458; AUD/USD 0.6477; EUR/USD 1.0607; JPY 162.38.
- The 52-week range uses unadjusted highs and lows.
- **EV/EBITDA figures from yfinance are wrong** where the price and reporting currencies differ (INCO, MBMA, MDKA report in USD but are quoted in IDR; VALE reports in BRL). For those I recomputed EV/EBITDA from yfinance cash, debt and EBITDA (ASSUMED arithmetic).
- Eramet's high predates a deeply discounted **€14.49 rights issue**, so its % off high overstates the loss to a shareholder who took up the rights.

| Ticker | Last | Ccy | Quote date | 52w low–high | % off high | YTD | Mkt cap (USD) | Trailing P/E | EV/EBITDA | Other | USD ADV (60d) |
|---|---:|---|---|---|---:|---:|---:|---:|---:|---|---:|
| INCO.JK | 3,600 | IDR | 12-29 | 2,960–7,900 | −54.4% | −32.1% | ~$2.02B | 12.7 | **~6.1× trailing** (recomputed: EV ≈ $1.96B / EBITDA $321M) | Net cash ~$57M; ROE 6.1% | $2.6M |
| PTNDY | 9.625 | USD | 12-29 (no trades Dec 24–29) | 8.92–20.93 | −54.0% | −18.0% | — | 11.9 | 6.1 | Implied from INCO.JK: 3,600×50/18,458 = **$9.75** | **~$1k** |
| ANTM.JK | 2,470 | IDR | 12-29 | 2,330–4,970 | −50.3% | −23.1% | ~$3.25B | 6.7 | 4.5 | ROE 28.7%; net cash; trailing yield 8.5% | $9.4M |
| MBMA.JK | 358 | IDR | 12-29 | 280–945 | −62.1% | −42.3% | ~$2.02B | 14.4 | **~4.6×** (recomputed; net debt ~$0.87B) | ROE 14.0% | $2.7M |
| NCKL.JK | 630 | IDR | 12-29 | 620–1,595 | −60.5% | −45.9% | ~$2.12B | **3.5** | 5.3 | P/B 0.83; ROE 24.4%; trailing yield 11.4% | $1.3M |
| MDKA.JK | 1,675 | IDR | 12-29 | 1,675–3,960 | −57.7% | −28.1% | ~$2.18B | 18.0 | **~5.1×** (recomputed) | D/E 92% | $3.7M |
| NIC.AX | 0.54 | AUD | 12-30 | 0.535–1.125 | −52.0% | −40.0% | ~$1.52B | n/m (fwd 7.1) | ~8.4× (recomputed; net debt ~$1.0B) | ROE 0.3% | ~$3.0M |
| ERA.PA | 17.21 | EUR | 12-30 | 15.61–88.2 | −80.5%* | −72.1%* | ~$1.15B | loss | 17.6 | ROE −38.7%; D/E 216% | ~$2.3M |
| VALE | 9.52 | USD | 12-30 intraday | 9.26–17.94 | −46.9% | −28.2% | $40.5B | 59.5 (fwd 5.9) | yfinance 1.85 (BRL mix, ignore) | Trailing yield 8.75% | $304M |
| SMMYY | 9.45 | USD | 12-30 | 8.04–20.51 | −53.9% | −5.7% | $10.0B | 7.6 | — | P/B 0.75 | $3.2M |
| EIDO | 10.11 | USD | 12-30 intraday | 9.61–19.29 | −47.6% | −46.3% | AUM $489M | 7.6 (fund) | — | ER 0.53%; yield 3.8% | $20.5M |
| IDX | 8.39 | USD | 12-30 | 8.39–17.32 | −51.6% | −50.0% | — | 7.7 | — | — | $0.4M |
| **NIKL** | **9.30** | USD | 12-30 intraday | **8.99–21.85** | **−57.4%** | **−44.0%** | AUM **$32.7M** | 7.7 (fund) | — | ER 0.75%; yield 4.0%; NAV $9.60 (yfinance) | **$0.39M** |
| ^JKSE | 5,120.6 | IDR | 12-29 | 4,824–9,175 | −44.2% | −41.5% | — | — | — | — | — |
| 603799.SS | 31.19 | CNY | 12-29 | 28.28–82.17 | −62.0% | −54.1% | ~$8.9B | 10.1 | 6.7 | Not accessible | — |

\* Distorted by the rights issue.

Not available or untradeable (VERIFIED: yfinance returned no data, or zero volume): PAEKF, ANTMY, NKLRF, NIKLF, MBMAF, TBPRF, PTMDF (no data); PAEKY (0 volume over 60 days).

---

## §6 Recommendation (PROPOSAL)

**Candid answer:** there is **no clean vehicle** for "Indonesia's hold on nickel" in Hooman's accounts. The **best practical proxy is NIKL**: about half Indonesian operators, US-listed, and holdable in any account, but small and thin. The best-*quality* direct name is **PT Vale Indonesia**. Its US ADR (PTNDY) barely trades, and the liquid IDX line needs a Schwab phone trade. If Hooman's real view is "Indonesia will hold supply back, so nickel prices rise", the most liquid way to express it is a **non-Indonesian producer** (VALE in the already-approved slot), not Indonesian equities.

### 6.1 Vehicles

| Rank | Vehicle | Role | Why | Why not |
|---|---|---|---|---|
| 1 | **NIKL** | Core (the only one I would act on) | ~49% Indonesian operators (Antam, NIC, MBMA, INCO, NCKL) in one US-listed line. No PFIC. Holdable at QT or Schwab. Fund P/E ~7.7, −57% off high | AUM $32.7M means closure risk. ~$0.4M/day, so use limit orders only. ER 0.75%. ~half non-Indonesian juniors |
| 2 (optional) | **PTNDY** (PT Vale Indonesia ADR) at Schwab, GTC limit | Quality satellite | Net cash, HPAL volume growth in 2027, Vale/MIND ID/SMM as holders, ~6× EBITDA | ~$1k/day, often no prints. Unsponsored. Fills are uncertain and the exit may be hard. Hooman's quality rules allow it, but only at a tiny size |
| Not recommended | NIC.AX via a new Schwab Global Account | — | Pure Indonesian operations, liquid on ASX | Levered (net debt ~$1.0B), ROE ~0.3%, depends on Tsingshan. Fails quality-first. A new account and FX conversion for a 0.25% position is not worth it |
| Not recommended | IDX names via the Schwab phone desk (ANTM, NCKL) | — | Cheapest valuations (NCKL P/E 3.5; ANTM ROE 29%) | ~$100+ per trade, Jakarta settlement, MSCI-standalone overhang, free-float concerns |
| Not recommended | EIDO / IDX | — | Liquid | ~50% banks and only ~3–5% nickel: this is an IDR/banking bet |
| Not recommended | ERA.PA / ERMAY | — | Weda Bay exposure | Distressed, just diluted, Weda Bay quota −71% |

### 6.2 Size and fit inside the critical-minerals cap

- The Dixon plan widened **industrial_metals from 1% to 2%** with a new **1% (~$6.1k)** in REMX 0.50 / NEO 0.25 / GLNCY-or-VALE 0.25 (dixon_notes.md §4.2, PROPOSAL).
- **Option A (recommended; fits the cap, no new decision on sleeve size):** NIKL **0.25% (~$1.5k)**, funded by cutting **REMX 0.50% → 0.25%**. The sleeve stays at 2%. This also diversifies the sleeve away from rare earths and lithium (ASSUMED).
- **Option B (needs a separate decision):** NIKL 0.25% *added on top*, taking industrial_metals to **2.25%**. Optional PTNDY 0.25% would take it to **2.5%**.
- Both options stay far below the 2% single-company cap. NIKL is a fund, and PTNDY at 0.25% is fine.
- **Do not exceed 0.5% combined** on Indonesian nickel. This is a policy bet in a country under MSCI review (ASSUMED).

### 6.3 Entry gates (staged thirds, price only)

Consistent with Hooman's limit-price, thirds preference. Gates are ASSUMED, set around the 52-week low.

| Vehicle | Third 1 | Third 2 | Third 3 | Ceiling (no buys above) |
|---|---|---|---|---|
| **NIKL** (now $9.30; 52w low $8.99) | ≤ **$9.25** | ≤ **$8.50** | ≤ **$7.75** | $11.00 |
| PTNDY (optional; now $9.625; 52w low $8.92) | ≤ **$9.50** (≈ INCO.JK 3,500 at 18,458) | ≤ **$8.75** (≈ 3,230) | ≤ **$8.00** (≈ 2,950) | $11.00 |

- Use GTC/DAY limit orders only. Questrade may reject GTC on some OTC lines (VERIFIED, Questrade page), so PTNDY belongs at Schwab.
- Event watch (informational, not a buy trigger): the **2027 RKAB approvals** (expected after the Nov 15 application close), the **INSG April 2027 meeting**, Pomalaa HPAL ramp-up, and **MSCI's end-June 2027 decision**.

### 6.4 Account placement and tax

- **NIKL → Schwab (ex-TDA) taxable** is the first choice (ASSUMED). It allows tax-loss harvesting on a volatile speculative line, possible FTC pass-through, and US 1099 reporting with no PFIC. **QT RRSP** is the fallback, if Hooman wants it in the treaty-recognized RRSP; NIKL is Nasdaq-listed, so it qualifies. **Avoid the TFSA**, because it is not tax-sheltered for US purposes.
- **PTNDY → Schwab taxable only.** It is OTC, so it is not RRSP/TFSA-eligible at Questrade, and Questrade's OTC GTC restrictions apply. Expect Indonesian WHT of 15–20% on dividends, creditable in a taxable account (ASSUMED).
- Confirm all tax points with a cross-border adviser.

### 6.5 Invalidation and exit triggers

Any one of these → stop buying and review. Two or more → exit. (ASSUMED thresholds.)

1. **The 2027 quota leaks.** Mid-2027 top-ups push realised 2027 ore output above ~300Mt, *or* the INSG April 2027 forecast shows a 2027 surplus of **≥100kt**.
2. **The price breaks down.** LME nickel averages **below $13,000/t for 3 months**. The ministry itself flagged a $12k downside.
3. **New state take** on miners: DSI expanded to NPI or other nickel products with a state margin, ore royalty above 19%, or forced divestment / mandatory state stakes.
4. **MSCI confirms standalone** (June 2027) *and* the IDR weakens further (beyond ~20,000/USD). Re-underwrite before adding.
5. **NIKL AUM falls below ~$20M, or Sprott announces closure.** Accept liquidation at NAV; do not average down into a closing fund.
6. **Drawdown of more than 40% from cost:** review the thesis and do not average beyond the sleeve allocation (same rule as dixon_notes.md).
7. **Trim:** if NIKL doubles from cost, trim back to target.

### 6.6 How this interacts with the REMX / NEO / GLNCY-or-VALE plan

- **VALE does not double as an Indonesia proxy.** Its PT Vale Indonesia stake is about **30% effective** (Vale owns ~90% of VBM; VBM/Vale Canada owns 33.88% of PTVI). That stake was deconsolidated in 3Q24 and is worth about **1.5% of Vale's market cap** (ASSUMED arithmetic on VERIFIED inputs). VALE's nickel leverage comes from **Canada and Brazil**, so it is the **"higher-LME-price" leg** of the Indonesia thesis, with no quota or MSCI risk. If Hooman's real bet is "Indonesia restrains supply", **choosing VALE over GLNCY** in that slot is the thesis-consistent pick (ASSUMED). The other agent is re-checking GLNCY vs VALE, so this is noted, not decided here.
- **Overlap:** VALE has ~1.5% PTVI look-through and NIKL holds 5.4% INCO, so the overlap is negligible. NIKL also holds **Sherritt 2.2%**, which overlaps with the Dixon/Cuba topic.
- **GLNCY is OTC Pink**, so it is not eligible for the QT RRSP/TFSA (see §4 flag).
- **Combined nickel exposure under Option A:** NIKL 0.25% plus part of VALE 0.25% (only a small share of VALE is nickel). Total nickel beta stays well under 0.5% of the portfolio, consistent with the 3.5–4/10 thesis score.

### 6.7 Red team: the strongest case against

1. **2026 was the natural experiment, and it failed for shareholders.** Indonesia cut quotas ~30%, shut Weda Bay for months, raised benchmarks and took control of export channels. Nickel still ended the year about flat (~$14.6k), INSG still sees surpluses, and the Indonesian nickel equities fell **40–60%**. If the strongest possible use of the hold could not lift prices or the stocks, buying the equities on the expectation that it will is a hope trade.
2. **The hold is a tax on the very companies you would own.** Quotas cut miners' volumes. HPM and royalties rise with price. DSI and FX retention trap cash. MIND ID is now INCO's largest holder. The state and the Chinese smelter owners (~75% of capacity) capture the rent.
3. **Country-level risk now dominates stock-specific value.** MSCI's complaint about opaque ownership and coordinated trading is exactly the governance risk a quality-first investor avoids. Standalone status would add forced selling in mid-2027. The IDR is at a record low.
4. **No good instrument.** NIKL could close, and PTNDY does not trade. Hooman would be paying a 0.75% ER for half-Indonesian exposure diluted by Canadian juniors.
5. **Portfolio fit.** Hooman is already heavy in real assets (~36%) and ADBE (~57% of net worth). A speculative EM-commodity punt adds risk without adding quality. The **honest default remains "skip or token size"**. The 0.25% proposal is a tracking position that keeps him engaged with the thesis at minimal cost.

---

## Open questions for Hooman

1. **What is "bullish on Indonesia's hold" a bet on?** (a) Higher nickel prices, which is better expressed via VALE in the existing slot, or (b) Indonesian miners re-rating, via NIKL or PTNDY?
2. Option A (fit inside the 2% sleeve by cutting REMX to 0.25%) or Option B (a separate +0.25–0.5%)?
3. Would you open a **Schwab Global Account**? It is only worth it if you want NIC.AX or other ASX/European names more broadly.
4. Do you still hold a **TFSA** at Questrade? It affects placement only.
5. OK to rely on a cross-border tax adviser for the Indonesian WHT reclaim and RRSP treatment, or should we skip dividend-paying direct names entirely?

## Limitations

- 40 web calls were used.
- Several policy details (royalty brackets, DSI, FX retention, Weda Bay) come from **secondary** policy-intelligence sites and press rather than the Indonesian regulations themselves.
- Schwab's global-trading page returned an authorisation error, so the market list and Indonesia phone-desk fee rely on a snippet plus secondary broker-review sites. Questrade's commission page returned 404.
- OTC Markets' PTNDY page timed out. The ADR facts come from Citi's DR directory.
- The Canada–Indonesia treaty dividend rate, the Indonesian 20% domestic WHT, MDKA's stake in MBMA, NCKL's Lygend partnership and ANTM's state ownership % were **not verified**.
- yfinance EV/EBITDA is unreliable for currency-mismatched tickers (recomputed where noted). Intraday Dec 30 US prices may move by the close.
- None of this is tax or legal advice.

## Sources

All retrieved 2026-12-30.

**Nickel market and policy**
- INSG, "The World Nickel Market in 2026 and 2027 – Carrying Ore to Indonesia" (Oct-2026 meetings; Dec 2026): https://insg.org/index.php/about-nickel/nickel-market-outlook-2026-12/
- S&P Global, "Global nickel market achieved 109,000 mt surplus Jan-Oct: INSG" (2026-12-18): https://www.spglobal.com/energy/en/news-research/latest-news/metals/121826-global-nickel-market-achieved-109000-mt-surplus-jan-oct-insg
- MeltValue, LME official prices, Dec 29 2026: https://meltvalue.com/lme-prices
- China Nonferrous Metals News (cnmn), LME official prices Dec 29: https://www.cnmn.com.cn/ShowNews1.aspx?id=476259
- CNBC Indonesia, 2027 RKAB nickel capped at 250Mt (2026-12-11): https://www.cnbcindonesia.com/news/20261211135531-4-793321/biar-gak-banjir-produksi-nikel-dalam-rkab-2027-dibatasi-250-juta-ton
- HydroMetInsight, 2027 quota 225–250Mt: https://www.hydrometinsight.com/haber/indonesia-2027-nickel-ore-quota-225-250-million-tonnes
- RiskSI / SRG, "Indonesia's four-year nickel policy reversal" (2026-10-14): https://risksi.ai/en/insights/indonesia-nickel-rules-rewritten/
- ESI, Indonesia hilirisasi policy 2026: https://energy-solutions.co/policy-intelligence/trade-and-tariffs/indonesia-downstreaming-policy-hilirisasi
- CommodityLens, nickel outlook 2027: https://commoditylens.com/analysis/nickel-outlook-2027/
- Discovery Alert, nickel price outlook 2027 (Dec 2026): https://discoveryalert.com/analysis/nickel-price-outlook-2027-indonesia-quota-december-2026/
- Discovery Alert, Eramet Weda Bay halt: https://discoveryalert.com/nickel-quota-eramet-weda-bay-indonesia-rkab-2026/
- Indonesian Mining Association, Eramet halts Weda Bay: https://ima-api.org/eramet-halts-weda-bay-nickel-production-in-indonesia-after-mining-quota-runs-out/

**Ownership and Chinese control**
- Yahoo / Reuters, "Chinese firms control around 75% of Indonesian nickel capacity" (C4ADS): https://tech.yahoo.com/business/articles/chinese-firms-control-around-75-080101216.html
- Mongabay, C4ADS report: https://news.mongabay.com/2025/02/us-security-think-tank-warns-of-chinas-grip-over-indonesian-nickel-industry/
- Pluang, INCO shareholders (MIND ID 34.00% / Vale Canada 33.88% / SMM 11.48%): https://pluang.com/akademi/berita-analisis/saham-inco-profil-vale-indonesia
- Dealert, MIND ID acquisition of PT Vale stake: https://dealert.ai/deal_public/pt-mineral-industri-indonesia-persero-mind-id-pt-vale-indonesia-tbk-2026-8rib
- Mining Frontier, $2B HPAL / Danantara: https://www.miningfrontier.com/news/2-billion-hpal-nickel-plant-accelerates-in-indonesia/
- Vale, Manara 10% of VBM completion: https://www.vale.com/zh/w/vale-announces-completion-of-strategic-partnership-agreement-with-manara-minerals-1
- Vale 4Q24 production report (PTVI deconsolidation; 80% offtake): https://docs.publicnow.com/viewDoc?filename=41932%5CEXT%5CB8DA0268A67806A2E186420B7A4130CE5AA2D891_FCA8E963465F592C8A1BA52BA6AF2B77874AE93E.PDF

**Companies**
- PT Vale Indonesia Q3 2026 report: https://financialfilings.com/filings/vale-indonesia-tbk/interim-quarterly-report/2026/74932528/
- Binaartha equity research, INCO (2026-12-15): https://binaartha.com/wp-content/uploads/2026/12/INCO_15_December_2026.pdf
- Antam 9M26 results: https://www.antam.com/en/news-and-events/ntams-net-profit-grows-46-to-rp966-trillion-in-9m26 and https://storage.googleapis.com/contents.antam.com/uploads/Rilis%20Pengantar%20LK%209M26_English%20(Final).pdf
- MBMA 2Q26 activities: https://assets.merdekabattery.com/dist/documents/Press%20Release%20-%20MBMA%202Q26%20Activities%20Report.pdf ; 1Q26 results: https://assets.merdekabattery.com/dist/documents/Press%20Release%20-%20MBMA%201Q26%20Financial%20Results.pdf
- Nickel Industries ASX releases: https://announcements.asx.com.au/asxpdf/20260826/pdf/0737rnhh34yg7s.pdf ; https://announcements.asx.com.au/asxpdf/20260729/pdf/0725b5z2psfnlc.pdf
- Eramet €500M rights issue (FT announcements): https://markets.ft.com/data/announce/detail?dockey=1330-1001316473en-79O3MPS407UKBDFM8MDO7PGDFS ; Eramet 2026 results page: https://www.eramet.com/en/investors/2026-results/
- Citi DR directory, PTNDY (unsponsored, 50:1): https://citiadr.factsetdigitalsolutions.com/stocks/profile.idms?cusip=69368D102

**ETFs**
- StockAnalysis, NIKL holdings (Dec 24 2026): https://stockanalysis.com/etf/nikl/holdings/
- StockAnalysis, EIDO holdings (Dec 28 2026): https://stockanalysis.com/etf/eido/holdings/

**Indonesian market / MSCI**
- Straits Times, six-year low on MSCI warning (2026-10-19): https://www.straitstimes.com/business/indonesian-stocks-slide-to-six-year-low-as-msci-warning-weighs
- KELO / Reuters, MSCI expulsion threat: https://kelo.com/2026/10/19/panic-selling-hits-indonesian-markets-on-msci-expulsion-threat/
- CNBC Indonesia, MSCI standalone (final decision end-June 2027): https://www.cnbcindonesia.com/market/20261226163113-17-797353/msci-bikin-geger-bursa-ri-terancam-turun-ke-standalone-market
- MacroHerald, MSCI reclassification: https://www.macroherald.com/msci-moves-to-reclassify-indonesia-ihsg-falls-11-57/
- MSCI free-float consultation results (Jan 2026; returned 403, snippet only): https://app2.msci.com/webapp/index_ann/DocGet?format=html&lang=en&pub_key=4YgVKowBJiE
- Grokipedia, 2026 MSCI Indonesia free-float review: https://grokipedia.com/page/2026_MSCI_Indonesia_Free_Float_Review

**ESG**
- El País, Weda Bay deforestation (2026-12-15): https://elpais.com/planeta-futuro/2026-12-15/el-precio-del-metal-del-diablo-la-mayor-mina-de-niquel-del-mundo-devora-la-selva-de-indonesia.html
- Greenpeace Indonesia, Raja Ampat nickel (Aug 2026): https://www.greenpeace.org/static/planet4-indonesia-stateless/2026/08/87ab1daf-nickel-raja-ampat_english_august-13.pdf

**Brokers and tax**
- Questrade, OTC stocks (not RRSP/TFSA-eligible; GTC limits): https://invest.questrade.com/learning/investment-concepts/stocks-201/over-the-counter-(otc)-stocks
- BrokerChooser, Questrade OTC/penny-stock fees: https://brokerchooser.com/broker-reviews/questrade-review/questrade-penny-stocks
- ForexBrokerListing, Questrade markets (Canada/US only): https://www.forexbrokerlisting.com/stock-brokers/questrade/
- Schwab, foreign stock transactions ($50 OTC foreign fee): https://welcome.schwab.com/node/3586
- Schwab Global Account (12 markets incl. Australia A$32; individual/joint; page blocked, snippet only): https://www.schwab.com/global-trading
- Global Broker Registry, Schwab international markets (Indonesia via phone desk): https://globalbrokerregistry.com/brokers/charles-schwab-international/
- ForexBrokerListing, Schwab fees (local-market broker trades): https://www.forexbrokerlisting.com/stock-brokers/charles-schwab/fees/
- Department of Finance Canada, designated stock exchanges (process): https://www.canada.ca/en/department-finance/services/designated-stock-exchanges.html
- TIN Compliance, US–Indonesia treaty rates (15% portfolio dividends): https://www.tincompliance.com/treaty-rates/indonesia/
- TaxInPangea, Indonesia–US treaty: https://www.taxinpangea.com/treaties/indonesia-united-states

**Data**
- yfinance pulls, 2026-12-30: INCO.JK, ANTM.JK, MBMA.JK, NCKL.JK, MDKA.JK, HRUM.JK, DKFT.JK, NICL.JK, IFSH.JK, NIC.AX, NICMF, VALE, ERA.PA, ERMAY, ERMAF, EIDO, IDX, NIKL, GLNCY, 5713.T, SMMYY, 603799.SS, PTNDY, PTNDF, PAEKY, IGO.AX, ^JKSE, IDR=X, AUDUSD=X, EURUSD=X, JPY=X, CNY=X.
