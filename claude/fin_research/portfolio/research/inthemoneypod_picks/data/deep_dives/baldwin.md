# Deep dive — Sam Baldwin (Guardian Capital LP) picks, In the Money 2026-11-19

Research only — **not financial advice**; nothing here is an order or allocation change. Prepared 2026-12-05 under
`data/DEEP_DIVE_SPEC.md`. Episodes: Pro Picks short `-cIoCstbD3k` and full interview `7hrIfaKxeMM` (both published
2026-11-19). Guest claims come from `data/picks/batch3.md` (lines 7–60) and the ASR transcript
`data/transcripts/7hrIfaKxeMM.txt`. Scripts and raw pulls are in `data/deep_dives/baldwin/`:
- `pull_yf.py` → `yf_raw_latest.json`
- `hist.py`
- `fx_hist.py` → `fx_hist.json`
- `track_record.py` → `track_record.json`, `track_prices.csv`, `context.json`
- `xic_cagr.py`
- `raw/*.txt`, plain-text copies of the primary releases

**Confidence labels**
- **VERIFIED**: read in a primary issuer release or filing (cited by [S#]).
- **SECONDARY**: yfinance or a third-party aggregator, not reconciled to a filing.
- **ASSUMED**: my arithmetic or judgment built on the cited inputs.
- **UNVERIFIED**: not found in any source.

Prices are yfinance closes on **2026-12-04** [S20]. FX is CADUSD **0.7006** (yfinance `CADUSD=X`, 2026-12-04, SECONDARY) [S20].
Each company uses **one currency** throughout: its reporting currency. BN, FFH and EFN are therefore in USD (TSX price × 0.7006); the rest are in CAD.

**Disclosures that matter**
- Guardian Capital sponsors the show.
- Baldwin's fund owns every pick he named.
- Host Amber Kanwar disclosed that she personally owns FFH (batch3.md).

**Ticker resolutions**
- The pick is **BN (Brookfield Corporation), not BAM** — VERIFIED from context. At 45:44–48:56 Baldwin cites the wealth business, the property business and "Nick's" investor day, and Nick Goodman is BN's President [S2].
- The ASR word **"Labatt" = Loblaw (L.TO)** — VERIFIED from context. At 50:12–50:15 the line is "TMX and Labatt and Fairfax", describing his 2022 "capital-lighter defensive growth" buys. Two sources list *TMX Group, Fairfax and Loblaw* together:
  - the Globe/ROB interview of 2025-04-22 [S16];
  - Guardian's July 2024 PDF "defensive alternatives" list: TMX, Fairfax, Loblaw, Element Fleet, CCL [S15].

  Labatt has no Canadian listing. Loblaw is not a current pick (see the card below).
- **SHOP** is covered by another agent. Baldwin's claim: the core strategy bought a 2–2.5% weight in early 2026 during the AI selloff. This file only references it.

---

## 1. Comparison (one currency per row; all multiples are ASSUMED arithmetic on the cited inputs)

| Company (ticker) | Price 2026-12-04 | Valuation screen (one currency) | Quality | Guest-claim check | Verdict + gate |
|---|---|---|---|---|---|
| **CGI** (GIB.A TSX / GIB NYSE) | C$121.86 (52w 84.60–130.61) | Mkt cap C$24.9B; EV C$28.3B; **EV/EBITDA 8.8×**; EV/adj EBIT 10.5×; **P/E 13.6× adj / 14.2× GAAP**; fwd 11.5× (SEC.); **FCF yield 8.4%**. Own P/E history 16.5–20.7× (FY23–25). Peers' EV/EBITDA: ACN 11.5×, CTSH 7.3×, CAP 9.3× | High: ROIC 13.9%, ROE ~17%, adj EBIT margin 16.3%, share count −12% in 3 yrs. Weak spots: low organic growth (+2.2% constant currency) and dual-class control | AI-backlog claim VERIFIED (AI-managed-services book-to-bill 122% in Q4). "Very low valuation mid-2026" VERIFIED (≈9.9× EPS at the May 13 low). "A bit of a bounce" REVISE: +44% off the low | **SHORTLIST** (Cheap × High). Gate: ≤C$126 (≤14× FY26 adj EPS, ≥8% FCF yield) and FY27 book-to-bill ≥100% |
| **Brookfield Corp** (BN) | C$61.45 = US$43.05 | Mkt cap ≈US$96B; **P/DE 17.4×** (LTM DE before realizations $2.47); 15.8× total DE; **P/B 2.2×**; GAAP P/E 38×; fwd 18.5× (SEC.). Peers' fwd P/E: KKR 13.2×, BX 16.6×, BAM 25.0× (SEC.) | High franchise but complex: US$282B consolidated debt (mostly asset level) and US$128B minority interests; GAAP ROE only 1–5% | $25B raised in Q3 VERIFIED. "$125B over the last year" REVISE: $123B is *9 months* YTD. Record Manhattan rents UNVERIFIED in the release | **WATCH** (Fair × High). Gate: ≤15× DE before realizations (≈US$37 ≈ C$53; the Oct-14 low was C$51.13) |
| **Fairfax** (FFH TSX) | C$2,768.82 = US$1,939.8 (record high) | **P/B 1.44×** on BVPS $1,349.15. ≈1.22× if the $5.1B unrecognized fair-value excess is added (ASSUMED ~21M shares). **Trailing P/E 9.9×**; fwd 11.7× (SEC.). Own P/B: ~0.9× (Nov-2022), 1.29× (YE24), 1.50× (YE25). Peers' P/B: MKL 1.27×, WRB 3.11× | High: BVPS +137% Q3-22 → Q3-26; Q3 undiscounted combined ratio 92.5%; total debt/capital 27.3%. Large pending deals: IDBI ~$5.6B, Boots 50% | Interest-and-dividend uplift VERIFIED in direction. REVISE on timing: run-rate went from $530M (end-2021) to $1.2B (Q3-22), and is now ~$2.7B (Q3-26 × 4). Boots and Indian bank deals VERIFIED | **WATCH** (Fair-to-cheap × High). Gate: P/B ≤1.3× reported BV (≈US$1,750 ≈ C$2,500) |
| **MDA Space** (MDA) | C$45.03 (52w 24.34–67.13) | Mkt cap C$7.3B; standalone EV ≈C$6.0B after C$1.33B net cash. That cash is earmarked for ~C$2.1B of CLS and Blue Canyon deals. **EV/adj EBITDA ≈16×** (TTM ≈C$380M); fwd P/E 24.4× (SEC.); **FY26 FCF guided neutral to negative** | Medium: adj EBITDA margin 19.3%; revenue +21.5%; **backlog down** (C$4.4B → C$3.95B year over year); shares +28% YTD | "~20% margins" VERIFIED (adjusted). "Positive FCF" REVISE (Q3 +C$61.6M, but FY guide ≤0). "Strong order book" REVISE (backlog shrinking). Telesat and Globalstar as clients VERIFIED | **PASS** for this quality-at-a-price screen (Expensive × Medium). Revisit if book-to-bill >1 for 2 quarters and EV/EBITDA ≤12× |
| **Element Fleet** (EFN) | C$20.75 = US$14.54 (−42.5% 1y) | Mkt cap US$5.65B. Financing model, so EV/EBITDA is not meaningful. **P/E ≈10.4×** on the low end of 2026 adj EPS guidance ($1.40); GAAP TTM 19×; **adj FCF/share yield ≈11.5%** ($1.67 low end); P/B 2.1×; P/TBV 5.5× | Medium-High: adj ROE 20.2%. But debt-to-capital is 76.7%, and growth is moderating into 2027 by management's own guidance | "FCF yield into double digits" VERIFIED (company-adjusted FCF, not OCF−capex). Guidance cut VERIFIED. "Down ~50%" REVISE (−43% from the 52w high). 2022 +45% VERIFIED (+46.5% price) | **WATCH** (Cheap × Medium-High; fixable question = sales execution). Gate: 2027 guidance (with Q4, ~Feb 2027) showing adj EPS growth and stable originations, price ≤C$22 |
| **Suncor** (SU) | C$96.55 (+58.9% 1y) | Mkt cap C$111.8B; net debt C$1.75B ex-leases / C$6.44B with leases; EV C$118.2B; **EV/EBITDA 5.0×**; **P/E 10.1×** TTM GAAP; fwd 9.3× (SEC.); **FCF yield 11.4%** at spot oil (Q3 WTI US$85.68). Own EV/EBITDA ≈2.8× (YE22) to 5.2× (YE25) | Medium: integrated and long-life, but cyclical. ROE 13–23% (2022–25); share count −13% since 2022 | "Roughly net-debt-free by year-end" VERIFIED-trending (C$6.34B → C$1.75B ex-leases). Buybacks VERIFIED (C$750M/month). "Attractive at $75 oil" ASSUMED: current FCF is at about $84–86 WTI | **WATCH** (Cheap at spot / Fair at mid-cycle × Medium). Gate: ≥10% FCF yield at $75 WTI (needs model) or ≤C$80 |
| **Canadian Natural** (CNQ) | C$67.00 (+45.2% 1y) | Mkt cap C$137.0B; net debt C$12.1B; EV C$149.1B; **EV/EBITDA 6.4×** (normalized TTM); **P/E 11.3×** adjusted TTM; fwd 11.3× (SEC.); P/AFF 6.7×; **FCF yield 9.5%**; dividend 3.7% | High within energy: long-life, low-decline assets; 26 straight years of dividend increases; 100% of FCF now going to buybacks | Long-life/low-decline VERIFIED (company language). $75 mid-cycle ASSUMED | **WATCH** (Fair-to-cheap at spot × High). Gate: ≤C$58 (≈10× TTM adj EPS) or ≥10% FCF yield at $75 WTI |
| **TMX Group** (X) | C$63.29 (near 52w high 63.97) | Mkt cap C$17.4B; net debt ≈C$2.5B (incl. ~C$0.1B leases); **P/E 25.2× adj TTM** / ~42× GAAP 2025; own adj P/E 24–25× (YE24–25); **FCF yield 4.0%**. Peers' fwd P/E: ICE 19.7×, CME 24.1×, NDAQ 23.4× (SEC.). yfinance EBITDA includes clearing interest, so it is not used | High: adj EPS +25% 9M; revenue +17% (+11% organic). Acquisitive: US$635M for Cboe Australia + RAFI. Negative tangible BV | Only a 2022-era "defensive growth" mention; current holding not stated | **WATCH** (Expensive × High). Gate: ≤20× adj EPS (≈C$50) |
| *Loblaw* (L), the ASR "Labatt" | C$71.27 | Trailing P/E 32×, fwd 25×, P/B 7.1× (SEC.) | High-quality grocer | Past (2022) buy, not a current pick | Not assessed further. Expensive (ASSUMED) |
| *Shopify* (SHOP) | — | Covered by another agent's file | — | Bought 2–2.5% in core strategy early 2026 (claim) | **Overlap: Hooman already holds SHOP.TO** |

Portfolio overlap:
- Hooman holds none of the eight named picks directly; SHOP.TO is the only direct overlap.
- **Thematic overlaps:**
  - CGI ↔ CGY.TO (Calian, IT/defence services; ASSUMED identity).
  - MDA ↔ FTG.TO and CGY.TO (aerospace/defence).
  - SU/CNQ ↔ EFX.TO (Enerflex, gas compression; energy-cycle exposure, ASSUMED identity).
- None of these add US-tech or Adobe-correlated risk. That matters given the ~57% Adobe concentration (ASSUMED judgment).

---

## 2. Company evidence

### 2.1 CGI Inc. — GIB.A (TSX), GIB (NYSE) — full depth
**Business.** Canada-based global IT and business consulting, systems integration and managed IT/BPO services.
- FY ends Sep-30.
- **Ticker trap:** TSX is `GIB.A` (yfinance `GIB-A.TO`); NYSE is `GIB` (USD).
- **Second trap:** yfinance "shares" shows Class A only (~180M). The total of Class A + Class B is **204.05M** [S1].
- **Dual-class:** Class B multiple-voting shares exist (VERIFIED [S1]). Founder-family control via those Class B shares is ASSUMED (not re-read in a circular).

**Valuation (CAD, FY2026 ended 2026-09-30, release dated 2026-11-10) [S1]:**

| Item | Value | Label |
|---|---|---|
| Market cap | 121.86 × 204.05M = **C$24.87B** | ASSUMED arithmetic |
| Net debt, incl. C$631.5M lease liabilities (company definition) | **C$3,422.7M** | VERIFIED [S1] |
| EV | **C$28.29B** | ASSUMED |
| Adjusted EBIT (16.3% margin); GAAP EBIT (yf) C$2,616M | C$2,706.4M | VERIFIED [S1] / SECONDARY |
| Adj EBITDA ≈ adj EBIT + D&A C$518.4M (yf) | ≈C$3,225M → **EV/EBITDA 8.8×**; EV/adj EBIT 10.5× | ASSUMED |
| EPS diluted / adjusted | 8.58 / 8.98 → **P/E 14.2× / 13.6×** | VERIFIED [S1] / ASSUMED |
| Forward P/E (consensus) | 11.5×. Looks low vs 8.98 adj EPS; treat with caution | SECONDARY [S20] |
| FCF = OCF C$2,479.4M − invested in business C$385.4M | **C$2,094M → 8.4% yield** | VERIFIED inputs [S1] |
| Buybacks FY26 | C$1,553.1M (14.16M shares) | VERIFIED [S1] |
| Dividend | raised 8.8% to C$0.185/quarter (≈0.6% yield) | VERIFIED [S1] |

**Own history** [S20], P/E = fiscal-year-end price / net income per share, with net income and share counts from yfinance:

| FY | P/E |
|---|---|
| FY23 | 19.8× |
| FY24 | 20.7× |
| FY25 | 16.5× |
| Now | ≈13.7× |

The 2026-05-13 low of C$84.60 was ≈9.9× FY26 GAAP EPS (ASSUMED).

**Peers** (yfinance 2026-12-04, SECONDARY) [S21]:

| Peer | EV/EBITDA | Fwd P/E |
|---|---|---|
| Accenture | 11.5× | 16.2× |
| Cognizant | 7.3× | 10.5× |
| Capgemini | 9.3× | 9.1× |

CGI sits mid-pack on EV/EBITDA but with a higher-quality margin and backlog profile (ASSUMED judgment).

**Quality.**
- **Returns:** ROIC 13.9% [S1]; ROE 16–20% across FY23–26 [S20].
- **Growth:** revenue C$16.57B (+4.2%, **+2.2% constant currency**) [S1]; adj EPS +8.2% [S1].
- **Orders:** bookings C$17.51B (book-to-bill 105.6%); backlog C$32.07B [S1].
- **Shares:** count fell from 231M (FY23) to 204M (FY26), about −12% [S20].
- **Leverage:** net debt / adj EBITDA ≈1.1× (ASSUMED).

**Guest claims.**

| Claim | Status |
|---|---|
| Founder-led compounder, many employees own shares | ASSUMED (not checked in this pass) |
| Rebuilt position at a "very low valuation" in mid-2026 on AI-disruption fears | VERIFIED: May-13-2026 low C$84.60 ≈ 9.9× EPS [S20] |
| AI-engagement backlog building | VERIFIED: AI-embedded managed services book-to-bill 122% in Q4 [S1] |
| Winning vendor consolidations | UNVERIFIED |
| "A bit of a bounce", still room to run | REVISE: +44% off the May low. "Room to run" is an ASSUMED forecast |
| AI as Jevons-paradox productivity tailwind | ASSUMED (forecast) |

**Risks / red team.**
- Generative AI could deflate labour-based IT-services pricing faster than volume grows. Constant-currency growth is only 2.2%.
- Growth depends on acquisitions.
- Dual-class governance.
- CAD strength would hit translated results.

What would change the verdict: book-to-bill below 100% for two quarters, or adj EBIT margin below 16%.

**Verdict: SHORTLIST** (Cheap × High). Gate: hold while price ≤C$126 (≤14× FY26 adj EPS, FCF yield ≥8%) and FY27 Q1 book-to-bill ≥100%. No direct holding overlap; CGY.TO is a thematic overlap (ASSUMED).

### 2.2 Brookfield Corporation — BN (TSX/NYSE) — medium depth
**Business.** Brookfield Corporation is the parent of the alternative-asset-management complex. It owns about 73% of BAM (ASSUMED, not re-checked), Brookfield Wealth Solutions (insurance) and direct operating/property investments.

**Ticker traps:**
- BAM is the asset-manager pure play; this pick is BN.
- On **2026-12-01** BN and BWS (BNT) completed a reorganization into Brookfield Corporation Ltd. Both share classes were exchanged 1:1, and the new company trades as **BN** from 2026-12-03 (VERIFIED [S3][S4]).
- There was a 3-for-2 split in Oct 2025, so per-share history before that is not comparable.

**Valuation (USD; Q3 2026 release) [S2].**
- **Price:** US$43.05 (C$61.45 × 0.7006; NYSE BN last US$43.28, SECONDARY).
- **Shares:** Q3 balance-sheet count 2,227.6M. The post-reorganization count, which adds former BWS holders, is UNVERIFIED.
- **Market cap:** ≈US$95.9B (ASSUMED).
- **Distributable earnings:**
  - LTM DE before realizations $5.815B ($2.47/share) → **P/DE 17.4×**.
  - Total DE $6.403B ($2.72) → 15.8× (VERIFIED inputs).
- **Book value:** common equity $42,991M → BVPS $19.30 → **P/B 2.23×**.
- **GAAP earnings:** LTM net income attributable $2,514M → GAAP P/E ≈38×. GAAP ROE has been 1–5% because of consolidation accounting [S20].
- **Not meaningful:** EV/EBITDA and FCF. The consolidated debt of $282B and minority interests of $128B are asset-level; asset-level debt is described as mostly non-recourse (ASSUMED).
- **Peers' fwd P/E:** KKR 13.2×, BX 16.6×, BAM 25.0× (SECONDARY [S21]).
- **Price history:** BN 5y price return +60% [S20]; YE prices C$39.6 (2021) → C$62.7 (2025).

**Quality.**
- **Asset management:** fee-bearing capital $682B (+13%); fee-related earnings +15% [S2].
- **Wealth solutions:** DE +22%, with ~$200B insurance assets after Just Group [S2].
- **Capital:** buybacks $889M YTD; corporate liquidity $5.4B; deployable capital $207B; unrealized carry $13.0B [S2].
- **Main flags:** complexity, leverage and related-party structure (ASSUMED).

**Guest claims.**

| Claim | Status |
|---|---|
| $25B raised in the quarter | VERIFIED [S2] |
| "~$125B over the last year" | REVISE: $123B is *year-to-date through Q3* (9 months) [S2]. Trailing 12 months is likely higher (ASSUMED) |
| Record Manhattan rents | UNVERIFIED in release. Release says office net rents 16% above expiring [S2] |
| Dip tied to private-credit worries; fund added | Price dip VERIFIED (Oct-14-2026 low C$51.13, −24% from the Jan high) [S20]. The cause is UNVERIFIED |
| Heavy employee ownership; delivers on investor-day plans | ASSUMED |

**Risks.**
- Private-credit and real-estate marks.
- Opacity of consolidated leverage.
- Fundraising cyclicality.
- Execution of the new single-share structure.

**Verdict: WATCH** (Fair × High). Gate: ≤15× DE before realizations (≈US$37 ≈ C$53), or evidence that LTM DE before realizations grows ≥20%. No holding overlap.

### 2.3 Fairfax Financial — FFH (TSX; FFH.U is the USD line) — full depth
**Business.** Global P&C insurance and reinsurance holding company (Odyssey, Allied World, Northbridge, Brit, Digit and others). It has a value-oriented investment portfolio run by Hamblin Watsa.
- Reports in USD.
- **Ticker trap:** FFH.TO (CAD) vs FFH-U.TO (USD).

**Valuation (USD; Q3 2026 release dated 2026-11-03) [S5][S6].**

| Item | Value | Label |
|---|---|---|
| Price | C$2,768.82 × 0.7006 = **US$1,939.8** | ASSUMED |
| BVPS 2026-09-30 (vs $1,260.19 at YE25, +8.4% adj. for the $15 dividend) | **$1,349.15** | VERIFIED [S5][S6] |
| **P/B** | **1.44×** | ASSUMED |
| Fair value over carrying value, not in BV (Eurobank $3.6B) | $5.1B ≈ $245/share (≈21M shares, SECONDARY) → adj P/B ≈ **1.22×** | VERIFIED input [S5] / ASSUMED |
| Trailing EPS: 9M-26 $137.65 + Q4-25 ($213.78 − $156.31 = $57.47) | **$195.12 → P/E 9.9×** | VERIFIED inputs [S5][S6] |
| Fwd P/E | 11.7× | SECONDARY |
| Q3 consolidated interest & dividends | $668.7M (≈$2.7B annualized) | VERIFIED [S5] |
| Q3 undiscounted combined ratio; underwriting profit | **92.5%**; $523.9M | VERIFIED [S5] |
| Total debt/total capital (excl. non-insurance) | 27.3% | VERIFIED [S5] |

**Own P/B history** (ASSUMED arithmetic; FX year-ends from [S20]):

| Date | P/B |
|---|---|
| Nov-2022 | ≈0.89× (C$692.14 × ~0.735 / $569.97) |
| YE2024 | 1.29× |
| YE2025 | 1.50× |
| Now | 1.44× |

**Peers' P/B** (SECONDARY [S21]): Markel 1.27×, W. R. Berkley 3.11× (higher ROE).

**Quality.**
- **Book-value growth:** BVPS rose from $569.97 (Q3-22) to $1,349.15 (Q3-26), +137% or ≈24%/yr ex-dividends [S5][S7]. FY2025 BVPS +20.5% adj.; FY2025 EPS $213.78, "best year in our history" [S6].
- **ROE:** 17–20% across 2022–25 (SECONDARY [S20]).
- **Buybacks:** heavy, about $2.9B in the last 4 quarters per yfinance cash flow (SECONDARY).
- **Pending capital commitments:**
  - **IDBI Bank:** a 60.72% stake for ~$5.6B; definitive agreements not yet signed.
  - **Boots:** 50% with Wittington, closing expected 2027.
  - Both VERIFIED [S5].

**Guest claims.**

| Claim | Status |
|---|---|
| Fund bought after Q3-2022 | ASSUMED (fund records not public). Q3-22 P/B ≈0.9× supports the "cheap then" framing |
| Interest and dividends went from ~$500M to ~$2B "within a few quarters" | REVISE on timing. Fairfax said run-rate rose from ~$530M at end-2021 to ~$1.2B by Q3-22 [S7]. Today ≈$2.7B annualized [S5]. Direction right, magnitude eventually exceeded |
| Disciplined underwriting; surplus to buybacks plus Boots and an Indian bank | VERIFIED (combined ratio 92.5%; Boots and IDBI in release [S5]) |
| Relative winner if rates rise | ASSUMED (forecast) |
| Opportunity cost vs banks; stock at a record high | VERIFIED: 52w high C$2,773.69 on 2026-12-02 [S20] |

**Risks.**
- **Concentrated deals:** IDBI and Boots are large and India/UK-specific.
- **Mark-to-market:** equity and total-return-swap marks swing earnings.
- **Insurance cycle:** soft-market pricing.
- **Key person:** Prem Watsa.
- **Host:** owns the stock (a disclosure, not a company risk).

**Verdict: WATCH** (Fair-to-cheap × High). P/E is under 10×, but P/B is near the top of its own 4-year range at a record price. Gate: P/B ≤1.3× reported BVPS (≈US$1,750 ≈ C$2,500), or BVPS growth ≥15% for FY26 with IDBI terms disclosed. No holding overlap.

### 2.4 MDA Space — MDA (TSX; NYSE since Mar-2026) — medium depth
**Business.** Canadian space company: satellite systems (digital/software-defined constellations), robotics (Canadarm3) and geointelligence. Reports in CAD.

**Valuation (CAD; Q3 2026 release) [S8].**

| Item | Value | Label |
|---|---|---|
| Market cap | 45.03 × 162.2M = **C$7.30B** | ASSUMED |
| Net cash (company; excludes leases); with yf leases of C$134M net cash ≈ C$1.19B | C$1,328M | VERIFIED [S8] |
| Standalone EV | ≈**C$5.98B** | ASSUMED |
| TTM adj EBITDA (implied by net debt / TTM adj EBITDA of −3.5×; 9M-26 = C$282.9M) | ≈C$380M → **EV/EBITDA ≈15.7×** | ASSUMED |
| FY26 guidance: revenue / adj EBITDA / capex | C$1.90–1.95B / C$355–375M / C$225–275M | VERIFIED [S8] |
| FY26 FCF guidance | **neutral to negative** → FCF yield ≈0% | VERIFIED [S8] |
| Fwd P/E | 24.4×. GAAP TTM ≈64× (NI ≈C$113M) | SECONDARY / ASSUMED |
| Pending acquisitions | CLS ~70% for €567M (≈C$920M) plus up to €198M of debt retired [S9]; Blue Canyon Technologies US$620M (≈C$874M) [S10] | VERIFIED (via 6-K summary / IR release) |

Pro-forma, the net cash becomes ≈C$0.8B of net debt before the acquired EBITDA, which is UNVERIFIED.

**Own history** (GAAP P/E from yfinance, SECONDARY [S20]):

| YE | P/E |
|---|---|
| 2023 | 28× |
| 2024 | 45× |
| 2025 | 31× |

No clean profitable listed peer was identified (ASSUMED).

**Quality.**
- **Growth and margin:** Q3 revenue C$498.1M (+21.5%); adj EBITDA margin 19.3% [S8].
- **Backlog:** C$3.95B vs C$4.4B at Q3-25 and C$4.01B at YE25. 9M bookings C$1,397M vs revenue C$1,460.8M, so book-to-bill <1 [S8].
- **Dilution:** shares rose 126.3M → 162.2M in 2026, +28%, from the NYSE IPO and a US$819M bought deal [S8][S9].

**Guest claims.**

| Claim | Status |
|---|---|
| ~20% margins | VERIFIED (adjusted EBITDA 19.3%) [S8] |
| Positive FCF | REVISE: Q3 FCF +C$61.6M, but FY26 guided neutral/negative [S8] |
| Strong order book | REVISE (backlog shrinking) [S8] |
| Telesat and Globalstar clients | VERIFIED [S8] |
| 50+ years, no failed missions; global leader in digital satellites | ASSUMED |
| Went to ~70 then ~40 in summer-2026 | REVISE: peak C$67.13 on 2026-05-28; now C$45.03 [S20] |
| ~$1B forward revenue when bought in 2023 | VERIFIED-ish: FY23 revenue C$808M, FY24 C$1,080M [S20] |

**Risks.**
- Lumpy, concentrated contracts (Telesat Lightspeed).
- Two acquisitions integrating at once.
- Equity-funded growth.
- Space-sector sentiment, such as the SpaceX IPO.

**Verdict: PASS** for a quality-at-a-price screen (Expensive × Medium). It could be a growth hold, but it is not cheap. Revisit if book-to-bill >1 for two quarters and EV/EBITDA ≤12×. Thematic overlap with FTG.TO and CGY.TO (aerospace/defence).

### 2.5 Element Fleet Management — EFN (TSX) — full depth
**Business.** The largest publicly listed pure-play fleet manager in North America (ASSUMED ranking). It provides vehicle financing plus services (maintenance, fuel, telematics) to corporate and government fleets.
- Reports in USD.
- **Trap:** it is a financing company, so EV/EBITDA and OCF − capex are distorted. Vehicle purchases are funded with debt and sit in investing/operating flows. Use P/E, P/B, ROE and company-adjusted FCF/share.

**Valuation (USD; Q3 2026 release) [S11].**

| Item | Value | Label |
|---|---|---|
| Price | C$20.75 × 0.7006 = US$14.54 | ASSUMED |
| Market cap | 388.9M shares → **US$5.65B** | ASSUMED |
| 2026 guidance: adj EPS / adj FCF/share | $1.40–1.45 → **P/E 10.4×** at the low end / $1.67–1.72 → **FCF yield 11.5%** | VERIFIED [S11] / ASSUMED |
| YTD actuals: adj EPS / adj FCF/share | $1.04 / $1.29 | VERIFIED [S11] |
| GAAP TTM EPS (Q4-25 charge, −$61M NI) | ≈$0.76 → 19× | SECONDARY [S20] |
| Common equity / tangible BV | $2.68B / $1.03B → **P/B 2.1×**, P/TBV 5.5× | SECONDARY [S20] |
| Adj ROE; debt-to-capital | **20.2%**; 76.7% | VERIFIED [S11] |
| Fwd P/E | 10.0× | SECONDARY |
| Price history | YE prices: C$28.13 (2024), C$35.45 (2025), C$20.75 now. Adj EPS 9M +14% while the price fell 42% → multiple roughly halved | ASSUMED |

**Quality.**
- **Q3:** net revenue $321M (+5%); adj EPS $0.35 (+6%); adj FCF/share $0.45 (+7%) [S11].
- **Weak spots:** originations −2%; services penetration flat; negative operating leverage in Q3 [S11].
- **Management outlook:** "moderation in revenue growth ... will continue into 2027" (Q3 call, SECONDARY [S12]).
- **Returned capital:** $341M via dividends and buybacks in Q3 [S11].

**Guest claims.**

| Claim | Status |
|---|---|
| Owned since 2020 | ASSUMED |
| +45% in 2022 | VERIFIED as a price move: C$11.70 → C$17.15 = +46.5% [S20] |
| Down ~50% | REVISE: −42.6% from the 52w high of C$36.12 (2025-12-04) [S20] |
| Guidance cut | VERIFIED: originations below range, other metrics at or near the low end [S11] |
| US sales leadership replaced, "elephant hunting" | VERIFIED-ish: "changes to commercial leadership, organization and operating processes", away from "a few mega opportunities" [S12] |
| ~18-month sales cycle | UNVERIFIED |
| FCF yield in double digits | VERIFIED on adjusted FCF/share guidance (≈11.5%) [S11] |

**Risks.**
- Execution fix may take through 2027 by management's own guidance.
- Funding-spread/credit risk at 76.7% debt-to-capital.
- Tariff and macro caution on originations.
- USD reporting vs CAD listing (FX).

**Verdict: WATCH** (Cheap × Medium-High; the fixable question is commercial execution). Gate: 2027 guidance (with Q4-26 results, ~Feb 2027) showing adj EPS growth ≥5% and originations stabilizing, at a price ≤C$22 (≈11× adj EPS). No holding overlap.

### 2.6 Suncor Energy — SU (TSX/NYSE) — medium depth
**Business.** Integrated Canadian oil: oil-sands mining and upgrading, offshore, and refining/marketing (Petro-Canada). Reports in CAD.

**Valuation (CAD; Q3 2026 release) [S13].**
- **Market cap:** 96.55 × 1,158M = **C$111.8B**.
- **Net debt:** C$1.751B (company definition, **excludes leases**). yfinance total debt C$14.44B includes C$4.69B leases, less C$8.00B cash, so net debt with leases = C$6.44B.
- **EV:** **C$118.2B**.
- **EBITDA:** TTM yf EBITDA C$23.7B → **EV/EBITDA 5.0×**.
- **Earnings:** TTM GAAP NI C$11.1B → **P/E 10.1×**; fwd 9.3× (SECONDARY).
- **FCF:** TTM OCF C$18.2B − capex C$5.5B = C$12.7B → **FCF yield 11.4%**.
- **Q3:** AFFO C$6.705B ($5.75/share, record); free funds flow C$5.196B; adjusted operating earnings C$4.631B [S13].
- **Dividend:** C$0.60/quarter → 2.5%.

**Own and peer comparison.**
- Own EV/EBITDA ≈2.8× (YE22), ≈5.2× (YE25); own P/E 5.4× → 12.0× (2022–25) [S20].
- Peers: CVE 4.6× EV/EBITDA, IMO 8.3× (SECONDARY [S21]).

**Oil context.**
- Q3-26 WTI averaged **US$85.68**; 9M US$83.62 (CNQ release [S14]).
- WTI front month was US$83.07 on 2026-12-04 (SECONDARY [S20]).
- Current yields are therefore struck **about 11–14% above Baldwin's $75 mid-cycle** (ASSUMED).

**Guest claims.**

| Claim | Status |
|---|---|
| Roughly net-debt-free by year-end | VERIFIED-trending: C$6.34B (YE25) → C$1.75B (Q3) ex-leases [S13] |
| Surplus FCF to buybacks | VERIFIED: C$750M/month from Oct; C$5.5B 2026 [S13] |
| Downstream profitable at any oil price | ASSUMED |
| Long-life, low-decline reserves | ASSUMED (oil-sands nature) |
| Global depletion "a Brazil plus a Norway every year"; energy beats gold as inflation hedge | UNVERIFIED / ASSUMED |

**Risks.**
- Oil price is the dominant driver (the stock is +59% in 1y).
- Carbon and policy risk in Canada.
- Turnaround durability.

**Verdict: WATCH** (Cheap at spot, Fair at mid-cycle × Medium). Gate: ≥10% FCF yield on a $75 WTI model (not built here; ASSUMED), or price ≤C$80. Overlap: energy-cycle exposure via EFX.TO (ASSUMED).

### 2.7 Canadian Natural Resources — CNQ (TSX/NYSE) — medium depth
**Business.** Canada's largest oil and gas producer: oil sands mining and upgrading, thermal, conventional and international operations. Reports in CAD.

**Valuation (CAD; Q3 2026 interim report) [S14].**
- **Market cap:** 67.00 × 2,045.5M = **C$137.0B**.
- **Net debt:** **C$12.1B**, below the C$13B target. It matches yf total debt C$16.63B − cash C$4.52B; whether leases are inside is UNVERIFIED.
- **EV:** **C$149.1B**.
- **EBITDA:** TTM normalized EBITDA C$23.4B (yf; Q4-25 GAAP includes the AOSP swap gain) → **EV/EBITDA 6.4×**.
- **Earnings:** TTM adjusted net earnings = Q4-25 C$1,711M [S17] + 9M-26 C$10,441M [S14] = C$12.15B → C$5.94/share → **P/E 11.3×**. GAAP 9.7× includes the gain.
- **Funds flow:** TTM adjusted funds flow C$20.5B → P/AFF 6.7×.
- **FCF:** TTM OCF C$20.9B − capex C$7.8B = C$13.1B → **FCF yield 9.5%**.
- **Dividend:** C$2.50 annualized → **3.7%**, 26 consecutive years of increases [S14].
- **Comparison:** own GAAP P/E 6.4× → 14.1× → 8.7× (2022/24/25) [S20]. Peers as in SU.

**Quality.**
- **Assets:** long-life, low-decline [S14].
- **Production:** 1.652M BOE/d in Q3 [S14].
- **Capital returns:** 100% of FCF now targeted to buybacks, C$800M/month in Nov–Dec [S14].
- **Q3 returns:** C$2.9B direct, plus C$2.4B through debt reduction [S14].

**Guest claims.**

| Claim | Status |
|---|---|
| Long-life, low-decline | VERIFIED (company language) [S14] |
| Attractive at $75 | ASSUMED; at Q3's US$85.68 WTI the business generated 9.5% FCF |

**Risks.**
- Oil price.
- WCS differential: US$13.86 in Q3 [S14].
- Egress and policy.

**Verdict: WATCH** (Fair-to-cheap × High within energy). Gate: ≤C$58 (≈10× TTM adj EPS), or ≥10% FCF yield on a $75 model. SU and CNQ are substitutes; owning both doubles the oil beta (ASSUMED).

### 2.8 TMX Group — X (TSX) — short card
**Business.** Operator of the TSX, TSXV, Montréal Exchange and CDS/CDCC clearing, plus TMX Trayport, VettaFi indices and data. Reports in CAD.
- Recent acquisitions: Cboe Australia (renamed TMX Australia Exchange) and RAFI Indices, for US$635.2M (C$883.1M) in Jul/Aug-2026; Verity in Oct-2025 [S18].

**Valuation.**
- **Market cap:** 63.29 × 275.2M = **C$17.4B**.
- **Net debt:** total debt C$2.86B (incl. ~C$0.1B leases) − cash C$0.34B ≈ **C$2.5B** [S20].
- **Earnings:** TTM adj diluted EPS = Q4-25 0.60 [S19] + 9M-26 1.91 [S18] = **2.51 → P/E 25.2×**. GAAP 2025 EPS 1.49 → ~42× [S19].
- **FCF:** TTM OCF C$808M − capex C$108M → **C$700M → 4.0% yield** [S20].
- **Own history:** adj P/E 25.2× (YE24) and 24.1× (YE25) — ASSUMED from adj EPS 1.70 / 2.13 [S19].
- **Peers' fwd P/E:** ICE 19.7×, CME 24.1×, NDAQ 23.4× (SECONDARY [S21]).
- **Excluded:** yfinance EBITDA, because it includes clearing interest and exceeds revenue.

**Quality.** High: Q3 revenue +17% (+11% organic); 9M adj EPS +25% [S18]. Negative tangible BV after acquisitions [S20].

**Guest claim.** It was a 2022 "capital-lighter defensive growth" buy. It is +71.7% since the 2024-07-02 Guardian PDF vs XIC +71.3% [S15][S20].

**Verdict: WATCH** (Expensive × High). Gate: ≤20× adj EPS (≈C$50). No overlap.

### 2.9 Loblaw — L (TSX), the ASR "Labatt"
Resolution is in the header above. Loblaw is a past (2022) buy, not a current pick.
- **Price and multiples:** C$71.27; trailing P/E 32×; fwd 25×; P/B 7.1× (SECONDARY [S20]).
- **Own history:** P/E rose from ≈19× (YE22) to ≈27× (YE25) (ASSUMED, from yf).
- **Since the July-2024 PDF:** +82.6% vs XIC +71.3%.

No further work: expensive for a value screen (ASSUMED).

### 2.10 Shopify — SHOP (reference only)
Covered by another agent's deep-dive file. Baldwin's claims:
- the core strategy bought a 2–2.5% weight in early 2026 during the AI-disruption selloff;
- growth is "2× the rate at half the size" (>30%);
- FCF is higher under the new CFO.

**Hooman already holds SHOP.TO**, so it is a direct overlap.

---

## 3. Guest track record — Sam Baldwin

**Credentials.**
- **Role:** Senior PM and Co-Head of Canadian Equities, **Guardian Capital LP** (VERIFIED via guardiancapital.com team page, per batch3.md).
- **Career:** joined Guardian in 2007 on the quantitative global equity team [S16].
- **Strategies:** co-manages Guardian Canadian (Core) Equity with Ted Macklin since 2022. He helped create the Guardian Canadian Focused Equity strategy in 2014 (batch3.md).
- **Ownership:** parent **Guardian Capital Group was taken private by Desjardins** (Desjardins Global Asset Management), closing **2026-03-23**. The deal was C$1.67B at C$68.00/share, and the combined business has ~C$280B AUM/AUA (VERIFIED [S22][S23]).
- **Registration:** Guardian Capital LP's OSC/CSA registration was **not** checked in the CSA National Registration Search (UNVERIFIED). It can be checked at https://info.securities-administrators.ca/nrsmobile/nrssearch.aspx.

**Fund performance.** Guardian Canadian Focused Equity Fund Series F (GCG692), per the Globe fund page as of ~2026-11-20 (SECONDARY [S24]):
- **AUM:** C$190M (C$115M in Apr-2025 [S16]).
- **Fund returns vs XIC** (fund is net of fees; XIC is an ETF total-return proxy to 2026-11-20 from yfinance [S20], `xic_cagr.py`):

| Horizon | Fund | XIC |
|---|---|---|
| 1-yr | 11.20% | 13.50% |
| 3-yr compound | 27.29% | 21.08% |
| 5-yr compound | 18.02% | 11.86% |

- **2024 claim:** "+38.2% vs index 21.7%" in 2024 (Globe interview claim, SECONDARY [S16]).
- **ETF series GCFE.TO** (yfinance adjusted, [S20]):

| From | GCFE.TO | XIC |
|---|---|---|
| 2024-07-02 | +86.0% | +71.3% |
| 2025-01-02 | +42.8% | +49.0% |
| 2026-01-02 | +14.2% | +13.4% |

  The mapping of GCFE to the Focused strategy is ASSUMED.

**Dated pick sets.** Close on the first trading day ≥ the date → 2026-12-04 close, yfinance auto-adjusted total-return proxy, equal-weighted (illustrative), vs XIC.TO over identical dates (`track_record.py`, [S20]). No BNN "Market Call" top-pick pages were found, and this is his only In the Money appearance, so firm and press calls are used.

| Date | Source | Picks → return | EW basket | XIC.TO | Excess |
|---|---|---|---|---|---|
| 2024-07-02 | Guardian PDF "Conviction over convention" — fund-holding examples [S15] | MDA +236.8%, MFI +56.7% | +146.7% | +71.3% | **+75.4 pts** |
| 2024-07-02 | Same PDF — illustrative "defensive alternatives" (not explicit buys) [S15] | X +71.7%, FFH +79.6%, L +82.6%, EFN −12.9%, CCL.B +55.0% | +55.2% | +71.3% | **−16.1 pts** |
| 2025-04-22 | Globe/ROB interview, recent buys [S16] | ATD +18.3%, BYD (Boyd) −46.7%, TSU −10.0% | −12.8% | +51.4% | **−64.2 pts** |
| 2026-11-19 | In the Money Pro Picks (only ~2 weeks) | GIB.A +8.6%, BN +9.9%, FFH +3.4% | +7.3% | +4.3% | +2.9 pts (noise) |

**One-line read (ASSUMED).** The record is mixed. The strategy has outperformed XIC over 3 and 5 years, and the 2024 MDA call was a big winner. But his publicly named 2024–25 buys lagged XIC badly: Boyd −47%, EFN −13%, the April-2025 basket −64 pts. Recent 1-yr fund returns trail the index. Treat his picks as idea sources, not signals.

**Conflicts.**
- Guardian sponsors In the Money.
- His funds own all named picks (talking his book).
- He is not a director or insider of any pick (no evidence found; ASSUMED).
- AdvisorAnalyst Guardian pieces [S25][S26] are sponsored "in collaboration with Guardian".
- The host owns FFH.
- Guardian's broader 13F entity shows ~US$4.2B and 182 holdings at Q3-2026 (SECONDARY). It is not the same book as the Focused fund.

---

## 4. Sources (all accessed 2026-12-04/05)
- [S1] CGI FY2026 Q4 press release (EX-99.3, 2026-11-10): https://www.sec.gov/Archives/edgar/data/1061574/000106157426000020/cgi-fy26_q4xpressrelease.htm
- [S2] Brookfield Corporation Q3 2026 press release: https://bn.brookfield.com/sites/brookfield-bn-v2/files/Brookfield-BN-IR-V2/2026/Q3/2026-q3-bn-press-release.pdf
- [S3] BWS 6-K on the 2026-12-01 reorganization (Stocktitan summary): https://www.stocktitan.net/sec-filings/BNT/6-k-brookfield-wealth-solutions-ltd-current-report-foreign-issuer-dcfa00067dab.html
- [S4] Stockwatch — TSX bulletin, new BN listed from 2026-12-03: https://www.stockwatch.com/News/Item/Z-C!BNT-3890070/C/BNT
- [S5] Fairfax Q3 2026 press release (2026-11-03): https://www.fairfax.ca/wp-content/uploads/2026/11/11_November03_2026-PRFFH-2026-Q3-Press-Release-32jhK2t19D.pdf
- [S6] Fairfax Q4/FY2025 press release (2026-02-19): https://www.fairfax.ca/wp-content/uploads/2026/02/02_February_19_2026-FFH-2025-Q4-Press-Release-Final.pdf
- [S7] Fairfax Q3 2022 press release: https://www.sec.gov/Archives/edgar/data/915191/000091519122000010/ffh-2022q3pressrelease.htm
- [S8] MDA Space Q3 2026 press release: https://filecache.investorroom.com/mr5ircnw_mda/753/MDA_Space_Ltd-Q3_2026-Press_Release.pdf
- [S9] MDA 6-K (CLS offer + US$819M bought deal), Stocktitan summary: https://www.stocktitan.net/sec-filings/MDA/6-k-mda-space-ltd-current-report-foreign-issuer-565c6f800b82.html
- [S10] MDA — Blue Canyon Technologies agreement (2026-06-19): https://mda-en.investorroom.com/2026-06-19-MDA-Space-announces-definitive-agreement-to-acquire-US-based-Blue-Canyon-Technologies-LLC?submitted=1
- [S11] Element Fleet Q3 2026 press release: https://www.elementfleet.com/assets/latest/3sbzc7ETJnPXDM2hDN1VDF/EFN_-_Q3_2026_-_Press_Release_vF.pdf
- [S12] Element Fleet Q3 2026 call summary/transcript (SECONDARY): https://www.marketbeat.com/earnings/reports/2026-11-3-element-fleet-management-corp-efnto-stock/ and https://www.alphaspread.com/security/otc/eleef/earnings-calls/q3-2026
- [S13] Suncor Q3 2026 news release (EX-99.1): https://www.sec.gov/Archives/edgar/data/311337/000110465926122236/su-ex99d1.htm
- [S14] Canadian Natural Q3 2026 interim report: https://www.cnrl.com/wp-content/uploads/2026/11/26-Q3-Interim-Report.pdf
- [S15] Guardian Capital, "Conviction over convention in Canadian Equities" (July 2024): https://www.guardiancapital.com/investmentsolutions/wp-content/uploads/2024/07/Guardian_Conviction-over-convention-in-Canadian-Equities_July2024.pdf
- [S16] Globe and Mail/ROB interview (Shirley Won, 2025-04-22), via syndicated copy: https://ourcommunitynow.com/P/guardian-capitals-sam-baldwin-outperforms-by-pursuing-asymmetric-opportunities
- [S17] Canadian Natural Q4/FY2025 results: https://www.sec.gov/Archives/edgar/data/1017413/000101741326000006/a12312025q4pressrelease.htm
- [S18] TMX Group Q3 2026 results: https://investors.tmx.com/English/News--Events/news/news-details/2026/TMX-Group-Limited-Reports-Results-for-the-Third-Quarter-of-2026/default.aspx
- [S19] TMX Group Q4/YE2025 press release: https://s21.q4cdn.com/671813756/files/doc_financials/2025/q4/02_05_2026-TMX-Group-Limited-Q4-2025-Earnings-English-FINAL.pdf
- [S20] Yahoo Finance via yfinance (prices to 2026-12-04, statements, FX, WTI `CL=F`), pulled 2026-12-05, saved in `data/deep_dives/baldwin/` (`yf_raw_latest.json`, `track_prices.csv`, `track_record.json`, `context.json`, `fx_hist.json`); quote pages e.g. https://finance.yahoo.com/quote/GIB-A.TO
- [S21] Peer multiples, yfinance `.info` 2026-12-04 (ACN, CTSH, CAP.PA, KKR, BX, BAM, MKL, WRB, ICE, CME, NDAQ, CVE.TO, IMO.TO), in `context.json`; e.g. https://finance.yahoo.com/quote/ACN
- [S22] Desjardins — closing of the Guardian Capital Group acquisition (2026-03-23): https://www.desjardins.com/en/news/desjardins-finalizes-acquisition-guardian-capital-group-limited.html
- [S23] Guardian Capital Group — completion of the take-private by DGAM: https://www.guardiancapital.com/investmentsolutions/wp-content/uploads/2026/03/GCGL-announces-completion-of-take-private-transaction-by-DGAM.pdf
- [S24] Globe and Mail fund page, Guardian Canadian Focused Equity Fund Series F (GCG692.CF): https://www.theglobeandmail.com/investing/markets/funds/GCG692.CF/fundamentals/
- [S25] AdvisorAnalyst, "Coiled Springs Beneath a Bank-Led TSX" (2026-11-26, Guardian-sponsored): https://advisoranalyst.com/2026/11/26/coiled-springs-beneath-a-bank-led-tsx.html/
- [S26] AdvisorAnalyst, "Uncovering Coiled Springs" (2025-08-10, Guardian-sponsored): https://advisoranalyst.com/2025/08/10/uncovering-coiled-springs-why-guardians-sam-baldwin-thinks-canadian-equities-are-ready-to-pop.html/
- [S27] In the Money Pro Pick page: https://inthemoneypod.com/propick/sam-baldwin-3-underappreciated-tsx-stocks/
- [S28] Episodes: https://www.youtube.com/watch?v=-cIoCstbD3k and https://www.youtube.com/watch?v=7hrIfaKxeMM (transcript `data/transcripts/7hrIfaKxeMM.txt`)
