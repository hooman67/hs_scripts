# Lyle Stein (Forvest Canada) — In the Money picks deep dive

Research only; **not financial advice**; nothing here is a trade instruction. Prepared 2026-12-04/05 for Hooman
(Canadian citizen, California resident, quality-first value framing). Spec:
`/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/DEEP_DIVE_SPEC.md`.

- **Episodes** (both published 2026-11-03; extraction in `data/picks/batch5.md`, lines 90–200):
  - Full interview, "'It's Time to Be More Cautious Than Optimistic'": https://www.youtube.com/watch?v=HjXm3pzyhKE (FI)
  - Pro Picks, "Top Stock Picker's 3 Best Stocks for a Cautious Market": https://www.youtube.com/watch?v=MhJGKHYuQ7A (PP)
  - Recording date is probably 2026-11-02 (ASSUMED from "we're filming on Monday").
- **Prices** come from yfinance (SECONDARY):
  - TSX lines use 2026-12-04 closes.
  - US lines use 2026-12-03 closes, because the Dec-4 NYSE/Nasdaq rows were NaN.
  - Script: `stein/pull_yf.py`, `stein/lastpx.py`.
- **Currency is one per company.**
  - USD: MU, AEM, TRI, XOM, SOBO. These report in USD, so NYSE/Nasdaq prices are used.
  - CAD: ENB, CCO, PEY, VET, GEI, ALA. These report in CAD, so TSX prices are used.
- **Confidence tags:**
  - VERIFIED: checked against the issuer's primary Q3-2026 / FY2026 document.
  - SECONDARY: yfinance, a news report or a mirror.
  - ASSUMED: my arithmetic or judgment.
  - UNVERIFIED: no source found.
  - Note: the 2–3-line **Business** descriptions are background context (ASSUMED) unless a source is cited. Every valuation number is sourced.
- **Scripts and raw pulls:** `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/stein/`
  - Price and history scripts: `pull_yf.py`, `lastpx.py`, `mu_hist.py`, `yield_hist.py`, `track_record.py`.
  - EDGAR and fetch helpers: `xbrl.py`, `edgar.py`, `sec_text.py`, `fetch_text.py`.
  - Primary documents as text: `raw/*.txt`.
  - Data pulls: `yf_raw_latest.json`, `raw/yield_hist.json`, `track_prices.csv`, `track_record.json`.

**Coverage.**
- **Full treatment:** MU (Top Pro Pick, valued on a mid-cycle view), PEY, VET, ENB, SOBO, GEI, ALA, TRI and CCO, all
  held per the guest.
- **Short cards:**
  - AEM (Top Pro Pick): defers to the Wellings deep dive, `data/deep_dives/wellings.md` §6.
  - XOM: the energy deep dive covers TTE vs XOM, `data/deep_dives/energy_gervais_currie.md` §2.8.
- **Macro view only:** the TIPS ladder (iBonds TIPS ETFs and STIP) and the Sprott physical gold "insurance".
- **Not carded:** sold or avoid names (CNQ, SU, CVE, FR/AG, SII, TOU, GOOGL, TRP, AGI, RY). They appear only in the
  claim checks and the track record.

**Stein's own framing** (FI, extraction): "more cautious than optimistic". He prefers income over growth and expects
about 8% a year from equities. His hard-asset ranking is uranium > copper > gas > oil, with gold as insurance, and he
prefers pipelines to producers. That framing matters below: four of his nine held names are pipelines or midstream,
and they all trade near **five-year price highs and five-year yield lows**.

## Comparison

| Company / ticker | Price (as of) | Valuation screen (one currency) | Quality | Guest-claim check | Verdict + gate |
|---|---|---|---|---|---|
| **Micron — MU (Nasdaq)** | US$761.10 (12-03) | Mcap US$861B; net cash US$68.3B (excludes US$12.9B of refundable customer deposits); EV US$793B. EV/EBITDA **7.3× FY26**; P/E **10.2× trailing**, **≈5.0× on FQ1-27 guidance annualized**, 3.6× consensus forward (SECONDARY). FCF yield 6.8%. **Mid-cycle** (30–35% net margin on FY26 revenue): **18.5–21.6×**. P/B 6.2× vs 1.3–2.5× at FY-ends 2016–25. | **High at peak, cyclical.** FY26 gross margin 80.7% (FY23: −9%); ROE 88% (SECONDARY). Volume HBM4; take-or-pay contracts with price floors. | P/E "4.5–5×" **VERIFIED on forward run-rate only**. "Contracts protect a downturn" **VERIFIED as company claim; untested**. "Down ≈30% from June" **VERIFIED** (−31.3%). | **WATCH** — Cheap on trailing numbers × Expensive mid-cycle; Quality High-cyclical. Gate ≤**US$530** (15× mid-cycle EPS ≈US$35), or the FQ2-27 guide holding gross margin ≥80%. Overlap: NVDA, LRCX, ANET (AI capex). |
| **Agnico Eagle — AEM (NYSE/TSX)** *(short card)* | US$178.79 (12-03); C$260.05 (12-04) | Net cash US$3.4B; EV ≈US$87B; ≈7.9× run-rate adj. EBITDA (ASSUMED); P/E 14.6× TTM. Wellings: 10.6× EV/EBITDA **at spot gold**. | High (Wellings). | Nunavut mine "in about a year" **UNVERIFIED** (Hope Bay approved May 2026; first-gold date not found). "Soft cost quarter" **VERIFIED** (costs toward the top of guidance). | **WATCH** (defer to `wellings.md`). Gate ≤C$200. Overlap: WPM (gold). |
| **Peyto — PEY (TSX)** | C$24.73 (12-04) | Mcap C$5.11B; net debt C$0.99B; EV C$6.10B. P/E **9.1× TTM**; EV/FFO ≈**6.2×** (9M annualized, ASSUMED); free funds flow yield ≈**9.7%**; dividend yield 6.3%. ND/FFO ≈1.0×. | **High for a gas E&P.** ROCE and ROE 18% TTM; 71% operating margin; realized gas 108% above AECO. | "+46% since 2025-10-02" **VERIFIED** (+49.6% to Oct 30). "Returns cash, not drilling" **VERIFIED** (78% total payout 9M; two dividend raises). | **SHORTLIST** (Cheap-to-Fair × High). Gate ≤**C$25**, with 2027 hedges in place (417 MMcf/d at C$3.32). Watch sizing inside the energy sleeve. |
| **Vermilion — VET (TSX/NYSE)** | C$15.32 (12-04) | Mcap C$2.33B; net debt C$1.17B; EV C$3.49B. EV/FFO ≈**3.7×**; FCF yield ≈**17.8%** (both 9M annualized, ASSUMED); GAAP 9M net loss (derivatives); 7.3× forward P/E (SECONDARY). | **Medium.** ND/FFO 1.2×; net debt down ≈C$900M in 18 months. GAAP losses; 59% of production still priced off AECO. | "European gas 7–10× Canadian" **VERIFIED, and understated** (Q3 TTF C$25.27/MMBtu vs AECO C$1.54/mcf ≈16×). But only **12%** of production is TTF/NBP-priced. | **WATCH** (Cheap × Medium; fixable question). Gate: 2027 FCF ≥C$300M at strip once the Q4 report is out, at a price ≤C$16. |
| **Enbridge — ENB (TSX/NYSE)** | C$69.22 (12-04) | Mcap C$154.3B; net debt C$109.4B; EV C$273.2B (with preferreds and NCI). EV/EBITDA **13.3×** 2026 guidance; P/DCF **11.7×**; P/E 24.0× GAAP TTM. GAAP FCF ≈0 after growth capex. | **High (contracted)**, but debt/EBITDA is **5.1×**, above target. 9M adj. EBITDA +1.9%. | 5.6% yield **VERIFIED** (5.61%). "$80 in July → <$70" **VERIFIED** (80.21 → 68.82). TRP swap "+1.5–2 points" **VERIFIED** (+1.96). | **WATCH** (Fair × High). Yield is the lowest year-end level in 5 years (5.7–7.5% in 2021–25). Gate: ≥6.3% yield (≤**C$61.6**). |
| **South Bow — SOBO (NYSE/TSX)** | US$35.15 (12-03) | Mcap US$7.32B; net debt US$4.88B (full hybrid, incl. leases); EV US$12.2B. EV/EBITDA **11.8× TTM**, 11.4× on 2027 guidance; P/DCF 10.8× TTM, **11.6× 2027 guidance**; P/E 15.8×. Dividend yield 5.7%. | **Medium.** One main system (Keystone); issuer leverage 4.3×; 2027 DCF guidance down to US$630M from US$690M. | "Great yield" **VERIFIED** (5.7%). | **WATCH** (Fair × Medium). Gate: ≥10% DCF yield on 2027 guidance (≤**US$30**). |
| **Gibson — GEI (TSX)** | C$33.62 (12-04) | Mcap C$5.80B (shares from yfinance, SECONDARY); net debt C$2.50B + C$0.45B hybrid; EV C$8.75B. EV/EBITDA **13.6× TTM**; P/DCF 15.7× (6.4% DCF yield); P/E ≈29× TTM. Payout 82%. | **Medium.** 3.9× leverage; marketing earnings volatile (C$15M in FY25 vs C$35M in Q3 alone). | "≈5% yield and still rising" **VERIFIED** (5.35%; price at the **99th percentile** of its 5-year range). | **WATCH** (Fair-to-Expensive × Medium). Yield is 5.3% now vs 6.2–8.5% at year-ends 2021–25. Gate: ≥6.5% yield (≤**C$27.7**). |
| **AltaGas — ALA (TSX)** | C$56.00 (12-04) | Mcap C$17.5B; net debt C$10.5B (full hybrid) + preferreds; EV ≈C$28.1B. EV/EBITDA **13.0× TTM**; P/E **21.5–23.8×** on 2026 normalized EPS guidance. Yield 2.4%. | **Medium-High.** TTM normalized EBITDA +16% vs FY25; rate base; issuer leverage 4.3×. | "≈2% bank yield" **VERIFIED** (2.39%). April-2026 "10% EBITDA growth" **VERIFIED, and exceeded**. | **WATCH** (Fair-to-Expensive × Medium-High). Price is at the 99th percentile of its 5-year range. Gate ≤**C$42** (11× TTM EBITDA). |
| **Thomson Reuters — TRI (NYSE/TSX)** | US$107.47 (12-03) | Mcap US$46.6B; net debt US$2.75B (incl. leases); EV US$49.3B. EV/adj. EBITDA **17.4× TTM**; P/E ≈30× TTM (ASSUMED), **23.5× forward** (SECONDARY); FCF yield ≈4.2% (9M annualized, ASSUMED). | **High.** 10% organic growth in Q3; ≈39% adj. EBITDA margin guidance; leverage 1.0×. **Woodbridge controls ≈70%.** | "Anti-AI; AI must license our data" **VERIFIED in part** (a GenAI content-licensing revenue line exists). "Cheap" **REVISE**: cheap vs its own history (−47% from the 5-year high) but above WKL (14.8× forward). | **WATCH** (Fair × High). Gate ≤**US$92** (20× forward EPS). |
| **Cameco — CCO (TSX) / CCJ (NYSE)** | C$93.94 (12-04) | Mcap C$40.9B; net debt ≈C$0.14B; EV C$41.05B. EV/adj. EBITDA **23.4× TTM**; P/E **103×** GAAP, 82× adjusted; FCF yield ≈1.1% (ASSUMED). US$1B at-the-market equity programme (Nov 5). | **High assets, weak current cash flow.** 9M operating cash flow C$112M vs C$731M. | "Westinghouse ≥ half the market cap" **REVISE → ASSUMED plausible only at ≥≈US$30B WEC value**. "13–14-month low" **VERIFIED** (Nov-2 close was the lowest since at least Sep 2025). | **WATCH** (Expensive × High). Gate: WEC IPO priced at ≥US$30B **and** ≤**C$83** (≈15× ex-WEC EBITDA, ASSUMED). Overlap: **NLR**. |
| **ExxonMobil — XOM (NYSE)** *(short card)* | US$161.37 (12-03) | Mcap US$658B; EV US$687B. EV/EBITDA **7.9× TTM**; P/E **16.6×**, 13.0× forward (SECONDARY); FCF yield 6.5%. | High. | "≈+50% this year" **VERIFIED** (+49.3% YTD to Nov 2); −10% since. | **WATCH** (Fair × High). The energy deep dive prefers TTE. Gate ≤**US$126** (13× TTM EPS). Overlap: possibly held (old snapshot). |
| TIPS ladder (iBonds TIPS / STIP) | — | Macro view only. | — | "≈2.5% real + CPI" UNVERIFIED (not priced here). | Not carded. Tax note (accrual taxed in non-registered accounts) is ASSUMED to be a sound framing. |

**Bottom line (ASSUMED).**
- Stein's book is a sensible income portfolio, but **most of it is not cheap today**:
  - The pipeline and midstream names (ENB, SOBO, GEI, ALA) trade near five-year price highs and five-year yield lows.
  - TRI is high quality at a fair price.
  - CCO is priced for Westinghouse.
- The cheap-quality ideas are the **gas producers**:
  - **PEY** is good and cheap.
  - **VET** is very cheap but more complex.
  - **MU** is cheap only if you believe the take-or-pay contracts break the memory cycle.

## Company evidence

### 1. Micron Technology — MU (Nasdaq) — Top Pro Pick (PP 08:19–13:13; FI 42:10–47:05)

**Business.**
- Micron makes DRAM (including HBM for AI accelerators) and NAND.
- It is one of three DRAM makers of scale, with Samsung and SK hynix, and the only one based in the US.
- Ticker trap: none. MU is on Nasdaq; a Frankfurt line exists but is irrelevant.

**Valuation** (USD; 10-K for FY ended 2026-09-03, filed 2026-10-09, VERIFIED; price 2026-12-03, SECONDARY):

| Item | Value | Note |
|---|---|---|
| Revenue FY26 / FY25 / FY24 / FY23 / FY22 / FY21 | 133,188 / 37,378 / 25,111 / 15,540 / 30,758 / 27,705 ($M) | VERIFIED (10-K, XBRL) |
| Gross margin FY26 | 80.7% (FY23: −9.1%) | VERIFIED |
| Operating income + D&A = EBITDA FY26 | 99,340 + 9,503 = **108,843** | VERIFIED inputs; EBITDA is ASSUMED arithmetic |
| Net income / diluted EPS FY26 | 84,969 / **US$74.33** (FY25 7.59; FY24 0.70; FY23 −5.34; FY22 7.75; FY21 5.14) | VERIFIED |
| OCF − capex = FCF FY26 | 89,675 − 30,712 = **58,963** (issuer-adjusted 62.31B) | VERIFIED |
| Cash + short-term + long-term marketable investments | 38,364 + 5,070 + 30,019 = 73,453 | VERIFIED |
| Debt (incl. finance leases) | 5,179 → **net cash 68,274** | VERIFIED; lease treatment: finance leases included |
| Noncurrent customer-contract liabilities (refundable take-or-pay prepayments) | 12,895 | VERIFIED; treating these as debt gives EV ≈US$805.7B |
| Shares (2026-10-02) / market cap | 1,131.4M / **US$861.1B** | VERIFIED shares; price SECONDARY |
| EV | **≈US$792.8B** | ASSUMED |
| EV/EBITDA / P/E / FCF yield | **7.3× / 10.2× / 6.8%** | ASSUMED arithmetic |
| FQ1-27 guidance | Revenue US$61.5B ± 1.5B; GM ≈86%; GAAP EPS **US$37.84 ± 1.00** → ≈US$151 annualized → **≈5.0×** | VERIFIED guidance (Q4 release / 10-K) |
| Consensus forward P/E | 3.6× (forward EPS ≈US$204) | SECONDARY (yfinance) |
| P/B | **6.2×** now (book US$122/share) vs **1.3–2.5×** at FY-ends 2016–25; 7.9× at FY26-end | ASSUMED, from XBRL equity and year-end prices (`mu_hist.py`) |

**Mid-cycle view** (ASSUMED; spec requirement for a cyclical):
- **Six-year average EPS** (FY21–26) is US$15.03, so the price is **50.6×** that.
- **Revenue-weighted FY21–25 net margin** is 13.2%. Applied to FY26 revenue, that gives a P/E of ≈49×.
- **A structurally higher margin of 30–35%** on FY26 revenue gives EPS of **US$35–41**, so a P/E of **18.5–21.6×**.
- In other words, MU looks like a value stock only if FY26–27 is the new normal. On any normalized basis it is fairly
  priced or expensive.
- Peers (SECONDARY): WDC 11.1× trailing / 8.0× forward; SNDK 5.8× / 2.9×. The whole memory group is on peak-cycle
  multiples.

**Quality.**
- **Economics:** FY26 ROE ≈88% (SECONDARY) and an 80.7% gross margin. Through-cycle, it is a brutal commodity: FY23
  lost money with a negative gross margin.
- **Balance sheet:** US$68B net cash is a genuine strength.
- **Dilution:** SBC was US$1.33B in FY26, against only US$650M of buybacks. About US$2.16B of authorization remains
  (VERIFIED, 10-K).
- **Governance:** no control flag. A director departed (8-K, Nov 2026; VERIFIED, no dispute cited).

**Guest thesis check.**

| Claim | Status | Evidence |
|---|---|---|
| P/E ≈4.5–5× | **VERIFIED (forward run-rate)** | FQ1-27 guidance annualized gives 5.0×; consensus gives 3.6×. **Trailing is 10.2×; mid-cycle 18–22×.** |
| Long-term contracts protect a downturn | **VERIFIED as a company claim; effectiveness ASSUMED** | 10-K: strategic take-or-pay agreements carry price floors and ceilings. Margins at floor prices are expected to be "meaningfully above our peak quarterly margins in any past cycle". Customer prepayments of US$12.9B are on the balance sheet. A secondary report says >75% of FY27 shipments are committed and nearly half of industry volume sits under price ceilings (SECONDARY, investing.com / Yahoo; see Sources). |
| Huge FCF and buyback capacity | **VERIFIED (FCF) / REVISE (buybacks)** | FCF was US$59B, but FY26 buybacks were only US$650M and the remaining authorization is US$2.16B. |
| Better to own the capex receiver than the spenders | ASSUMED (opinion) | — |
| AI is >40% of US market cap | UNVERIFIED | Not checked. |
| Host: down ≈30% from the June peak | **VERIFIED** | Close of US$1,213.56 on 2026-06-25 vs US$833.59 on 2026-11-02 is −31.3% (`track_record.py`). |

**Red team.**
- Since the episode, MU fell to **US$594.51 on Nov 20**, then recovered to US$761.10. Over the month that is −11% since
  the episode-day close of US$855.10 (SECONDARY, yfinance).
- **SK hynix gained share:** a secondary report says Micron's DRAM share slipped to 20.6% while SK hynix grew DRAM
  revenue 43% (Yahoo Finance citing TrendForce).
- **Analyst caution:** BNP cut MU to Neutral with a US$775 target (SECONDARY).
- **NAND oversupply** is reported (SECONDARY).
- **The test** is whether the contract floors hold when spot DRAM prices roll. A hyperscaler capex cut would be visible
  first in the FQ2-27 guidance.
- **Concentration (ASSUMED):** Hooman already holds NVDA, LRCX and ANET, and Adobe is ≈57% of his net worth. MU adds
  to the same AI-capex factor.

**Verdict: WATCH.** Cheap on trailing and forward numbers, expensive mid-cycle; Quality High but cyclical.
- **Gate:** ≤US$530 (15× the ≈US$35 mid-cycle EPS), **or** FQ2-27 guidance with gross margin ≥80% plus evidence that
  the contract floors are being honoured.

### 2. Agnico Eagle — AEM (NYSE/TSX) — Top Pro Pick (PP 06:34–08:19) — short card

**The full card is in Wellings** (`/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/wellings.md` §6). Wellings' verdict: **WATCH**, Fair-to-Expensive × High, gate ≤C$200
(≈8× spot EBITDA). My independent pull is consistent with it (USD, Q3-2026 MD&A, VERIFIED):

- **Earnings:** 9M26 net income US$4,648.8M (FY25 US$4,461.5M). TTM net income ≈US$6.17B, EPS ≈US$12.2, **P/E ≈14.6×**
  (ASSUMED arithmetic).
- **Valuation:** net cash US$3.42B; 505.5M shares; mcap ≈US$90.4B; EV ≈US$87.0B. Against 9M adjusted EBITDA of
  US$8.21B annualized that is **≈7.9×** (ASSUMED), but trailing realized gold (US$4,264/oz in Q3) is ≈10% above spot
  (Wellings).
- **Free cash flow:** TTM OCF − capex ≈ US$7.36B − 3.13B = **US$4.23B (4.7% yield)**, ASSUMED.
- **Capital return:** US$2B NCIB, with US$800M repurchased in 9M; dividend US$0.45/quarter.
- **Guest claims:**
  - Gold "≈$5,200 → ≈$4,000": direction **VERIFIED** (spot is US$3,820 per Wellings, SECONDARY); the peak level is
    UNVERIFIED.
  - Nunavut mine "in about a year": **UNVERIFIED**. Hope Bay received a positive decision in May 2026; the PEA envisages
    400–435 koz a year over 11 years; no first-gold date was found.
  - Dividend increase within 12 months: ASSUMED forecast.
  - Soft cost quarter: **VERIFIED** (costs toward the top of guidance; production at the low end of 3.3–3.5 Moz).
  - Malartic rock-mass event on Jul 1 2026: VERIFIED.
- **Overlap:** WPM (gold).

### 3. Peyto Exploration — PEY (TSX) — held; past pick (+46%) (PP 02:43–03:46)

**Business.**
- Deep Basin (Alberta) natural-gas producer, known for the lowest cash costs in the group.
- It sells into AECO but diversifies to Dawn, Malin, Ventura, Chicago and Henry Hub, and hedges mechanistically.
- Ticker trap: PEY.TO only. The US OTC line PEYUF is thin.

**Valuation** (CAD; Q3-2026 release, 2026-11-09, VERIFIED unless noted; price 12-04, SECONDARY):

| Item | Value |
|---|---|
| Shares / market cap | 206.6M (SECONDARY) / **C$5.11B** |
| Net debt (Sep 30) | **C$992M** (down from C$1,222M a year earlier; issuer non-GAAP, no lease add-back) |
| EV | **C$6.10B** (ASSUMED) |
| TTM earnings (Q4'25 125.9 + Q1 171.1 + Q2 106.3 + Q3 155.7) | **C$559M → P/E 9.1×** (yfinance 9.3×) |
| 9M adjusted diluted EPS | C$1.83 (vs 1.44) → annualized C$2.44 → **10.1×** (ASSUMED) |
| 9M FFO / free funds flow | C$741.5M / C$373.1M → annualized FFO C$989M, **EV/FFO ≈6.2×**; free funds flow yield **≈9.7%** (ASSUMED) |
| Adjusted EBIT, TTM | C$727.4M → **EV/EBIT ≈8.4×** (ASSUMED) |
| Dividend | C$0.13/month (raised twice in 2026, +18% vs 2025) → **6.3% yield** |
| Net debt / annualized FFO | ≈1.0× (ASSUMED) |
| 2027 | Preliminary capex C$475–525M. 2027 hedges of 417 MMcf/d at C$3.32/Mcf secure ≈C$690M of revenue. |

**Five-year history** (SECONDARY): trailing dividend yield at year-ends 2023/2024/2025 was 11.0% / 7.7% / 6.3%, vs 5.7%
now. Price is at the 89th percentile of its five-year range (C$8.84–28.98).

**Peer** (SECONDARY): TOU trades at 30.0× trailing and 13.7× forward, against PEY at 9.3× / 12.0×. ARX.TO data is stale
in yfinance (last bar 2026-09-04).

**Quality.**
- ROCE and ROE are each 18% TTM, with a 71% operating margin and a 30% profit margin (VERIFIED, issuer non-GAAP).
- Realized gas after hedging was C$3.50/Mcf against AECO 7A at C$1.68 (+108%).
- Cyclical, but the low-cost position plus hedges dampen it.
- Dilution: weighted diluted shares were +3% year on year (VERIFIED).

**Guest thesis check.**
- "+46% since 2025-10-02" (host): **VERIFIED** as +49.6% to 2026-10-30, and +43.8% to 12-04 (auto-adjusted).
- "Disciplined, returns cash instead of drilling": **VERIFIED**. The 9M total payout ratio was 78%, and net debt fell
  C$185.5M year to date.

**Red team.**
- About C$0.82/Mcf of the Q3 realized price came from hedging gains. 2027 hedges are lower (C$3.32 vs C$4.20 for Q4-26).
- If AECO stays near C$1.5–2, 2027 FFO falls.
- Diluted share count is rising (+3%).
- What would change the verdict: Q4 FFO below ≈C$220M, or a dividend raise funded by debt.

**Verdict: SHORTLIST.** Cheap-to-Fair × High.
- **Gate:** ≤C$25, and confirm the Q4 2026 results / final 2027 budget.
- **Sizing:** Hooman's energy sleeve is already large (≈30% oil & gas in the July snapshot; confirm current), so any
  add should replace a weaker E&P rather than sit on top of it (ASSUMED).

### 4. Vermilion Energy — VET (TSX/NYSE) — held, "stick with it" (PP 04:10–06:33)

**Business.**
- Producer with roughly 71% gas: Canada (Montney/Deep Basin), the US, and Europe (Germany, Netherlands, Ireland's
  Corrib), plus Australia.
- Its distinguishing feature is European gas sold at TTF/NBP prices.
- Tickers: VET.TO and VET on the NYSE (CAD reporting, so TSX is used).

**Valuation** (CAD; Q3-2026 release and report, VERIFIED; price 12-04):

| Item | Value |
|---|---|
| Shares / market cap | 151.8M (VERIFIED) / **C$2.33B** |
| Net debt (Sep 30) | **C$1.165B** (long-term debt C$1.18B) |
| EV | **C$3.49B** (ASSUMED) |
| FFO Q3 / 9M | C$236.9M / C$700.4M → annualized C$934M → **EV/FFO ≈3.7×** (ASSUMED) |
| FCF Q3 / 9M | C$90.5M / C$309.8M → annualized ≈C$413M → **≈17.8% FCF yield** (ASSUMED) |
| GAAP net earnings 9M | **−C$45.9M** (Q3 −34.6 on unrealized derivative losses), so trailing P/E is n/m |
| Forward P/E | 7.3× (SECONDARY) |
| Net debt / trailing FFO | **1.2×** (issuer) |
| Dividend | C$0.135/quarter → C$0.14 from Q1-27 (+4%), a **3.5% yield** |
| Q3 shareholder returns | C$41M (C$21M dividends + C$20M buybacks) |
| 2027 budget | E&D capex C$675–725M; production 122–126 kboe/d (+2% absolute, +5% per share) |

**Five-year history** (SECONDARY): price is at the 42nd percentile of its five-year range (C$7.72–38.20) and −60% from
its five-year high.

**Quality.**
- Debt reduction of ≈C$900M in 18 months is real (VERIFIED).
- GAAP earnings are volatile because of hedging and impairments.
- Sovereign and windfall-tax exposure in Europe is ASSUMED as a risk; I did not source a current levy.
- Price mix in Q3: **59% AECO, 12% TTF/NBP, 22% WTI, 7% Brent** (VERIFIED). Despite the European story, most volumes
  are North American.

**Guest thesis check.**
- "European gas 7–10× the Canadian price": **VERIFIED and understated** on benchmarks. Q3 TTF averaged C$25.27/MMBtu
  vs AECO 7A at C$1.54/Mcf, ≈16× (9M ≈11×). **REVISE the implication**: only 12% of production is priced off TTF/NBP.
  The company's blended realized gas price of C$5.60/Mcf is "more than triple" AECO.
- "Profits redeployed into Western Canada": **VERIFIED**. The 2027 plan puts ≈C$385M into Montney/Deep Basin.

**Red team.** European gas prices normalizing would remove the premium. Decline rates are higher than Peyto's. The Q3
GAAP loss shows hedge sensitivity.

**Verdict: WATCH** (Cheap × Medium; fixable question).
- **Gate:** 2027 FCF of ≥C$300M at strip, confirmed with the Q4 2026 report (expected ≈March 2027), at a price ≤C$16.
- Statistically it looks cheaper than PEY, but it is lower quality and more complex.

### 5. Enbridge — ENB (TSX/NYSE) — held; "buy the dip" (FI 16:54–18:16)

**Business.** North America's largest crude and liquids pipeline network (Mainline), plus gas transmission, gas
utilities (Ohio, Utah and North Carolina after the 2024 purchases) and renewables. CAD reporting.

**Valuation** (CAD; Q3-2026 10-Q and release, VERIFIED; price 12-04):

| Item | Value |
|---|---|
| Debt | 1,534 short-term + 7,406 current LTD + 105,343 LTD = **C$114.3B**; cash 4,898 → **net debt C$109.4B** (operating leases of ≈C$0.67B excluded) |
| Preferreds / NCI | C$6.82B / C$2.70B |
| Shares / market cap | 2,228.9M / **C$154.3B** |
| EV | **C$273.2B** (ASSUMED) |
| 2026 adjusted EBITDA guidance | C$20.2–20.8B → **EV/EBITDA ≈13.3×** at the midpoint |
| DCF/share guidance | C$5.70–6.10 → **P/DCF ≈11.7×** (8.5% DCF yield) |
| Dividend | C$0.97/quarter = C$3.88/yr → **5.61% yield**; ≈66% of DCF |
| GAAP EPS TTM / P/E | C$2.88 / **24.0×** |
| TTM OCF − capex | 12,267 − 11,885 = **≈C$0.38B** (growth capex absorbs FCF; the dividend of C$8.41B is effectively debt- and DCF-funded) |
| Debt / EBITDA | **5.1×**, above the issuer's target range (the issuer cites the FX translation rate) |
| Backlog | ≈C$38B secured |

**Five-year history** (SECONDARY): trailing yield at year-ends 2021–25 was 6.8%, 6.5%, 7.5%, 6.0% and 5.7%, vs **5.6%
now, the lowest in the window**. Price is at the 88th percentile of its five-year range.

**Peers** (SECONDARY): TRP yields 3.65%, at 25.7× trailing P/E. PPL yields 3.9%, at 21.8×.

**Quality.** Contracted and regulated cash flows, with 9M adjusted EBITDA up 1.9% year on year. The weakness is
leverage at the top of the range and near-zero GAAP FCF.

**Guest thesis check.**
- 5.6% yield: **VERIFIED**.
- Host: "≈$80 in July → below $70": **VERIFIED**. July range C$75.91–80.21; Nov-2 close C$68.82.
- TRP → ENB swap "+1.5–2 points of yield": **VERIFIED** (5.61% vs 3.65% = +1.96 points).
- "Business hasn't gotten worse": **VERIFIED**. 9M adjusted EBITDA rose and DCF guidance was reaffirmed.
- The yield "covers most of an 8% return target": ASSUMED. That arithmetic holds only if the multiple stays constant
  and the ≈5% DCF growth target is met.

**Red team.** Leverage of 5.1× is above target; rates moving higher; Line 5 litigation is ASSUMED as a risk and not
sourced here.

**Verdict: WATCH** (Fair × High).
- **Gate:** ≥6.3% yield, i.e. ≤C$61.6. That is near the five-year median yield.

### 6. South Bow — SOBO (NYSE/TSX) — held, "great yield" (FI 18:16–18:24)

**Business.**
- The liquids pipeline spin-off from TC Energy (October 2024): Keystone, Marketlink and the Gulf Coast system.
- Reports in USD.
- Ticker trap: SOBO.TO is the CAD line of the same shares.

**Valuation** (USD; Q3-2026 release, 6-K, VERIFIED; price 12-03):

| Item | Value |
|---|---|
| Debt | Senior notes US$4,330M + junior subordinated (hybrid) US$1,086M + leases 27; cash 564 |
| Net debt | **US$4.88B** (100% hybrid). The issuer's figure is US$4.44B, with 50% equity credit for hybrids → **4.3×** |
| Shares / market cap | ≈208.3M / **US$7.32B** |
| EV | **≈US$12.2B** (ASSUMED) |
| Normalized EBITDA | TTM US$1,037M; 2026 guidance US$1,040M; **2027 guidance US$1,070M ± 2%** |
| EV/EBITDA | **11.8× TTM**, 11.4× 2027 guidance |
| DCF | TTM ≈US$679M (US$3.25/share) → P/DCF 10.8×. **2027 guidance US$630M ± 4%** (down from 2026's US$690M) → 11.6× (8.6% yield) |
| TTM EPS / P/E | ≈US$2.23 / **15.8×** (ASSUMED from quarterly releases) |
| Dividend | US$0.50/quarter → **5.7% yield**; ≈66% of 2027 DCF guidance (ASSUMED) |

**Quality.**
- Medium: concentrated asset base, leverage 4.3× (issuer basis), and a declining 2027 DCF guide (higher interest and
  tax; VERIFIED guidance).
- An auditor-change 6-K was filed Nov 12 (VERIFIED filing; no disagreement disclosed in the summary I read).
- Growth options: Prairie Connector and Liberty Bridge final investment decisions are targeted for mid-2027.

**Guest thesis check.** "Great yield": **VERIFIED** (5.7%). The yield is covered, but DCF falls in 2027.

**Five-year history:** only about two years of trading (SECONDARY). Price is at the 88th percentile of its range.

**Verdict: WATCH** (Fair × Medium).
- **Gate:** ≥10% DCF yield on 2027 guidance (≤US$30), or clear sanction of a growth project at the 2027 final
  investment decision.

### 7. Gibson Energy — GEI (TSX) — held, recent buy (FI 18:16–18:39)

**Business.** Oil-terminal and pipeline infrastructure: Hardisty, Edmonton, the Gateway (Corpus Christi) export
terminal and the Chauvin assets acquired in 2026. Also a marketing arm. CAD.

**Valuation** (CAD; Q3-2026 release, 2026-11-02, VERIFIED; price 12-04):

| Item | Value |
|---|---|
| Net debt (issuer) | **C$2,495.7M**: debt 2,932 + leases 106 − C$450M hybrid − cash 93. Adding the hybrid back gives C$2.95B |
| Shares / market cap | 172.6M (SECONDARY; share count not in the release) / **C$5.80B** |
| EV (hybrid as debt) | **C$8.75B** (ASSUMED) |
| Adjusted EBITDA TTM | **C$645.5M** → **EV/EBITDA 13.6×** (12.9× excluding the hybrid) |
| Distributable cash flow TTM | C$369.1M → **P/DCF 15.7×**; payout 82% |
| Net income TTM | 9M C$158.6M + Q4-25 C$41M ≈ C$199.6M → **P/E ≈29×** (ASSUMED) |
| Dividend | C$0.45/quarter → **5.35% yield** |
| Leverage | 3.9× consolidated; 4.2× infrastructure |

**Five-year history** (SECONDARY): trailing yield at year-ends 2021–25 was 6.2%, 6.3%, 7.8%, 6.7% and 8.5%, vs **5.3%
now**. Price is at the **99th percentile** of its five-year range.

**Peers** (SECONDARY): KEY yields 3.9%, at 66× trailing / 19× forward P/E. PPL yields 3.9%, at 21.8×.

**Quality.**
- Record infrastructure EBITDA (C$177M in Q3) and leverage improving from 4.2× to 3.9×.
- Marketing earnings are volatile: C$15M for FY25, C$35M in Q3 2026 alone.
- The Chauvin expansion is sanctioned, with in-service in 1H 2028.

**Guest thesis check.** "≈5% yield, upside plus yield": **VERIFIED** (5.35%). The "rising" part is **VERIFIED** too
(+80% from the five-year low), which means much of the re-rating has already happened.

**Verdict: WATCH** (Fair-to-Expensive × Medium).
- **Gate:** ≥6.5% yield, ≤C$27.7.

### 8. AltaGas — ALA (TSX) — held (FI 18:39–20:09)

**Business.**
- **Utilities:** Washington Gas (DC/Maryland/Virginia, the data-centre corridor) and SEMCO (Michigan).
- **Midstream:** Ridley Island and REEF LPG export to Asia.
- CAD.

**Valuation** (CAD; Q3-2026 release, 2026-10-29, VERIFIED; price 12-04):

| Item | Value |
|---|---|
| Net debt | **C$10,478M**, with 100% of the C$2.2B hybrids as debt and finance leases included. The issuer's adjusted net debt is C$9,313M (50% hybrid/pref equity credit) → **4.3×** |
| Preferreds | ≈C$196M (implied from the 50% treatment of C$98M) |
| Shares / market cap | 312M / **C$17.47B** |
| EV | **≈C$28.1B** (ASSUMED; NCI not added) |
| Normalized EBITDA | 9M C$1,598M (vs 1,299); FY25 C$1,863M → **TTM ≈C$2,162M**; 2026 guidance C$2.0–2.1B ("tracking toward upper end") |
| EV/EBITDA | **13.0× TTM** |
| Normalized EPS guidance | C$2.35–2.60 → **P/E 21.5–23.8×**; GAAP 9M EPS C$1.33 |
| Normalized FFO 9M | C$1,183M (vs 927) |
| Dividend | C$0.334/quarter → **2.39% yield** |

**Five-year history** (SECONDARY): trailing yield at year-ends 2021–25 was 3.7%, 4.5%, 4.0%, 3.6% and 3.0%, vs 2.4% now.
Price is at the **99th percentile** of its five-year range (C$21.44–57.27).

**Quality.**
- Strong growth: Q3 normalized EBITDA +45%, driven by LPG exports.
- The regulated rate base gives stability (SEMCO received a US$33M rate increase at a 9.85% ROE).
- REEF Phase I is ≈90% complete, with commercial operation targeted for Q1 2027.
- Leverage of 4.3× sits below its target range.
- GAAP Q3 was a loss (−C$0.07/share).

**Guest thesis check.**
- "Yield too low, a bank yield": **VERIFIED** (2.4%).
- "Stable growth / comfort of the rate base": **VERIFIED**.
- Stein's April 9 2026 BNN claim of "10% EBITDA growth": **VERIFIED, and exceeded** (TTM +16% vs FY25).

**Red team.** LPG export margins are spread-driven (Asia vs Alberta propane) and exposed to tariff and shipping risk.
The rerating has already happened, with the stock +16.5% since his April pick.

**Verdict: WATCH** (Fair-to-Expensive × Medium-High).
- **Gate:** ≤C$42 (11× TTM EBITDA), or REEF online on time with 2027 EBITDA guidance of ≥C$2.3B.

### 9. Thomson Reuters — TRI (NYSE/TSX) — held, bought 2–3 weeks before the episode (FI 21:36–24:19)

**Business.**
- Legal (Westlaw, CoCounsel), Tax & Accounting, Corporates and Reuters News information/software.
- USD reporting.
- Ticker trap: TRI.TO and TRI are the same shares.

**Valuation** (USD; Q3-2026 release, VERIFIED; price 12-03):

| Item | Value |
|---|---|
| Net debt (Sep 30) | **US$2,747M**, including US$228M of leases. This is before the ≈US$500M gross Print proceeds received on Oct 1 |
| Shares / market cap | 433.3M / **US$46.6B** |
| EV | **US$49.3B** |
| Adjusted EBITDA TTM | **US$2,827M** → **EV/EBITDA 17.4×** |
| EPS | 9M diluted US$2.83 (vs 2.59); adjusted US$2.78 (vs 2.43). TTM diluted ≈US$3.5 (ASSUMED; yfinance implies 3.18) → **P/E ≈30–34×** |
| Forward P/E | **23.5×** (SECONDARY) |
| FCF | 9M US$1,467M (vs 1,369) → ≈US$1.96B annualized → **≈4.2% yield** (ASSUMED) |
| Leverage | 1.0× |
| Capital moves | US$600M buyback completed; ≈US$2.0B of notes issued in September; 51% of Global Print sold to KKR |

**Five-year history** (SECONDARY): price is at the 34th percentile of its five-year range. TRI.TO's five-year high was
C$293.53, so it is now **−47%**. The 52-week low was US$75.57.

**Peers** (SECONDARY): WKL is 15.7× trailing / 14.8× forward. RELX is 25.1× / 19.8×.

**Quality.**
- High: 10% organic growth in Q3, a ≈35.5% adjusted EBITDA margin in Q3 (≈39% guidance for 2026), and leverage of
  1.0×.
- **Control flag:** Woodbridge (Thomson family) holds ≈70% (yfinance insiders 70.4%, SECONDARY). Minority holders have
  no takeover optionality.

**Guest thesis check.**
- "Anti-AI: proprietary data AI must license": **VERIFIED in part**. The Reuters segment reports "generative AI content
  licensing revenues" (Q3 release). Whether AI disintermediates Westlaw is ASSUMED to be the key open debate.
- "Cheap": **REVISE**. It is cheap vs its own five-year history, but at 23.5× forward it is above WKL's 14.8×.
- "U-shaped bottom after the SaaS selloff": price is +42% off the 52-week low (SECONDARY). The pattern itself is
  UNVERIFIED as a signal.

**Verdict: WATCH** (Fair × High).
- **Gate:** ≤US$92 (20× forward EPS of ≈US$4.58), or evidence that CoCounsel/GenAI revenue is accelerating organic
  growth above 10%.

### 10. Cameco — CCO (TSX) / CCJ (NYSE) — held >2 years (FI 26:13–28:14)

**Business.**
- Uranium mining (McArthur River/Key Lake, Cigar Lake), fuel services, and a 40% stake in JV Inkai.
- **49% of Westinghouse**, held with Brookfield.
- CAD reporting.

**Valuation** (CAD; Q3-2026 release and MD&A, VERIFIED; price 12-04):

| Item | Value |
|---|---|
| Cash / debt | C$860M / ≈C$1.0B → net debt ≈C$0.14B |
| Shares / market cap | 435.5M / **C$40.9B** |
| EV | **C$41.05B** |
| Adjusted EBITDA | 9M26 C$1,166M (vs 1,338); FY25 C$1,929M → **TTM ≈C$1,757M** → **EV/EBITDA 23.4×** |
| EPS | TTM adjusted ≈C$1.14 → **82×**; diluted ≈C$0.91 → **103×** |
| OCF | 9M C$112M (vs 731); FY25 C$1,408M → TTM ≈C$789M. Less capex (≈FY25's C$333M, ASSUMED) → **FCF ≈C$0.46B (≈1.1% yield)** |
| Westinghouse share of adjusted EBITDA | 9M26 C$427M (vs 569, which included the 2025 Dukovany boost); Q3 C$143M (vs 124) |
| Dilution | **US$1B equity distribution (at-the-market) agreement signed Nov 5 2026** |
| Operations | 2026 production narrowed to 19.5–20.5 Mlb; UxC spot US$89.50 and long-term US$96 at Sep 30; Port Hope licence expires Feb 2027 |

**Five-year history** (SECONDARY): price is −48% from the January 2026 high of C$181.66, but still at the 71st
percentile of the five-year range (low C$23.48).

**Westinghouse arithmetic** (ASSUMED):
- **Value range:** Westinghouse is reportedly seeking an IPO above US$50B; analysts cite ≈US$30B (SECONDARY, Motley
  Fool, Dec 1 2026).
- **US government cut:** the US government gets 20% of value above US$17.5B (SECONDARY).
- **Cameco's share at US$30B:** 49% of (30 − 2.5), ≈US$13.5B or ≈C$19.3B. That is **≈47% of Cameco's market cap**,
  ignoring Westinghouse debt.
- **Remaining core business:** EV ≈C$21.75B against core EBITDA of ≈C$1.15B is **≈19×**.
- **"At least half":** true only at a Westinghouse equity value of ≥≈US$32–35B.
- The non-binding Korea framework (up to US$120B for reactors) would give Korea a 5–10% stake (SECONDARY).

**Guest thesis check.**
- "Westinghouse ≥ half of market cap": **REVISE → plausible at the ≥US$32–35B IPO value; ≈47% at US$30B**.
- "Possible IPO with Brookfield": **VERIFIED as reported** (SECONDARY; not yet priced as of Dec 1).
- "Production miss is noise": ASSUMED. Guidance was cut (narrowed) and OCF fell sharply.
- Host: "13–14-month low": **VERIFIED**. The Nov-2 close of C$102.50 was the lowest since at least 2025-09-01; it has
  since fallen to C$93.94.

**Red team.** Spending the equity programme dilutes holders. The IPO may slip or price low. On core earnings the
multiple is still rich.

**Overlap:** Hooman holds **NLR** (nuclear/uranium ETF; Cameco is typically a top holding, ASSUMED), so adding CCO
duplicates exposure.

**Verdict: WATCH** (Expensive × High).
- **Gate:** Westinghouse IPO priced at ≥US$30B **and** a price ≤C$83 (≈15× ex-Westinghouse EBITDA plus the stake value,
  ASSUMED).

### 11. ExxonMobil — XOM (NYSE) — held, bought in the fall (FI 29:38–29:58) — short card

**Comparison vs TTE:** `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/energy_gervais_currie.md` §2.8 (TTE is roughly half XOM's P/E and EV/EBITDA). Note
that XOM now files under the new holding company, ExxonMobil Holdings Corp (CIK 2115436).

**Valuation** (USD; Q3-2026 10-Q filed 2026-11-02, VERIFIED; price 12-03):
- **TTM to Sep 30:** net income US$40.6B, EPS US$9.72 → **P/E 16.6×**.
- **EBITDA:** pretax 55.7B + interest 0.9B + DD&A 30.0B ≈ **US$86.5B**.
- **EV:** debt 34.25B − cash 12.15B + NCI 6.73B + mcap 658.3B (4,079.2M shares) = **US$687B** → **EV/EBITDA 7.9×**.
- **FCF:** 70.6B − 27.6B = **US$43.0B (6.5% yield)**.
- **Shareholder returns (TTM):** buybacks 20.5B; dividends 17.3B.
- **Forward P/E:** 13.0× (SECONDARY).

**Guest and host claims.**
- "Up ≈50% this year": **VERIFIED**, +49.3% from the 2025 close to Nov 2. Since the episode it is **−10%** (US$179.67
  → 161.37).
- "Global, Brent-linked liquidity vs Canadian producers": ASSUMED preference.

**Verdict: WATCH** (Fair × High).
- **Gate:** ≤US$126 (13× TTM EPS).
- **Overlap:** the July snapshot showed XOM held (confirm current).

### Macro view (not carded) — TIPS ladder and gold "insurance"

- **TIPS ladder (iBonds TIPS / STIP):** an RRSP-held, defined-maturity ladder as a GIC alternative.
  - The guest's "≈2.5% real + CPI" is UNVERIFIED here; real yields were not pulled.
  - Holding them in a registered account (inflation accrual taxed annually in taxable accounts) is the right framing
    (ASSUMED).
  - For Hooman, a California resident with Canadian citizenship, the account-type tax treatment differs. Confirm with
    his tax adviser (ASSUMED).
- **Gold:**
  - He holds about 14% of client portfolios in gold, down from about 25% (guest claim, UNVERIFIED).
  - His April 2026 pick PHYS is **−21.1%** since 2026-04-09 (SECONDARY).
  - **Hooman's own gold exposure (WPM) already covers this factor.**

## Guest track record — Lyle Stein

**Credentials** (SECONDARY):
- President of **Forvest Global Wealth Management Inc.** since 2020-08-31, per MarketScreener. The podcast brands it
  "Forvest Canada".
- Earlier roles (LinkedIn):
  - Managing Director and CCO at Vestcap Investment Management, 2015–19.
  - Portfolio manager at Sceptre Investment Counsel, 1992–2002.
  - Chief Portfolio Strategist, described as "twice voted Canada's top-ranked portfolio strategist".
- Director of ASEP Corp. (2024–) and a CFA Society Toronto member.
- **Not found:** OSC/CSA registration, Forvest AUM and any public fund performance (UNVERIFIED). There is no public fund
  to audit; his returns are client-account claims.
- **Conflicts:** none found. He is not an insider of any pick; ASEP is unrelated to the picks.

**Dated picks:**
- Total-return proxy: yfinance auto-adjusted closes, recommendation-date close → latest close. US lines end 2026-12-03,
  TSX lines 2026-12-04.
- Weights are equal and illustrative. Currencies are as listed (no FX conversion).
- Script: `stein/track_record.py` (SECONDARY).

| Appearance (date) | Picks | Returns to 2026-12-04 | Equal-weight | Benchmark (same dates) | Excess |
|---|---|---|---|---|---|
| In the Money Pro Picks (2025-10-02) | PEY.TO, SII.TO, FR (proxy AG, NYSE) | PEY **+43.8%**; SII **+30.2%**; AG **+4.9%** | **+26.3%** | XIC.TO +20.6% | **+5.8 pts** |
| BNN Market Call (2025-12-22) | AEM.TO, SIA.TO (Sienna Senior Living), GOOGL | +6.0%; +8.5%; −5.6% | **+2.9%** | XIC.TO +13.1% | **−10.2 pts** |
| BNN Market Call (2026-04-09) | ALA.TO, MU, PHYS | +16.5%; **+80.6%**; −21.1% | **+25.3%** | XIC.TO +7.3% | **+18.0 pts** |
| BNN Market Call (2026-07-27) | XOM, EWY, SYK | +5.6%; −3.7%; −6.6% | **−1.6%** | SPY +0.3% | **−1.8 pts** |
| In the Money Pro Picks (2026-11-03; 1 month) | MU, AEM (TIPS excluded) | −11.0%; +7.2% | −1.9% | SPY −2.0% | +0.1 pts (too early) |

- **Host-stated returns** (as of about 2026-10-30; host said PEY +46%, SII +27%, FR +23%):
  - Recomputed to Oct 30: PEY **+49.6%**, SII **+23.3%**, AG **+18.5%** (USD line).
  - All are within ≈5 points: **VERIFIED, approximately**. The FR gap is likely the TSX CAD line, which has no yfinance
    data now (FR.TO is delisted or absent), against the NYSE USD line.
- **Sold-before-drop claim:** "sold FR and SII before the silver drop" is consistent with the data. Silver is at
  US$46.50 vs a Q3 realized US$63.74 (Wellings, SECONDARY). He calls it luck.
- **Older appearances:**
  - A BNN listing names CAE, Paychex and Agnico Eagle as picks from his Vestcap era, but its date is unclear, so it is
    excluded.
  - BNN also has 2024-08-21 and 2024-12-12 strategy segments with no picks listed in the search results.

**Judgment** (ASSUMED):
- **Score:** 2 of 4 seasoned appearances beat the benchmark. The mean excess is **+3.0 points** (range −10.2 to +18.0),
  driven by MU (+81%) and PEY.
- **Pattern:** his resource and energy picks have worked; defensive and consumer-ish picks (GOOGL, SYK, SIA) and bullion
  (PHYS) have lagged.
- **Sample:** too small (n = 4) to call skill.
- **Credibility:** the claim checks show he is careful with numbers. His yield claims were all verified. The main
  overstatements are "cheap" for TRI and "≥ half" for Westinghouse.

## Sources

All accessed 2026-12-04/05. Primary documents are saved as text under `stein/raw/`.

**Issuer filings and releases**
- **MU:**
  - 10-K FY2026: https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
  - Q4 FY26 release: https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm
  - 8-K Nov 2026: https://www.sec.gov/Archives/edgar/data/723125/000110465926123389/tm2629062d1_8k.htm
- **AEM:**
  - Q3-2026 MD&A: https://www.sec.gov/Archives/edgar/data/2809/000110465926119671/tm2628160d2_ex99-1.htm
  - Nov 2026 6-K: https://www.sec.gov/Archives/edgar/data/2809/000110465926121185/tm2628539d1_ex99-1.htm
- **PEY Q3-2026 release:** https://www.peyto.com/Files/News/2026/Q32026PressRelease.pdf (mirror: https://money.tmx.com/quote/PEY/news/6248972025779958/Peyto_Reports_Third_Quarter_2026_Results_and_Preliminary_2027_Capital_Program)
- **VET:**
  - Q3 release: https://www.sec.gov/Archives/edgar/data/1293135/000127956926001036/ex991.htm
  - Q3 report: https://www.sec.gov/Archives/edgar/data/1293135/000127956926001034/ex991.htm and https://www.sec.gov/Archives/edgar/data/1293135/000127956926001034/ex992.htm
  - Other: https://www.sec.gov/Archives/edgar/data/1293135/000127956926001035/ex991.htm
- **ENB:**
  - 10-Q Q3: https://www.sec.gov/Archives/edgar/data/895728/000119312526450714/enb-20260930.htm
  - Release: https://www.sec.gov/Archives/edgar/data/895728/000119312526450711/enb-ex99_1.htm
- **SOBO Q3 release:** https://www.sec.gov/Archives/edgar/data/2019061/000117184326007115/exh_991.htm
- **GEI:**
  - Q3-2026 release: https://www.gibsonenergy.com/press-releases/gibson-energy-reports-third-quarter-2026-results-highlighted-by-record-consolidated-and-infrastructure-adjusted-ebitda-and-sanctions-the-chauvin-pipeline-expansion-project/
  - FY2025 release: https://www.gibsonenergy.com/press-releases/gibson-energy-reports-2025-fourth-quarter-and-full-year-results-highlighted-by-record-infrastructure-ebitda-and-announces-5-dividend-increase/
- **ALA Q3-2026 release:** https://www.altagas.ca/newsroom/news-releases/altagas-reports-record-third-quarter-results
- **TRI Q3-2026 release:** https://www.sec.gov/Archives/edgar/data/1075124/000119312526444408/d65855dex991.htm
- **CCJ:**
  - Q3 release: https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex991.htm
  - Q3 MD&A: https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm
  - FY2025 release: https://www.sec.gov/Archives/edgar/data/1009001/000119312526049832/d34107dex991.htm
  - At-the-market equity programme (2026-11-05): https://www.sec.gov/Archives/edgar/data/1009001/000119312526451174/d58993dex991.htm
  - Other 6-Ks: https://www.sec.gov/Archives/edgar/data/1009001/000119312526449424/d172780dex991.htm, https://www.sec.gov/Archives/edgar/data/1009001/000119312526447681/d183354dex991.htm
- **XOM 10-Q Q3-2026:** https://www.sec.gov/Archives/edgar/data/2115436/000211543626000020/xom-20260930.htm (FY history: old CIK 34088, XBRL companyfacts)
- **SEC XBRL companyfacts:** https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json (cached in `stein/raw/cf_*.json`)

**Secondary**
- yfinance (prices, forward P/E, peers, dividends), pulled 2026-12-04/05: `stein/yf_raw_latest.json`, `stein/track_prices.csv`, `stein/raw/yield_hist.json`
- Westinghouse IPO valuation:
  - https://www.fool.com/investing/2026/12/01/westinghouse-s-ipo-still-hasn-t-priced-here-s-what-cameco-s-49-stake-is-worth-at-usd30-billion-usd40-billion-and-usd50-billion/
  - https://www.fool.com/investing/2026/09/21/westinghouse-could-ipo-at-a-usd50-billion-valuation-cameco-s-stake-alone-would-be-worth-usd24-5-billion/
- MU selloff, SK hynix share and BNP downgrade:
  - https://finance.yahoo.com/markets/stocks/articles/micron-stock-just-had-worst-172226930.html
  - https://www.investing.com/analysis/micron-stocks-20-selloff-signals-growing-fears-over-the-2028-memory-cycle-200692328
- GEI call summary: https://www.investing.com/news/transcripts/earnings-call-transcript-gibson-energy-tops-q3-2026-estimates-on-record-ebitda-93CH-4995690
- AltaGas Q3 call: https://www.altagas.ca/sites/default/files/2026-10/AltaGas%20-%20AltaGas%20Q3%202026%20Conference%20Call.pdf
- Wellings deep dive (AEM, gold/silver spot): `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/wellings.md`
- Energy deep dive (XOM vs TTE): `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/energy_gervais_currie.md`

**Track record and credentials**
- ITM 2025-10-02 picks and recap:
  - https://inthemoneypod.com/propick/top-stock-pickers-3-best-stocks-for-a-cautious-market/
  - https://podcasts.apple.com/ca/podcast/canadian-stocks-at-all-time-highs-where-to-invest-next/id1790432796?i=1000729683076
- BNN 2025-12-22: https://www.bnnbloomberg.ca/video/shows/market-call/2025/12/22/lyle-steins-top-picks-agnico-eagle-sienna-senior-living-alphabet/
- BNN 2026-04-09:
  - https://www.bnnbloomberg.ca/markets/2026/04/09/lyle-steins-top-picks-for-april-9-2026/
  - Mirror: https://ca.headtopics.com/news/lyle-stein-s-top-picks-for-april-9-2026-82030951
  - Video: https://www.youtube.com/watch?v=9H-I8XBsQ1E
- BNN 2026-07-27: https://www.bnnbloomberg.ca/video/shows/market-call/2026/07/27/lyle-steins-top-picks-exxonmobil-ishares-msci-south-korea-etf-stryker/
- BNN undated Vestcap-era picks: https://www.bnnbloomberg.ca/video/lyle-stein-s-top-picks~1317298/
- BNN strategy segments:
  - https://www.bnnbloomberg.ca/video/shows/morning-markets/2024/08/21/how-to-position-for-potentially-turbulent-fall/
  - https://www.bnnbloomberg.ca/video/shows/the-open/2024/12/12/top-investing-strategies-for-2025/
- Credentials:
  - https://ca.marketscreener.com/insider/LYLE-STEIN-A03LD3/
  - https://ca.linkedin.com/in/lyle-stein-9a9a3124
- Episodes: https://www.youtube.com/watch?v=HjXm3pzyhKE, https://www.youtube.com/watch?v=MhJGKHYuQ7A
