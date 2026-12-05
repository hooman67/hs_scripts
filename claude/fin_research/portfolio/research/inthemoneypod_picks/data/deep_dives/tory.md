# Jeff Tory (Pembroke Management) — In the Money picks deep dive

Research only; **not financial advice**; nothing here is a trade instruction. Prepared 2026-12-04/05 for Hooman
(Canadian citizen, California resident, quality-first value framing). Spec:
`/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/DEEP_DIVE_SPEC.md`.

- **Episodes:** "The Death of Canadian Small Caps: What Happens Next?" https://www.youtube.com/watch?v=wgdY09Rd-0A and
  "Pro Picks: 3 Canadian Small Caps…" https://www.youtube.com/watch?v=ClQGxolFFdw, both published 2026-11-12. Recording
  was probably late October 2026 (ASSUMED; see the extraction in `data/picks/batch4.md`).
- **Prices:** all prices are 2026-12-04 TSX/TSXV closes from yfinance (SECONDARY). Amounts are CAD unless marked.
- **Confidence tags:** VERIFIED means checked against an issuer primary document. SECONDARY means yfinance or a
  news mirror. ASSUMED means my judgment or arithmetic on stated inputs. UNVERIFIED means no source was found.
- **Raw pulls and scripts:** `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/tory/`.

**Coverage.**
- Full treatment: RAY (Stingray), AGF.B, WI, EQB, CAE and CGX.
- Short update cards: VNP, FTG and CGY. Hooman already holds these, and they were covered in Build Canada
  (`/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/build_canada/SUMMARY.md`).
- FFH is covered by the Baldwin deep dive (`.../deep_dives/baldwin.md`) and is only referenced here.

## Comparison

| Company / ticker | Price (2026-12-04) | Valuation screen (one currency) | Quality | Guest-claim check | Verdict + gate |
|---|---|---|---|---|---|
| **Stingray Group — RAY (TSX)**. Yahoo symbol is `RAY.TO`; the old RAY.A/RAY.B tickers no longer exist. | C$18.30 | Mkt cap ≈C$1,228M; net debt C$529M (ex-leases); EV ≈C$1,757M; 9.0× LTM adj. EBITDA (C$195.6M); 7.9× pro forma (C$221.2M); fwd P/E 7.9× (SECONDARY). FCF yield: 10.3% on the issuer "adj. FCF", ~5.7% conventional after interest and leases. | **Medium.** 34% adj. EBITDA margin; growth is mostly from acquisitions; net debt / PF EBITDA 2.4×; tangible book −C$540M; IFRS EPS negative TTM. | "6× 2028 EBITDA" = ASSUMED forecast (needs ~C$290M EBITDA). "15% FCF yield" = **REVISE** (trailing 10.3% adj. / 5.7% conventional). "40% insiders" = **REVISE/UNVERIFIED** (yfinance 14.9%). | **WATCH.** Gate: *either* reported (not pro forma) LTM adj. EBITDA ≥C$221M with net debt/EBITDA ≤2.2× (2027 synergy proof), *or* price ≤≈C$14 (≈7.5× current LTM adj. EBITDA). |
| **AGF Management — AGF.B (TSX)**. Yahoo symbol `AGF-B.TO`. | C$14.58 | Mkt cap C$922M; P/E 6.85× (LTM IFRS EPS $2.13); P/B 0.74×; issuer FCF C$142.7M → **15.5%** yield (conventional OCF−capex C$117.5M → 12.7%, SECONDARY). EV ex-investments / LTM adj. EBITDA ≈2.6–3.2×. | **Medium.** ROE ≈11%; dividend 3.7%; LTM buybacks C$46M; fee-rate compression of 2–3 bps guided; alternatives (ACP) earnings are lumpy; goodwill + intangibles C$1.05B. | "C$430M investments" **REVISE** (C$414.9M). "No debt" **REVISE** (C$79.9M drawn; roughly net-cash neutral). "~C$140M FCF" **VERIFIED** (issuer definition). "Ops at ~3× EBITDA" = plausible look-through (ASSUMED). "Guardian at ~11×" **UNVERIFIED**. | **SHORTLIST (research).** Cheap × Medium. Gate: price ≤≈C$16 (≈7.5× LTM adj. EPS) **and** Q4 FY26 results (expected late Jan 2027, ASSUMED) show stable AUM, fee-rate cut ≤3 bps and LTM FCF ≥C$120M. |
| **Western Investment Co. of Canada — WI (TSXV)**. Yahoo symbol `WI.V`. | C$1.33 | Pro forma ≈222.9M shares → mkt cap ≈C$296M (yfinance's C$222M is stale). Pro forma equity ≈C$130M (ASSUMED) → **P/B ≈2.3×**, vs FFH 1.46× and TSU 1.48× (SECONDARY). Fortress rolling 12-month combined ratio 89.1%. | **Unproven / Low-Medium.** Micro-cap. Earnings are dominated by a C$15.4M gain on the GlassMasters sale. The Fortress insurance unit's gross written premiums (GWP) were C$15.8M (−6%). Operators are high-calibre (Tannas, Rivett). | "C$50M cash" ≈**VERIFIED** (≈C$50.8M at holdco, derived). "Raised another ~C$50M" **VERIFIED** (C$55.9M gross). Host "up 65% YTD" **REVISE** (+94% YE25→Nov 12). Host "<C$200M mkt cap" **REVISE**. | **SPECIAL SITUATION.** Not cheap on book. Gate: Canadian Farm / Stockmens close (Q1 2027) plus one post-close quarter showing consolidated ROE ≥10% ex-gains; or price ≤≈1.5× pro forma book (≈C$0.85–0.90). |
| **EQB Inc. — EQB (TSX)** | C$116.58 | P/B 1.35×; P/TBV 1.76× (TBV/share ≈$66.12); P/E 12.4× FY26 adj. EPS ($9.37); 9.1× fwd (SECONDARY). Reported EPS only $0.82 because of acquisition charges. | **Medium.** FY adj. ROE 11.3% (Q4 13.2%); CET1 13.5%. PC Financial integration: C$21M of C$30M synergies done. Gross impaired loans fell 6% q/q (first drop in 10 quarters). Loblaw owns ~19.9%. | "P/E understates (not pro forma PC Financial)" **VERIFIED directionally**. Host "~13× P/E" ≈ consistent with 12.4× adj. Host "+72% Jan→July peak" **REVISE** (+44% from the YE25 close). | **WATCH.** Fair × Medium. Gate: P/TBV ≤1.4× (≈C$93) **or** two quarters of adj. ROE ≥13% with impaired loans falling. EQB is a podcast sponsor. |
| **CAE Inc. — CAE (TSX/NYSE)** | C$41.03 | Mkt cap C$13.1B; net debt C$2.53B (issuer; leases likely included, ASSUMED); EV ≈C$15.6B → **13.3× LTM adj. EBITDA**; P/E ≈31× FY27 guidance midpoint ($1.315); trailing reported 48.8×; OCF−capex C$750M → 5.7%. | **Medium.** Adj. ROIC 7.7%; backlog C$19.6B. Defense margin is rising (13.6%) and Civil is falling (15.9% vs 18.5%). C$175M restructuring. | "Reasonably valued" **REVISE**: not cheap on a value lens. "Activist + new CEO cutting capacity" **VERIFIED** (restructuring line items). | **PASS** (for this lens). Revisit if adj. ROIC >10% or price ≤≈C$32 (≈11× LTM adj. EBITDA). |
| **Cineplex — CGX (TSX)** | C$14.45 | Mkt cap C$910M; net debt ex-leases ≈C$613M (lease liabilities another C$1.0B); EV ex-leases ≈C$1.52B → 10.1× LTM adj. EBITDAaL (C$150.7M); issuer adj. FCF C$79.0M → 8.7%. | **Low.** Shareholders' equity is negative (−C$69M); lease-heavy; cyclical box office. Q3 was a record (attendance +23%). | "~80% Canadian share" **UNVERIFIED**. "FCF will pay down debt" consistent with the adj. FCF above (ASSUMED). Leverage definitions conflict (issuer "within 2.5–3.0×" vs my ≈4.1×). | **SPECIAL SITUATION (strategic review / possible sale).** Not a quality-first candidate. Tory does not own it; management are his friends. |
| **5N Plus — VNP (TSX)** *(held: 80 sh @ C$26.56)* | C$35.58 (+29% vs C$27.52 on Oct 20) | US$: EV ≈US$2.27B (net debt US$32.4M) / LTM adj. EBITDA ≈US$105.3M → **≈21.6×** (was 17.3× in Build Canada). Fwd P/E 27.7× (SECONDARY). | Q3 revenue +30%, adj. EBITDA +7%; adj. gross margin fell to 31.4% (from 36.9%); LTM OCF−capex negative (−US$25.8M, capacity build). | Tory: "multi-year compounder", sell-off driven by space-ETF flows (ASSUMED). Pembroke fund holds 5.4% (conflict). | **No add.** About 60% above the Build Canada review range (C$19.01–22.24). Hold/trim decisions are outside this scope. |
| **Firan Technology — FTG (TSX)** *(held: 100 sh, avg ≈C$33.64)* | C$35.29 (+6.6% vs C$33.11) | No new quarter: EV ≈C$884M / TTM adj. EBITDA C$40.8M → **≈21.7×** (was 20.3×). | Unchanged from Build Canada; insiders ≈31% (SECONDARY). | Bourne "15% hurdle; owns 11%; another family 29%" **UNVERIFIED** (proxy circular not checked). | **No add.** About 35% above the review range (C$22.84–26.09). |
| **Calian — CGY (TSX)** *(held: 36 sh)* | C$80.13 (−3.7% vs C$83.25) | FY26 continuing operations: EV ≈C$1,021M (net debt C$96.95M ex-leases) / adj. EBITDA C$88.8M → **11.5×** (Build Canada 10.5× used C$100.5M *including* the since-divested US IT business). P/E 20.0× FY26 adj. diluted EPS $4.00. Operating FCF C$66.9M → 7.2%. | Revenue +14% (+9% organic); margin 11.3%; record backlog C$1.7B; Q4 adj. EBITDA −26%. | Only mentioned (defense exposure). Pembroke fund holds 3.3–4.6% (conflict). | **No add.** Above the review range. Re-based at 8–9× continuing EBITDA it would be ≈C$53–61 (ASSUMED). |
| **Fairfax — FFH (TSX)** | C$2,768.82 | See the Baldwin deep dive. | — | "$14 in 1990 → ~$2,500, ~20%/yr" **REVISE**: price-only CAGR to today's C$2,769 is **≈15.4%/yr** (1990 entry price UNVERIFIED). | Reference only. |

**Bottom line (ASSUMED judgment):**
- **AGF.B** is the only name that passes "cheap + decent quality" on trailing primary numbers.
- **Stingray** is cheap on adjusted metrics, but its quality is lower than the pitch implies: leverage, negative tangible book, and adjusted-FCF add-backs.
- **WI** is a bet on its operators, not a value stock.
- **EQB** is fair value. **CAE** is not cheap. **CGX** is an event-driven situation.
- Tory adds no new valuation support for the three names Hooman already holds, and all three remain above their Build Canada review ranges.

---

## Company evidence

### 1. Stingray Group — RAY (TSX)

**Business and ticker.**
- Montreal-based B2B curated-music and audio/video distributor. Lines include cable music channels, FAST channels on connected TVs, in-store music, and radio (about 100 Canadian stations).
- Bought TuneIn, a global streaming-audio platform; US revenue grew 110% to C$109M in Q2 FY27.
- **Ticker trap:** RAY.A and RAY.B were merged into one TSX ticker, "RAY" (CUSIP 86084H407), on 2026-02-13 (VERIFIED: https://corporate.stingray.com/financial-information/tsx-under-a-single-ticker/).
  - The show notes still say "RAY.A". Yahoo `RAY-A.TO` returns 404; use `RAY.TO`.
  - The single ticker trades alongside unlisted multiple-voting shares (≈19% of equity, derived from yfinance share counts: 54.2M listed vs ≈67.1M implied total; ASSUMED).

**Valuation.** Q2 FY27, quarter ended 2026-09-30 (VERIFIED: https://corporate.stingray.com/wp-content/uploads/2026/11/Stingray-PR-Q2-2027-vFINAL.pdf). FY26 annual figures from https://corporate.stingray.com/wp-content/uploads/2026/06/ray-q4-2026-stingray-report-communique-en.pdf.

| Item | Value | Tag |
|---|---|---|
| Q2 revenue / adj. EBITDA / margin | C$171.4M (+51.3%) / C$58.3M / 34.0% | VERIFIED |
| Q2 net income / diluted EPS / adj. EPS | C$16.2M / $0.24 / $0.51 | VERIFIED |
| LTM adj. EBITDA; pro forma (TuneIn full year + synergies) | C$195.6M; C$221.2M | VERIFIED (issuer-adjusted) |
| Net debt excluding leases; leases | C$529.2M; ≈C$22.2M | VERIFIED |
| Net debt / PF EBITDA | 2.39× | VERIFIED |
| Market cap (≈67.1M shares) | ≈C$1,228M | SECONDARY |
| EV (ex-leases) / LTM adj. EBITDA / PF EBITDA | ≈C$1,757M / **9.0×** / **7.9×** (lease-inclusive 9.1×) | ASSUMED arithmetic |
| LTM issuer adj. FCF (102.1 + 71.5 − 47.2) | C$126.4M → **10.3%** yield | VERIFIED inputs |
| LTM conventional FCF to equity: OCF C$122.3M − capex C$18.9M − interest paid C$28.9M − lease principal C$5.0M | ≈C$69.5M → **≈5.7%** | ASSUMED arithmetic |
| Fwd P/E (consensus EPS $2.31, 7 analysts); trailing IFRS EPS | 7.9×; −$0.50 | SECONDARY |
| P/B; tangible book | 5.7×; ≈−C$540M (goodwill + intangibles C$755M) | SECONDARY |
| Dividend; NCIB | $0.10/quarter (raised); up to 4.4M shares | VERIFIED |
| 5-yr adjusted price range | C$3.50 (2022-11-09) → C$18.67 (2026-12-02); +219% over 5 years | SECONDARY |

- The gap between adjusted FCF (C$126M) and conventional FCF (C$70M) comes from three things:
  - Stingray classifies interest paid outside operating cash flow.
  - Lease principal.
  - Adjusted FCF adds back acquisition and restructuring costs (C$25.1M in H1 FY27) and working-capital swings.
- This gap is the central valuation question.

**Peers (SECONDARY, yfinance).**
- SiriusXM: 8.1× EV/EBITDA, 10.5× forward P/E.
- iHeartMedia and Corus: distressed, with negative equity.
- On EBITDA, Stingray trades in line with SiriusXM rather than at a discount. It is cheaper only on forward EPS, which depends on synergies.

**Quality.**
- Positives: a high adjusted margin and B2B contracts (cable operators; an Amazon revenue share per Tory, UNVERIFIED).
- Negatives:
  - Growth is mostly acquired; organic growth is not separated in this summary.
  - IFRS earnings are negative TTM (acquisition costs, amortization).
  - Return on equity is −13.6% (SECONDARY).
  - Leverage rose to fund TuneIn and buybacks, which Tory acknowledged.
  - Radio is structurally declining.
- Governance: CEO Eric Boyko and the multiple-voting shareholders control the company.

**Guest-claim check.**
- **"Trading at ~6× 2028 EBITDA with a 15% FCF yield."**
  - In the transcript (ClQGxolFFdw 09:23) this line is said about Stingray. The inthemoneypod.com show notes attribute it to AGF.
  - For Stingray: 6× 2028 implies 2028 EBITDA of ≈C$290M, +31% over pro forma LTM. That is an **ASSUMED forecast**.
  - The 15% FCF yield is **REVISE**: trailing is 10.3% adjusted or ≈5.7% conventional. 15% would need FCF of about C$185M.
- **"40% inside ownership."** **REVISE/UNVERIFIED.**
  - yfinance shows 14.9% insiders. Multiple-voting shares are ≈19% of equity.
  - The 40% figure may refer to voting power; not verified against the management information circular.
- **"Last quarter a little squishy."** Q1 FY27 was not re-checked. Q2 grew strongly, but mostly through acquisition (ASSUMED).
- **"Pembroke is buying"** — a disclosure, flagged as a conflict.
- **Host: "doubled/tripled in 5 years, near record high"** — **VERIFIED** (+219% over 5 years; the 52-week high was set 2026-12-02).

**Red team.**
- The cheapness relies on adjusted add-backs and pro forma synergies.
- Equity holders sit behind C$529M of debt plus a negative tangible book.
- An ad-market slowdown would hit programmatic and radio revenue first.
- **Would change the verdict:** reported LTM adj. EBITDA ≥C$221M with leverage under 2.2×, *and* a conventional FCF yield ≥8%.

**Verdict.** Cheap (adjusted) / Fair (conventional) × Medium quality → **WATCH**, with the gate in the table. No overlap with Hooman's holdings.

### 2. AGF Management — AGF.B (TSX)

**Business.**
- Toronto-based mutual-fund and ETF manager with C$74.2B of AUM plus fee-earning assets.
- AGF Capital Partners (ACP) is its private and alternatives arm. ACP holds 50% of New Holland Capital, with options to increase the stake.
- Controlled by the Goldring family through voting shares; the B shares are non-voting (ASSUMED class structure, standard for AGF.B).

**Valuation.** Q3 FY26, quarter ended 2026-08-31 (SECONDARY GlobeNewswire mirror: https://www.finanznachrichten.de/nachrichten-2026-09/69654888-...). Q4 FY25 from https://markets.financialcontent.com/prnews/article/gnwcq-2026-1-27-agf-management-limited-reports-fourth-quarter-and-fiscal-year-2025-financial-results. agf.com blocks automated downloads.

| Item | Value | Tag |
|---|---|---|
| Q3 adj. EBITDA / adj. EPS / IFRS EPS / issuer FCF | C$48.8M / $0.49 / $0.48 / C$38.9M | SECONDARY (issuer PR mirror) |
| LTM adj. EBITDA / adj. EPS / IFRS EPS / issuer FCF | C$195.5M / $2.12 / $2.13 / C$142.7M | ASSUMED sum of quarters |
| Market cap (63.19M shares) | C$922M | SECONDARY |
| P/E (IFRS LTM); fwd P/E | **6.85×**; 6.7× | ASSUMED / SECONDARY |
| Book value/share; P/B; tangible book | ≈$19.6; **0.74×**; C$206M | SECONDARY (balance sheet 2026-08-31) |
| Long-term investments (ACP) | C$414.9M (≈45% of market cap) | SECONDARY |
| Debt / leases / cash + short-term investments | C$79.9M / C$79.8M / C$69.1M | SECONDARY |
| EV ex-leases; EV / LTM adj. EBITDA | ≈C$933M; 4.8× | ASSUMED |
| (EV − investments) / LTM adj. EBITDA; / adj. EBITDA ex-ACP (≈C$160–170M, ASSUMED) | ≈2.6×; ≈3.0–3.2× | ASSUMED |
| FCF yield: issuer; conventional OCF−capex (C$117.5M) | **15.5%**; 12.7% | ASSUMED / SECONDARY |
| ROE; dividend; LTM buybacks | ≈11.4%; $0.54 (3.7%); C$45.8M | SECONDARY |
| 5-yr adjusted range | C$4.62 (2022-09-27) → C$23.67 (2026-08-07); +134% over 5 years | SECONDARY |

**Peers (SECONDARY).**
- IGM Financial: 14.9× P/E, 2.0× P/B, ROE 15%.
- Fiera Capital: 10.8× P/E, 0.93× P/B. Its yfinance forward P/E of 2.4× is clearly bad data.
- CI Financial is no longer quoted on Yahoo (`CIX.TO` 404); likely taken private, UNVERIFIED.
- AGF trades at about half of IGM's multiples.

**Quality.**
- Positives:
  - Mid-teens returns on adjusted figures, and steady buybacks (~5% of market cap a year).
  - Fund performance improved (Tory; UNVERIFIED here).
- Negatives:
  - Fee-rate compression: management guides 2–3 bps lower.
  - ACP revenue is lumpy. Q2 included a one-time C$14.7M NHC transaction gain, which drove the Q3 sell-off (SECONDARY: https://www.ainvest.com/news/agf-beat-fell-10-story-2609/).
  - Intangible-heavy balance sheet (C$1.05B goodwill and intangibles; tangible book only C$206M).

**Guest-claim check.**
- **"C$430M investment portfolio."** **REVISE** → C$414.9M carrying value.
- **"Fully liquid in 2 years."** **UNVERIFIED** (no primary schedule found).
- **"No debt."** **REVISE** → C$79.9M drawn long-term debt, roughly offset by C$69.1M of cash.
- **"~C$140M FCF/yr."** **VERIFIED** (LTM issuer FCF C$142.7M; FY25 C$117.6M).
- **"Operating business at ~3× EBITDA."** Arithmetic plausible: ≈2.6–3.2× (ASSUMED).
- **"Guardian Capital bought at ~11×."** **UNVERIFIED**. Guardian Capital is also a podcast sponsor.
- **Host: "$24 → $15."** **VERIFIED** (2026-08-07 close C$23.88 → 2026-11-20 low C$14.17, unadjusted).

**Red team.**
- Active-management outflows are secular.
- A bear market would cut AUM and fees, and the ACP marks, at the same time.
- A family-controlled board limits catalysts.
- "Cheap" has persisted for years: the stock was C$4.62 in 2022.

**Verdict.** Cheap × Medium → **SHORTLIST (research)**, with the gate in the table. No overlap with Hooman's holdings. Tory calls himself an AGF "fanboy."

### 3. Western Investment Company of Canada — WI (TSXV)

**Business.**
- Alberta-based insurance holding company. It owns 100% of Fortress Insurance (P&C), consolidated after the November 2024 C$30M raise.
- Agreed acquisitions:
  - Canadian Farm Insurance and Stockmens Insurance for C$52.5M (C$42.3M + C$10.2M), closing Q1 2027 subject to Alberta approval. The sellers guarantee C$7.0M a year of pre-tax earnings for two years, implying ≈7.5× pre-tax.
  - About 30% of Attorneys Title Guaranty Fund for US$250k.
- VERIFIED: https://westerninvest.ca/western-to-acquire-cfi-stockmens-insurance-private-placement-50-million/

**Valuation.**
- Placement closed 2026-11-03: 55,865,500 shares at $1.00 (net ≈C$53.8M). Four insiders bought 2.425M shares (VERIFIED: https://westerninvest.ca/western-raises-gross-proceeds-of-over-55-8-million/).
- Shares ≈167.06M + 55.87M ≈ 222.9M → market cap ≈**C$296.5M** (ASSUMED). The seller (NBI) may take up to 9.8M more shares at $1.07.
- Q3 2026 (SECONDARY mirror, finanznachrichten 2026-11-24):
  - Q3 net loss C$1.1M. Nine-month net income C$11.9M, including the C$15.4M GlassMasters sale gain, so ex-gain earnings were negative.
  - Fortress: GWP C$15.8M (−6%); rolling 12-month combined ratio 89.1%; investment portfolio C$34.9M.
  - June 30 consolidated cash C$85.7M; equity C$77.2M.
- Pro forma equity ≈C$130M → **P/B ≈2.3×** (ASSUMED).
- Peers (SECONDARY): FFH 1.46×, Trisura 1.48×, Definity 2.11×.
- 5-yr range C$0.30 (2023-04) → C$1.47 (2026-11-13). The stock is +94% from the YE25 close to Nov 12.

**Quality.**
- Unproven. Fortress is small and its premiums are shrinking.
- Underwriting looks profitable (89% combined ratio).
- People are the asset: Scott Tannas (built Western Financial Group, sold to Desjardins) and Paul Rivett (ex-Fairfax President, Torstar).
- Repeated share issuance; the share count rose about a third this month.
- Insiders ≈33% before the placement (SECONDARY).

**Guest-claim check.**
- "C$50M cash" ≈**VERIFIED** (≈C$50.8M at holdco: consolidated cash minus Fortress's portfolio, derived).
- "Raised another ~C$50M, Desjardins-led" **VERIFIED** (C$55.9M; Desjardins and TD per MarketScreener, SECONDARY).
- "Mini Fairfax / 5-year compounder" is an **ASSUMED forecast**.
- "On no one's radar" is consistent with one analyst on yfinance.
- Host "up 65% YTD" **REVISE** (+94% to Nov 12).
- Host "<C$200M" **REVISE** (≈C$224M even before the placement).

**Red team.**
- 2.3× book for a sub-scale insurer prices in the operators' future value creation.
- Acquisition integration and regulatory-approval risk.
- TSXV liquidity is thin.
- **Conflict:** Tory invested personally in the November 2024 re-IPO.

**Verdict.** **SPECIAL SITUATION** (operator bet). Gate in the table. No overlap with Hooman's holdings.

### 4. EQB Inc. — EQB (TSX)

**Business.**
- Canada's "challenger bank" (Equitable Bank / EQ Bank): alternative mortgages, commercial lending, and digital deposits.
- Closed the PC Financial acquisition on 2026-07-01 at 1.15× book: C$234.5M cash plus 7.2M shares to Loblaw (SECONDARY: eqb.investorroom.com 2026-07-01 release).
- Loblaw now owns ≈19.9% and may go to 25%. Galen Weston joined the board.

**Valuation.** Q4 FY26, year ended 2026-10-31 (VERIFIED: https://eqb.investorroom.com/download/EQB_Earnings_Release-Q4_2026_SEDAR.pdf).

| Item | Value | Tag |
|---|---|---|
| Adj. EPS: Q4 / FY; reported EPS: Q4 / FY | $2.87 / $9.37; $0.78 / $0.82 | VERIFIED |
| Adj. ROE: Q4 / FY; reported ROE | 13.2% / 11.3%; 1.0% | VERIFIED |
| BVPS; TBV/share (less goodwill C$236.2M and intangibles C$632.3M) | $86.62; ≈$66.12 | VERIFIED / ASSUMED |
| P/B; P/TBV | **1.35×**; **1.76×** | ASSUMED arithmetic |
| P/E: FY adj.; Q4 annualized; forward (consensus $12.84) | 12.4×; 10.2×; 9.1× | ASSUMED / SECONDARY |
| CET1; dividend; FY26 buyback | 13.5%; $0.65/quarter (2.2%); 2.65M shares at avg $111.09 | VERIFIED |
| Adjustments (FY) | C$219M day-1 provision on acquired cards; C$84M exit costs (Bennington sale); C$79M integration; C$37M intangible amortization/impairment | VERIFIED |
| 5-yr range | C$41.62 (2022-11) → C$148.88 (2026-07-15); −22% from the July peak | SECONDARY |

**Peers.** Laurentian Bank trades at 0.69× P/B (SECONDARY). Home Capital, First National and CWB are no longer independently quoted (acquired; UNVERIFIED detail). EQB's premium to Laurentian reflects its higher ROE.

**Quality.**
- Historically a mid-teens ROE lender (Build Canada did not cover it). FY26 adj. ROE was 11.3%.
- Credit: gross impaired loans fell 6% q/q, the first decline in 10 quarters, but residential pressure continues (VERIFIED).
- Integration: C$21M of the C$30M synergy target realized.
- Adjusted and reported earnings diverge heavily this year.

**Guest-claim check.**
- "P/E understates because not pro forma PC Financial" — **VERIFIED directionally**: adj. EPS includes only four months of PC Financial, and reported EPS is distorted by the day-1 provision.
- "Credit losses rising but no crisis; underwriting fine except the 2021–22 cohort" — **partly VERIFIED** (impaired loans turned down). The cohort detail is UNVERIFIED.
- Host "~13× P/E vs RY ~17×" — EQB 12.4× adj. is consistent; RY not checked.
- Host "+72% Jan→July peak" — **REVISE** (+44% from the YE25 close to the 2026-07-15 peak; may be from an intra-January low).
- **Ownership:** Pembroke Canadian Growth Fund held EQB at 3.6% (fund facts, 2026-03-31), which resolves the extraction's "UNVERIFIED".

**Red team.**
- Alt-mortgage credit in a soft housing market.
- A credit-card book adds unsecured loss risk.
- Loblaw's growing stake creates a related-party and governance dynamic.
- Consensus forward EPS of $12.84 implies a big jump; there is execution risk.

**Verdict.** Fair × Medium → **WATCH**. Gate in the table. No overlap with Hooman's holdings. EQB is a podcast sponsor.

### 5. CAE Inc. — CAE (TSX; NYSE: CAE)

**Business.** Global flight-simulator maker and pilot-training network (Civil), plus defense training. Matt Bromberg became CEO; Calin Rovinescu is executive chair. An activist is involved.

**Valuation.** Q2 FY27 (VERIFIED, EDGAR 6-K: https://www.sec.gov/Archives/edgar/data/1173382/000117338226000046/cae_q2fy27xex1xpressrelease.htm).
- Q2 revenue C$1,204.7M (−2.6%); adj. EPS $0.33.
- LTM adj. EBITDA C$1,174.3M; IFRS EBITDA C$999.0M (C$175.3M restructuring).
- Net debt C$2,534.6M (issuer); matches yfinance total debt including leases (ASSUMED).
- EV ≈C$15.64B → **13.3×** LTM adj. EBITDA (15.7× IFRS).
- FY27 adj. EPS guidance raised to $1.28–1.35 → **≈31×** at the midpoint. Trailing reported P/E 48.8× (SECONDARY).
- OCF−capex C$749.8M → 5.7% (SECONDARY).
- Adj. ROIC 7.7%; backlog C$19.6B. Flightscape sale to SITA for US$500M pending.
- 5-yr range C$21.16–47.40.

**Peers (SECONDARY).** TransDigm 18.5×, HEICO 36.8× and MDA Space 30.7× EV/EBITDA. These are higher-return aerospace businesses, so CAE is cheaper than them but not cheap in absolute terms.

**Quality.**
- Medium. ROIC is below its likely cost of capital until the restructuring pays off.
- Civil margin compressed (15.9% vs 18.5%) while Defense improved (13.6% vs 9.3%).
- About 3.0M shares repurchased year to date.

**Guest-claim check.**
- "New CEO + activist cutting overcapacity and costs" — **VERIFIED** (restructuring charges, guidance raise).
- "Reasonably valued / setup good" — **REVISE** for a value lens.
- Tory himself said he is "not the global expert" on CAE.

**Verdict.** Fair–Expensive × Medium → **PASS** for this lens. Revisit if adj. ROIC exceeds 10% or the price falls to ≤≈C$32 (≈11× LTM adj. EBITDA). No direct overlap with Hooman's holdings (sector overlap with FTG and CGY defense).

### 6. Cineplex — CGX (TSX)

**Business.** Canada's dominant movie-theatre chain, plus amusement/gaming and media. A strategic review is under way, including a possible sale (Goldman Sachs and TD advising). Bill Walker was named CEO on 2026-09-23.

**Valuation.** Q3 2026 (VERIFIED: https://mediafiles.cineplex.com/Q3%202026%20Press%20Release_20261105030134.pdf) plus Q4 2025 (VERIFIED: https://mediafiles.cineplex.com/investor-relations/earnings-calls/Q4%202025%20Press%20Release.pdf).
- Q3: record revenue C$440.2M; attendance 14.8M (+23.1%); adj. EBITDAaL C$70.7M.
- LTM: revenue C$1,449.7M; adj. EBITDAaL C$150.7M; issuer adj. FCF C$79.0M → **8.7%** yield.
- yfinance OCF−capex is C$149.2M, but that is *before* lease principal (SECONDARY).
- Balance sheet (Sep 30, SECONDARY):
  - Long-term debt C$750.6M; cash C$137.3M; net debt ex-leases ≈C$613M.
  - Lease liabilities C$1,002M.
  - Equity −C$68.6M.
- EV ex-leases ≈C$1.52B → **10.1×** LTM adj. EBITDAaL.
- Peers (SECONDARY): Cinemark 9.2×, AMC 12.0×, IMAX 15.1×.
- The stock is at its 5-yr high (C$14.45; low C$7.12 in June 2024).

**Quality.**
- Low: negative equity, heavy lease obligations, and box-office cyclicality.
- Leverage definitions conflict. The issuer says leverage is within its 2.5–3.0× target; my net debt / LTM adj. EBITDAaL is ≈4.1×. The issuer's covenant definition is likely different (UNVERIFIED).

**Guest-claim check.**
- "~80% Canadian share" — **UNVERIFIED**.
- "Strategic review" — **VERIFIED**.
- "Better slate 2027–28" — ASSUMED forecast.
- Tory does not own the stock, and its management are his friends.

**Verdict.** **SPECIAL SITUATION** (sale optionality). The stock already sits at the top of its range, and it is not a quality-first candidate. No overlap with Hooman's holdings.

---

## Held names — updated cards (vs Build Canada, 2026-10-20 prices)

**5N Plus (VNP.TO) — Hooman holds 80 shares @ C$26.56 (+34%).**
- Q3 2026 (VERIFIED, USD: https://www.5nplus.com/media/uploads/news/2026-11/b2026-11-02_q3-2026_press_release_H97ha9f.pdf):
  - Revenue US$136.4M (+30%); adj. EBITDA US$31.1M (+7%); adj. gross margin 31.4% (vs 36.9%).
  - Net debt US$32.4M ex-leases (leases US$28.3M); backlog US$447.3M.
  - FY26 adj. EBITDA guided to the high end of US$100–105M.
- Valuation:
  - LTM adj. EBITDA ≈ US$103.3M (Build Canada TTM) + 31.1 − 29.1 = **US$105.3M** (ASSUMED).
  - Market cap C$3,200M × CADUSD 0.7006 = US$2,242M → EV ≈US$2,274M → **21.6×** (21.9× lease-inclusive), vs 17.3× on Oct 20.
  - LTM OCF−capex −US$25.8M (SECONDARY; St. George, Utah GaAs capacity build).
- What Tory adds: Pembroke's thesis is a "multi-year compounder." He blames the sell-off from the May high (C$47.65) on space-ETF outflows. He offers no new numbers.
- Conflict: VNP is 5.4% of the Pembroke Canadian Growth Fund (2026-03-31).
- **No add.** About 60% above the Build Canada review range (C$19.01–22.24).

**Firan Technology (FTG.TO) — Hooman holds 100 shares (avg ≈C$33.64; +4.9%).**
- No quarter since Q3 (Aug 28).
- EV ≈ C$35.29 × 25.17M − C$3.9M net cash ≈ C$884M → **21.7×** TTM adj. EBITDA C$40.8M (vs 20.3×). yfinance shows 23.8× on its own definition.
- What Tory adds: governance praise for CEO Brad Bourne. The claims (15% hurdle rate, 11% ownership, another family 29%) are UNVERIFIED. yfinance shows insiders at ≈31%, which is consistent in spirit.
- **No add.** About 35% above the review range (C$22.84–26.09). The stock is at a 5-yr high (C$36.71 on 2026-12-03).

**Calian (CGY.TO) — Hooman holds 36 shares.**
- FY26 annual results (VERIFIED: https://investors.calian.com/app/uploads/sites/2/2026/02/Combined-Calian-Group-Ltd.-2026-Annual-Results-Press-Release-Audited-Annual-Consolidated-Financial-Statements-and-Annual-MDA.pdf):
  - Continuing operations: revenue C$788M (+14%, +9% organic); adj. EBITDA C$88.8M (11.3%).
  - Net debt C$96.95M (debt facility C$159.25M − cash C$62.3M; leases C$38.4M separate) → 1.1×.
  - Operating FCF C$66.9M (75% conversion); OCF−capex C$53.2M.
  - Receivable from the US IT sale C$45.5M (would cut net debt to ≈C$51M when collected; ASSUMED).
  - Record backlog C$1.7B (C$1.2B defense); Q4 adj. EBITDA −26%.
- Valuation: EV ≈C$1,021M → **11.5×** continuing adj. EBITDA. Build Canada's 10.5× used C$100.5M, which included the now-divested business. P/E 20.0× FY26 adj. diluted EPS $4.00. Operating FCF yield 7.2%.
- Re-basing Build Canada's 8–9× multiple onto continuing EBITDA gives **≈C$53–61** (≈C$57–65 if the receivable is collected; ASSUMED). That is lower than the old C$61.60–70.34 range.
- What Tory adds: nothing (a mention only).
- Conflict: CGY was 3.3% (Mar 31) and 4.6% (Oct 31, Fund Library) of the Pembroke fund.
- **No add.**

**Fairfax (FFH.TO).** See `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/baldwin.md`. Tory's "$14 (1990) → ~$2,500, ~20%/yr" works out to ≈15.4%/yr price-only CAGR at today's C$2,769 (dividends excluded; 1990 entry UNVERIFIED) → **REVISE**.

---

## Guest track record — Jeff Tory / Pembroke

**Credentials (VERIFIED unless tagged).**
- Jeffrey S.D. Tory, CFA. Chair, Partner, Director and Portfolio Manager at Pembroke Management (Montreal). He joined in 1987 as an analyst under founders Ian Soutar and Scott Taylor (https://pml.ca/team/tory-jeffrey/).
- Pembroke is an SEC-registered adviser, Form ADV filed 2026-03-05. Regulatory AUM was about **US$1.9B**, all discretionary, as of January 1, 2026.
  - Source (SECONDARY aggregators): https://radientanalytics.com/firm/adv/pembroke-management-ltd-155405 and https://adv.news/firm/155405.
- Hedge Fund Alpha describes the firm as "around C$2 billion" (https://hedgefundalpha.com/conferences/jeffrey-tory-sohn-montreal/).
- He launched Pembroke's microcap strategy in 2022 (YouTube "Club Conversation", https://www.youtube.com/watch?v=hybK9Er5nE8; SECONDARY).

**Fund performance: Pembroke Canadian Growth Fund (firm proxy).**
- Which mandates Tory personally manages is UNVERIFIED.
- Fund Library data as of 2026-11-30, NAVPS dated 2026-12-01 (SECONDARY: https://www.fundlibrary.com/MutualFunds/Detail/1000?FundName=Pembroke+Canadian+Growth+Fund):

| Annualized | 1Y | 3Y | 5Y | 10Y | Since inception (Nov 1988) |
|---|---|---|---|---|---|
| Fund | 8.81% | 21.76% | 6.15% | 9.59% | 10.89% |
| Fund Library benchmark | 24.04% | 30.75% | 13.77% | 10.59% | — |
| Category average | 11.97% | 20.00% | 7.77% | 7.92% | — |

- Calendar-year quartile rankings 2016–2025: 4, 1, 4, 1, 1, 4, 4, 1, 2, 4. The fund is volatile: −19% in 2018, −20% in 2022, +29% in 2020.
- Fund facts (VERIFIED: https://pml.ca/wp-content/uploads/fund-facts/Pembroke-Canadian-Growth-Fund.pdf):
  - Fund size C$268M at 2026-03-31.
  - $1,000 grew to $2,335 over 10 years (8.85%/yr).
- Over 10 years the fund beats its category but trails its benchmark. This matches Tory's own on-air admission that returns were "below the market."

**Dated picks and appearances (recommendation-date close → 2026-12-04 close).**
- Method: yfinance auto-adjusted closes; benchmark XIC.TO over identical dates (`tory/track_record.py` → `tory/track_record_2026-12-04.json`).
- No BNN Market Call "top picks" pages for Tory surfaced in web search. BNN's site search is JavaScript-rendered and returned nothing. Two BNN appearances (2025-11-25, 2026-01-20) were market commentary with no picks visible.
- So fewer than 3 clean pick-dated cohorts exist. The third row below uses fund holdings, which are **revealed positions, not recommendations**.

| Cohort | Date (close used) | Picks | Return | XIC.TO | Excess |
|---|---|---|---|---|---|
| In the Money Pro Picks | 2026-11-12 | RAY +2.3%, AGF.B −2.7%, WI −0.7% | eq-wt −0.4% | −1.7% | +1.3 pp (3 weeks: noise) |
| Sohn Montreal 2026 pitch | 2026-06-08 (article publish date; actual pitch date slightly earlier, ASSUMED) | Black Diamond BDI +14.5% | +14.5% | +3.9% | +10.6 pp |
| Pembroke Canadian Growth Fund top 10 (fund facts) | 2026-03-31 | BDI +39.7, VNP +12.3, MDA +27.8, HPS.A +9.8, IMAX +32.0 (USD), EQB +5.6, GRGD −28.1, CGY +10.5, PBL −15.0; Jamieson excluded (no price history, likely taken private, UNVERIFIED) | eq-wt 9 names **+10.5%** | +9.8% | +0.7 pp |

- Off-air track-record statements (GUEST CLAIM):
  - Firm down >50% in 1968–74.
  - Poor US results in 2000.
  - Best year around 1999.
  - FFH from 1990, re-checked above at ≈15.4%/yr, not ~20%.

**Judgment (ASSUMED).**
- A long-tenured, credible small-cap specialist whose firm-level record roughly matches the market over 10 years, with large swings.
- Recent pick-level evidence is thin, but slightly positive: one strong Sohn pick, and a holdings basket in line with XIC.
- Treat his names as sourcing ideas, not as validated alpha.

**Conflicts.**
- He invested personally in WI's November 2024 re-IPO.
- Pembroke is "buying" Stingray.
- Self-described AGF "fanboy."
- Pembroke holds VNP (5.4%), EQB (3.6%) and CGY (3.3–4.6%), so the fund benefits from interest in these names.
- Cineplex management are his friends.
- EQB and Guardian Capital are podcast sponsors; Guardian is also the AGF comparable.

---

## Sources (accessed 2026-12-04/05)

**Episodes**
- https://www.youtube.com/watch?v=wgdY09Rd-0A
- https://www.youtube.com/watch?v=ClQGxolFFdw
- https://inthemoneypod.com/propick/3-small-cap-picks-from-jeff-tory-of-pembroke/
- Local transcripts: `data/transcripts/ClQGxolFFdw.txt`, `data/transcripts/wgdY09Rd-0A.txt`

**Stingray**
- https://corporate.stingray.com/wp-content/uploads/2026/11/Stingray-PR-Q2-2027-vFINAL.pdf
- https://corporate.stingray.com/wp-content/uploads/2026/06/ray-q4-2026-stingray-report-communique-en.pdf
- https://corporate.stingray.com/financial-information/tsx-under-a-single-ticker/

**AGF**
- Q3 FY26 (GlobeNewswire mirror): https://www.finanznachrichten.de/nachrichten-2026-09/69654888-... (exact URL slug in session pulls)
- Q4 FY25: https://markets.financialcontent.com/prnews/article/gnwcq-2026-1-27-agf-management-limited-reports-fourth-quarter-and-fiscal-year-2025-financial-results
- Q3 sell-off coverage: https://www.ainvest.com/news/agf-beat-fell-10-story-2609/

**Western Investment Co.**
- https://westerninvest.ca/western-to-acquire-cfi-stockmens-insurance-private-placement-50-million/
- https://westerninvest.ca/western-raises-gross-proceeds-of-over-55-8-million/
- Q3 2026: finanznachrichten.de GlobeNewswire mirror (2026-11-24)

**EQB**
- https://eqb.investorroom.com/download/EQB_Earnings_Release-Q4_2026_SEDAR.pdf
- PC Financial closing release, 2026-07-01: eqb.investorroom.com

**CAE**
- https://www.sec.gov/Archives/edgar/data/1173382/000117338226000046/cae_q2fy27xex1xpressrelease.htm

**Cineplex**
- https://mediafiles.cineplex.com/Q3%202026%20Press%20Release_20261105030134.pdf
- https://mediafiles.cineplex.com/investor-relations/earnings-calls/Q4%202025%20Press%20Release.pdf

**5N Plus**
- https://www.5nplus.com/media/uploads/news/2026-11/b2026-11-02_q3-2026_press_release_H97ha9f.pdf

**Calian**
- https://investors.calian.com/app/uploads/sites/2/2026/02/Combined-Calian-Group-Ltd.-2026-Annual-Results-Press-Release-Audited-Annual-Consolidated-Financial-Statements-and-Annual-MDA.pdf

**Build Canada baseline**
- `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/build_canada/SUMMARY.md`
- `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/build_canada/data/valuation_comparison.json`

**Guest track record and credentials**
- https://pml.ca/team/tory-jeffrey/
- https://pml.ca/wp-content/uploads/fund-facts/Pembroke-Canadian-Growth-Fund.pdf
- https://www.fundlibrary.com/MutualFunds/Detail/1000?FundName=Pembroke+Canadian+Growth+Fund
- https://radientanalytics.com/firm/adv/pembroke-management-ltd-155405
- https://adv.news/firm/155405
- https://hedgefundalpha.com/conferences/jeffrey-tory-sohn-montreal/
- https://vimeo.com/1140576589 (BNN, 2025-11-25)
- https://www.bnnbloomberg.ca/video/shows/the-close/2026/01/20/buy-the-dip-in-software/
- https://www.youtube.com/watch?v=hybK9Er5nE8

**Market data (yfinance, SECONDARY, 2026-12-04)**
- `tory/yf_info_2026-12-04.json`
- `tory/peers_2026-12-04.json`
- `tory/track_record_2026-12-04.json`
- `tory/host_claims.py`
