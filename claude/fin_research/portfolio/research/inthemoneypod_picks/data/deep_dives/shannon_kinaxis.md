# Deep dive — Kinaxis CEO interview + Kim Shannon (Sionna) picks + Omelchak update, In the Money Oct 15–22 2026

Research only — **not financial advice**; nothing here is an order or allocation change. Prepared 2026-12-05 under
`data/DEEP_DIVE_SPEC.md`. Guest claims and timestamps come from `data/picks/batch7.md`:
- Pair A, Kinaxis: lines 20–72.
- Pair B, Shannon: lines 74–146.
- Pair C, Omelchak: lines 147–200.

The ASR transcripts are `data/transcripts/6J8iP8-x4fY.txt`, `QYdI010V7Bw.txt`, `vyS0fzBPNMU.txt` and `uTPuEoI6kKA.txt`.

Scripts and raw pulls are in `data/deep_dives/shannon_kinaxis/`:
- `pull_yf.py` → `yf_raw_latest.json`
- `hist.py`
- `hist2.py`
- `track_record.py` → `track_record.json`
- `fetch_text.py`
- `raw/*.txt`, plain-text copies of the primary releases
- `CHECKPOINT.md`, working notes

**Confidence labels**
- **VERIFIED**: read in a primary issuer release or filing (cited by [S#]).
- **SECONDARY**: yfinance or a third-party aggregator, not reconciled to a filing.
- **ASSUMED**: my arithmetic or judgment built on the cited inputs.
- **UNVERIFIED**: not found in any source.

**Prices and FX**
- TSX prices are yfinance closes on **2026-12-04**; NYSE prices are 2026-12-03 [S40]. FX is CADUSD **0.7006** (yfinance `CADUSD=X`, 2026-12-04, SECONDARY).
- Each company uses **one currency**: its reporting currency. Kinaxis, AQN and BRK.B are in **USD** (TSX price × 0.7006). Banks, telcos and MFC are in CAD.
- yfinance EV and EV/EBITDA fields for USD reporters listed on the TSX (KXS, AQN) mix CAD market cap with USD debt and EBITDA. They were **rejected** and rebuilt from filings.

**Disclosures and conflicts that matter**
- **Kinaxis (Pair A) is the company's own CEO, Razat Gaurav, promoting his company.** He is paid partly in equity and was in his Q3 quiet period, so he gave no new numbers. Treat his statements as management messaging, not an independent pick. Section 2 checks his claims against filings instead of a track record.
- **Shannon owns every name she discussed**, through Sionna funds.
- **The host disclosed she owns CNQ, TD and FFH** (batch7.md).

**Ticker and resolution notes**
- **Barrick** is ABX (TSX) / B (NYSE). It was renamed Barrick Mining.
- **"Life insurers" = Manulife (MFC)** is now VERIFIED as a Sionna holding. MFC is a 3.2% top-10 position in the Sionna Canadian Equity Fund at 2026-11-30 [S30]. Shannon herself did not name it on air; the host did.
- **Kinaxis reports under IFRS in U.S. dollars**, not CAD ("All amounts are in U.S. dollars") [S1]. The caller's "IFRS, CAD" note is REVISED.
- **TSX: EFX = Enerflex**, not Equifax. **CF.TO = Canaccord**, not CF Industries.

---

## 1. Comparison (one currency per row; all multiples are ASSUMED arithmetic on the cited inputs)

| Company (ticker) | Price 2026-12-04 | Valuation screen (one currency) | Quality | Guest / CEO claim check | Verdict + gate |
|---|---|---|---|---|---|
| **Kinaxis** (KXS TSX) | C$243.99 = US$170.94. Up 23% since the Oct 22 episode and 41% YTD; near its 52-week high | Mkt cap US$4.63B; net cash US$318M (leases US$45M excluded); EV US$4.31B. **EV/adj EBITDA 24.7×; EV/IFRS EBITDA 32.9×; P/E 53×**; fwd 32× (SEC.). **FCF yield 3.25%** (2.3% after SBC). Peers' EV/EBITDA (SEC.): DSG 30.4×, MANH 50.3× | High: ARR +19%, SaaS +22%, adj EBITDA margin 26–32%, no borrowings. SBC is 7% of revenue. A new CEO (Jan 2026) and CFO (Jul 2026) | Most claims VERIFIED: −30% fall, 25–27% margins, zero debt and >$300M cash, R&D +23–25%, ~$500M ARR, Canada <5% of revenue. **REVISE:** the host's "revenue doubled since 2023" is +47%. Several claims UNVERIFIED (450 customers, seats <15%, cuOpt 12–14×) | **Expensive × High → WATCH.** Gate ≤**C$182** (≈18× adj EBITDA, ~4.3% pre-SBC FCF yield) or evidence of ARR ≥20% with margin above 28%. No overlap |
| **Algonquin Power & Utilities** (AQN TSX/NYSE) | C$8.36 = US$5.86 (US$5.83 NYSE). Up 13.7% since Oct 20 | Mkt cap US$4.51B; EV US$11.49B (incl. preferred and NCI). **EV/EBITDA 11.9×**. **P/B 1.01×, P/TBV 1.42×**. Adj P/E 17.2× TTM, 16.3× FY26 guide, 14.6× FY27 guide. **FCF negative** (OCF 686 < capex 719). Yield 4.4%. Peers' P/B (SEC.): FTS 1.82×, EMA 1.79×, H 2.67× | Low–Medium: earned ROE ~6.8% vs 9.4–10.25% authorized or filed. Dividend cut twice (2023, 2024). Wildfire and gas-explosion litigation. BBB rating | 0.9× P/B and ~5% yield VERIFIED at Oct 20. New management VERIFIED. **REVISE:** "$18 in the past" — the peak close was C$22.54 (Feb 2021). C$12 target ASSUMED (≈1.45× book, 23× FY26) | **Fair × Low–Med → SPECIAL SITUATION.** Gate ≤**C$7.45** (0.9× book) **or** evidence earned ROE ≥8% in FY26/27 rate orders. No overlap |
| **Barrick** (ABX / B) | C$53.99 | *Reference only*: `energy_gervais_currie.md` §2.5 | — | Shannon's numbers reconciled there | **WATCH**, gate ≤US$34 (pending the ABGC IPO), per that file. −4.7% since Oct 20 |
| **CGI** (GIB.A) | C$121.86 | *Reference only*: `baldwin.md` §2.1 (EV/EBITDA 8.8×, FCF yield 8.4%) | High | "Value tech" thesis consistent with that card | **SHORTLIST**, gate ≤C$126, per baldwin.md. +9.9% since Oct 20 |
| **Bank of Nova Scotia** (BNS) | C$119.18. Down 8.2% since Oct 20 | **P/B 1.88×; P/TBV ≈2.3×** (TBV inferred); **P/E 14.0× adj FY26** EPS C$8.51; yield 3.8%. Market-to-book was 1.5× a year ago (issuer) | Medium–High: adj ROE 13.5% (up from 11–12%), CET1 12.7%, PCL 51bp in Q4. BVPS growth only +2.1% YoY | "Value bank that did well" VERIFIED: +53% TR from 2025-09-16 to Oct 20 | **Fair × Med-High → WATCH.** Gate ≤**C$102** (1.6× book). Not held; the financials sleeve is small |
| **TD Bank** (TD) | C$160.19. Down 6.7% since Oct 20 | **P/B 2.31×; P/TBV ≈2.8×; P/E 16.0× adj FY26** EPS C$10.03; yield 2.8% | Medium–High: adj ROE 14.6%, ROTCE 17.6%, CET1 14.0% (well above the 13% target). U.S. AML remediation ongoing. Q4 missed consensus | "Did well, trimmed" VERIFIED: +67% TR from 2025-09-16 to Oct 20 | **Fair-to-Expensive × Med-High → WATCH.** Gate ≤**C$138** (2.0× book) |
| **Rogers** (RCI.B) | C$51.88. Up 14.4% since Oct 20 | EV/EBITDA ≈8.1× (SEC.). Issuer **leverage 3.7×**. **P/E ≈10.9×** run-rate adj EPS (ASSUMED). FCF C$3.13B in 9M, an equity FCF yield of roughly 15% annualized (ASSUMED) | Medium: service revenue +1%, record low capital intensity, but heavy debt. Now owns 100% of MLSE; selling a minority of Rogers Sports to deleverage | Overweight ~2%+ is not checkable (outside the fund's top 10). "Telecom financing-cost challenge" consistent with 3.7× leverage | **Cheap on FCF × Medium → WATCH.** Gate: a completed Rogers Sports minority sale with issuer leverage ≤3.5× at ≤C$55 |
| **Quebecor** (QBR.B) | C$59.66. Down 8.3% since Oct 20 | Mkt cap C$13.3B; issuer net debt C$6.78B; **EV/adj EBITDA ≈8.0×**; trailing P/E 13.7× (SEC.). FCF yield ≈10.8% (9M annualized, ASSUMED). Yield 3.0% | High operator: leverage 2.69×, the lowest among Canadian telcos (issuer); adj EPS +18% 9M; mobile ARPU rising. **But it bid ~C$31B for TELUS** (pro forma ~4.1× leverage) | "Great run" VERIFIED: +54% TR to Oct 20. The run then reversed: −15% on Nov 16 on the TELUS bid | **Fair × High, bid-risk → WATCH.** Gate: TELUS bid resolved (withdrawn, or terms with leverage ≤3.5×), then ≤C$60 |
| **Manulife** (MFC) | C$60.02. Down 4.0% since Oct 20 | **P/B 2.14×; P/adj BV 1.44×** (adj BVPS C$41.78); **P/E ≈12.1×** run-rate core EPS (Q3 C$1.24 × 4); fwd 11.9× (SEC.); yield 3.2% (SEC.). Peers (SEC.): SLF P/B 2.26× fwd 11.7×; GWO 2.94× fwd 14.7× | High: core ROE 17.8%, LICAT 136%, core EPS +6% (Asia double-digit) | Held by Sionna (3.2%) — VERIFIED. Shannon prefers P&C over lifecos (claim only) | **Fair × High → WATCH.** Gate ≤**C$55** (~11× core run-rate, ~1.3× adj BV) |
| **Berkshire Hathaway** (BRK.B) | US$574.46 (12-03) | **P/B 1.61×** on BVPS US$357.73 (Q3 10-Q). Cash plus T-bills US$372.8B. Op earnings 9M US$37.0B (+8%) | High; buying back stock (US$9.6B in Q3) | "We do like it" (firm holding outside the Canadian mandate) | **Fair × High → hold (held 0.6%).** Add-gate P/B ≤1.5× (≈US$537) |
| **Fairfax** (FFH) | C$2,768.82 | *Reference*: `baldwin.md` §2.3 | High | Shannon's "30–40% expected return" ASSUMED forecast | **WATCH**, gate P/B ≤1.3× (≈C$2,500), per baldwin.md. **Held 1.2%** |
| **Agnico Eagle** (AEM) | C$260.05 | *Reference*: `wellings.md` §6 | High | "Switched AEM→ABX": **still a 5.2% Sionna top-10 holding** (> ABX 3.2%) [S30] — the switch applied to the pick, not the fund | **WATCH**, gate ≤C$200, per wellings.md. **Held 0.6%** |
| **Cenovus** (CVE) | C$40.29. Down 13.6% since Oct 20 | *Reference*: `energy_gervais_currie.md` §2.6 | — | "~5% weight" VERIFIED approximately (4.5% at Nov 30) [S30] | **WATCH**, gate ≤C$33, per that file |
| **CNQ** | C$67.00 | *Reference*: `baldwin.md` §2.7 | — | She **sold** it for CVE. Over 2025-09-16 → Oct 20, CVE TR +98% vs CNQ +78% | **WATCH**, gate ≤C$58, per baldwin.md. **Held 3.2%** |
| **WSP / Stantec** (WSP, STN) | C$206.32 / C$131.13 | *Reference*: `ci_debate.md` (dd-ci-debate agent) | — | "Got cheap on AI fears and tax-loss selling": since Oct 20, WSP +22% and STN +35% — the rebound came fast | Refer to `ci_debate.md` |

---

## 2. Kinaxis (KXS.TO) — CEO interview, 2026-10-22 (USD, IFRS)

**Business.** Ottawa-based supply-chain planning software (Maestro / RapidResponse). It is a "concurrent planning" system of record with optimisation and ML engines. Revenue is SaaS (70%), professional services, and term licences/maintenance [S1].

**Geography and listings**
- Geography mix: US 56.6% and Canada 1.1% of FY25 revenue (SECONDARY) [S7].
- Listing: TSX only. The CEO stated an intent to add a US listing; no filing found, so UNVERIFIED.
- Ticker trap: **KXS** on the TSX. There is no US ADR.

### 2.1 Valuation (rebuilt, USD)

| Item | Value | Source / label |
|---|---|---|
| Price | C$243.99 × 0.7006 = **US$170.94** | yfinance 2026-12-04 [S40], SECONDARY |
| Shares outstanding | 27.07M (Sep 30, 2026); 27.75M diluted weighted | Q3-26 [S1], VERIFIED |
| Market cap | **US$4.63B** | ASSUMED |
| Cash + short-term investments | US$317.9M (cash 159.1 + STI 158.7); **no borrowings**; lease obligations US$45.2M | Q3-26 [S1], VERIFIED |
| EV (excluding leases) | **US$4.31B** (US$4.35B including leases) | ASSUMED |
| TTM revenue | US$628.8M (Q4-25 + 9M-26) | [S1][S2], VERIFIED inputs |
| TTM adjusted EBITDA (issuer) | US$174.6M (27.8% margin) | [S1][S2][S3], VERIFIED inputs |
| TTM IFRS EBITDA (op income ≈112.6 + D&A 18.3) | ≈US$130.9M (≈21% margin) | ASSUMED from [S1][S2] |
| TTM profit / diluted EPS | US$90.2M / ≈US$3.21 | ASSUMED from [S1][S2] |
| TTM OCF − capex = FCF | 154.1 − 3.8 = **US$150.3M** (call: 24% trailing FCF margin); lease payments ≈6.2/yr | ASSUMED from [S1][S2] |
| TTM share-based comp | US$43.5M (6.9% of revenue) | [S1][S2], VERIFIED inputs |
| **EV / adj EBITDA** | **24.7×** | ASSUMED |
| **EV / IFRS EBITDA** | **32.9×** | ASSUMED |
| **EV / sales** | 6.9× | ASSUMED |
| **P/E (IFRS, TTM)** | **53×**; forward 32× (consensus, SECONDARY) | ASSUMED / [S40] |
| **FCF yield** | **3.25%**; **2.3% after SBC** | ASSUMED |
| Buyback | Q3: 244,067 shares for US$29.5M (avg US$120.79). Since start: 1.4M shares for US$163M (avg US$111.12) — **~30% below today's price** | [S1], VERIFIED |

**History**
- Revenue: FY22 366.9, FY23 427.0, FY24 483.1, FY25 548.0, TTM 628.8, a ≈14% CAGR [S7] (SECONDARY) and [S1][S2].
- Adjusted EBITDA: FY24 106.1, FY25 138.4, TTM 174.6 [S2][S1].
- Year-end closes (CAD): 2020 180.34; 2021 177.33 (peak C$229.10); 2022 151.91; 2023 148.71; 2024 173.14; 2025 173.08 [S40].
- Interpretation (ASSUMED): the stock went nowhere for five years while EBITDA rose. At C$244, the price has now caught up with and passed the 2021 peak. Most of the 2026 rise (+41% YTD) is a re-rating on top of adjusted EBITDA growth of about 26%.

**Peers (SECONDARY yfinance trailing, CAD/USD consistent per issuer)**

| Peer | EV/EBITDA | Forward P/E |
|---|---|---|
| Descartes (DSG.TO) | 30.4× | 26.2× |
| Manhattan Associates (MANH) | 50.3× | 41.7× |

On IFRS EBITDA, Kinaxis (≈33×) now sits at a similar level to Descartes.

**Price path (SaaSpocalypse)**
- Kinaxis: 2026-01-12 high C$180.66 → 2026-02-24 low C$118.75, a **−34%** fall [S40].
- Peers from Jan 8 to their lows: XIT −25%, DSG −27.5%, MANH −30% [S40].
- Since the low, KXS has more than doubled.

### 2.2 Quality

- **Growth (Q3-26)** [S1], VERIFIED:
  - Revenue +19% to US$160.3M; SaaS +22% to 112.3M.
  - **ARR +19% to US$483.9M** (486.8M at constant currency).
  - RPO US$1,026.9M.
- **FY26 guidance raised twice** [S4][S1], VERIFIED:
  - Revenue: 625–640 in August → **640–650** in November.
  - SaaS growth: **20–21%**.
  - Adj EBITDA margin: 25–26% in August → **26.5–27.5%** in November.
- **Margins** [S1][S3][S4], VERIFIED: adj EBITDA Q1-26 53.6M (32%), Q2 41.4M (26%), Q3 42.0M (26%). The gap from adjusted to IFRS is mostly SBC.
- **Balance sheet:** net cash of about 7% of market cap. ROE about 22% on equity of US$404.7M (ASSUMED), which is flattered by buybacks.
- **Reinvestment:** R&D +24.5% in Q3 (29.67 vs 23.83) and +25.2% in 9M (85.6 vs 68.4) [S1], VERIFIED.
- **Governance and people:**
  - Founder-era CEO John Sicard retired at the end of 2024. Interim CEO Courteau is now chair.
  - **Daventry (1.4%) publicly urged a sale in 2024** [S5].
  - CEO Gaurav started in Jan 2026: BetaKit says Jan 12 [S5]; Jan 8 was the announcement date [S6].
  - New CFO Herb Yeh effective 2026-07-27.
  - Insider ownership is only about 0.3% (SECONDARY) [S40].
  - Interpretation (ASSUMED): the leadership team is new, and activist/takeover pressure has a history.

### 2.3 CEO's on-air claims vs filings (conflicted source)

| Claim (speaker) | Evidence | Label |
|---|---|---|
| Stock "fell ~30%" in the SaaSpocalypse (CEO) | −34% peak-to-trough, Jan 12 → Feb 24 2026 [S40] | **VERIFIED** |
| "H1 beat consensus and guidance" (CEO) | Q1 was a record quarter [S3]. Q2 revenue US$158.8M beat consensus of US$152.9M; adj EPS beat [S8]. Guidance was raised in Aug and Nov [S4][S1] | **VERIFIED** (Q2 consensus is SECONDARY) |
| "EBITDA margins 25–27%" (CEO) | Adjusted: 26–32% in 2026 quarters; Nov guide 26.5–27.5% [S1]. **IFRS EBITDA margin ≈21%** | **VERIFIED on adjusted basis**; flag the definition |
| "Zero debt, >$300M cash" (CEO) | No borrowings; cash + STI US$317.9M; lease liabilities US$45.2M [S1] | **VERIFIED** |
| "R&D up 23–25% this year" (CEO) | 9M +25.2%; Q3 +24.5% [S1] | **VERIFIED** |
| "Nearly $500M ARR" (CEO) | US$483.9M at Q3 [S1] | **VERIFIED** |
| "~450 customers" (CEO) | Not disclosed in the Q3 release | **UNVERIFIED** |
| "Seats <15% of revenue; consumption pricing" (CEO) | Not disclosed | **UNVERIFIED** (management statement) |
| "Canada <5% of revenue" (CEO) | Canada 1.1% of FY25 revenue [S7] | **VERIFIED** (SECONDARY) |
| "NVIDIA cuOpt 12–14× faster" (CEO) | No primary benchmark found | **UNVERIFIED** |
| US dual listing planned (CEO) | No filing found | **UNVERIFIED** (stated intent) |
| "Double or triple the business" (CEO) | Aspiration; no dated target | **ASSUMED forecast** |
| "Revenue doubled since 2023" (HOST) | FY23 US$427.0M → TTM 628.8M = **+47%** [S7][S1] | **REVISE** |
| "Not for sale; board would weigh offers" (CEO) | Consistent with Daventry history [S5] | Context |

### 2.4 Risks / red team

1. **The valuation already prices the recovery.**
   - At 24.7× adj EBITDA and a 2.3% SBC-adjusted FCF yield, the stock is 2× its February low and above its 2021 peak of C$229.10.
   - A return to the 2023–25 range (C$150–175) would be −30–40% with no change in fundamentals (ASSUMED).
2. **SBC is a real cost.** It runs at about 7% of revenue, and the gap from adjusted to IFRS EBITDA is about 25%. Buybacks partly offset the dilution.
3. **AI disruption.** The CEO's argument — system of record plus optimisation, with LLMs as only one layer — is plausible but unproven.
   - Agentic-planning startups and hyperscaler tools could compress pricing.
   - Consumption pricing cuts both ways: it is not seat-based, but customers can optimise their usage.
4. **Execution under new leadership.** Both the CEO and CFO are new, and R&D spending is up 25%. Margin guidance needs to hold while that reinvestment continues.
5. **Customer concentration and cyclicality.** Customers are large manufacturers and CPG firms, so tariff and industrial slowdowns can delay deals.

**What would change the verdict**
- A pullback to ≤C$182 (≈18× adj EBITDA) while ARR growth stays at or above 19%.
- Or disclosed net revenue retention and customer counts that show durable expansion.

### 2.5 Verdict

**Expensive × High → WATCH.**
- Gate: **≤C$182**, or FCF yield ≥4.5% before SBC.
- No overlap with holdings. Hooman's software exposure is via SHOP.TO and others.

---

## 3. Kim Shannon (Sionna Investment Managers) — picks, 2026-10-20

Episodes:
- Full interview `QYdI010V7Bw`.
- Pro Picks short `vyS0fzBPNMU`, a re-cut of the full episode at about 38:51–54:00.

Her three Top Pro Picks are **ABX, GIB.A and AQN**.

She describes herself as a sector-neutral (±5%) relative-value manager. Her macro view: an inflationary regime in which value and Canada beat growth and the US.

### 3.1 Algonquin Power & Utilities (AQN) — full card (USD, US GAAP)

**Business**
- AQN is now a US-centred **pure-play regulated utility**: electric, gas and water. It sold its renewable energy business (excluding hydro) and its 42.2% Atlantica stake, and used the proceeds to retire about US$1.6B of debt [S11], VERIFIED.
- It sold its 64% Suralis (Chile) stake at an US$8.3M loss [S9].
- **It intends to redomicile to the United States** [S12], VERIFIED. For a Canadian holder this could change dividend tax treatment; the dividend tax credit eligibility after the move is UNVERIFIED.
- Tickers: AQN on both TSX and NYSE. The TSX line trades in CAD.

**Valuation (rebuilt, USD; price US$5.857 = C$8.36 × 0.7006)**

| Item | Value | Source / label |
|---|---|---|
| Shares | 769.95M | Q3-26 FS [S10], VERIFIED |
| Market cap | US$4.51B | ASSUMED |
| Total debt / cash | US$6,500.3M (LT 5,913.3 + current 587.0) / US$44.2M | [S10], VERIFIED |
| Preferred / NCI | US$184.3M / US$338.3M | [S10], VERIFIED |
| EV | **US$11.49B** | ASSUMED |
| TTM EBITDA (9M op income 426.0 + D&A 321.5 + Q4-25 ≈217.4) | ≈US$965M | [S10][S11], with Q4-25 split from yfinance (SECONDARY) → ASSUMED |
| **EV/EBITDA** | **11.9×**. Peers (SEC.): FTS 14.5×, EMA 13.7×, H 16.4× | ASSUMED / [S40] |
| Common equity / BVPS / TBVPS | US$4,468.3M / **US$5.80 / US$4.12** (goodwill 1,251.9; intangibles 44.3) | [S10], VERIFIED → ASSUMED |
| **P/B / P/TBV** | **1.01× / 1.42×**. Peers' P/B (SEC.): FTS 1.82×, EMA 1.79×, H 2.67× | ASSUMED |
| Adj EPS | FY25 US$0.34 (beat the top of guidance by US$0.02). 9M-26 US$0.28 (= 9M-25). Q3 0.11 vs 0.09; Q3 GAAP 0.07 | [S11][S9], VERIFIED |
| **Adj P/E** | **17.2× TTM; 16.3× FY26 guide (0.35–0.37); 14.6× FY27 guide (0.38–0.42)** | [S11] guidance; Q3 restatement UNVERIFIED → ASSUMED |
| FCF (TTM OCF − capex) | 685.7 − 719.1 = **−US$33M** | [S9][S11] → ASSUMED |
| Dividend | US$0.065/qtr (C$0.0907) → **4.4% yield**; ≈72% of FY26 adj EPS midpoint | [S9], [S40] → ASSUMED |

**Quality**
- Earned ROE: about 6.8% in 2025 (5.5% in 2024), against 9.4% authorized (Arizona water) and 10.0% / 10.25% filed (Oklahoma / New Hampshire) [S11][S9], VERIFIED.
- Rate base: a capex plan of US$3.2B for 2026–28, rate-base CAGR 5–6%, and **no equity issuance through 2027** [S11], VERIFIED.
- Credit: BBB.
- Dividend cut twice: US$0.181 → 0.109 (2023), then → 0.065 (Sep 2024) [S40], SECONDARY.
- The 5-year price return is about −37% [S40].
- Interpretation (ASSUMED): a fixable-but-unproven turnaround.

**Shannon's claims**

| Claim | Evidence | Label |
|---|---|---|
| New management ~1.5 years | CEO Rod West effective 2025-03-07 [S13], so about 1.6 years | **VERIFIED** |
| Sold most non-regulated assets; cutting costs | Renewables sold (excl. hydro), Atlantica sold, Suralis sold [S11][S9] | **VERIFIED** (hydro retained) |
| Asked regulators to re-rate allowed ROE | Rate cases filed at 10.0% and 10.25% [S9] | **VERIFIED** |
| 0.9× price/book | 0.9× at C$7.35 on Oct 20; **1.01× now** | **VERIFIED** at episode date |
| Dividend yield near 5% | 4.9% at Oct 20; **4.4% now** | **VERIFIED** at episode date |
| "Was $18 in the past" | Unadjusted peak close **C$22.54 (2021-02-11)** [S40] | **REVISE** (understated) |
| Target ≥$12 (peer valuation) | C$12 = US$8.41 ≈ 1.45× book, ≈23× FY26 guide. Peers trade at 1.8–2.7× book, but they earn 7–11% ROE (SEC.) | **ASSUMED forecast**. It needs ROE convergence to about 9% |
| Downside limited ("fall out of a basement window") | P/TBV 1.42×, negative FCF, BBB rating, open litigation | **ASSUMED**; not free of downside |
| Down ~14% in 2026 (HOST) | YE25 C$8.44 → Oct 20 C$7.35 = **−12.9%** [S40] | **VERIFIED** (approximately) |
| Dividend cut in 2024 (HOST) | Sep 2024 cut [S40]; there was also a 2023 cut | **VERIFIED** |

**Risks / red team**
- **Mountain View Fire (2020)**: 22 lawsuits; US$33.8M of non-recoverable costs in 9M-26 [S9].
- **Lexington, Missouri gas explosion (Apr 2025)**: one fatality; 11 lawsuits [S9].
- **Higher interest expense** after the June 2026 notes [S9].
- **Regulatory lag**: the earned/authorized ROE gap is about 300bp and has persisted for years.
- **Redomicile tax risk** for Canadian holders.
- **Negative FCF**: the dividend and capex depend on debt, but there are no new shares through 2027.
- Since Oct 20 the stock is +13.7% to about 1.0× book, so much of the "0.9× entry" is gone.

**Verdict: Fair × Low–Medium → SPECIAL SITUATION.**
- Gate ≤**C$7.45** (0.9× book), **or** rate orders that lift earned ROE to at least 8%.
- No overlap with holdings.

### 3.2 Barrick (ABX / B) and CGI (GIB.A) — reconciled, not redone

**Barrick**
- See `energy_gervais_currie.md` §2.5: **WATCH**, gate ≤US$34, pending the North American (ABGC) IPO.
- Shannon's Fourmile, P/NAV and AISC claims are graded there.
- Price: C$56.90 on Oct 20 → C$53.99 (−4.7% TR) [S40].
- The fund holds ABX at 3.2% — less than AEM at 5.2% [S30].

**CGI**
- See `baldwin.md` §2.1: **SHORTLIST**, gate ≤C$126.
- The host's "about $100, down ~18% from ~$130": Oct 20 close C$111.10 [S40], so the stated price was roughly right; the fall from the C$129 Sep-2025 level was about −14%.
- Now C$121.86 (+9.9% TR since Oct 20).

### 3.3 Canadian banks — BNS and TD (CAD)

**Results**

| Metric | BNS (FY Oct-26) [S14] | TD (FY Oct-26) [S15] |
|---|---|---|
| Adj EPS FY26 (FY25) | 8.51 (7.09) | 10.03 (8.37) |
| Reported EPS | 8.14 | 9.94 |
| ROE reported / adjusted | 12.9% / 13.5% (Q4 13.3) | 14.5% / 14.6% |
| ROTCE reported / adjusted | 15.8% / 16.3% | 17.5% / 17.6% |
| CET1 | 12.7% | 14.0% |
| PCL ratio | 51bp Q4 (58bp a year ago) | 0.41% FY |
| BVPS Q4-26 / Q4-25 | 63.53 / 62.22 (+2.1%) | 69.21 / 68.78 (+0.6%) |
| Dividend | 1.14/qtr | 1.12/qtr (4.40 FY) |

**Valuation at the 12-04 price** (TBV inferred as BVPS × ROE/ROTCE, ASSUMED)

| Metric | BNS | TD |
|---|---|---|
| P/B | **1.88×** | **2.31×** |
| P/TBV | **≈2.3×** | **≈2.8×** |
| P/E (adj) | **14.0×** | **16.0×** |
| Yield | 3.8% | 2.8% |

Peers (SECONDARY, yfinance trailing):

| Peer | P/B | P/E |
|---|---|---|
| RY | 2.79× | 17.0× |
| BMO | 1.86× | 18.0× |
| CM | 2.16× | 14.9× |

**Notes**
- The 2026 bank rally was multiple-driven. The issuer-reported market-to-book for BNS went from 1.5× (Oct-25) to 2.1× (Oct-26) [S14].
- Banks fell 6–8% after Nov 4 on **Bank of Canada rate-hike and oil-inflation fears** [S26]. That is *not* the "US-bank scare" Shannon said she would buy into.
- TD Q4 adj EPS of C$2.44 missed consensus of C$2.53 (SECONDARY) [S16].
- TD's FY27 targets are an adj ROE of at least 15% and EPS growth of 8–10% [S15].
- Low BVPS growth at both banks reflects buybacks above book value and BNS's Latin America exits [S14].
- Interpretation (ASSUMED): quality is solid, but neither is cheap against its own pre-2026 history (about 1.2–1.5× book).

**Shannon context**
- She is "modestly underweight banks" and trimmed both, yet TD (6.9%), RY (6.8%) and BNS (6.2%) are the **top three fund positions** [S30]. Underweight is relative to the roughly 30%+ financials index weight.
- Her past BNS pick: **+53% TR** (2025-09-16 → Oct 20); +41% to now [S40].

**Verdicts**
- **BNS: Fair × Med-High → WATCH**, gate ≤C$102 (1.6× book).
- **TD: Fair-to-Expensive × Med-High → WATCH**, gate ≤C$138 (2.0× book).
- Hooman holds no Canadian banks. The 1.9% financials sleeve has FFH and BRK.B.

### 3.4 Rogers (RCI.B) — short card (CAD)

**Results (Q3-26)** [S17]
- Service revenue and adj EBITDA both +1% (Q3 adj EBITDA C$2,535M; 9M C$7,341M).
- **FCF 9M C$3,128M** (C$2,340M a year earlier); capex down 27%.
- Adj diluted EPS: Q3 C$1.29 (1.37); 9M C$3.46.
- **Debt leverage ratio 3.7×**, down from 4.0× at YE25.
- Bought the remaining MLSE stake on Oct 1 and is running a process to sell a minority interest in Rogers Sports to deleverage further by H1-27. 2026 outlook reaffirmed.

**Valuation**
- Mkt cap ≈C$28.0B (540.2M implied shares, SECONDARY).
- EV/EBITDA ≈8.1× (SECONDARY) [S40].
- P/E ≈10.9× on a run-rate adj EPS of about C$4.75 (ASSUMED); forward 11.2× (SECONDARY).
- Yield ≈4.0% (SECONDARY).
- Trades well below its 2022 high of C$76.07 [S40].

**Assessment**
- Quality: Medium. It has strong FCF and margins, but leverage is high and growth is flat.
- Shannon's "2%+ overweight" cannot be checked: RCI.B is not in the fund's top 10.

**Verdict: Cheap on FCF × Medium → WATCH.** Gate: completed minority sale with leverage ≤3.5×, at ≤C$55. No overlap with holdings.

### 3.5 Quebecor (QBR.B) — short card (CAD)

**Results (Q3-26)** [S18]
- Adj EBITDA +12.5% (C$706.7M, helped by a C$31.5M SBC reversal).
- Adj EPS: Q3 C$1.32 (1.05); 9M C$3.36 (2.84, +18%).
- FCF 9M C$1,076.5M.
- **Consolidated net debt C$6,781.4M / TTM adj EBITDA C$2,521.1M = 2.69×**, the industry's lowest (issuer definition).
- Dividend C$0.45/qtr.

**Valuation**
- Mkt cap ≈C$13.3B (223.2M implied shares, SECONDARY).
- EV ≈C$20.1B, so **EV/adj EBITDA ≈8.0×** (ASSUMED).
- Trailing P/E 13.7× (SECONDARY).
- FCF yield ≈10.8% on 9M annualized (ASSUMED).
- Yield 3.0%.

**New fact since the episode — the TELUS bid**
- Quebecor proposed a combination with TELUS on Jun 26 and amended it on Nov 9: **C$6.35 cash + 0.17 QBR.B per TELUS share (≈C$19.45, a 60% premium)** [S19].
- TELUS's board is "not satisfied" and cites pro forma leverage of **about 4.1× 2027 EBITDA** [S20].
- QBR.B fell from C$77.06 to C$65.25 (−15.3%) on Nov 16 [S21]. It is now C$59.66, −8% since Oct 20.

**Assessment**
- Shannon's "great run" was VERIFIED (+54% TR from 2025-09-16 → Oct 20).
- The investment case now depends on whether management takes on leverage of about 4× (ASSUMED).

**Verdict: Fair × High, with bid risk → WATCH.** Gate: bid resolved (withdrawn, or terms keeping leverage ≤3.5×), then ≤C$60. No overlap with holdings.

### 3.6 Manulife (MFC) — short card (CAD)

**Results (Q3-26, Nov 4)** [S22][S23]
- **Core EPS C$1.24** (+6% at constant FX).
- **Core ROE 17.8%** (ROE 11.8%).
- **LICAT 136%**.
- BVPS C$28.06; adjusted BVPS C$41.78 (+9% YTD).
- Core earnings by quarter: Q4-25 1,993, Q1-26 1,836, Q2 1,923, Q3 2,125 (C$M).

**Valuation**
- **P/B 2.14×, P/adj BV 1.44×**.
- P/E ≈12.1× run-rate core (ASSUMED); forward 11.9× (SECONDARY).
- Peers (SECONDARY): SLF P/B 2.26× and forward 11.7×; GWO 2.94× and 14.7×.

**Resolution:** VERIFIED as a Sionna holding (3.2%) [S30].

**Verdict: Fair × High → WATCH**, gate ≤C$55. No overlap with holdings.

### 3.7 Berkshire Hathaway (BRK.B) — short card (USD); Hooman holds 0.6%

**Q3-26 10-Q** [S24]
- Berkshire shareholders' equity US$761,368M on 1,418,900 Class A-equivalent shares, so **BVPS = US$357.73 per B share** (ASSUMED arithmetic). **P/B 1.61×** at US$574.46.
- Cash US$36.0B + T-bills US$336.7B = **US$372.8B** (insurance and other).
- Operating earnings: Q3 US$12.7B (13.5B a year ago); 9M US$37.0B (34.3B).
- **Buybacks: about US$9.6B in Q3** and US$14.4B over 9M [S25]. Management only buys below its conservative estimate of intrinsic value.

The yfinance P/B and forward P/E fields are broken for BRK; do not use them.

**Context:** Shannon said "we do like it"; it is a firm holding outside her Canadian mandate.

**Verdict: Fair × High → keep current position.** Add-gate P/B ≤1.5× (≈US$537). Already held at 0.6%.

### 3.8 Reference-only names

| Name | Where it is carded | Status |
|---|---|---|
| FFH | `baldwin.md` §2.3 | WATCH, gate ≈C$2,500 |
| AEM | `wellings.md` §6 | WATCH, gate ≤C$200 |
| CVE | `energy_gervais_currie.md` §2.6 | WATCH, gate ≤C$33 |
| CNQ | `baldwin.md` §2.7 | WATCH, gate ≤C$58 |
| WSP / STN | `ci_debate.md` (dd-ci-debate) | Not duplicated here. Context from `ci_debate/CHECKPOINT.md`: STN TTM adj EPS C$6.08, net debt/EBITDA 1.2×; WSP TTM adj EBITDA C$2,995.9M, net debt C$6.70B |

**Pipelines (macro caution):** a starter position at most. Not carded.

---

## 4. Shannon track record

### 4.1 Dated picks (yfinance closes; TR = adjusted close incl. dividends; benchmark XIC.TO over identical dates) [S40]

**Past picks, 2025-09-16 → 2026-10-20 and → 2026-12-04**

| Appearance | Pick | Start close | TR to Oct 20 | Host stated | TR to 12-04 |
|---|---|---|---|---|---|
| ITM 2025-09-16 [S27] | BNS | C$89.13 | **+53.4%** | +52% | +40.9% |
| ITM 2025-09-16 | CVE | C$24.17 | **+97.8%** | ~+100% | +70.9% |
| ITM 2025-09-16 | ABX (switched in from AEM) | C$39.71 | **+46.3%** | +47% | +39.5% |
| *(AEM, the stock she rotated out of)* | AEM | C$209.56 | +26.0% | +25% | +25.5% |
| **Equal-weight average** | — | — | **+65.8%** | **+66%** | **+50.4%** |
| XIC.TO benchmark | — | C$46.95 | +26.1% | — | +24.2% |
| **Excess vs XIC** | — | — | **+39.7 pp** | — | **+26.2 pp** |

**Other dated picks**

| Appearance | Pick | Start close | TR to 12-04 | XIC over the same dates |
|---|---|---|---|---|
| Globe & Mail 2026 picks, Jan 2026 [S28] (date ASSUMED Jan 2) | Methanex (MX.TO) | C$55.97 | **+70.8%** | +13.4% |
| ITM 2026-10-20, ~6 weeks (noise) | ABX / GIB.A / AQN | 56.90 / 111.10 / 7.35 | −4.7% / +9.9% / +13.7%; **avg +6.3%** | −1.5% |

**Checks**
- **The host's "+66% average" is VERIFIED on a total-return basis** (+65.8%). On price alone it is +60.6%.
- **Host: "TSX +25% vs S&P 500 +17% since Sep 2025" — VERIFIED.** Over 2025-09-16 → Oct 20, ^GSPTSE was +23.2% on price and XIC +26.1% TR; ^GSPC was +16.7% [S40].
- **Rotation decisions both added value:**
  - CNQ → CVE: CVE +97.8% vs CNQ +77.8%.
  - AEM → ABX: ABX +46.3% vs AEM +26.0%.
- Since Oct 20, the energy and bank picks have given back 8–14%.
- BNN Bloomberg appearances were found (e.g. 2025-04-16, *The Close*) but no dated pick list was retrievable. **Only 2–3 independent dated pick events were verified**, below the spec's target of 3+.

### 4.2 Fund performance and credentials

**Sionna Canadian Equity Fund**, Series F (MER 1.04%), C$409M, 32 holdings; inception 2006-12-29; as of 2026-11-30 [S30], VERIFIED.

| Period | Fund | S&P/TSX Composite | Difference |
|---|---|---|---|
| YTD | 22.31% | 12.38% | +9.9 |
| 1-yr | **24.60%** | 13.86% | **+10.7** |
| 3-yr | 23.99% | 23.21% | +0.8 |
| 5-yr | **17.32%** | 14.32% | **+3.0** |
| 10-yr | 11.37% | 12.00% | **−0.6** |
| Since inception | 7.83% | 8.25% | **−0.4** |

**Calendar years 2016–2025:** the fund **beat the index in only 3 of 10 years** (2016, 2017, 2022). It lagged in 2018, 2019, 2020, 2021, 2023, 2024 and 2025 (2025: 31.11% vs 31.68%) [S30].

**Claim checks**
- **"Canadian funds +27–31% over one year, 4–7% ahead of benchmark"**: UNVERIFIED for its date (probably a Sep-30 basis). It is directionally consistent: the Nov-30 1-yr figure is 10.7 points ahead.
- **"2–4% ahead over 5 years"**: VERIFIED (+3.0).
- Interpretation (ASSUMED): the recent outperformance is real and large, but it is concentrated in 2026. Over 10 years and since inception the fund trails the index net of fees. She acknowledged on air that one year of outperformance is "unusual for a value manager".

**Holdings** (top 10 at 2026-11-30) [S30]:

| Holding | Weight |
|---|---|
| TD | 6.9% |
| RY | 6.8% |
| BNS | 6.2% |
| Cash | 5.3% |
| AEM | 5.2% |
| SU | 5.0% |
| CVE | 4.5% |
| FFH | 4.0% |
| ABX | 3.2% |
| MFC | 3.2% |

**Firm:** Sionna is Toronto-based, distributed via Bridgehouse Asset Managers. Firm-wide AUM and OSC registration were not retrieved this pass, so both are UNVERIFIED.

**Conflicts:** she owns all of her picks through Sionna. She is not a director of any pick (none found; ASSUMED).

**One-line track record (ASSUMED):** strong recent stock-picking — the Sep-2025 picks averaged +66% TR vs XIC +26%, and the 2026 Methanex pick is +71% — but the fund lags the TSX over 10 years and since inception, so treat her as a good contrarian value source rather than a proven long-term outperformer.

---

## 5. Andrey Omelchak (Pro Picks, `uTPuEoI6kKA`, Oct 15) — UPDATE only

**Baseline:** Oct 20 multiples from `build_canada/SUMMARY.md` (lines ~90–99) [S29]. That file used EV / trailing issuer-adjusted EBITDA with leases excluded, in one currency, at CADUSD 0.71119.

**Method for "today":** today's price with the same EBITDA and net debt, scaled by price (ASSUMED), unless a newer filing was read. The vendor TSX EV fields for EFX and BDGI mix currencies and **were not used**.

| Company (TSX) | Oct 20 price | Oct 20 multiple [S29] | 2026-12-04 price [S40] | Price Δ | Today's multiple (ASSUMED) | Cheaper now? | Held? |
|---|---|---|---|---|---|---|---|
| **Enerflex (EFX)** | C$33.96 | 6.4× EV/EBITDA | **C$29.40** | **−13.4%** | **≈5.5×**. Rebuilt in USD: 122M shares (ASSUMED from Q3 EPS) × US$20.60 + Q3 net debt US$312M = EV ≈US$2.83B, on run-rate adj EBITDA ≈US$514M (Q2+Q3 annualized) [S31] | **Yes — the cheapest of the six.** Q3 adj EBITDA US$129M (145M a year ago); FCF US$102M; leverage 0.6×; record US$1.0B bookings; dividend raised [S31] | **Yes** |
| **Calian (CGY)** | C$83.25 | 10.5×; ~18.7× adj P/E | C$80.13 | −3.7% | ≈10.1×; ≈18.0× | Slightly. FY results were released late Nov but **not reviewed** here | **Yes** |
| **Badger Infrastructure (BDGI)** | C$86.81 | 10.8×; ~28.6× adj P/E | C$84.82 | −2.3% | ≈10.6×; ≈27.9× | Marginally. Q3 not reviewed | **Yes** |
| **Magellan Aerospace (MAL)** | C$33.07 | 12.9×; ~31.7× P/E | C$36.61 | **+10.7%** | ≈14.2×; ≈35× (yf trailing P/E 31.3×, SEC.) | **No — richer** | No |
| **Canaccord (CF.TO)** | C$13.47 | 9.0× adj earnings | C$14.68 | +9.0% | ≈9.8× (yf fwd P/E 10.6×, SEC.) | **No — richer** | No |
| **Bird Construction (BDT)** | n/a (past pick, +128.8% per [S29]) | No valuation row | C$81.66 | n/a | yf trailing P/E 58.7×, EV/EBITDA 31.8× (SEC.) | Not cheap | No |

**Conclusion (ASSUMED)**
- **Only EFX is materially cheaper**: about 5.5× EBITDA, net debt/EBITDA 0.6×, record bookings. Part of the fall is fundamental: Q3 EBITDA was −11% YoY because a large Bisat C milestone fell in the prior-year quarter.
- CGY and BDGI are flat to slightly cheaper.
- MAL and CF have re-rated upward.
- No change to the build_canada verdicts. EFX stays on the first shortlist.

---

## 6. Holdings overlap (household)

| Holding | Position | This file |
|---|---|---|
| FFH.TO | 1.2% | Shannon's preferred P&C name (WATCH, per baldwin.md) |
| CNQ | 3.2% | Shannon *sold* it for CVE |
| AEM | 0.6% | Still a 5.2% Sionna holding |
| BRK.B | 0.6% | Keep; add-gate P/B ≤1.5× |
| EFX, BDGI, CGY | — | Omelchak names; EFX is cheaper now |

- None of the new cards (KXS, AQN, BNS, TD, RCI.B, QBR.B, MFC) is currently held.
- Adding BNS or TD would be the first Canadian-bank exposure. Neither passes its gate today.

---

## 7. Sources (accessed 2026-12-04/05)

- [S1] Kinaxis Q3-2026 results (Nov 4 2026): https://investors.kinaxis.com/news-releases/news-release-details/2026/Kinaxis-Inc--Reports-Third-Quarter-2026-Financial-Results/default.aspx — raw `raw/kxs_q3_2026.txt`
- [S2] Kinaxis Q4-2025 results: https://investors.kinaxis.com/news-releases/news-release-details/2026/Kinaxis-Inc--Reports-Record-Fourth-Quarter-2025-Results/default.aspx — raw `raw/kxs_q4_2025.txt`
- [S3] Kinaxis Q1-2026 results: https://www.kinaxis.com/en/news/press-releases/2026/kinaxis-inc-reports-record-first-quarter-2026-results
- [S4] Kinaxis Q2-2026 results (Aug 5 2026): http://investors.kinaxis.com/news-releases/news-release-details/2026/Kinaxis-Inc--Reports-Second-Quarter-2026-Financial-Results/default.aspx
- [S5] BetaKit, Kinaxis appoints Razat Gaurav: https://betakit.com/kinaxis-appoints-former-plainview-head-razat-gaurav-as-ceo/
- [S6] Ottawa Business Journal: https://obj.ca/kinaxis-taps-razat-gaurav-ceo-one-year-sicard-retirement/
- [S7] StockAnalysis, KXS revenue and geography (SECONDARY): https://stockanalysis.com/quote/tsx/KXS/revenue/
- [S8] Investing.com, Kinaxis Q2-2026 call (SECONDARY): https://www.investing.com/news/transcripts/earnings-call-transcript-kinaxis-tops-q2-2026-estimates-and-raises-outlook-93CH-4842785
- [S9] AQN Q3-2026 MD&A (6-K exhibit): https://www.sec.gov/Archives/edgar/data/1174169/000117416926000055/a2026q3-exhibit992xmda.htm — raw `raw/aqn_q3_mda.txt`
- [S10] AQN Q3-2026 financial statements: https://www.sec.gov/Archives/edgar/data/1174169/000117416926000055/a2026q3-ex991xfinancialsta.htm — raw `raw/aqn_q3_fs.txt`
- [S11] AQN Q4-2025 results release: https://www.sec.gov/Archives/edgar/data/1174169/000117416926000014/a2025q4-ex991xearningspres.htm — raw `raw/aqn_q4_2025_pr.txt`
- [S12] AQN Q3-2026 earnings release: https://www.sec.gov/Archives/edgar/data/1174169/000117416926000055/a2026q3-ex995xearningspres.htm — raw `raw/aqn_q3_pr.txt`
- [S13] AQN CEO appointment (Rod West, eff. 2025-03-07): https://www.sec.gov/Archives/edgar/data/1174169/000117416925000010/aqnceotransitionpressrelea.htm
- [S14] Scotiabank Q4/FY2026 (Dec 2 2026): https://scotiabank.investorroom.com/2026-12-02-Scotiabank-reports-fourth-quarter-and-2026-results — raw `raw/bns_q4_2026.txt`
- [S15] TD Q4/FY2026 (Dec 3 2026): https://td.mediaroom.com/2026-12-03-TD-Bank-Group-Reports-Fourth-Quarter-and-Fiscal-2026-Results — raw `raw/td_q4_2026.txt`
- [S16] Investing.com, TD misses Q4 estimates (SECONDARY): https://www.investing.com/news/transcripts/earnings-call-transcript-td-bank-group-misses-q4-2026-estimates-as-shares-fall-93CH-5065014
- [S17] Rogers Q3-2026 release (SEC exhibit 99.3): https://www.sec.gov/Archives/edgar/data/733099/000073309926000019/rci-09302026xexhibit993.htm — raw `raw/rci_q3_2026.txt`
- [S18] Quebecor Q3-2026 release: https://m1.quebecor.com/QI_Press_release_Q32026_Eng_1aa74e37c1.pdf — raw `raw/qbr_q3_2026.txt`
- [S19] Quebecor, proposal to TELUS (Nov 16 2026): https://www.quebecor.com/en/-/a-venir-1443
- [S20] TELUS, receipt of the Québecor proposal: https://www.telus.com/en/about/news-and-events/media-releases/TELUS-confirms-receipt-of-unsolicited-proposal
- [S21] Kalkine, QBR.B falls on the TELUS bid (SECONDARY): https://kalkine.ca/news/technology/why-tsxqbrb-sank-on-the-sptsx-composite-investors-balked-at-its-c31-billion-bid-for-telus
- [S22] Manulife Q3-2026 press release: https://www.manulife.com/content/dam/manulife-com/ca/financial-documents/investors/MFC_QPR_2026_Q3_EN.pdf
- [S23] Manulife Q3-2026 report to shareholders: https://www.manulife.com/content/dam/manulife-com/ca/financial-documents/investors/MFC_SR_2026_Q3_EN.pdf
- [S24] Berkshire Hathaway Q3-2026 10-Q: https://www.berkshirehathaway.com/qtrly/3rdqtr26.pdf — raw `raw/brk_q3_2026.txt`
- [S25] Berkshire Q3-2026 news release (Business Wire): https://www.businesswire.com/news/home/20261107409212/en/Berkshire-Hathaway-Inc.-News-Release
- [S26] Bank selloff on rate-hike/inflation fears (SECONDARY): https://kalkine.ca/news/financial/how-rate-hike-worries-dragged-tsxry-tsxtd-and-tsxbmo-lower-on-the-sptsx-composite ; https://tradingeconomics.com/canada/stock-market/news/601962
- [S27] In the Money Pro Pick recap, Kim Shannon (Oct 20 2026): https://inthemoneypod.com/propick/3-underdog-stocks-from-top-value-investor-kim-shannon/
- [S28] Kim Shannon LinkedIn post on the Globe 2026 pick, Methanex (SECONDARY): https://www.linkedin.com/posts/kim-shannon-11a65517_nine-canadian-fund-managers-reveal-their-activity-7414067294697357312-DgGA
- [S29] Build Canada summary, Omelchak Oct 20 baseline: `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/build_canada/SUMMARY.md`
- [S30] Bridgehouse, Sionna Canadian Equity Fund page (performance and holdings as of 2026-11-30): https://www.bridgehousecanada.com/investment-solutions/sionna-canadian-equity-fund/ — raw `raw/sionna_bridgehouse.txt`
- [S31] Enerflex Q3-2026 results (Oct 29 2026): https://markets.ft.com/data/announce/detail?dockey=1330-9855811en-4VGCLSSBB4U5SP4T2UNNJPRHOL
- [S32] BNN Bloomberg, Kim Shannon value picks (2025-04-16; pick list not retrievable): https://www.bnnbloomberg.ca/video/shows/the-close/2025/04/16/value-picks-in-canadian-equities/
- [S40] yfinance (SECONDARY):
  - `shannon_kinaxis/pull_yf.py` → `yf_raw_latest.json`: prices and info fields, 2026-12-04.
  - `hist.py` and `hist2.py`: price paths and AQN dividends.
  - `track_record.py` → `track_record.json`: returns.
  - FX: `CADUSD=X`.
- Cross-referenced deep dives (same folder): `baldwin.md`, `energy_gervais_currie.md`, `wellings.md`, `ci_debate/CHECKPOINT.md`.
