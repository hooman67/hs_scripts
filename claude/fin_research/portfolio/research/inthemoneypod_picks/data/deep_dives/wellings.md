# Mark Wellings (Timbercreek Resource Fund) — In the Money picks deep dive

Research only; **not financial advice**; nothing here is a trade instruction. Prepared 2026-12-04/05 for Hooman
(Canadian citizen, California resident, quality-first value framing). Spec:
`/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/DEEP_DIVE_SPEC.md`.

- **Episodes** (both published 2026-12-01; extraction in `data/picks/batch1.md`, lines 87–135):
  - "Gold, Silver, Copper: How to Profit From the Commodity Sell-Off": https://www.youtube.com/watch?v=NV0bCElw6BI (FI)
  - "Pro Picks: 3 Small-Cap Mining Stocks With Major Growth Potential": https://www.youtube.com/watch?v=epqaW8kvi5g (PP)
- **Prices:** 2026-12-04 TSX/TSXV closes from yfinance (SECONDARY). For US-dual-listed names, NYSE rows were NaN for
  Dec 4, so I use the TSX close converted at **CAD/USD 0.7025** (yfinance `CADUSD=X`, 2026-12-04). Check:
  PAAS.TO C$50.90 → US$35.76, against the NYSE Dec-3 close of US$35.57.
- **Currency:** one per company. Every producer here reports in **USD**, so USD is used throughout. The exception is
  SICO, which reports in CAD.
- **Commodity deck** (2026-12-04, yfinance continuous futures, SECONDARY):

  | Deck | Gold | Silver | Copper | Tin |
  |---|---|---|---|---|
  | Spot | US$3,820/oz (`GC=F`) | US$46.50/oz (`SI=F`) | US$5.68/lb (`HG=F`) | ≈US$43,000/t LME cash on Dec 3 (thevaultreport / tradingeconomics, SECONDARY) |
  | Lower deck (ASSUMED) | US$3,056 (−20%) | US$37.20 (−20%) | US$4.83 (−15%) | US$36,550 (−15%) |

- **Confidence tags:**
  - VERIFIED: checked against the issuer's Q3-2026 primary document.
  - SECONDARY: yfinance, a news report or a mirror.
  - ASSUMED: my arithmetic or judgment.
  - UNVERIFIED: no source found.
- **Scripts and raw pulls:** `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/wellings/`
  - Scripts: `pull_yf.py`, `ttm.py`, `hist.py`, `sens.py`, `totext.py`.
  - Primary documents: `raw/*_q3_2026.*`.
  - Data pulls: `raw/yf_info_2026-12-04.json`, `raw/hist_track_2026-12-04.json` and `raw/sens_2026-12-04.json`.

**Coverage.**
- **Full treatment:** LUN, ARG, AFM, PAAS, ERO and AEM. These were positive or neutral mentions, promoted because the
  vendor screen flags them as cheap.
- **Short cards:** SICO and HSTR, two of his three Pro Picks. Both are micro- or small-cap, so liquidity is flagged.
  WPM gets a valuation-only card because Hooman holds about 3.4% of the portfolio in it, above his 2% single-name cap.
- **Excluded by scope** (junior or pre-production miners): CADY (his third Pro Pick) and NOU, one line each.
- **Not covered:** FCX, SCCO and HL, which were passing mentions only. They appear only as peer multiples.

**The key method point: trailing multiples flatter every miner here.** Q3-2026 realized prices were well above
today's spot:

| Metal | Q3 realized (issuer, VERIFIED) | Spot | Spot vs realized |
|---|---|---|---|
| Copper | LUN US$6.85/lb; ARG US$6.55/lb | US$5.68/lb | ≈ −13% to −17% |
| Gold | AEM US$4,264/oz; LUN US$4,321/oz | US$3,820/oz | ≈ −10% to −12% |
| Silver | PAAS US$63.74/oz | US$46.50/oz | −27% |
| Tin | AFM US$54,377/t | ≈US$43,000/t | −21% |

All "spot" and "lower deck" numbers below re-price Q3-annualized EBITDA and FCF for those deltas.
- **Method (ASSUMED):** price change × annual payable volume. EBITDA moves pre-tax; FCF moves after a 30% tax (35% for
  AFM).
- **Not modelled:** price-linked royalties, TC/RC changes and costs that move with commodity prices. These make the
  estimates **conservative** for ARG and AFM.
- **Script:** `wellings/sens.py`.

## Comparison

| Company / ticker | Price (2026-12-04) | Valuation screen (USD unless noted) | Quality | Guest-claim check | Verdict + gate |
|---|---|---|---|---|---|
| **Lundin Mining — LUN (TSX)**. Yahoo symbol `LUN.TO`. | C$25.96 (US$18.24) | Market cap US$15.4B; net cash US$237M. EV US$16.5B, including US$1.25B book NCI (Candelaria 80%, Caserones 70%). EV / adj. EBITDA: **6.3× TTM** (US$2.62B), **9.4× at spot**, **15.3× lower deck**. FCF yield: 8.1% (Q3 annualized), **4.3% at spot**, 1.2% lower deck. | **Medium-High.** Net cash; US$159M buybacks YTD; consolidated AISC ≈US$2.72/lb. Caserones guidance cut for weather. Big Vicuña capital call ahead (50% JV with BHP). | "Down ~45%" ≈**VERIFIED** (−41% from the 52-week high). "6–7× cash flow" **REVISE**: 7.7× TTM OCF and higher at spot. "≈0.6× NAV" **UNVERIFIED** (no consensus NAV found; price is 0.63× the mean target, SECONDARY). | **WATCH.** Fair at spot × Medium-High quality. Gate: ≤C$20 (≈7.5× spot EBITDA), or two quarters of Caserones on plan with copper ≥US$5.5/lb. |
| **Amerigo Resources — ARG (TSX)**. Yahoo symbol `ARG.TO`. | C$7.13 (US$5.01) | Market cap US$810M; net cash US$50M; EV US$760M. EV/EBITDA: **5.2× TTM** (SECONDARY), 4.0× Q3 annualized, **5.6× at spot**, 9.2× lower deck. FCF yield (company definition): 13.9% Q3 annualized, **9.1% at spot**, 4.4% lower deck. | **Medium.** No debt; C1 cash cost US$1.55/lb. Single asset with no owned reserves: it depends on the Codelco El Teniente tailings contract to 2037 (SECONDARY). High payout. | "+88% 1y / +442% 5y" **REVISE**: +106% and +779% on total-return-adjusted closes to Dec 4. "~10% yield incl. special" ≈**VERIFIED** (company: 8.12% YTD shareholder yield). "Dividend could fall at US$5.50 copper" **ASSUMED**; consistent with the spot FCF drop. | **WATCH** (cheap, with a fixable question). Gate: ≤C$6.50 (≈10% spot FCF yield) **and** evidence on post-2037 tailings access. |
| **Alphamin Resources — AFM (TSXV)**. Yahoo symbol `AFM.V`. | C$1.24 (US$0.871) | Market cap US$1.12B. Net cash ≈US$80M after the ≈US$120M October dividend. EV ≈US$1.12B, including US$81M NCI. EV / EBITDA (100% basis): **1.6× Q3 annualized, 2.5× at spot, 3.4× lower deck**. Attributable FCF yield ≈34% / **≈22% at spot** / ≈16% lower deck. | **Asset high, jurisdiction low.** Very high grade; AISC US$20,642/t; net cash. DRC Kivu conflict: the mine was evacuated in March 2025. 50% DRC super-profit tax tier. 57% held by insiders (Tremont control). | "AISC ~US$18k/t" **REVISE**: Q3 was US$20,642/t; price-linked royalties inflate it. "~13¢ H1 dividend" **VERIFIED** (C$0.13 interim declared Oct 6). "Only new tin mine in 10–15 years" **UNVERIFIED**. | **SPECIAL SITUATION** (jurisdiction). Cheap × asset quality High, but DRC risk dominates; not quality-first. Size like an option if at all. |
| **Pan American Silver — PAAS (TSX; NYSE)** | C$50.90 (US$35.76) | Market cap US$14.7B; net cash US$722M (debt includes US$124M leases); EV US$14.0B. EV / EBITDA: **5.2× TTM** (SECONDARY), **9.2× at spot**, 18× lower deck. Attributable FCF yield: 10.2% Q3 annualized, **6.7% at spot**, 3.1% lower deck. P/E 9.4× trailing, 9.2× forward (SECONDARY). | **Medium-High.** Net cash; US$701M returned YTD. Diversified Americas portfolio; silver reserve life ≈17 years. Gold guidance cut to 660–680 koz; gold AISC US$2,281 in Q3. | "Producers outperform on silver upcycles" **ASSUMED** (generic). | **WATCH.** Fair at spot × Medium-High. Gate: ≤C$42.5 / US$30 (≈8% spot FCF yield). Overlaps WPM silver exposure. |
| **Ero Copper — ERO (TSX; NYSE)** | C$31.97 (US$22.46) | Market cap US$2.35B; net debt US$354M; EV US$2.70B. EV / adj. EBITDA: **4.1× TTM** (company US$656.6M). After stripping the one-off historic gold-stockpile margin: 4.9× normalized, **6.7× at spot**. **≈16× at spot if Tucumã stays offline.** | **Medium.** Leverage 0.5×; Caraíba C1 US$2.89/lb (rising). **Tucumã suspended late Nov 2026** by the Pará environment secretariat (SEMAS) after water overflows; National Bank estimates Tucumã at 21% of NAV. | "Overflow event needs new plan; wait for execution" **VERIFIED**. | **SPECIAL SITUATION** (regulatory restart). Gate: SEMAS lifts the suspension with a dated restart, then re-underwrite. |
| **Agnico Eagle — AEM (TSX; NYSE)** | C$260.05 (US$182.69) | Market cap US$92.4B; net cash US$3.4B; EV US$88.9B. EV / adj. EBITDA: **8.2× TTM**, **10.6× at spot**, 15.4× lower deck. FCF before working capital: yield 4.6% Q3 annualized, **3.4% at spot**, 1.5% lower deck. P/E 14.5× trailing, 15.9× forward (SECONDARY). | **High.** Q3 AISC US$1,648/oz (57% margin at spot); reserves 55.4 Moz (≈16 years); Canada/Australia/Finland/Mexico; net cash. | "Looks pretty good in the pullback" **ASSUMED**: fair, not cheap. "Likely acquirer of Cadillac / Cerro del Gallo" **UNVERIFIED** (speculation). | **WATCH.** Fair-to-Expensive × High. Gate: ≤C$200 (≈8× spot EBITDA). |
| **Wheaton Precious Metals — WPM (TSX; NYSE)** — **HELD (≈3.4%, cap 2%)** | C$198.02 (US$139.11) | Market cap US$63.2B; net debt US$1.5B; EV US$64.7B. EV/EBITDA **22× TTM**, 25× Q3 annualized, **≈32× at spot**, ≈42× lower deck. P/E ≈28× (SECONDARY). | **High.** Streaming model; cash cost US$548/GEO; growth to 1.2M GEO by 2030. | "Silver US$44 from US$120" ≈**VERIFIED** (SI=F close peak US$115.08 on 2026-01-26; US$46.50 now). | **No add.** Expensive × High; the valuation gives no reason to override Hooman's 2% cap. |
| **Silverco Mining — SICO (TSXV)**. Yahoo symbol `SICO.V`; OTCQB SICOF. **Not Silvercorp (SVM).** | C$7.83 | CAD: market cap C$441M; net cash ≈C$21M; EV ≈C$420M ≈ 4.3× Q3-annualized revenue. Loss-making (Q3 net loss C$1.1M). Market cap ≈0.94× the Cusi PEA NPV5 alone (US$329M at US$50 silver; spot is US$46.50). | **Low-Medium / unproven.** Ramp-up stage. Micro-cap liquidity: ≈81k shares/day ≈ C$0.6M/day (SECONDARY). | "3–5 Moz/yr in 1–2 years" **ASSUMED forecast** (Q3 run-rate ≈1.4 Moz AgEq). "Peers worth C$1–1.5B" **UNVERIFIED**. | **SPECIAL SITUATION** (restart/ramp). Guest conflict: early financing. |
| **Heliostar Metals — HSTR (TSX)**. Yahoo symbol `HSTR.TO`. | C$2.54 (US$1.78) | Market cap US$509M; cash US$53.6M, no debt; EV US$455M → **6.1× TTM EBITDA** (US$74.1M, SECONDARY). AISC US$1,948 → 49% margin at spot, 36% on the lower deck. | **Low-Medium.** Short mine lives (Veta Madre reserves 48 koz); the growth case rests on Ana Paula financing. Liquidity ≈645k shares/day ≈ C$1.6M/day. | "~US$50M cash" **VERIFIED**. "Earns US$80–90M this year" **REVISE** (TTM EBITDA US$74M). "Ana Paula feasibility soon" **REVISE** (due Q2 2027). | **SPECIAL SITUATION** (development optionality). |
| Cadillac Mines — CADY (TSX) | C$4.30 | **Excluded:** pre-production developer. IPO C$6.90 (Aug 2026); now −38%. Guest is a former director and personal holder. | — | — | Out of scope. |
| Nouveau Monde Graphite — NOU (TSXV) / NMG (NYSE) | n/a | **Excluded:** pre-production graphite developer; the guest is "not in it." | — | — | Out of scope. |

**Bottom line (ASSUMED judgment).**
- **No SHORTLIST names.** On today's spot deck, none of the mid/large producers is both cheap and high-quality.
  - They screen cheap only because Q3 earnings were struck at peak prices.
  - At spot, LUN and PAAS re-rate to about 9× EBITDA, AEM to about 11× and WPM to about 32×.
- **ARG is the closest to "cheap with a fixable question":**
  - about 9% spot FCF yield, no debt, and a copper-price-linked royalty that cushions the downside.
  - But it is a single tailings contract ending in 2037.
- **AFM is the cheapest name by far** (about 2.5× spot EBITDA, about 22% FCF yield). It is a DRC-war-zone asset with a
  rising tax take, so treat it as a special situation, not a quality compounder.
- **ERO's cheapness is mostly an artefact** of a one-off gold stockpile and a now-suspended mine.
- **WPM's valuation supports nothing beyond Hooman's existing cap rule.**

## Company evidence

### 1. Lundin Mining — LUN (TSX; also Nasdaq Stockholm)

**Business.**
- Mid-tier copper producer with Candelaria (80%) and Caserones (≈70%) in Chile and Chapada in Brazil (copper-gold).
- Owns 50% of the Vicuña JV with BHP in Argentina/Chile, which holds the Josemaría and Filo del Sol deposits. The guest
  says "Filo with BHP"; that is the same JV.
- Yahoo symbol `LUN.TO`. No ticker trap.

**Valuation (USD; Q3-2026 release dated 2026-11-04, VERIFIED unless noted).**

| Item | Value | Tag |
|---|---|---|
| Price / shares | C$25.96 × 0.7025 = US$18.24; 846.86M shares | SECONDARY |
| Market cap | US$15,444M | ASSUMED (arithmetic) |
| Net cash (Sep 30) | US$237.0M; about US$200M on Nov 4. Leases are included in the issuer's net-cash measure (ASSUMED). | VERIFIED |
| Non-controlling interest (book) | US$1,253.5M | SECONDARY (yfinance balance sheet) |
| EV (with NCI) | US$16,461M | ASSUMED |
| TTM adj. EBITDA | Q4'25 686.4 + 9M'26 1,932.4 = **US$2,618.8M** → **6.3×** | VERIFIED inputs |
| Q3-annualized adj. EBITDA | 647.7 × 4 = 2,591 → 6.4× | VERIFIED / ASSUMED |
| Spot EBITDA | ≈US$1,747M → **9.4×** (copper 655.9 Mlb at guidance midpoint × −US$1.17/lb; gold 147 koz × −US$501) | ASSUMED |
| Lower-deck EBITDA | ≈US$1,077M → 15.3× | ASSUMED |
| TTM adj. earnings / P/E | US$1,161.5M ≈ US$1.37/share → **13.3×** | VERIFIED inputs |
| Forward P/E | 12.4× (n=24 analysts) | SECONDARY |
| TTM OCF − capex | OCF 2,017.1 − total capex 794.8 = **US$1,222M → 7.9%** | VERIFIED |
| Q3-annualized FCF | (531.6 − 122.8 − 97.0) × 4 = 1,247 → 8.1% | VERIFIED / ASSUMED |
| FCF at spot / lower deck | ≈657 (**4.3%**) / ≈187 (1.2%), before Vicuña equity contributions | ASSUMED |
| Vicuña share of 2026 capital | ≈US$395M of US$980M guidance | SECONDARY |
| AISC vs spot | Derived consolidated YTD ≈US$2.72/lb (Caserones 3.17, Candelaria 2.51, Chapada 2.14) → 52% margin at spot, 44% on the lower deck | VERIFIED inputs / ASSUMED |
| Reserve life | Not re-derived this pass; reserves page dated 2025-12-31 is listed in Sources | UNVERIFIED |
| History (year-end EV/EBITDA) | 2022 4.1×, 2023 7.2×, 2024 6.8×, 2025 10.1× | SECONDARY (yfinance annual EBITDA) |
| Peers (TTM EV/EBITDA) | HBM 6.6×, CS 7.9×, FCX 9.7×, SCCO 11.9× | SECONDARY |
| yfinance EV/EBITDA | 9.9×. It does not match my 6.3× because yfinance uses a different EBITDA definition; I use the issuer's adjusted EBITDA. | SECONDARY |

**Quality.**
- Q3 copper output was 62,610 t at US$2.01/lb cash cost; 2026 guidance is 285–310 kt at US$1.95–2.15/lb (VERIFIED).
- Caserones guidance was cut to 105–115 kt because of El Niño weather. Management calls the tonnes deferred, not lost.
- Shareholder returns: US$158.8M of buybacks YTD plus a dividend of C$0.0275 per quarter (VERIFIED).
- Minority partners take 20–30% of Candelaria and Caserones cash flows.
- The 52-week high was C$44.31 on 2026-02-24; the stock is −41% from it, −2.8% over one year and +199% over five
  years (SECONDARY).

**Guest claims.**
- "Down about 45% on copper and Caserones weather": ≈**VERIFIED** (−41% from the high; Caserones cut VERIFIED).
- "6–7× cash flow": **REVISE**. Market cap / TTM OCF = 7.7×, and about 9–10× at spot (ASSUMED).
- "≈0.6× NAV": **UNVERIFIED**. No consensus NAV was found; price / mean target of C$40.99 = 0.63× (SECONDARY).
- "Wait for Chapada ball mill and Filo with BHP": **VERIFIED**.
  - Ball mill commissioning late 2027, +15 kt copper and +45 koz gold.
  - The Vicuña sanction was targeted for year-end (SECONDARY).
- **Conflict:** he worked on Lundin's IPO at GMP (disclosed).

**Red team.**
- At spot copper, the "cheap" headline disappears: 9.4× EBITDA and a 4.3% FCF yield before Vicuña funding.
- Vicuña is a multi-billion build in a 50% JV (Argentina), so expect years of negative FCF on that line.
- Caserones is the high-cost asset (AISC US$3.17/lb), where weather issues hit hardest.
- **What would change the verdict:** copper sustained above US$6.5/lb, or the price falling to about 7.5× spot EBITDA.

**Verdict: WATCH.** Fair (at spot) × Medium-High quality.
- **Gate:** ≤C$20 (≈7.5× spot EBITDA, ASSUMED), or two clean Caserones quarters with copper ≥US$5.5/lb.
- **Holdings overlap:** none.

### 2. Amerigo Resources — ARG (TSX)

**Business.**
- Through Minera Valle Central (MVC), Amerigo reprocesses fresh and historic tailings from Codelco's El Teniente under
  a long-term contract.
- It owns no mine. Royalties to Codelco/DET are on a sliding scale linked to copper price.
- Yahoo symbol `ARG.TO`; OTC ARREF. No trap.

**Valuation (USD; Q3 release dated 2026-10-28, VERIFIED unless noted).**

| Item | Value | Tag |
|---|---|---|
| Price / shares | C$7.13 × 0.7025 = US$5.01; 161.7M shares → market cap **US$810M** | SECONDARY / ASSUMED |
| Cash / debt | US$50.1M / nil → EV **US$760M** | VERIFIED |
| Q3 results | Revenue 84.6; EBITDA 48.0; net income 22.7; FCF 28.1 (company definition: OCF before working capital less capex) | VERIFIED |
| TTM EBITDA | US$146.5M → **5.2×** | SECONDARY (yfinance quarterly; yfinance revenue lines are inflated and ignored) |
| EV / EBITDA | Q3 annualized 4.0×; **spot 5.6×**; lower deck 9.2× | ASSUMED |
| Volume and price inputs | 63.4 Mlb (YTD 48.2 Mlb = 76% of guidance); realized copper US$6.55/lb | VERIFIED |
| FCF yield | Q3 annualized 13.9%; **spot 9.1%**; lower deck 4.4%. Price-linked royalty relief is not modelled, so these are conservative. | ASSUMED |
| P/E | 11.7× trailing; forward EPS has only one analyst | SECONDARY |
| Cost | C1 US$1.55/lb in Q3; YTD normalized US$1.65 vs guidance US$1.98 → 73% margin at spot | VERIFIED / ASSUMED |
| Reserve life | Contract term to 2037 (≈11 years); no owned reserves | SECONDARY (advfn mirror) |
| History (year-end EV/EBITDA) | 2022 4.3×, 2023 5.9×, 2024 2.7×, 2025 6.0× | SECONDARY |

**Quality.**
- Net cash and no debt.
- Payout:
  - Performance dividends of C$0.55 YTD plus C$0.04 per quarter.
  - US$69.5M returned YTD, which the company calls an 8.12% shareholder yield.
  - The October and December payments (≈US$29M) equal 58% of Q3-end cash (VERIFIED/ASSUMED).
- Earnings track copper price; volume depends on El Teniente throughput.
- Returns: one year +106%, five years +779% (total-return-adjusted, SECONDARY).

**Guest claims.**
- "+88% 1y, +442% 5y": **REVISE**. Returns to Dec 4 are higher (+106% / +779%); the guest likely quoted an earlier
  date.
- "~10% yield including special": ≈**VERIFIED** (8.12% YTD per company; C$0.55 YTD / C$7.13 = 7.7% plus the December
  payment).
- "Paid to wait; dividend may fall if copper stays US$5.50": **ASSUMED/consistent**. Spot FCF is about US$74M against
  a recent payout run-rate of about US$90M/yr (ASSUMED).

**Red team.**
- Single asset, single counterparty (Codelco), and the contract ends in 2037.
- Performance dividends shrink with copper.
- Small cap, so liquidity is thinner than large caps.
- **What would change the verdict:** a contract extension, or price ≤C$6.50.

**Verdict: WATCH.** Cheap × Medium quality.
- **Gate:** ≤C$6.50 (≈10% spot FCF yield, ASSUMED) plus evidence on the post-2037 regime.
- **Holdings overlap:** none.

### 3. Alphamin Resources — AFM (TSXV; also JSE AltX)

**Business.**
- Owns 84.14% of Alphamin Bisie Mining, which runs the Mpama North and Mpama South high-grade tin mines in North Kivu,
  DRC. Bisie is one of the world's highest-grade tin operations (≈7% of world supply, SECONDARY).
- Yahoo symbol `AFM.V`. No trap.

**Valuation (USD, 100% basis unless noted; Q3-2026 MD&A, VERIFIED unless noted).**

| Item | Value | Tag |
|---|---|---|
| Price / shares | C$1.24 × 0.7025 = US$0.871; 1,288.46M shares → market cap **US$1,122M** | SECONDARY / ASSUMED |
| Net cash | US$199.8M including leases (debt 36.6) at Sep 30, before the ≈US$120M C$0.13 dividend paid after quarter-end → ≈US$80M pro forma | VERIFIED / ASSUMED |
| EV | ≈US$1,124M including US$81.5M book NCI | ASSUMED |
| Q3 results | Tin sold 5,046 t at US$54,377/t; revenue 262.9; EBITDA 170.9; net profit 92.3; current tax 67.6 | VERIFIED |
| EV / EBITDA | **1.6×** Q3 annualized (684); **2.5× at spot** (≈456); 3.4× lower deck (≈327) | ASSUMED (20 kt/yr guidance) |
| P/E | Q3 annualized, attributable ≈311 → **3.6×**; ≈5.7× at spot | ASSUMED |
| Attributable FCF | (OCF 119.8 − sustaining capex 7.7) × 4 × 84.14% ≈ 377 → **33.6%**; spot ≈22.5%; lower deck ≈16.2% (35% tax on price change) | VERIFIED inputs / ASSUMED |
| AISC | US$20,642/t → 52% margin at spot, 44% lower deck | VERIFIED / ASSUMED |
| DRC super-profit tax | Marginal rate rises 30% → 50% on the excess when the 2026 average tin price exceeds US$37,916/t; US$29M accrued YTD | VERIFIED |
| Reserve life | 2022 Mpama North schedule: 99 months from mid-2022 (to ≈2030); Mpama South extends it; updated estimate due late Q4 2026 | SECONDARY (company 2022 release) |
| History (year-end EV/EBITDA) | 2022 3.5×, 2023 7.1×, 2024 4.0×, 2025 3.4× | SECONDARY |

**Quality.**
- The asset is exceptional (grade), with net cash and a large dividend.
- Governance: insiders hold 57% (Tremont/Orion lineage, SECONDARY).
- Jurisdiction: North/South Kivu armed conflict. Operations were halted and the site evacuated in March 2025
  (VERIFIED in MD&A).
- Five-year return is only +60.5% despite the tin boom (SECONDARY), which shows the market's persistent discount.

**Guest claims.**
- "Best deposit in the world / only new tin mine in 10–15 years": **UNVERIFIED** (plausible on grade).
- "All-in cost ~US$18k/t": **REVISE** (Q3 AISC US$20,642/t; price-linked royalties).
- "Tin US$40–56k": **VERIFIED** (Q3 realized 54,377; spot ≈43k).
- "~13¢ dividend; host ~22%": **VERIFIED** (C$0.13 interim). The host's 22% is ASSUMED annualization; a C$0.13 single
  payment is 10.5% of today's price.
- "We won't be investing in Alphamin": a disclosure, not a pick.

**Red team.**
- War-zone logistics; a repeat evacuation would stop revenue.
- The super-profit tax rises as prices rise.
- Short published reserve life.
- Controlling shareholder; TSXV-only liquidity.
- **What would change the verdict:** a durable Kivu peace and the late-Q4 reserve update showing more than 10 years.

**Verdict: SPECIAL SITUATION.** Very cheap × asset High / jurisdiction Low. Not a quality-first holding (ASSUMED).
- **Holdings overlap:** none.

### 4. Pan American Silver — PAAS (TSX; NYSE)

**Business.**
- Americas silver and gold producer (Mexico, Peru, Bolivia, Argentina, Canada, Brazil, Chile).
- Owns 44% of Juanicipio, equity-accounted, from the MAG acquisition.

**Valuation (USD; Q3-2026 financial report, VERIFIED unless noted).**

| Item | Value | Tag |
|---|---|---|
| Market cap | US$35.76 × 412.32M = **US$14,745M** | SECONDARY / ASSUMED |
| Net cash | Cash 1,510 + investments 56 − debt 844 (including US$124M leases) = **US$722M**; EV **US$14,026M** | VERIFIED |
| TTM EBITDA | ≈US$2,703M → **5.2×** | SECONDARY |
| EBITDA at spot / lower deck | ≈1,523 → **9.2×** / ≈770 → 18× (re-priced from 9M realized US$74.12 silver and US$4,509 gold) | ASSUMED |
| Attributable FCF | Q3 US$377M (9M 1,209) | VERIFIED |
| FCF yield | Q3 annualized 10.2% → **6.7% at spot** → 3.1% lower deck | ASSUMED |
| P/E | 9.4× trailing; 9.2× forward | SECONDARY |
| AISC | Silver segment US$11.21/oz (heavy by-product credits); gold segment US$2,281/oz → 40% margin at spot, 25% lower deck | VERIFIED / ASSUMED |
| Reserve life (Jun 30, 2025) | P&P 452.3 Moz silver / ≈26 Moz/yr ≈ **17 years**; 6.3 Moz gold / ≈0.67 Moz/yr ≈ 9 years | VERIFIED source / ASSUMED division |
| History (year-end EV/EBITDA) | 2023 13.3×, 2024 6.9×, 2025 12.0× | SECONDARY |
| Peers | HL 7.8×, CDE 7.3×, FSM 3.2×, SVM 5.5× | SECONDARY |

**Quality.**
- Net cash; US$224M bought back in Q3 and US$701M returned YTD (VERIFIED).
- Gold guidance cut to 660–680 koz; silver guidance at the low end of 25–27 Moz (VERIFIED).
- Equity value is diversified, but the business is cyclical.
- Returns: one year −19.5%; −47% from the 52-week high (SECONDARY).

**Guest claim.**
- "Producers like Pan American outperform on silver upcycles": **ASSUMED** (generic and directionally plausible).

**Red team.**
- Q3 realized silver was US$63.74 against US$46.50 spot, so earnings fall sharply.
- Guidance cuts suggest operating drift.
- Latin-America jurisdiction mix.

**Verdict: WATCH.** Fair at spot × Medium-High.
- **Gate:** ≤US$30 / C$42.5 (≈8% spot FCF yield, ASSUMED).
- **Holdings overlap:** it doubles the silver/gold beta already in WPM.

### 5. Ero Copper — ERO (TSX; NYSE)

**Business.**
- Brazilian copper producer: Caraíba (underground, Bahia) and Tucumã (open pit, Pará; commercial production July
  2025). Also owns the Xavantina gold mine.

**Valuation (USD; Q3 release dated 2026-11-02, VERIFIED unless noted).**

| Item | Value | Tag |
|---|---|---|
| Market cap | C$31.97 × 0.7025 × 104.42M = **US$2,345M** | SECONDARY / ASSUMED |
| Net debt / EV | Net debt US$353.5M; EV ≈**US$2,705M** | VERIFIED / ASSUMED |
| Q3 results | Revenue 348.0; adj. EBITDA 200.6; OCF 191.2; adj. net income 129.3 | VERIFIED |
| TTM adj. EBITDA | US$656.6M → **4.1×** | VERIFIED |
| One-off gold stockpile | Q3 sold 17,414 oz from historic concentrate stockpiles at US$710/oz AISC, worth ≈US$62M/quarter of margin (≈30% of Q3 EBITDA). Stripping it gives normalized Q3-annualized EBITDA ≈555 → 4.9×. | VERIFIED inputs / ASSUMED |
| EBITDA at spot | ≈401 → **6.7×** (copper realized ASSUMED at US$6.55; 160 Mlb/yr) | ASSUMED |
| Tucumã out (spot) | Removing ≈US$232M/yr Tucumã EBITDA → ≈170 → **≈16×** | ASSUMED |
| FCF yield | Spot ≈7.8% (including Tucumã); capex ≈US$300M/yr guidance | ASSUMED |
| P/E | 6.1× trailing; 4.8× forward | SECONDARY |
| Unit costs | C1 Caraíba US$2.89/lb, Tucumã US$2.12/lb; consolidated guidance US$2.25–2.45 | VERIFIED |
| Reserve life | Tucumã ≈12-year LOM | SECONDARY (nsenergybusiness) |
| History (year-end EV/EBITDA) | 2022 7.4×, 2023 9.4×, 2025 7.5× | SECONDARY |

**Quality.**
- Leverage 0.5× (company).
- Caraíba costs are rising (US$2.32 → US$2.89/lb year over year).
- Tucumã: SEMAS suspended mining and processing in late November 2026 after rain-driven overflows. Fines are
  ≈US$2.9M; National Bank puts Tucumã at about 21% of NAV; the stock fell 6.7% (SECONDARY: mining.com, FT/RNS).

**Guest claims.**
- "Overflow event; needs new reclamation plan; wait": **VERIFIED**.
- "Park in FCX/SCCO meanwhile": **ASSUMED** (opinion). FCX trades at 9.7× and SCCO at 11.9× EV/EBITDA, both richer.

**Red team.**
- Restart timing is in regulators' hands.
- The gold stockpile tailwind is finite.
- Net debt while about a third of copper is offline.
- Brazilian real (BRL) strength inflates costs.

**Verdict: SPECIAL SITUATION.**
- **Gate:** a SEMAS lifting order with a dated restart, then re-underwrite at spot.
- **Holdings overlap:** none.

### 6. Agnico Eagle Mines — AEM (TSX; NYSE)

**Business.**
- Largest Canadian gold producer: Detour, Malartic, LaRonde, Meliadine, Fosterville and others in Canada, Australia,
  Finland and Mexico.

**Valuation (USD; Q3-2026 release, VERIFIED unless noted).**

| Item | Value | Tag |
|---|---|---|
| Market cap | C$260.05 × 0.7025 × 505.55M = **US$92,356M** | SECONDARY / ASSUMED |
| Net cash | **US$3,416M** (debt US$197M); EV **US$88,940M** | VERIFIED |
| TTM EBITDA | ≈US$10,900M → **8.2×** (derived; matches yfinance) | VERIFIED / SECONDARY |
| Q3 adj. EBITDA | 2,466 → annualized 9.0× | VERIFIED |
| EBITDA at spot / lower deck | 8,355 → **10.6×** / 5,757 → 15.4× (3.4 Moz × price change from US$4,264) | ASSUMED |
| FCF before working capital | Q3 US$1,057M → 4.6% annualized; **3.4% at spot**; 1.5% lower deck. Reported Q3 FCF is US$852M. | VERIFIED / ASSUMED |
| P/E | 14.5× trailing; 15.9× forward | SECONDARY |
| AISC | US$1,648 in Q3 → **57% margin at spot**, 46% lower deck. 2026 guidance US$1,400–1,550, tracking near the top. | VERIFIED / ASSUMED |
| Reserve life | 55.4 Moz P&P (Dec 31, 2025) / ≈3.4 Moz/yr ≈ **16 years** | VERIFIED source / ASSUMED division |
| History (year-end EV/EBITDA) | 2022 10.8×, 2023 7.3×, 2024 9.0×, 2025 9.8× | SECONDARY |
| Peers | KGC 4.1×, AGI 8.6× | SECONDARY |

**Quality.**
- **High.** Best-in-class jurisdictions; net cash; reserves grew 2% after depletion.
- 2026 production 3.3–3.5 Moz (near the low end).
- Five-year return +315%; one year +6% (SECONDARY).

**Guest claims.**
- "Looks pretty good in the pullback": **ASSUMED**. At spot it trades above its own 2023–25 range and well above KGC.
- "Likely acquirer of Cadillac / Cerro del Gallo": **UNVERIFIED** speculation.

**Red team.**
- Priced for gold well above the lower deck.
- 3.4% spot FCF yield after about US$2.7B of capex.
- **What would change the verdict:** price ≤C$200, or gold sustained above US$4,300.

**Verdict: WATCH.** Fair-to-Expensive × High.
- **Gate:** ≤C$200 (≈8× spot EBITDA, ASSUMED).
- **Holdings overlap:** none directly; gold beta overlaps with WPM.

### 7. Wheaton Precious Metals — WPM (held; valuation-only card)

**Valuation (USD).**
- Market cap: C$198.02 × 0.7025 × 454.19M = **US$63.2B**. Net debt US$1.5B (VERIFIED, Q3 exhibit). EV US$64.7B.
- Q3 results: revenue US$772M (51% gold, 46% silver); OCF US$645M; cash cost US$548/GEO (VERIFIED).
- EV / EBITDA:
  - **22× TTM** (US$2,944M, SECONDARY)
  - ≈25× Q3 annualized (ASSUMED)
  - **≈32× at spot**: realized ≈US$4,014/GEO and a −18% mix-weighted price change (ASSUMED)
  - ≈42× on the lower deck (ASSUMED)
- P/E ≈28× (SECONDARY). Spot OCF yield ≈3.2% (ASSUMED).
- History (year-end EV/EBITDA, SECONDARY): 2022 18.8×, 2023 28.9×, 2024 27.7×, 2025 26.1×. Today's 22× trailing is
  inside that range, but the spot multiple is at the top of it.
- Peer: FNV 23.5× (SECONDARY).
- Returns: +27.7% over one year; −17% from the March 2026 high (SECONDARY).

**Guest claims.**
- "Royalty/streaming is the conservative way to play silver; formed at GMP": thesis **ASSUMED**; formation is a
  disclosed conflict.
- "Silver at US$44 from US$120": ≈**VERIFIED**. SI=F closing peak was US$115.08 on 2026-01-26 and US$46.50 now; the
  intraday high is likely near US$120 (ASSUMED).

**Verdict: no add.** Expensive × High.
- At about 3.4% versus Hooman's 2% cap, the valuation offers no argument for an exception to the cap. Whether and when
  to trim is Hooman's call under his rule.
- PAAS and AEM would add correlated precious-metals beta.

### 8. Silverco Mining — SICO (TSXV; OTCQB SICOF) — short card

- **Ticker trap:** this is **not Silvercorp Metals (TSX/NYSE: SVM)**. The host misspoke "Silvercorp" (extraction).
- **Business:** restarted two dormant Mexican silver mines.
  - La Negra (Querétaro) is producing and ramping to 2,500 tpd in H1 2027.
  - The Cusi (Chihuahua) mill is refurbished, with commercial production targeted for H1 2027.
- **Valuation (CAD):**
  - Market cap C$440.7M (56.28M × C$7.83, SECONDARY).
  - Cash C$36.2M (VERIFIED, Q3 release); debt ≈C$15.4M at Jun 30 (SECONDARY). EV ≈C$420M.
  - Q3 revenue C$24.6M; mine operating earnings C$3.4M; net loss C$1.1M (VERIFIED). EV/revenue ≈4.3× annualized
    (ASSUMED).
  - Cusi PEA (Sep 2026, at US$50 silver): after-tax NPV5 US$329M; 4.1 Moz AgEq/yr for 8.2 years; AISC US$24.86;
    capex US$20.9M (SECONDARY, company PEA summary).
  - Market cap US$310M ≈ **0.94× the Cusi NPV alone**, but the PEA deck is above today's US$46.50 spot.
- **Liquidity flag:** ≈81k shares/day ≈ C$0.6M/day (SECONDARY). Insiders 16%. US$15M optional prepayment facility on
  the Cusi offtake.
- **Guest claims:**
  - "3–5 Moz/yr in 1–2 years, 7–10 Moz expansion": **ASSUMED forecast**. Q3 was 348,578 oz AgEq ≈ 1.4 Moz/yr; the
    company goal is 10 Moz in three years.
  - "Peers worth C$1–1.5B vs C$420M": **UNVERIFIED**.
- **Conflict:** Wellings's network was in the early financing (disclosed).
- **Verdict: SPECIAL SITUATION** (restart/ramp micro-cap; loss-making). Not quality-first.
  - **Revisit on:** two quarters of Cusi commercial production at or below PEA AISC.
- **Holdings overlap:** none.

### 9. Heliostar Metals — HSTR (TSX) — short card

- **Business:** Mexican gold producer. La Colorada and San Agustín were bought from Alamos/Argonaut. It also owns the
  Ana Paula development project and Cerro del Gallo.
- **Valuation (USD; issuer reports USD):**
  - Market cap US$508.6M (285.06M × C$2.54 × 0.7025). Cash US$53.6M, no debt (VERIFIED). EV US$455M.
  - TTM EBITDA US$74.1M (SECONDARY) → **6.1×**; historical TTM EBITDA was negative before 2025.
  - Q3 results: revenue US$66.3M; net income US$10.2M; AISC US$1,948 (YTD US$2,072 vs guidance US$2,025–2,125)
    → 49% margin at spot, 36% on the lower deck (VERIFIED/ASSUMED).
  - P/E 12.1× trailing (SECONDARY).
- **Reserve life:** short. Veta Madre reserves are 48 koz, mined through 2027–28 (VERIFIED, Q3 release). Ana Paula
  aims at 100 koz/yr over 10 years; the feasibility study is due Q2 2027 and debt-financing talks are under way.
- **Liquidity flag:** ≈645k shares/day ≈ C$1.6M/day (SECONDARY). Six analysts; mean target C$5.46 (SECONDARY).
- **Guest claims:**
  - ">50 koz/yr": **VERIFIED** (guidance 50–55 koz).
  - "US$80–90M this year at US$3,600 gold": **REVISE** (TTM EBITDA US$74M at higher realized gold of US$4,243).
  - "~US$50M cash": **VERIFIED**.
  - "~7× the two mines": ≈**VERIFIED** (6.1×).
  - "Ana Paula feasibility soon; ~US$1,000 AISC; ~US$300M capex; funded without equity": timing **REVISE** (Q2 2027);
    economics **UNVERIFIED**; funding **ASSUMED forecast**.
  - "Cerro del Gallo 5 Moz": **UNVERIFIED**.
- **Verdict: SPECIAL SITUATION** (development optionality on short-life cash flows).
- **Holdings overlap:** none.

### Excluded by scope (one line each)

- **Cadillac Mines — CADY (TSX):** pre-production developer, out of scope. IPO at C$6.90 (TMX listing 2026-08-05);
  C$4.30 now. Guest is a former director and a locked-up personal holder.
- **Nouveau Monde Graphite — NOU (TSXV) / NMG (NYSE):** pre-production graphite developer, out of scope. The guest
  says "we're not in that."

## Guest track record — Mark Wellings / Timbercreek

**Documented past picks: none found.**
- No BNN Bloomberg Market Call or In the Money appearances were found before 2026-12-01 (web searches 2026-12-04/05).
  The extraction also notes no "past picks" segment. The spec's ≥3-appearance target **cannot be met**, so below are a
  3-trading-day baseline and affiliation proxies, labelled as such.

| Basket / proxy | Start (close) | End (2026-12-04) | Return | Benchmark, same dates | Tag |
|---|---|---|---|---|---|
| Pro Picks 2026-12-01: SICO 7.80→7.83, HSTR 2.30→2.54, CADY 3.84→4.30 (equal weight) | 2026-12-01 | 2026-12-04 | **+7.6%** | XIC +1.3%; XGD +5.8% | SECONDARY. Three days; not meaningful. |
| Mentions basket (LUN, ARG, AFM, PAAS, ERO, AEM, WPM; TSX lines, equal weight) | 2026-12-01 | 2026-12-04 | +2.7% | XIC +1.3%; XGD +5.8% | SECONDARY |
| CADY since listing (guest was a director; personal holder) | First close 2026-08-05: C$7.45 (IPO C$6.90) | C$4.30 | **−42.3%** from first close (−37.7% from IPO) | XIC −1.2%; XGD +3.0% | SECONDARY / VERIFIED IPO |
| Lithium Royalty Corp (LIRC) — guest co-founder | IPO C$17.00, TSX debut 2023-03-09 | Altius cash option **C$9.50** (agreement 2025-12-22) | **≈−44%** nominal, dividends excluded | XIC +93% (2023-03-08 → 2026-12-04; end dates differ, ASSUMED) | VERIFIED prices / ASSUMED comparison. yfinance has no LIRC history (delisted). |

**Credentials and firm (verification).**
- **Timbercreek Resource Fund** is an open-ended trust.
  - Launched as a private placement on 2026-10-20 (VERIFIED, newsfile release).
  - Manager: Timbercreek Investment Management Services. Bookrunner: Raymond James.
  - Portfolio manager **Adrian Morante** (spelling VERIFIED).
  - Investment committee: Wellings (chair), Morante and Fraser McEwen.
  - **No AUM or performance is public; the fund is too new to have a track record.** Manager registration with the
    Ontario Securities Commission (OSC) or the Canadian Securities Administrators (CSA) was not checked (UNVERIFIED).
- **Career** (MarketScreener and episode description; SECONDARY):
  - GMP Securities, MD investment banking, 1996–2014.
  - Infor Financial, principal, 2016–20.
  - GCM Mining, director, 2016–24.
  - Chair of Superior Gold.
  - Director of Li-Cycle and Eurotin.
  - Lithium Royalty Corp co-founder, vice-chair and EVP-technical.
  - Cadillac Mines independent director.
  - Geological engineer (1988), with operating stints at Inco Thompson and Hemlo (guest claim).

**Conflicts (disclosed on air; VERIFIED from extraction):**
- Silverco: involved in early financing.
- Cadillac Mines: former director and locked-up personal holder; the fund is "evaluating" it.
- Lithium Royalty Corp: co-founder.
- Lundin Mining IPO and Silver Wheaton formation: worked on both at GMP.
- Timbercreek: director/advisor.
- **Two of his three Pro Picks (SICO, CADY) are names he personally financed or directed.**

**Judgment (ASSUMED).**
- He is a credible resource-finance veteran (banker/financier) rather than a portfolio manager with a public
  stock-picking record.
- The two verifiable financing/founding outcomes are both negative: LIRC about −44% from IPO to takeout, and CADY about
  −38% from IPO.
- Treat his Pro Picks as deal-flow ideas with conflicts, not as value screens. His macro comments are thesis
  statements, not evidence.

## Sources (accessed 2026-12-04/05)

**Episodes and extraction**
- Episodes: https://www.youtube.com/watch?v=NV0bCElw6BI ; https://www.youtube.com/watch?v=epqaW8kvi5g
- In the Money Pro Pick page: https://inthemoneypod.com/propick/3-mining-stocks-for-the-risk-ready-investor/
- Episode summary: https://podcastrex.com/shows/in-the-money-with-amber-kanwar/gold-silver-copper-how-to-profit-from-the-commodity-sell-off
- Extraction: `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/picks/batch1.md` (lines 87–135)

**Issuer primary documents (copies in `wellings/raw/`)**

| Company | Documents |
|---|---|
| LUN | Q3-2026 release: https://lundinmining.mediaroom.com/2026-11-04-Lundin-Mining-Reports-Third-Quarter-2026-Results,-Delivering-Strong-Financial-Performance-Amidst-Record-Copper-Prices<br>Reserves page: https://lundinmining.com/our-portfolio/reserves-resources/ |
| ARG | Q3 release: https://amerigoresources.com/_resources/news/nr-20261028.pdf<br>Production release: https://amerigoresources.com/_resources/news/nr-20261013b.pdf |
| AFM | Q3 MD&A: https://www.alphaminresources.com/wp-content/uploads/2026/11/5.1.2-MDA_2026_Q3_Final.pdf<br>2022 reserve/life-of-mine release: https://www.alphaminresources.com/2022/08/03/alphamin-announces-updated-mineral-resource-and-mineral-reserve-estimates-and-life-of-mine-schedule-for-mpama-north-tin-mine/ |
| PAAS | Q3 report: https://panamericansilver.com/wp-content/uploads/2026/10/Q3-Financial-Report.pdf<br>Reserves (Jun 30, 2025): https://www.sec.gov/Archives/edgar/data/771992/000077199225000077/nr2025reserves.htm |
| ERO | Q3 release: https://filemanager-cdn.mziq.com/published/1951db45-c927-4b21-b514-7cb902782309/ddf4c645-b752-4c2f-83a5-1cbab9c8c097 |
| AEM | Q3 release: https://s205.q4cdn.com/243646470/files/doc_news/2026/_AEM-News-Release-Q3-2026-FINAL.pdf<br>Reserves (Dec 31, 2025): https://www.agnicoeagle.com/English/news-and-media/news-releases/news-details/2026/AGNICO-EAGLE-PROVIDES-AN-UPDATE-ON-2025-EXPLORATION-RESULTS-AND-2026-EXPLORATION-PLANS---YEAR-OVER-YEAR-MINERAL-RESERVES-INCREASE-2-TO-55-4-MOZ-INDICATED-MINERAL-RESOURCES-INCREASE-10-TO-47-1-MOZ-AND-INFERRED-MINERAL-RESOURCES-INCREASE-15-TO-41-8-MOZ/default.aspx |
| WPM | Q3 exhibit 99.1: https://www.sec.gov/Archives/edgar/data/1323404/000119312526450320/d152875dex991.htm |
| HSTR | Q3 release: https://www.heliostarmetals.com/_resources/news/2026/20261113_Heliostar%20Press%20Release%20Q3_2026.pdf |
| SICO | Q3 filing release: https://www.silvercomining.com/news-releases/silverco-mining-announces-filing-of-q3-2026-financial-statements-and-mda |

**News and secondary**
- ERO Tucumã suspension: https://www.mining.com/ero-copper-halts-brazil-mine-after-water-overflows/ ; https://markets.ft.com/data/announce/detail?dockey=1330-9885767en-1R7O44G79J9ECIS4DEPEVPIJQL
- Tucumã life of mine: https://www.nsenergybusiness.com/projects/tucuma-operation-brazil/
- Tin price: https://thevaultreport.com/lme/tin ; https://tradingeconomics.com/commodity/tin
- Bisie profile: https://miningdataonline.com/property/3449/profile.aspx?pid=3449

**Guest, fund and track record**
- Timbercreek Resource Fund: https://www2.newsfilecorp.com/release/319965/Timbercreek-Resource-Fund-Announces-Launch-of-Private-Placement-Offering ; https://tcalternatives.com/timbercreek-resource-fund/
- Wellings roles: https://www.marketscreener.com/insider/MARK-WELLINGS-A1DFU0/
- CADY listing: https://www.tsx.com/en/news/new-company-listings?id=2470
- LIRC IPO: https://www.newswire.ca/news-releases/lithium-royalty-corp-announces-completion-of-initial-public-offering-831714300.html
- LIRC–Altius deal: https://markets.ft.com/data/announce/full?dockey=600-202512220730BIZWIRE_USPRX____20251222_BW835302-1

**Market data**
- yfinance (Yahoo Finance) quotes, financials and history, pulled 2026-12-04. Raw JSON is in `wellings/raw/`.
