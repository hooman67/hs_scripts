# Deep dive: Ivana Delevska (Spear Invest) — AI semiconductors, optics and semicap picks, plus her track record

**Episodes:** In the Money with Amber Kanwar.
- Full interview: `OFUdFpDittk`, "AI Stocks Are Down 50%. Is This the Buying Opportunity?"
- Pro Picks short: `OmbkXg0Xj44`.
- Both were published on 2026-10-29 (VERIFIED from YouTube `publishDate`; see `data/picks/batch6.md`). This was her third appearance on the show.

**Scope:**
- Top Pro Picks: **ALAB**, **LITE** and **ARM**.
- Names she holds and discussed: **ANET**, **COHR**, **KLAC**, **LRCX** and **MRVL**.
- ASML, AMD and NVDA appear only as peers.
- §3 covers her track record.

**Prepared:** 2026-12-05, using 2026-12-04 closes. This is research only and **not financial advice. Nothing was traded.**

**Labels:**
- **VERIFIED:** read from a primary filing (SEC 8-K/6-K/10-Q, XBRL) or from reproducible price data.
- **SECONDARY:** consensus, vendor or press figures (including yfinance prices and consensus).
- **ASSUMED:** my arithmetic or judgment.
- **UNVERIFIED:** I could not confirm it.

**Reproducible work:** everything is in `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/delevska/`.
- **Scripts:**
  - `pull_yf.py`: prices and consensus.
  - `px_dec4.py`: Dec-4 closes.
  - `xbrl_q.py`: SEC XBRL discrete quarters and trailing-twelve-month (TTM) figures.
  - `valuation.py`: valuation screen and 5-year history.
  - `track_record.py`: guest picks and SPRX against benchmarks.
  - `find8k.py`, `fetch_doc.py`, `idx.py`: EDGAR helpers.
- **Outputs:** `xbrl_q.json`, `valuation.json`, `track_record.json`, `track_prices.csv`, `px_dec4.json`, `yf_raw_latest.json`, plus filing text in `raw/` (each file starts with its sec.gov URL).
- **Data quirks:**
  - yfinance's 2026-12-04 daily bar was empty at pull time. The Dec-4 close is therefore `regularMarketPrice` (SECONDARY). For return series, it is spliced onto the adjusted Dec-3 close.
  - Some XBRL tags are missing or broken: COHR and KLAC operating income, and MRVL depreciation and amortization (D&A). The substitutes are stated in each row and in `valuation.py`.

**Lease treatment:** enterprise value (EV) = market cap + financial debt (including finance leases; LITE's converts at carrying value) − cash − marketable securities. **Operating leases are excluded throughout.** For reference, operating lease liabilities ($M, VERIFIED, XBRL) are:

| ALAB | LITE | ARM | ANET | COHR | KLAC | LRCX | MRVL |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 45 | 34 | 432 | ~60 | 316 | 269 | 387 | 320 |

**Market context on 2026-12-04:**
- SOXX fell 6.6% on the day (VERIFIED, yfinance); QQQ fell 2.6%.
- NVDA fell about 8% to $138.81. A late-filing notice (NT 10-Q) disclosed **material weaknesses** in internal control ("tone at the top", undisclosed relationships, hotline reports not escalated). Separately, a WSJ-sourced report said OpenAI was running about 20% behind its internal Q4 revenue targets (SECONDARY: [Yahoo/Barchart](https://finance.yahoo.com/markets/stocks/articles/nvidia-plunges-8-expected-10-160556986.html), [Yahoo/Motley Fool](https://finance.yahoo.com/markets/stocks/articles/nvidia-just-admitted-financial-controls-222416843.html), both 2026-12-04).
- From the 10-29 episode to 12-04 (VERIFIED, `track_record.py`): SOXX −19.7% and QQQ −8.5%.

**Holdings overlap:**

| Holding | Shares / basis | Mark-to-market at Dec-4 close | Weight | Status |
|---|---|---|---|---|
| LRCX | 20 sh at $190.5181 (Nov 5) | $3,930 (+3.1%) | ≈0.58% | 1% cap |
| ANET | 17 sh at $159.4435 (Nov 5) | $3,333 (+23.0%) | ≈0.49% | No-add pending review |
| NVDA | Held | — | — | — |
| JQUA | Quality-sleeve default | — | — | — |

- Weights use the $674,780 sizing value from the Nov-1 SUMMARY (ASSUMED; stale).
- The Quality sleeve is 5.5%, with JQUA as the default.
- **Standing rules (user-confirmed Nov 2):**
  - Do **not** buy LITE, MRVL, LRCX, ANET, ARM, COHR or KLAC merely because they declined.
  - Any direct name replaces JQUA dollar-for-dollar.
  - LRCX + KLAC ≤ 1.5% combined.
- JQUA look-through to these names was not checked (UNVERIFIED).
- **Prior analysis that this file updates rather than redoes:** `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/ai_quality_silver_2026-11-01/SUMMARY.md`. It covers the JQUA default, the LRCX gate (~$205 / ~22x GAAP), the KLAC gate (~$140 / ~25x GAAP), the ANET review zone ($150–155), and avoid calls on ARM, MRVL, LITE and COHR.

**Market yardsticks (VERIFIED, yfinance, adjusted, to 2026-12-04):**

| | 2026 YTD | 1 yr |
|---|---:|---:|
| SPY | +7.6% | — |
| QQQ | +6.9% | — |
| SOXX | +37.3% | +39.6% |

- JQUA trailing P/E is 22.7x (SECONDARY, yfinance).

---

## 1. Comparison table

Everything is in USD.
- **Fwd P/E** = yfinance consensus (SECONDARY).
- **Run-rate P/E** = Dec-4 price ÷ (4 × midpoint of next-quarter guided EPS from the latest primary release) (ASSUMED arithmetic). This is not a normal forward estimate and is flattering for fast growers.
- TTM figures are summed SEC XBRL discrete quarters (VERIFIED) unless noted.

| Company (ticker) | Price & date | Valuation screen (USD) | Quality | Guest claim check | Verdict + gate |
|---|---|---|---|---|---|
| **Astera Labs** (ALAB Nasdaq) — Top Pro Pick | $201.43, 2026-12-04 (−58% from 52-wk high $483.02) | Mcap $37.7B (187M guided diluted shares). Net cash $1.38B. EV $36.3B. TTM EV/EBITDA 87.9x. EV/sales 23.3x. TTM GAAP P/E 81.7x. Run-rate P/E 43.8x GAAP / 30.7x non-GAAP. Fwd P/E 27.8x. FCF yield 0.9% (0.3% after SBC). | **High, early.** Revenue +154% y/y in Q3 (TTM $1.56B, +115%). GAAP gross margin 72%. GAAP operating margin 30.6% in Q3. No debt. SBC is 15% of revenue. Amazon warrant. | "Sold for beta, not fundamentals" **VERIFIED**: Q3 +49% q/q and Q4 guide $730–750M (+27% q/q). Host's "≈$267, high ≈$499, +60% YTD" **REVISE**: the Oct-29 close was $290.43, the 52-wk high $483.02, and YTD +74.5%. "Networking share of server spend 10%→20%" is an **ASSUMED forecast**. | **Expensive × High → WATCH.** Gate: ≤ ~$150 (≈23x run-rate non-GAAP, ≈33x GAAP), or 2027 GAAP operating margin above 35% with SBC under 10% of revenue (ASSUMED). |
| **Lumentum** (LITE Nasdaq) — Top Pro Pick; **now a Marvell target** | $577.87, 2026-12-04 (−37% since episode) | **Deal math:** 4.5 MRVL per LITE share = $683.60, a **+18.3% gross spread**. LITE is effectively MRVL bought at $128.42 vs $151.91. **Standalone:** mcap $58.8B (101.7M diluted). Net cash $0.58B (converts at carrying). EV $58.2B. TTM EV/EBITDA 50.3x. Run-rate non-GAAP P/E 23.9x. Fwd P/E 14.4x. FCF yield 0.6%. TTM GAAP P/E not meaningful ($7.76B convert-extinguishment loss). | **Medium-High operations, low cash conversion.** Revenue +136.5% in FQ1. TTM capex $605M absorbs OCF of $961M. Two customers were 37% and 11% of revenue. NVIDIA bought $2.0B of convertible preferred. | "Best optics play; lasers tightest supply" is **UNVERIFIED as stated** (the release cites pump-laser and OCS strength and a second NPO/CPO win backed by >$5B purchase commitments). "More than doubled this year" **VERIFIED** (+149% YTD at Oct 29). **Overtaken:** on Nov 2, MRVL agreed to buy LITE. | **SPECIAL SITUATION (merger arbitrage = leveraged MRVL bet) → PASS as a standalone optics pick.** Gate: only if MRVL passes its own gate, and the HSR/China path is visible with a spread ≥15% (ASSUMED). |
| **Arm Holdings** (ARM Nasdaq ADS) — Top Pro Pick | $161.39, 2026-12-04 (−10.2% on the day; −63% from high) | Mcap $174.1B (1,079M diluted). Net cash $3.6B. EV $170.5B. TTM EV/EBITDA 141x. EV/sales 31.2x. TTM GAAP P/E 186x. Run-rate non-GAAP P/E 72x. Fwd P/E 52.1x. FCF yield 0.7%; **≈0% after SBC**. | **Medium-High franchise, low GAAP economics.** Gross margin 97%, but TTM GAAP operating margin 16.7%. SBC $1.27B (23% of revenue). SoftBank-controlled. Royalties +8% in FQ2. | "Arm is the CPU in Vera Rubin" **VERIFIED on the instruction set, REVISE on economics**: Vera uses NVIDIA's custom Olympus cores (Armv9.2-compatible), not Arm Neoverse/CSS. "Meta lead customer" **VERIFIED** (Arm 2026-03-24). "2027 capacity secured" **VERIFIED** (POs "extending through calendar 2027"). "CPU cycle turned" **REVISE**: data-center royalties doubled, but total royalties grew only +8% (smartphone memory pricing). | **Expensive × Medium → PASS** (unchanged from Nov 1). Reconsider ≤ ~$90 (≈40x run-rate non-GAAP), or GAAP operating margin above 30% (ASSUMED). |
| **Arista Networks** (ANET NYSE) — held by guest; **Hooman holds 17 sh** | $196.05, 2026-12-04 (−10% from high) | Mcap $250.6B. Net cash $14.4B. EV $236.2B. TTM EV/EBITDA 44.5x. TTM GAAP P/E 52.7x. Run-rate non-GAAP P/E 38.3x. Fwd P/E 32.5x. FCF yield 2.0%. | **High.** Revenue +58.5% in Q3. TTM GAAP operating margin 43.8%. ROE 29%. No debt. Two customers were 42% of FY25 revenue. | "Favourite; good entry point" — the stock was −15% from its high on Oct 29 (**VERIFIED**) and is +6.4% since. "Memory-efficiency business becomes large" **UNVERIFIED** (not in the Q3 release). | **Fair-to-Expensive × High → WATCH (hold, no add).** The Nov-5 review zone of $150–155 (≈29–30x run-rate non-GAAP) is unchanged. |
| **Coherent** (COHR NYSE) — held by guest | $244.30, 2026-12-04 (−9.5% on the day) | Mcap $49.3B (202M diluted). Net debt $2.25B. EV $51.6B. TTM EV/EBITDA ≈31x. TTM GAAP P/E 51.2x. Run-rate non-GAAP P/E 25.7x. Fwd P/E 15.5x. **FCF −$1.83B TTM (−3.7% yield)**. | **Medium.** Revenue +50% in FQ1. GAAP gross margin 39%. GAAP operating margin about 14% TTM. ROE 8.5%. Capex $1.78B over TTM exceeds OCF. Basic shares +26% y/y (196.2M vs 156.2M; Series B preferred conversion). | "Well off highs" **VERIFIED** (−44% on Oct 29). | **Fair on forward / Expensive on FCF × Medium → PASS** (unchanged). Gate: two straight quarters of positive FCF and ≤ ~$190 (≈20x run-rate non-GAAP) (ASSUMED). |
| **KLA** (KLAC Nasdaq) — held by guest; her preferred semicap stock | $145.65, 2026-12-04 | Mcap $191.0B. Net debt $0.98B. EV $191.9B. TTM EV/EBITDA 29.2x. TTM GAAP P/E 36.3x. **Run-rate GAAP P/E 25.8x.** Fwd P/E 20.5x. FCF yield 2.1%. | **High.** TTM operating margin about 43%. ROE 81% (buyback-shrunk equity). FCF $4.0B. | "Semicap cycle turned in 2026" **VERIFIED** (TTM revenue +16%; FQ2 guide $4.7B vs FQ1 $4.14B). "Capacity constraints held 2026 back" **UNVERIFIED**. "Prefer KLA to ASML" is opinion (forward P/E 20.5x vs 20.9x). | **Fair × High → WATCH, at the gate.** The Nov-1 gate is $140 ≈ 25x run-rate GAAP; Dec-4 is 3.9% above it. JQUA-replacement only; LRCX + KLAC ≤ 1.5%. |
| **Lam Research** (LRCX Nasdaq) — "our picks"; **Hooman holds 20 sh** | $196.50, 2026-12-04 (−22.6% since episode) | Mcap $246.2B. Net cash $3.7B (finance leases included). EV $242.5B. TTM EV/EBITDA 24.0x. TTM GAAP P/E 29.1x. **Run-rate GAAP P/E 21.1x.** Fwd P/E 16.0x. FCF yield 2.7%. | **High.** Revenue +33% TTM. GAAP operating margin 40% in Q1. ROE 61%. Buybacks of $3.9B TTM. SBC 1.5% of revenue. | Same semicap-upcycle claim **VERIFIED** (TTM revenue +33%; Q2 guide $8.6B vs $8.22B). | **Fair × High → SHORTLIST (re-underwrite trigger hit).** $196.50 is below the Nov-1 $205 / 22x GAAP gate, and no earnings cut has been published. Remaining room under the 1% cap is about $2.8k (≈14 sh), funded from JQUA. **This is a review trigger, not a buy signal (Nov-2 rule).** |
| **Marvell** (MRVL Nasdaq) — held by guest; **acquirer of LITE** | $151.91, 2026-12-04 (−40% from the Oct 28 unaffected $251.65) | Mcap $140.1B (922M diluted). Net debt $1.0B. EV $141.1B. TTM EV/EBITDA ≈45x (D&A partly ASSUMED). TTM GAAP P/E 97.8x. Run-rate P/E 42.7x GAAP / 25.8x non-GAAP. Fwd P/E 17.4x. FCF yield 1.3% (0.6% after SBC). | **Medium.** Revenue +52% in FQ3. TTM GAAP operating margin 17.5%. ROE 7.5%. Goodwill $14.0B. Top 10 customers were 82% of revenue. **New customer warrant for up to 59.0M shares (≈6.4%).** | "Investor day raised targets" **VERIFIED** (FY2028 outlook raised again; FY31 non-GAAP EPS target >$35 is an **ASSUMED company forecast**). "Very good opportunity even here" — −30.4% since Oct 29 (**VERIFIED**). | **Fair on non-GAAP / Expensive on GAAP × Medium → PASS** (unchanged). Revisit after the LITE deal closes or breaks, and once GAAP operating margin exceeds 25% (ASSUMED). |

**Bottom line (ASSUMED judgment):**
- **The three new Top Pro Picks are not value buys.**
  - ALAB is a high-quality, very expensive grower.
  - LITE is now a merger-arbitrage proxy for MRVL.
  - ARM is the most expensive name in the set on every cash measure (≈0% FCF yield after SBC).
- **The best value is in names Hooman already owns or has pre-set gates for.**
  - LRCX is now through its $205 gate at about 21x run-rate GAAP EPS.
  - KLAC is within 4% of its $140 gate.
  - Both are capped and must replace JQUA.
- The Dec-4 drawdown is AI-sentiment driven (the NVDA control failure and the OpenAI report). It does not by itself change any verdict, and the Nov-2 rule forbids decline-driven buying.

---

## 2. Company evidence

### 2.1 Astera Labs (ALAB) — Top Pro Pick

**Business.** Astera Labs sells connectivity silicon for AI racks: PCIe/CXL retimers (Aries), Scorpio fabric switches, Leo memory controllers and Taurus cables. Scorpio fabric switches became its largest product family in Q3 2026 (VERIFIED, [Q3 release](https://www.sec.gov/Archives/edgar/data/1736297/000173629726000044/q326exhibit991.htm)).
- Ticker: ALAB on Nasdaq; IPO'd March 2024.
- Ticker trap: none.

**Valuation** (USD, Dec-4 $201.43 SECONDARY; filings VERIFIED; arithmetic ASSUMED):

| Item | Value |
|---|---|
| Market cap | $37.7B (187M diluted shares, the company's Q4 guide) |
| Cash + marketable securities | $1,378M (no debt) |
| EV | $36.3B |
| TTM revenue / GAAP operating income / D&A | $1,556M / $397M / $16M |
| EBITDA | $413M |
| EV/EBITDA | 87.9x |
| EV/sales | 23.3x |
| TTM GAAP net income / P/E | $461M / 81.7x (net income includes interest income) |
| Q4 guide (GAAP / non-GAAP EPS) | $1.13–1.17 / $1.62–1.66 |
| Run-rate P/E (GAAP / non-GAAP) | 43.8x / 30.7x |
| Consensus forward P/E (SECONDARY) | 27.8x (forward EPS $7.24) |
| Mean target (SECONDARY) | $339 |
| OCF / capex | $437M / $92M |
| FCF / FCF yield | $345M / 0.9% |
| SBC | $237M (15.2% of revenue) |
| FCF after SBC yield | 0.3% |

- **History (ASSUMED approximation):** price-to-sales at calendar year-end was 43.9x (2024) and 35.0x (2025), versus about 24x price-to-TTM sales now. It is the cheapest on sales since the IPO, but only because revenue doubled.
- **Peer:** CRDO trades at 8.9x EV/sales, 27x EV/EBITDA and a 10.3x forward P/E, with revenue +134%. On every metric it is far cheaper than ALAB for similar growth.

**Quality.**
- Hypergrowth: Q3 revenue was $584.9M (+154% y/y), GAAP gross margin 72.3% and GAAP operating margin 30.6%.
- The balance sheet has no debt.
- Risks:
  - SBC runs at 15% of revenue.
  - An Amazon warrant adds dilution.
  - Customers are hyperscalers and GPU makers, and their concentration is not quantified here (UNVERIFIED).
  - The business depends on NVIDIA's and the hyperscalers' architecture choices (NVLink Fusion, UALink, Ethernet scale-up).

**Guest claims:**
- "Sold for beta, not fundamentals": **VERIFIED.** The Nov-3 print beat, and Q4 is guided +27% q/q.
- "Picks and shovels for scale-up connectivity": VERIFIED as a description.
- Networking share of server spend going from 10% to 20%: an **ASSUMED forecast**. No primary source was found.
- Host price facts: **REVISE.** On Oct 29, yfinance shows a $290.43 close, a $483.02 52-wk high and +74.5% YTD. The host's $267 may be an intraday figure (UNVERIFIED).

**Red team.**
- The stock has already been cut in half once in 2026 (−58% from its high).
- At 23x EV/sales, any slip in custom-ASIC or scale-up timing, or NVIDIA integrating switching in-house, could cut it in half again.
- After SBC, the FCF yield is 0.3%.

**Verdict:** **Expensive × High → WATCH.**
- Gate: ≤ ~$150 (≈23x run-rate non-GAAP, ≈33x run-rate GAAP), or evidence that GAAP operating margin holds above 35% with SBC under 10% of revenue in 2027 (ASSUMED).
- Overlap: none directly. ALAB would also sit inside the JQUA-replacement constraint.

### 2.2 Lumentum (LITE) — Top Pro Pick, now an arbitrage on Marvell

**Business.** Lumentum makes indium-phosphide lasers (EML/CW), transceivers, pump lasers and optical circuit switches (OCS) for AI data centers, plus telecom optics.
- Ticker: LITE on Nasdaq.
- **Trap:** since Nov 2, the stock's price is driven by the MRVL exchange ratio, not by its standalone value.

**Merger terms** (VERIFIED, [MRVL 8-K ex99.1, 2026-11-02](https://www.sec.gov/Archives/edgar/data/1835632/000119312526442714/d81187dex991.htm)):
- All-stock, at **4.500 MRVL per LITE share**.
- At announcement this implied about $1,132 per share, a 23.9% premium to the Oct-28 unaffected price, and an EV of about $115B.
- LITE holders get about 33% of the combined company.
- Termination fees: LITE pays $2.9B; MRVL pays $5.8B, or $3.2B for a regulatory failure.
- Timing: the company originally guided H1 CY2028 and now targets about end-CY2027. MRVL filed the S-4 on 2026-12-01. HSR and other regulatory approvals are needed; China SAMR risk is ASSUMED.

**Spread** (VERIFIED prices from `track_record.py`; arithmetic ASSUMED):

| Date | LITE | MRVL | 4.5 × MRVL | Gross spread |
|---|---:|---:|---:|---:|
| Oct 28 (unaffected) | 913.95 | 251.65 | 1,132.42 | +23.9% |
| Oct 29 (episode) | 919.53 | 218.34 | 982.53 | +6.9% |
| Nov 2 (announcement) | 684.40 | 171.41 | 771.35 | +12.7% |
| **Dec 4** | **577.87** | **151.91** | **683.60** | **+18.3%** |

- Owning LITE today equals owning MRVL at $128.42 (15.5% below MRVL's price), plus deal-break risk, for roughly 12+ months.
- If the deal breaks for regulatory reasons, LITE receives about $31 per share ($3.2B ÷ 101.7M shares, ASSUMED). It would then trade on standalone fundamentals.

**Standalone valuation** (USD, FQ1 FY27 ended Sep 26; [release](https://www.sec.gov/Archives/edgar/data/1633978/000162828026068655/lite_ex991xq1fy27.htm), [10-Q](https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm) VERIFIED):

| Item | Value |
|---|---|
| Market cap | $58.8B (101.7M diluted weighted shares; this already includes the convert/preferred dilution in the diluted count, so it is not double-counted (ASSUMED)) |
| Cash + short-term investments / converts at carrying | $1,980M / $1,400M (principal must be settled in cash) |
| Net cash / EV | $0.58B / $58.2B |
| TTM revenue / GAAP operating income | $3,743M / $878M |
| D&A | $279M (depreciation $145M + amortization $134M) |
| EBITDA / EV/EBITDA | $1,157M / 50.3x |
| TTM GAAP net income | Not meaningful: FQ4 FY26 net loss of $7.16B from a $7,756.6M loss on debt extinguishment |
| Q2 guide | Revenue $1.575–1.625B; non-GAAP EPS $5.90–6.20 |
| Run-rate non-GAAP P/E | 23.9x |
| Consensus forward P/E (SECONDARY) | 14.4x |
| FCF | $356M (OCF $961M − capex $605M); yield 0.6% |

**History (ASSUMED approximation):** price-to-sales at calendar year-end ran 2.0–4.8x in 2021–2024, then 15.6x in 2025. It is about 15.7x now.

**Quality.**
- Revenue grew +136.5% in Q1, and the non-GAAP operating margin was 42.3%.
- Heavy capex absorbs most of the cash flow.
- Two end customers accounted for 37% and 11% of Q1 revenue (VERIFIED, 10-Q).
- NVIDIA bought about 2.9M convertible preferred shares at $695.31 ($2.0B) on 2026-03-02 (VERIFIED, 10-Q).

**Guest claims:**
- "Best optics play; lasers are the tightest part of the supply chain": **UNVERIFIED as stated.** The release cites pump lasers and OCS as growth leaders, a second NPO/CPO win backed by more than $5B of purchase commitments, and OCS visibility "expanded significantly". It does not use the supply-tightness language.
- "Co-packaged optics starts 2H 2027": UNVERIFIED in the filings read.
- "More than doubled this year": **VERIFIED** (+149% YTD at the Oct-29 close).

**Red team.**
- The thesis is now Marvell's integration and AI-ASIC execution.
- Since the episode, LITE fell 37% and MRVL fell 30%.
- A deal break would return LITE to a 50x-EBITDA standalone with a 0.6% FCF yield.

**Verdict:** **SPECIAL SITUATION → PASS for Hooman.**
- It is a leveraged MRVL bet, and MRVL itself is a PASS (§2.8). It is also on the Nov-2 no-decline-buy list.
- Gate (ASSUMED): consider only if MRVL clears its own gate **and** the regulatory path is visible with the spread still ≥15%.

### 2.3 Arm Holdings (ARM) — Top Pro Pick

**Business.** Arm licenses CPU instruction-set architecture and core IP (licence + royalty revenue). Since March 2026 it has also sold its own silicon, the Arm AGI CPU (136 Neoverse V3 cores).
- Ticker: ARM, Nasdaq ADS (UK plc).
- Controlled by SoftBank. The exact stake was not pulled here (UNVERIFIED).
- CEO Rene Haas is extended through 2033 and becomes SoftBank Vice Chairman on 2026-12-01 (VERIFIED, [6-K 2026-11-23](https://www.sec.gov/Archives/edgar/data/1973239/000197323926000155/ex991pressrelease.htm)).

**Valuation** (USD, US-GAAP 6-K XBRL, FQ2 FY27 ended Sep 30; [release](https://www.sec.gov/Archives/edgar/data/1973239/000197323926000141/exhibit991fye27q230-sepx26.htm), [shareholder letter](https://www.sec.gov/Archives/edgar/data/1973239/000197323926000141/exhibit992fye27q230-sepx26.htm)):

| Item | Value |
|---|---|
| Market cap | $174.1B (1,079M diluted) |
| Net cash | $3.6B |
| EV | $170.5B |
| TTM revenue / GAAP operating income | $5,464M (+24%) / $915M |
| D&A / EBITDA / EV/EBITDA | $290M / $1,205M / 141x |
| TTM net income / P/E | $936M / 186x |
| FQ3 guide | Non-GAAP EPS $0.56 ± 0.04 |
| Run-rate non-GAAP P/E | 72x |
| Consensus forward P/E (SECONDARY) | 52.1x |
| OCF / capex / FCF | $1,734M / $522M / $1,212M (yield 0.7%) |
| SBC | **$1,266M (23% of revenue) → FCF after SBC ≈ $0** |

**History (ASSUMED approximation):** price-to-sales at year-end was 24–33x in 2023–25 (vs 31x EV/sales now); P/E was 129–256x.

**Quality.**
- Gross margin is 97%, but GAAP operating margin is only about 17% TTM (13.9% in FQ2) because of R&D and SBC.
- The move into its own silicon brings lower-margin, capital-intensive revenue (capex is $522M TTM) and channel conflict with licensees.
- In FQ2, licence revenue rose 50% to $773M and royalties rose 8% to $670M, "with data center royalties doubling".

**Guest claims:**
- "CPU market turned this year": **REVISE.** Data-center royalties doubled and hyperscaler share is above 50% (company claim), but total royalty growth was only +8% because memory pricing hit smartphones (VERIFIED, letter).
- "Arm is the CPU behind Vera Rubin": **VERIFIED on the instruction set.** Vera's 88 Olympus cores are NVIDIA-designed and Armv9.2-compatible ([NVIDIA tuning guide](https://docs.nvidia.com/dccpu/vera-perf-tuning-guide/vera-cpu-and-superchip.html); [NVIDIA blog](https://developer.nvidia.com/blog/nvidia-vera-cpu-delivers-high-performance-bandwidth-and-efficiency-for-ai-factories/)). It is **not Arm Neoverse/CSS core IP**, so per-chip royalty economics are likely lower (ASSUMED).
- "Own data-center CPU; 2027 capacity secured; Meta lead customer": **VERIFIED.** Meta is the "lead partner and co-developer" ([Arm newsroom 2026-03-24](https://newsroom.arm.com/news/arm-agi-cpu-launch)). The letter cites "purchase orders … extending through calendar 2027", first deliveries in FQ4'27 and OCI instances in 2027.
- "2–3 years of CPU upside" and "best risk/reward vs AMD": ASSUMED forecasts.

**Red team.**
- Even after a 63% fall from its high, ARM is the most expensive name here: 141x EBITDA and about 0% FCF yield after SBC.
- SoftBank control and the CEO's dual role are governance flags.
- The AGI CPU competes with Arm's own licensees.

**Verdict:** **Expensive × Medium → PASS** (consistent with the Nov-1 avoid).
- Reconsider at ≤ ~$90 (≈40x run-rate non-GAAP), or if GAAP operating margin exceeds 30% (ASSUMED).
- It is also on the Nov-2 no-decline-buy list.

### 2.4 Short cards — names she holds (four of them overlap Hooman's research set)

**ANET — Arista Networks** (Hooman holds 17 sh at $159.44; +23.0%):
- **Valuation:** run-rate non-GAAP P/E 38.3x, TTM GAAP P/E 52.7x, consensus forward 32.5x, FCF yield 2.0%. Net cash $14.4B (VERIFIED, [Q3 release](https://www.sec.gov/Archives/edgar/data/1596532/000159653226000252/ex991q326-earningsrelease.htm)).
- **Quality:** Q3 revenue $3.66B (+58.5%). TTM GAAP operating margin 43.8%. ROE 29%. Two customers were 42% of FY25 revenue (Nov-1 SUMMARY).
- **History (ASSUMED approximation):** year-end P/E was 28–55x in 2020–25 (median about 42x), so today's 52.7x TTM is at the high end.
- **Guest claims:**
  - The memory-efficiency business is **UNVERIFIED**; it is not in the release.
  - "Home run" since Feb 17: **VERIFIED** (+29.2% to Oct 29; +37.5% to Dec 4).
- **Verdict:** **WATCH: hold, no add.** The Nov-5 review zone of $150–155 (≈29–30x run-rate non-GAAP) stays. The stock is 21–24% above it.

**COHR — Coherent:**
- **Valuation:** run-rate non-GAAP P/E 25.7x, consensus forward 15.5x, TTM GAAP 51.2x.
- **Cash flow:** **FCF −$1.83B TTM** (OCF −$59M; capex $1,775M). Net debt $2.25B (debt $4.0B).
- **Operating income:** GAAP operating income ≈ $1.1B TTM (yfinance sum, SECONDARY; the XBRL tag is missing). The release gives Q1 GAAP operating income of $378M ([FQ1 release](https://www.sec.gov/Archives/edgar/data/820318/000119312526447200/d176836dex991.htm)).
- **Targets:** FY27 pro-forma growth above 60%; non-GAAP gross margin above 45% by end-CY2028 (company target, ASSUMED forecast).
- **History (ASSUMED approximation):** year-end price-to-sales was 1.2–4.9x in 2021–25, versus about 6.2x now.
- **Verdict:** **PASS** (unchanged). Gate: two consecutive quarters of positive FCF and ≤ ~$190 (ASSUMED).

**KLAC — KLA:**
- **Valuation:** run-rate GAAP P/E 25.8x (FQ2 guide $1.41 GAAP EPS), TTM GAAP P/E 36.3x, consensus forward 20.5x. EV/EBITDA 29.2x; FCF yield 2.1% (VERIFIED, [FQ1 release](https://www.sec.gov/Archives/edgar/data/319201/000031920126000032/exhibit991earningsrelease0.htm)).
- **History (ASSUMED approximation, split-adjusted):** year-end P/E was 17x (2022), 24x (2023), 31x (2024) and 40x (2025), so mid-cycle is about 24–31x.
- **Prior gate:** the Nov-1 SUMMARY set $140 ≈ 25x GAAP. **The Dec-4 price is 3.9% above it.**
- **Overlap rule:** KLAC can only replace JQUA. LRCX + KLAC ≤ 1.5%; at LRCX's current $3.9k, KLAC headroom is about $6.2k (≈42 sh) (ASSUMED, $674,780 base).
- **Verdict:** **WATCH: at the gate.** No earnings cut has been published.

**LRCX — Lam Research** (Hooman holds 20 sh at $190.52; +3.1%):
- **Valuation:** run-rate GAAP P/E **21.1x** (FQ2 guide $2.33 ± 0.15; 1.253B diluted shares), TTM GAAP 29.1x, consensus forward 16.0x. EV/EBITDA 24.0x; FCF yield 2.7%.
- **History (ASSUMED approximation, split-adjusted):** year-end P/E was 12x (2022 trough), 23–25x (2021/2023/2024) and 41x (2025). Today's 21x run-rate sits **below its mid-cycle range**.
- **Gate status:** the Nov-1 gate was $205 / 22x next-year GAAP. **The trigger is hit** with no published earnings cut ([FQ1 release](https://www.sec.gov/Archives/edgar/data/707549/000070754926000052/lrcx_exhibitx991xq1x2027.htm), VERIFIED).
- **Verdict:** **SHORTLIST, within the existing cap.**
  - Up to about $2.8k (≈14 sh) brings LRCX to the 1% cap, funded dollar-for-dollar from JQUA.
  - Per the Nov-2 rule this is a **valuation-gate review, not a decline-driven buy**. Hooman decides.
  - Check the January FQ2 print for any WFE-guide cut before acting (ASSUMED).

**MRVL — Marvell:**
- **Valuation:** run-rate P/E 42.7x GAAP / 25.8x non-GAAP (FQ4 guide $0.89 / $1.47), consensus forward 17.4x, TTM GAAP 97.8x.
- **Balance sheet and cash flow:** net debt $1.0B; goodwill $14.0B; FCF $1.8B (yield 1.3%); SBC $976M.
- **Risks** (VERIFIED, [FQ3 release](https://www.sec.gov/Archives/edgar/data/1835632/000110465926133339/tm2630963d1_ex99-1.htm), [10-Q](https://www.sec.gov/Archives/edgar/data/1835632/000183563226000034/mrvl-20261031.htm)):
  - **New customer warrant for up to 59.0M shares at $206.58** (7-year term, vests on revenue).
  - Top 10 customers were 82% of FY26 revenue.
  - 86% of shipments go to Asia.
  - It is about to absorb LITE (~33% new shares).
- **Company target:** FY31 non-GAAP EPS above $35 ($151.91 ≈ 4.3x that target). This is an **ASSUMED company forecast, not evidence**.
- **History (ASSUMED approximation):** year-end price-to-sales was 5.3–16.5x in 2020–25, versus 13.3x now.
- **Verdict:** **PASS** (unchanged). Revisit after the deal outcome and once GAAP operating margin exceeds 25% (ASSUMED).

---

## 3. Guest track record — Ivana Delevska

**Credentials (SECONDARY unless noted):**
- Founder and CIO of **Spear Advisors LLC** (brand "Spear Invest"), an **SEC-registered investment adviser (CRD #314594)**.
- Ivana Delevska is managing member and 75–100% owner.
- Regulatory AUM was **$268.4M** per the Form ADV filed 2026-10-28 ([adv.news](https://adv.news/firm/314594), [Radient](https://radientanalytics.com/firm/adv/spear-advisors-llc-314594)). The IAPD record itself was not fetched (UNVERIFIED).
- She previously worked at Citadel Asset Management ([Business Insider 2024-02-11](https://www.businessinsider.com/stocks-to-buy-2024-ai-tech-top-fund-manager-spear-2024-2)).
- She manages the **Spear Alpha ETF (SPRX)**, launched 2021-08-02. Its expense ratio is 0.75% and net assets $172.7M, and it reported 223% turnover in FY to Jun-2026 ([spear-funds.com](https://spear-funds.com/), [annual TSR](https://spear-invest.com/wp-content/uploads/2026/08/Spear-Alpha-ETF_TF_TSR-Annual_webproof.pdf)).

**Conflicts:**
- Her fund holds ALAB, LITE, ARM, ANET, COHR, KLAC and MRVL, and she described LRCX as one of "our picks". This was disclosed on air.
- The fund is small (about $173M) relative to these large caps, so the risk of the fund moving prices is low (ASSUMED).
- She is not a director or insider of any pick (no evidence found).
- With 223% turnover, a stated pick can leave the fund quickly.

**Dated picks.** Total-return proxy = yfinance auto-adjusted close on the recommendation date → 2026-12-04 (VERIFIED, `track_record.py`). Equal weights are illustrative.

| Date & venue | Picks | Pick return (each) | Equal-weight | SPY | QQQ | SOXX |
|---|---|---|---:|---:|---:|---:|
| 2024-02-11 Business Insider ("3 stocks for 2024"; first close 02-12) | NVDA, SNOW, ZS | NVDA +93.0%, SNOW +26.3%, ZS +17.0% | **+45.4%** | +50.1% | +52.5% | +100.1% |
| 2025-01-28 In the Money ep. 5 (DeepSeek sell-off; "DeepSeek strengthens the NVDA thesis") | NVDA (other names UNVERIFIED; show notes do not list them) | NVDA +8.1% | **+8.1%** | +22.8% | +26.5% | +95.1% |
| 2025-11-11 Business Insider ("highest-conviction pick") | ALAB | ALAB +20.2% | **+20.2%** | +7.8% | +5.8% | +40.3% |
| 2026-02-17 In the Money Pro Picks | COHR, KLAC, ANET | COHR +11.1%, KLAC −0.5%, ANET +37.5% | **+16.0%** | +7.5% | +9.2% | +16.8% |
| 2026-10-29 In the Money Pro Picks (this episode; 5 weeks) | ALAB, LITE, ARM | ALAB −30.6%, LITE −37.2%, ARM −29.5% | **−32.4%** | −5.4% | −8.5% | −19.7% |

Notes on the table:
- **Host scorecard check** (Feb 17 → Oct 29): ANET +29.2% (host said +31%), COHR +7.8% (+8%), KLAC **+14.2% (host said +8%; REVISE)**, QQQ +19.4% (host said Nasdaq +17%).
- The host also said she liked MRVL in 2025 (HOST CLAIM, undated). MRVL is +79.1% YTD 2026.

**SPRX fund performance** (yfinance adjusted, to 2026-12-04, VERIFIED/SECONDARY):

| Window | SPRX | SOXX | QQQ | SPY |
|---|---:|---:|---:|---:|
| Since inception 2021-08-02 | +71.1% | +180.4% | +85.1% | +78.5% |
| 3 yr (from 2023-11-30) | +76.4% | +145.2% | +71.2% | +65.4% |
| 1 yr (from 2025-11-28) | −13.3% | +39.6% | +6.2% | +7.7% |
| 2026 YTD | −11.2% | +37.3% | +6.9% | +7.6% |
| CY2022 / CY2023 / CY2024 / CY2025 | −45.0% / **+88.0%** / +20.6% / +41.9% | −35.1% / +67.1% / +12.9% / +40.7% | −32.6% / +54.9% / +25.6% / +20.8% | — |
| Max drawdown | **−52.4%** (2026-11-20); −41.8% from the 2026-06-02 peak | −45.8% (2022) | −35.1% (2022) | — |

Cross-checks against other sources:
- Spear's site reports a since-inception NAV return of +66.09% and a 1-yr return of −16.05% as of 11/30/2026. That is consistent with the table.
- BI's "+88% in 2023" is **VERIFIED** (+88.0%).
- The Nov-2025 claim of "+135% since Apr 8, 2025" is **VERIFIED** (+129.5% to Nov 11).

**Track-record judgment (ASSUMED):**
- She has a high-beta AI-hardware style with excellent timing in up-legs: 2023, April–November 2025, and the Feb-2026 picks beat QQQ.
- Since inception she trails SOXX by 109 points and QQQ by 14 points, after 0.75% fees and deep drawdowns (−45% in 2022, −52% in 2026).
- Her October "buy the dip" call is −32% in five weeks.
- Treat her picks as **idea sources for AI-hardware winners**, not as value or entry-timing signals.

---

## 4. Sources

**Primary filings (SEC EDGAR, VERIFIED; accessed 2026-12-04/05):**
- ALAB Q3-2026 release: https://www.sec.gov/Archives/edgar/data/1736297/000173629726000044/q326exhibit991.htm
- LITE FQ1-FY27 release: https://www.sec.gov/Archives/edgar/data/1633978/000162828026068655/lite_ex991xq1fy27.htm
- LITE FQ1-FY27 10-Q: https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm
- ARM FQ2-FY27 release: https://www.sec.gov/Archives/edgar/data/1973239/000197323926000141/exhibit991fye27q230-sepx26.htm
- ARM FQ2-FY27 shareholder letter: https://www.sec.gov/Archives/edgar/data/1973239/000197323926000141/exhibit992fye27q230-sepx26.htm
- ARM CEO 6-K (2026-11-23): https://www.sec.gov/Archives/edgar/data/1973239/000197323926000155/ex991pressrelease.htm
- ARM AGI CPU 6-K (2026-03-24): https://www.sec.gov/Archives/edgar/data/1973239/000197323926000050/exhibit991-march24finalarm.htm
- ANET Q3-2026 release: https://www.sec.gov/Archives/edgar/data/1596532/000159653226000252/ex991q326-earningsrelease.htm
- COHR FQ1-FY27 release: https://www.sec.gov/Archives/edgar/data/820318/000119312526447200/d176836dex991.htm
- COHR FQ4-FY26 release: https://www.sec.gov/Archives/edgar/data/820318/000119312526346860/d128030dex991.htm
- KLAC FQ1-FY27 release: https://www.sec.gov/Archives/edgar/data/319201/000031920126000032/exhibit991earningsrelease0.htm
- LRCX FQ1-FY27 release: https://www.sec.gov/Archives/edgar/data/707549/000070754926000052/lrcx_exhibitx991xq1x2027.htm
- MRVL FQ3-FY27 release: https://www.sec.gov/Archives/edgar/data/1835632/000110465926133339/tm2630963d1_ex99-1.htm
- MRVL FQ3-FY27 10-Q: https://www.sec.gov/Archives/edgar/data/1835632/000183563226000034/mrvl-20261031.htm
- MRVL–LITE merger 8-K: https://www.sec.gov/Archives/edgar/data/1835632/000119312526442714/d81187dex991.htm
- XBRL company facts: `https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json`. CIKs:

| ALAB | LITE | ARM | ANET | COHR | KLAC | LRCX | MRVL | CRDO |
|---|---|---|---|---|---|---|---|---|
| 1736297 | 1633978 | 1973239 | 1596532 | 820318 | 319201 | 707549 | 1835632 | 1807794 |

**Company and technical (VERIFIED):**
- Arm AGI CPU launch: https://newsroom.arm.com/news/arm-agi-cpu-launch
- NVIDIA Vera tuning guide: https://docs.nvidia.com/dccpu/vera-perf-tuning-guide/vera-cpu-and-superchip.html
- NVIDIA Vera blog: https://developer.nvidia.com/blog/nvidia-vera-cpu-delivers-high-performance-bandwidth-and-efficiency-for-ai-factories/

**Prices and consensus (SECONDARY):** yfinance pulled 2026-12-05 (`yf_raw_latest.json`, `px_dec4.json`, `track_prices.csv`).

**Guest, show and fund:**
- Guest page: https://inthemoneypod.com/guest/ivana-delevska/
- Oct-29 Pro Picks recap with the past-pick scorecard: https://inthemoneypod.com/propick/the-ai-sell-off-is-a-gift-here-are-three-stocks-to-buy-the-dip/
- Feb-17 Pro Picks: https://inthemoneypod.com/propick/pro-picks-3-stocks-leading-ais-next-chapter/ and https://youtu.be/HlcYMPaQTAs
- Ep. 5 DeepSeek (2025-01-28): https://inthemoneypod.com/podcast/how-deepseek-caused-a-1-trillion-sell-off/ and https://inthemoneypod.com/in-the-money-5-things-to-know-100/
- Business Insider 2024-02-11: https://www.businessinsider.com/stocks-to-buy-2024-ai-tech-top-fund-manager-spear-2024-2
- Business Insider/Yahoo 2025-11-11: https://finance.yahoo.com/news/tech-investor-139-since-april-183001893.html
- Spear funds: https://spear-funds.com/ and https://spear-invest.com/wp-content/uploads/2026/08/Spear-Alpha-ETF_TF_TSR-Annual_webproof.pdf
- Form ADV summaries: https://adv.news/firm/314594 and https://radientanalytics.com/firm/adv/spear-advisors-llc-314594

**Market context (SECONDARY):**
- https://finance.yahoo.com/markets/stocks/articles/nvidia-plunges-8-expected-10-160556986.html
- https://finance.yahoo.com/markets/stocks/articles/nvidia-just-admitted-financial-controls-222416843.html

**Internal:**
- `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/ai_quality_silver_2026-11-01/SUMMARY.md`
- `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/picks/batch6.md`
