# Wave 1 — Electricity GENERATION exposure for 2027 (+ "Does the Utilities sleeve matter?")

Research only — no trades, not advice. Prices are 2026-12-11 closes (yfinance, pulled 2026-12-12). Author: research agent (Copilot CLI), 2026-12-12. Status: COMPLETE for wave 1.
Confidence labels: VERIFIED = primary source / reproducible calc; SECONDARY = reputable secondary or vendor data; ASSUMED = my stated planning assumption; UNVERIFIED = not confirmed.

**Contents:** 1 Bottom line · 2 Explainer (Utilities vs IPPs vs nuclear vs grid) · 3 Candidate table · 4 Does the Utilities sleeve matter? · 5 Red team · 6 Recommended implementation · 7 Sources · Appendix A: raw evidence log

---

## 1. Bottom line

1. **VPU is not a generation bet.** About 89% of it is regulated utilities, wires-only utilities, gas utilities and water companies. Only about 11% is independent power producers (IPPs): CEG 5.4%, VST 3.1%, plus about 1.4% NRG and about 1.0% TLN (the NRG/TLN weights are estimates). XLU's IPP share is 10.4% (issuer file dated 2026-12-10, VERIFIED). Hooman's VPU holding therefore gives him only about **$1.4k of real generation economics (~0.2% of the portfolio)**. Statistically, VPU behaves like a bond proxy: it falls about **0.48% for every +10bp rise in the 10-year yield**, has an equity beta of 0.33, and its correlation with AI stocks is −0.05 (VERIFIED, reproducible calc).
2. **The best way to own generation for 2027 is a few direct, investment-grade, heavily hedged IPP leaders, mainly VST and CEG.** Both have *raised* guidance while their shares fell 28–40% over 1 year. As a result, their valuations have compressed by about 30–40% compared with their own 52-week highs (VERIFIED from company guidance plus my calculations):
   - **VST:** about 7.6× 2027E EBITDA and an ~11% 2027 FCF yield. Its 2027 output is 98% hedged, and it is rated BBB- by S&P and Fitch.
   - **CEG:** 16.9× 2027E EPS.
   - **BEPC** adds contracted hydro/renewables with lower AI-beta and a 4.7% yield.
3. **Answer to "does the Utilities sleeve matter?": Yes, but as a defensive hedge, not as a generation or AI-power play.** Its job is to diversify away from ADBE, AI and equity risk, and it helps most in a recession when rates fall. It is the *wrong* tool in a hiking cycle or stagflation. Its yield is 2.77% against a 4.88% 10-year Treasury, and regulators push back on rate increases when customers' bills are already high.
   - **Recommendation:** restructure the sleeve. Cut the VPU target from 2.5% to **2.0%** (the current holding, so no trade is needed) and add a **separate 2.0% "Generation" sleeve**. The Utilities + Generation total becomes 4.0%, which uses **1.5 points** of the 6 available from the global core.
4. **Generation sleeve (2.0%) by position.** Execution is staged:
   - **VST 1.0%.**
   - **CEG +0.5%**, on top of the 0.5% already planned in the nuclear sleeve, for a total direct CEG weight of 1.0%. Including what NLR and VPU hold, CEG is about 1.26%, under the 2% cap.
   - **BEPC 0.5%.**
   - **Now (starter tranches):** about half of the sleeve.
   - **On confirmation:** the remainder after Q4 results in February 2027.
5. **Drop or avoid these names:**
   - **CPX.TO:** being taken private at C$85, so it is merger-arb only.
   - **TA.TO:** its data-centre deal is still only an MOU, and its forward P/E is 32×.
   - **OKLO/SMR:** pre-revenue and diluting shareholders.
   - **NRG:** the cheapest name, but retail-heavy, with higher leverage and recent earnings misses. Keep it on the watchlist.
   - **TLN:** good but pure PJM and highly levered. Keep it as the watchlist alternate to VST.
   - **Regulated "load-growth" single names** (ETR, SO, AEP): not needed, because VPU already holds them.
6. **The biggest risk:** IPP *stocks* trade as AI proxies. They have equity beta of 1.5–1.75, correlation of about 0.4 with an AI basket, and annualized volatility of 50–59%. They have already fallen 25–32% since October. Their *earnings* are mostly hedged or contracted with several investment-grade hyperscalers, so cash flows do not depend on any single AI winner, but share prices will still swing with AI sentiment. Positions are sized small for that reason.

Overall confidence: **MEDIUM-HIGH** on the diagnosis of what VPU holds and how it behaves; **MEDIUM** on the IPP valuation case; **LOW-MEDIUM** on near-term timing, because AI-credit stress is ongoing and NVDA is down 47.5% from its peak since October.

---

## 2. What Utilities vs IPPs vs nuclear vs grid each include (plain English)

| Bucket | What the company actually does | How it makes money | What drives the stock | Hooman's vehicles |
|---|---|---|---|---|
| **Regulated utilities** (most of VPU/XLU: NEE's FPL, SO, DUK, AEP, D, ETR, XEL, Fortis) | Owns poles, wires and often power plants in a franchise territory where it is a legal monopoly | A state regulator lets it earn an allowed return (about 9–10.5% ROE, ASSUMED typical) on the money it invests (its "rate base"). More load means more capex, a bigger rate base and earnings growth of about 5–8%/yr. Power prices are passed through to customers. | **Interest rates** (bond-like dividend), regulatory decisions, affordability politics | VPU (75 names) |
| **Wires-only utilities** (EXC, PCG, CNP, ES, FE, EIX ≈ 13% of XLU) | Transmission and distribution only; they generate no power | Same regulated model | Rates, regulators, wildfire liability (California) | Inside VPU |
| **IPPs / merchant generators** (VST, CEG, TLN, NRG; Capital Power and TransAlta in Canada) | Own power plants (nuclear, gas, coal) that sell into competitive wholesale markets (ERCOT, PJM) plus retail supply | **Market power prices and capacity payments**, increasingly locked in through 10–20-year contracts with data centers. Higher demand or higher gas prices mean higher margins. | Power and capacity prices, hyperscaler deals, **AI sentiment**; little rate sensitivity | CEG 7 sh; ~11% of VPU; ~10% of NLR |
| **Contracted renewables / hydro** (BEP/BEPC, NEE's NextEra Energy Resources) | Hydro, wind, solar and storage sold under long PPAs | Contracted, often inflation-linked cash flows | Rates (moderately), contract pricing, capital recycling | none today |
| **Nuclear fuel and technology** (CCJ, KAP, NXE, BWXT, Westinghouse, OKLO/SMR) | Mines uranium, makes fuel or components, or designs reactors | Uranium contract prices, reactor build-outs, government defence and naval work | Commodity cycle, policy, risk appetite | NLR, CCO.TO, UROY |
| **Grid / electrification equipment** (GEV, ETN, Siemens Energy, Mitsubishi Heavy, Bird Construction) | Builds turbines, transformers and switchgear, or performs grid construction | Equipment orders and backlog | Capex cycle, **AI capex** (GEV beta 1.8) | GEV, ETN, BDGI.TO (covered by grid agent) |

**One-line takeaway:** "Utilities" means getting paid a regulated return for building infrastructure. "IPPs" means getting paid for scarce electrons. Only IPPs (and contracted generators such as BEP) gain directly when power gets scarce or expensive.

---

## 3. Candidate table (2026-12-11 close)

Trend column: 1y % / 60d % / % of 52-week high (VERIFIED, reproducible). Rate column: % move per +10bp in the 10-year yield, holding the market constant (VERIFIED, reproducible regression, 2024-12 to 2026-12). ROIC was **not found** for any name from a reliable source; ROE (TTM, from yfinance) is shown instead (SECONDARY).

| Ticker | What it is | Theme purity | Quality | Valuation now vs history | Trend | Rate | Key risk | Proposed entry gate | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| **VST** (NYSE) | Largest US IPP: Texas (ERCOT) and PJM gas, nuclear and coal fleet, plus TXU retail | High. Merchant but **98% hedged for 2027**, 78% for 2028. Data-center PPAs: AWS 1.2 GW Comanche Peak (20-yr, from Q4-27) and Meta >2.6 GW of PJM nuclear (SECONDARY) | IG (S&P Dec-2025, Fitch BBB- Mar-2026, VERIFIED). ND/EBITDA 2.4× TTM; 2027 FCFbG guidance $4.3–5.1bn (VERIFIED); ROE 46%, op margin 23% (SECONDARY) | **~7.6× 2027E EV/EBITDA; ~11% FCF yield (9.1× P/FCF)** vs 12.9× at the 52w high (my calc). Fwd P/E 12.8; yield 0.74% | −27.7 / −12.5 / 69.9 | +0.53 (none) | ERCOT forward prices weak (~$30/MWh, battery glut); AI-sentiment beta 1.75; vol 54% | **Starter 0.5% now.** Add 0.5% if Q4 results (Feb-27) reaffirm 2027 EBITDA ≥ $7.7bn **and** price ≤ $152 (11× 2027 FCFbG/sh of $13.85) | **CORE BUY** |
| **CEG** (Nasdaq) | Largest US nuclear operator plus Calpine gas and geothermal fleet | High. Contracted nuclear: Microsoft (Crane), Meta (Clinton), new 20-yr Amazon and Google deals, Calvert Cliffs (SECONDARY/VERIFIED in Q3 release) | 2026 adj. EPS guidance raised to $12.50–12.80 (VERIFIED); ND/EBITDA 2.4×; 97.2% nuclear capacity factor; FCF TTM negative (Calpine deal, buybacks, uprate capex) | **16.9× 2027E EPS ($13.40 consensus)** vs ~29.8× at the 52w high on the same 2026 guidance (my calc); EV/EBITDA 10.8× TTM; yield 0.76% | −40.0 / −13.9 / 60.0 | +0.53 (none) | Trades with AI (−20% in 20d with no company news); federal data-center bills; FERC co-location rules | **+0.25% now** (to 0.5% total direct). +0.5% on confirmation: 2027 guidance (Feb-27) ≥ $13 and price ≤ $281 (21× 2027E) | **CORE BUY** (1.0% total across sleeves) |
| **BEPC** (NYSE/TSX; BEP is the LP) | Global hydro, wind, solar and storage; Westinghouse stake | Medium-high. Contracted. **Google Hydro Framework up to 3 GW** (VERIFIED, BAM PR 2025-07-15); Microsoft framework (UNVERIFIED in this pass) | LTM FFO $2.18/unit, +12% (VERIFIED); part of the gain came from asset sales; asset-level non-recourse debt (consolidated ND/EBITDA 7.6–13.6×, not meaningful) | **P/FFO ≈ 15.4×; yield 4.67%**; history not compiled | −10.3* / +13.8 / 79.1 | −0.26 (mild) | Rates and refinancing; complexity; dependence on asset-sale gains | **0.25% now; +0.25%** on a ≥5% pullback or yield ≥ 5.0% | **BUY (diversifier)** |
| **TLN** (Nasdaq) | PJM IPP: Susquehanna nuclear plus newly acquired gas plants | High; pure PJM. **AWS 1,920 MW** PPA ramping to 2032 (~$18bn, SECONDARY) | 2027 Adj. FCF guidance $1.50–1.75bn (VERIFIED); ND ≈ 3.4× 2027E EBITDA (my calc); $3bn buyback | ~9.3× 2027E EV/EBITDA; ~10.3% FCF yield; no dividend | −2.2 / +23.0 / 82.4 | +0.08 | Single-market PJM, capped capacity collar, leverage, vol 59% | Watchlist; alternate to VST if VST passes $152 | WATCH |
| **NRG** (NYSE) | Retail power (Reliant, Direct Energy, Vivint) plus LS Power generation fleet | **Medium-low** (retail-heavy). 1.2 GW BYOP data-center project | 2027 EPS guidance $8.05–10.05 (VERIFIED); ND/EBITDA 5.6× TTM; Q2 miss; $4bn asset sale for deleveraging | **10.7× 2027E EPS; ~15.5% FCFbG yield**; yield 1.96% | −42.5 / −8.5 / 53.2 | +0.18 | Leverage, retail margin squeeze, execution | Watch: revisit after the asset sale closes and leverage falls below 3× | WATCH (fails quality-first) |
| CPX.TO | Canadian IPP | — | — | Agreed **C$85 cash take-private** by Apollo + CPP (VERIFIED, multiple outlets); price C$82.62 | +36.7 / +35.4 / 99.7 | — | Deal break | n/a | **DROP** (merger-arb only) |
| TA.TO | Alberta hydro, gas and wind IPP | Medium. Keephills data-centre is an **MOU only** (230 MW initial, up to 1 GW) | 9M Adj. EBITDA −11% y/y (VERIFIED) | Fwd P/E 32.5; EV/EBITDA 11.8× | +3.9 / +18.8 / 95.7 | n/m | Execution; Alberta price | Revisit only if a definitive PPA is signed | AVOID |
| NEE | FPL (regulated) plus NextEra Energy Resources (largest renewables developer); merging with D | Medium (≈ ⅓ competitive generation, ASSUMED) | ND/EBITDA 8.1× TTM; FCF negative | Fwd P/E 18.3; yield 3.11% | +1.4 / −0.8 / 83.6 | −0.66 | All-stock D merger (close mid-2027 to late-2027; FERC/NRC); dilution | Hold via VPU only | Via VPU |
| SO / DUK / AEP / ETR / D | Vertically integrated regulated utilities with data-center load (ETR: Louisiana/Meta, SECONDARY) | Low (regulated return on generation) | ND/EBITDA 5.0–6.2×; FCF negative by design | Fwd P/E 16.7–19.6; yields 2.7–4.2% | SO +12.7, DUK +14.8, AEP +9.3, ETR +10.2, D +14.0 (1y) | −0.31 to −0.68 | Rates; affordability backlash (record $4.6bn of rate requests in Q3-26) | No single names; VPU suffices | Via VPU |
| FTS (TSX/NYSE) | Canadian regulated T&D/gas (ITC transmission) | Low (wires) | ND/EBITDA 6.2× | Fwd P/E 21.3; yield 3.14% | +20.9 / +8.9 / 97.0 | −0.69 (most rate-sensitive) | Rates | n/a | Not generation |
| **VPU** | Vanguard US Utilities (MSCI IMI Utilities 25/50), ER 0.09% | **~11% IPP**, ~89% regulated/wires/gas/water | — | P/E ~18.2 TTM; yield 2.77% (vs 10y 4.88%) | −0.8 / +0.8 / 89.5 | **−0.48** | Rates, regulation | Hold; no adds while 10y > 4.5% | **HOLD, target cut to 2.0%** |
| XLU / IDU | Same exposure (XLU 0.08% ER; IDU 0.37%) | 10.4% IPP (XLU, VERIFIED) | — | XLU P/E 17.4; yield 2.78% | ≈ VPU | −0.49 | same | No switch needed | — |
| NLR | VanEck Uranium & Nuclear | ~37% nuclear generators (PEG, CEG, Fortum, CGN Power); rest miners/fuel/SMR | — | P/E 19.3 (SECONDARY) | −42.2 / −29.5 / 47.4 | −0.22 | Uranium cycle; includes OKLO/SMR/CGN | Per the accepted nuclear plan | Nuclear sleeve |
| CCJ | Uranium plus 49% of Westinghouse | Fuel, not generation | ND/EBITDA 0.2×; realized U3O8 C$91.76/lb (VERIFIED) | Fwd P/E 38; EV/EBITDA 35.7× | −33.5 / −31.4 / 47.5 | −0.35 | Uranium price; Key Lake ramp | Per the nuclear plan | Nuclear sleeve |
| BWXT | Naval reactors and nuclear components | Nuclear supply chain | ROE 28%; ND/EBITDA 2.9× | Fwd P/E 24.1 | −30.9 / −13.8 / 53.1 | −0.10 | Defence budget | Per the nuclear plan | Nuclear sleeve |
| OKLO / SMR | Pre-revenue SMR developers | Speculative | Q2-26 revenue $1.2m / $75k; dilution (SECONDARY) | n/m | −82.4 / −87.1 (1y) | — | Dilution, solvency | none | **AVOID** |
| NUKZ / URNM | Nuclear and uranium ETFs (ER 0.85% / 0.75%) | NUKZ broader nuclear; URNM miners | — | — | NUKZ −21.5; URNM −37.1 (1y) | — | — | none (NLR already held) | No add |
| GEV / ENR.DE / 7011.T | Gas turbines and grid equipment | Equipment, not generation economics | GEV net cash | GEV fwd P/E 25.8; 58% of 52w high | GEV −2.5, ENR 0.0, MHI −25.0 (1y) | GEV +0.87 | AI capex cycle | **Grid agent covers** | Note only |

*BEPC's 1y figure may be distorted by how its share structure is price-adjusted (UNVERIFIED).

---

## 4. Does the Utilities sleeve matter?

**What it is:** a low-volatility (15.4% annualized), low-beta (0.33) bond proxy whose correlation with the AI basket is about zero (−0.05 over 1 year). It is **not** a power-scarcity play, since only ~11% is IPPs (≈ $1.4k).

| Scenario | VPU (regulated) | IPPs (VST/CEG) | Read |
|---|---|---|---|
| **Hiking cycle** (now: Fed raised to 4.00–4.25% on Dec 9; 10y 4.88%) | **Hurt.** About −0.5% per +10bp. Its 2.77% yield is 2.1pp below the 10-year, and borrowing costs rise for capex-heavy utilities with 5–6× leverage. | Neutral on rates. Hurt only through equity and AI beta. | Do not add to VPU now |
| **Stagflation** (inflation sticky, growth slow, gas ~$4) | Mixed. Regulators let costs through only after a lag (regulatory lag), and affordability politics bite (record $4.6bn of rate requests in Q3-26; 334 state affordability actions). | **Helped.** Higher gas prices set higher power prices, which widens margins on nuclear and unhedged gas output. 2027 is 98% hedged, so the benefit arrives mostly in 2028+. | IPPs are the better stagflation generation exposure |
| **Recession / AI bust** (rates fall) | **Helped.** Typically outperforms as yields fall; earnings are regulated and stable. | **Hurt hardest.** −25% to −32% drawdowns since October show how they trade with AI. Contracts protect cash flow but not the share price. | **This is why VPU still matters**: it hedges ADBE (57% of net worth), the AI sleeve and IPP positions |
| **Soft landing with AI capex continuing** | Lags (+3.8% YTD vs S&P +8.4%) | Re-rates up toward history | IPPs win |

**Verdict:** keep VPU, but recognise it as the portfolio's **defensive, anti-AI, recession hedge**, not its generation exposure. Cut the target from 2.5% to **2.0%** (no sale needed; current ≈ 2.0%) and stop topping it up while the 10-year is above ~4.5%. Revisit raising it back to 2.5% if the 10-year falls below 4.0% *or* the Fed pivots to cuts. Do not swap to XLU or IDU: they hold the same exposure, and XLU is only 1bp cheaper (a switch would add tax and transaction friction).

---

## 5. Red team: is the AI-power thesis already priced?

**It is less priced than a year ago.**
- CEG is −40%, VST −28% and NRG −42.5% over 1 year, while 2026 and 2027 guidance went *up*.
- The multiple on the same earnings compressed by about 30–40% (my calc).
- Private capital is paying a 33% premium to buy Capital Power at an EV of about C$21bn, which supports the valuation of contracted generation.
- **Counterpoint:** consensus targets (CEG mean $337, VST $197, SECONDARY) still assume the thesis works, and sell-side targets lagged on the way down.

**Doubts about data-center demand forecasts:**
- Planned data-center capacity is 102 GW (Deloitte, SECONDARY). Interconnection queues contain duplicates and speculative requests, so realized load usually comes in well below what is "planned".
- EIA's baseline is +3% demand in 2027 (VERIFIED). That is strong for utilities but far below the "hockey stick" implied in some equity narratives.
- AI-credit stress is real: Oracle spreads widened 178bp, neocloud and data-center bonds widened 61–290bp (SECONDARY), and NVDA is down 47.5% from its peak since Oct-1 (VERIFIED calc).
- If hyperscalers cut 2027 capex, new PPAs slow. Existing 20-year contracts with investment-grade counterparties (AMZN, META, MSFT, GOOGL had only +15bp spread widening) are the protection.

**Power-price and PPA risk:**
- ERCOT forwards are around $30/MWh because of a battery glut, which pushed VST toward the low end of its 2027 range (SECONDARY).
- Solar is adding the most new generation (+21% in 2026 and 2027, EIA).
- PJM capacity prices are capped at $325/MW-day under a political collar (VERIFIED). Upside is capped even though supply is 6.8 GW short; the collar covers four auctions, and what happens after it ends is UNVERIFIED.
- Gas at about $4 supports power prices; a gas collapse would hurt unhedged margins.

**Regulatory and political risk:**
- Affordability backlash: record bills of $222/month; Sen. Hawley's proposed data-center moratorium; the GRID Act pushing data centers off-grid; FERC rules on locating data centers at power plants ("co-location"), which already forced TLN to restructure its AWS deal to front-of-meter.
- For regulated utilities: rate-case pushback and the NEE–D merger approval (FERC/NRC, 12–18 months).
- The off-grid mandate is ambiguous for IPPs: it could *favour* IPPs that build dedicated on-site plants. Impact is UNVERIFIED.

**Correlation trap:** the IPPs' correlation with the AI basket is 0.36–0.46, and their equity beta is 1.5–1.75. Adding 2% of IPPs adds AI-*sentiment* risk even if the cash flows are diversified. One mitigant: IPPs' correlation with **ADBE** was *negative* (−0.17 to −0.31) over the past year, so they do not compound Hooman's single largest risk.

**What would change my mind:**
- VST or CEG cuts 2027 guidance by more than 10%.
- A hyperscaler cancels or renegotiates a contract.
- A federal moratorium is enacted.
- Hyperscaler 2027 capex guidance (late-Jan/Feb 2027) is cut by more than 15%.

---

## 6. Recommended implementation

The portfolio is assumed to be about $630k (implied by VPU ≈ $12.6k ≈ 2.0%), so 1 point ≈ $6.3k (ASSUMED).

**Sleeve structure (proposal; not yet confirmed by Hooman):**

| Sleeve | Old target | New target | Change |
|---|---|---|---|
| Utilities (VPU) — defensive hedge | 2.5% | **2.0%** | −0.5 (no trade; hold current 70 sh) |
| **Generation (new)** | — | **2.0%** | +2.0 |
| — of which from the freed Utilities target | | | 0.5 |
| — **of which from the Global equity core** | | | **1.5 of the 6 available points** |
| Uranium/nuclear (accepted plan) | 3.5% | 3.5% | unchanged (CEG 0.5% stays here) |
| Grid | 1.5% | ≥2.5% (grid agent) | — |
| **Direct power complex total** | 7.5% | **~10.0%** | Hooman must confirm a higher cap |

**Generation sleeve positions (2.0%):**

| Position | Target | Starter now | On confirmation (Feb–Mar 2027) | Approx. $ / shares at target |
|---|---|---|---|---|
| VST | 1.0% | 0.5% (~$3.15k ≈ 25 sh) | +0.5% | $6.3k ≈ 50 sh @ $125 |
| CEG (generation portion) | 0.5% | 0.25% | +0.25% | Total direct CEG across sleeves 1.0% ≈ $6.3k ≈ 28 sh (holds 7) |
| BEPC | 0.5% | 0.25% | +0.25% on ≥5% pullback / yield ≥5% | $3.15k ≈ 94 sh @ $33.6 |
| **Total** | **2.0%** | **1.0%** | **1.0%** | |

**Gates for the confirmation tranche (all must hold):**
1. **Fundamental.** Q4-2026 results (Feb 2027) must show VST reaffirming 2027 Adj. EBITDA ≥ $7.7bn, and CEG's initial 2027 guidance at ≥ $13.00/share.
2. **Valuation cap (do not chase).** VST ≤ $152 (11× 2027 FCFbG/sh of $13.85); CEG ≤ $281 (21× 2027E $13.40). If a cap is breached, hold the starter and wait.
3. **Demand.** Aggregate hyperscaler 2027 capex guidance (late-Jan/Feb 2027) is not cut by more than 15%.
4. **Policy.** No enacted federal data-center moratorium or off-grid mandate.
5. **Trend (optional tie-breaker).** Price reclaims its 50-day average (VST ~$137, CEG ~$262) *or* makes no new 20-day low for 2 weeks. This avoids buying a falling knife during AI-credit stress.

**Exit / kill triggers:**
- 2027 guidance cut by more than 10%.
- Loss of investment-grade rating (VST).
- Cancellation of a major hyperscaler PPA.
- Position above 1.5% of the portfolio for any single IPP: trim. This is a volatility-adjusted ceiling below the 2% cap because these names run at 50%+ volatility.

**Other rules:**
- **Per-company cap check:** CEG direct 1.0% + NLR look-through ~0.15% + VPU ~0.11% ≈ **1.26% < 2%**. VST 1.0% + ~0.06% via VPU ≈ 1.06%.
- **Account placement (ASSUMED; confirm with a tax adviser):** VST and CEG are US dividend payers, so put them in the **RRSP**. BEPC is a Canadian corporation and could also sit in the RRSP; avoid **BEP** (LP/K-1) in taxable accounts.
- **Funding:** fund from the Global equity core. **UROY** is slated for sale (~$0.7k) and can fund part of the CEG top-up.
- **Not recommended:** a utilities-ETF swap, single regulated utilities, SMR names, NRG/TLN for now, CPX.TO, TA.TO.

**Status:** `[PROPOSAL — NOT YET CONFIRMED]`. Hooman has not approved the sleeve restructure or the higher power-complex cap.

---

## 7. Sources (accessed 2026-12-12 unless noted)

- Prices, trend, regressions, correlations: yfinance (Yahoo Finance) daily closes to 2026-12-11; scripts are reproducible inline in this file's appendix description (VERIFIED calc).
- XLU holdings 2026-12-10: https://www.ssga.com/library-content/products/fund-data/etfs/us/holdings-daily-us-en-xlu.xlsx
- VPU holdings (as of 2026-10-31): https://stockanalysis.com/etf/vpu/holdings/ ; also https://portfolioslab.com/symbol/VPU/holdings
- NLR holdings 2026-12-11: https://stockanalysis.com/etf/nlr/holdings/
- Vistra Q3-2026 (2026-11-06): https://investor.vistracorp.com/2026-11-06-Vistra-Reports-Third-Quarter-2026-Results
- Vistra investment grade (2026-03-17): https://investor.vistracorp.com/2026-03-17-Vistra-Achieves-Investment-Grade-Credit-Ratings-from-S-P-and-Fitch
- Vistra Amazon/Meta PPAs (2026-02-27): https://www.world-nuclear-news.org/articles/ppas-support-extended-operations-at-vistra-plants
- ERCOT price softness (2026-10-29): https://elite.finviz.com/news/411949/vistras-third-quarter-must-show-whether-softer-ercot-prices-threaten-its-2027-outlook ; https://commercial.vistracorp.com/resources/ercot-market-snapshot-energy-procurement-strategy/ (2026-10-09)
- Constellation Q3-2026 (2026-11-09): https://www.constellationenergy.com/news/2026/11/constellation-reports-third-quarter-2026-results.html
- CEG 2027 consensus (2026-12-11): https://www.gngresearch.com/stock/CEG/forecast/
- CEG AI-linked selloff (2026-12-07, 2026-12-10): https://finance.yahoo.com/markets/stocks/articles/why-did-constellation-energy-stock-160700532.html ; https://finance.yahoo.com/markets/stocks/articles/constellation-energy-sinks-12-month-130151977.html
- Talen Q3-2026 8-K (2026-11-03): https://www.sec.gov/Archives/edgar/data/1622536/000162253626000084/a20261103q32026earningsrel.htm
- Talen–AWS PPA: https://dealflow.energy/deals/ppa-2025-002 ; https://fjordjournal.com/projects/salem/ (2026-10-06)
- NRG Q3-2026 8-K (2026-11-09): https://www.sec.gov/Archives/edgar/data/1013871/000101387126000022/nrgq32026ex991.htm
- NRG Q2 miss (2026-08-04): https://ca.investing.com/news/stock-market-news/why-is-nrg-energy-stock-tumbling-today-93CH-4775405
- Capital Power take-private (2026-12-03/04): https://www.investing.com/news/stock-market-news/why-is-capital-power-stock-surging-today-93CH-5065005 ; https://gazewire.com/economy/capital-markets/capital-power-soars-19-7-on-c-21-billion-take-private-by-apollo-and-cpp-investments
- TransAlta Q3-2026 (2026-11-03): https://www.sec.gov/Archives/edgar/data/1144800/000114480026000048/q32026newsreleasecombined.htm ; Keephills MOU (2026-02-27): https://transalta.com/newsroom/transalta-enters-memorandum-of-understanding-for-data-centre-development-at-keephills-site-with-potential-to-scale-up-to-1-gw
- Brookfield Renewable Q3-2026 (2026-11-03): https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q3/bep-q3-2026-press-release.pdf
- Brookfield–Google Hydro Framework (2025-07-15): https://bam.brookfield.com/press-releases/brookfield-and-google-sign-hydro-framework-agreement-deliver-3000-mw-homegrown
- NEE–Dominion merger (2026-05-18): https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/news-and-events/news-releases/2026-05-18%20NEED_PR_vFinal.pdf
- NEE selling pressure (2026-12-12): https://www.ainvest.com/news/nextera-energy-tops-trading-volume-with-1-point-11b-as-merger-uncertainty-and-revenue-misses-weigh-on-stock-2612/
- Cameco Q3-2026: https://www.cameco.com/invest/financial-information/quarterly-reports/2026/q3 ; call transcript (2026-10-30): https://www.fool.com/earnings/call-transcripts/2026/10/30/cameco-ccj-q3-2026-earnings-call-transcript/
- SMR/OKLO (2026-08): https://www.fool.com/investing/2026/08/27/oklo-and-nuscale-power-have-shed-a-combined-853-th/ ; https://finance.yahoo.com/markets/stocks/articles/nuscale-power-oklo-drop-5-173717296.html
- PJM 2028/29 BRA (2026-07-14): https://www.pjm.com/-/media/DotCom/about-pjm/newsroom/2026-releases/20260714-pjm-capacity-auction-procures-138318-mw-of-generation-resources.ashx
- EIA demand forecast (2026-01-13): https://www.eia.gov/pressroom/releases/press582.php ; EIA regional data-center load: https://www.eia.gov/todayinenergy/detail.php?id=67344
- Deloitte 2027 outlook (2026-12-08): https://www.deloitte.com/global/en/insights/industry/power-and-utilities/power-and-utilities-industry-outlook.html
- Fidelity utilities sector note (2026-12-11): https://clearingcustody.fidelity.com/insights/spotlights/equity-sector-performance-outlook/utilities-sector
- AI debt selloff (2026-12-02): https://www.channelnewsasia.com/business/analysisai-debt-selloff-exposes-growing-divide-in-financing-its-growth-6598471 ; (2026-11-25) https://www.kitco.com/news/off-the-wire/2026-11-25/ai-stocks-slide-fears-over-infrastructure-buildout-costs
- Hawley data-center bill (2026-12-11): https://www.kcur.org/housing-development-section/2026-12-11/josh-hawley-data-center-ban ; GRID Act S.3852: https://www.govtrack.us/congress/bills/119/s3852/text

---

# Appendix A — Raw evidence log

## A.1 Raw evidence log (batch 1 — prices, valuation snapshots)

### Price trend (yfinance auto-adjusted closes, 2026-12-11; reproducible calc) — VERIFIED (reproducible)
Cols: last close, 5d %, 20d %, 60d %, 1y %, % of 52-week high

| Ticker | Last | 5d | 20d | 60d | 1y | %52wH |
|---|---|---|---|---|---|---|
| VST | 125.45 | -2.8 | -6.7 | -12.5 | -27.7 | 69.9 |
| CEG | 225.93 | -8.9 | -19.9 | -13.9 | -40.0 | 60.0 |
| TLN | 360.81 | -5.2 | -6.7 | +23.0 | -2.2 | 82.4 |
| NRG | 96.77 | -2.6 | -1.3 | -8.5 | -42.5 | 53.2 |
| CPX.TO | 82.62 | -0.3 | +28.1 | +35.4 | +36.7 | 99.7 |
| TA.TO | 20.33 | -2.1 | +8.4 | +18.8 | +3.9 | 95.7 |
| BEP | 33.53 | -1.7 | +14.7 | +14.3 | +25.2 | 92.6 |
| BEPC | 33.61 | -2.1 | +12.4 | +13.8 | -10.3* | 79.1 |
| NEE | 80.04 | -8.5 | -5.5 | -0.8 | +1.4 | 83.6 |
| SO | 92.47 | -3.5 | +0.8 | +7.5 | +12.7 | 95.6 |
| DUK | 126.85 | -4.0 | -0.5 | +7.9 | +14.8 | 96.0 |
| AEP | 121.17 | -6.6 | -6.0 | +0.4 | +9.3 | 88.7 |
| D | 63.72 | -7.9 | -4.7 | +0.1 | +14.0 | 90.6 |
| ETR | 100.44 | -8.7 | -9.7 | -2.2 | +10.2 | 86.6 |
| FTS (NYSE) | 58.86 | -2.4 | +0.2 | +8.9 | +20.9 | 97.0 |
| VPU | 180.53 | -5.8 | -4.7 | +0.8 | -0.8 | 89.5 |
| XLU | 41.81 | -5.9 | -4.6 | +1.0 | -0.1 | 89.4 |
| IDU | 107.38 | -5.4 | -4.4 | +1.7 | +0.9 | 90.5 |
| NLR | 77.93 | -5.6 | -12.9 | -29.5 | -42.2 | 47.4 |
| URNM | 36.33 | -3.5 | -9.8 | -29.2 | -37.1 | 43.3 |
| NUKZ | 52.86 | -4.3 | -6.2 | -16.6 | -21.5 | 69.3 |
| CCJ | 63.53 | -3.8 | -11.3 | -31.4 | -33.5 | 47.5 |
| BWXT | 125.85 | -4.0 | +1.7 | -13.8 | -30.9 | 53.1 |
| OKLO | 18.13 | -8.2 | -25.8 | -54.3 | -82.4 | 17.2 |
| SMR | 2.74 | -23.0 | -43.2 | -69.7 | -87.1 | 12.9 |
| GEV | 684.93 | -12.8 | -16.3 | -25.9 | -2.5 | 58.3 |
| ENR.DE (EUR) | 123.02 | -5.4 | -6.3 | -12.3 | 0.0 | 65.6 |
| 7011.T (JPY) | 3017 | -0.7 | -4.4 | -18.7 | -25.0 | 58.5 |
| SPY | 705.29 | -3.1 | -6.8 | -7.3 | +3.4 | 90.5 |
| US 10y (^TNX, %) | 4.88 | | | | | |
| Nat gas NG=F ($/MMBtu) | 3.97 | +10.8 | +18.9 | +36.9 | -6.1 | 53.2 |
| WTI CL=F | 77.20 | -7.2 | -13.0 | -24.2 | +34.0 | 68.3 |

*BEPC 1y figure may be distorted by adjusted-price handling of the BEPC share structure; treat as UNVERIFIED.
VST answer to the brief's "VST? check": **VST −6.7% over 20 days, −12.5% over 60d, −27.7% over 1y, 69.9% of 52w high** (VERIFIED, reproducible).

### Valuation / quality snapshot (yfinance `.info`, pulled 2026-12-12) — SECONDARY (vendor-aggregated; TTM; GAAP distortions from hedges/M&A)
Dividend yield in %, margins as fraction, mcap/FCF/debt/EBITDA in $bn (CPX/TA in C$). ND/EBITDA = (totalDebt − cash)/TTM EBITDA, my calc.

| Ticker | Mcap | Trail P/E | Fwd P/E | EV/EBITDA (TTM) | Div yld % | Op margin | ROE | FCF TTM | ND/EBITDA (TTM) | Beta |
|---|---|---|---|---|---|---|---|---|---|---|
| VST | 42.6 | 17.0 | 12.8 | 8.2 | 0.74 | 0.23 | 0.46 | 0.90 | 2.4 | 1.40 |
| CEG | 79.4 | 18.2 | 16.9 | 10.8 | 0.76 | 0.18 | 0.18 | −5.37 | 2.4 | 1.15 |
| TLN | 15.7 | n/m | 11.2 | 37.0 (TTM EBITDA distorted) | 0 | 0.03 | −0.17 | 0.94 | 13.7 (distorted) | 1.49 |
| NRG | 20.3 | 16.9 | 10.0 | 10.7 | 1.96 | 0.08 | 0.35 | 1.38 | 5.6 | 1.19 |
| CPX.TO | 13.0 | n/m | 32.0 | 18.9 | 3.36 | 0.10 | 0.01 | −0.14 | 6.4 | 0.41 |
| TA.TO | 6.4 | 185 | 32.5 | 11.8 | 1.38 | 0.22 | 0.06 | 0.35 | 4.1 | 0.44 |
| BEP | 22.9 | n/m | neg | 31.4 | 4.68 | 0.09 | −0.01 | −10.3 | 13.6 | 0.88 |
| NEE | 167.9 | 14.5 | 18.3 | 21.6 | 3.11 | 0.30 | 0.14 | −21.2 | 8.1 | 0.59 |
| SO | 107.7 | 21.1 | 18.7 | 12.5 | 3.29 | 0.27 | 0.12 | −5.1 | 5.0 | 0.28 |
| DUK | 98.9 | 18.6 | 17.7 | 11.7 | 3.42 | 0.28 | 0.10 | −6.0 | 5.6 | 0.30 |
| AEP | 66.0 | 19.8 | 17.5 | 12.9 | 3.20 | 0.24 | 0.11 | −7.8 | 5.8 | 0.45 |
| D | 56.1 | 21.0 | 16.7 | 13.2 | 4.19 | 0.31 | 0.09 | −7.8 | 6.2 | 0.58 |
| ETR | 48.0 | 23.0 | 19.6 | 13.3 | 2.71 | 0.25 | 0.11 | −5.1 | 5.2 | 0.43 |
| FTS | 30.4 | 23.5 | 21.3 | 12.1 | 3.14 | 0.29 | 0.08 | −2.9 | 6.2 | 0.42 |
| CCJ | 27.7 | 96 | 38.0 | 35.7 | 0.26 | 0.13 | 0.06 | 0.20 | 0.2 | 1.17 |
| BWXT | 11.5 | 30.9 | 24.1 | 26.1 | 0.86 | 0.10 | 0.28 | 0.29 | 2.9 | 0.75 |
| GEV | 181.3 | 18.0 | 25.8 | 33.6 | 0.29 | 0.08 | 0.93 | 22.1 (likely includes deposits) | net cash | 1.19 |

Notes: regulated utilities show negative FCF by design (capex funded by debt/equity, recovered via rate base). TLN TTM EBITDA (0.67bn) looks inconsistent with its acquisitions — do not rely on it (UNVERIFIED).

### Rate sensitivity (reproducible regression, yfinance, 2024-12-01 → 2026-12-11, n=508 daily obs) — VERIFIED (reproducible calc)
Model: daily return = a + b1·SPY return + b2·Δ(10y yield, pp). "Per +10bp" = b2×0.1. Negative = falls when yields rise, holding the market constant.

| Ticker | Equity beta (SPY) | Return per +10bp 10y | t-stat | Read |
|---|---|---|---|---|
| VST | 1.75 | +0.53% | 1.8 | NOT rate-sensitive; high equity/AI beta |
| CEG | 1.52 | +0.53% | 1.9 | same |
| TLN | 1.64 | +0.08% | 0.3 | same |
| NRG | 1.56 | +0.18% | 0.7 | same |
| BEP | 0.71 | −0.26% | −1.6 | mild bond-proxy |
| NEE | 0.29 | −0.66% | −4.8 | bond-proxy |
| SO | −0.02 | −0.68% | −6.9 | bond-proxy |
| DUK | −0.09 | −0.65% | −7.1 | bond-proxy |
| AEP | 0.08 | −0.58% | −5.4 | bond-proxy |
| ETR | 0.40 | −0.31% | −2.7 | partial (load-growth story offsets) |
| FTS | −0.07 | −0.69% | −8.7 | bond-proxy (strongest) |
| VPU | 0.33 | −0.48% | −5.9 | **bond-proxy** |
| XLU | 0.33 | −0.49% | −5.8 | bond-proxy |
| NLR | 1.36 | −0.22% | −1.1 | equity/commodity beta |
| CCJ | 1.53 | −0.35% | −1.3 | equity/commodity beta |
| BWXT | 1.34 | −0.10% | −0.5 | equity beta |
| GEV | 1.80 | +0.87% | 3.3 | cyclical-growth |

Key finding: **VPU behaves like a bond proxy (≈ −0.5% per +10bp in the 10y, equity beta 0.33). The IPPs behave like high-beta cyclical/AI-adjacent equities (beta 1.5–1.75) with no negative rate sensitivity.** They are different exposures.

### Look-through: what the Utilities ETFs actually hold
- **XLU, as of 2026-12-10 (issuer file, ssga.com holdings-daily-us-en-xlu.xlsx) — VERIFIED:** NEE 12.87, SO 8.09, DUK 7.53, **CEG 5.75**, AEP 5.06, D 4.32, SRE 3.86, ETR 3.65, XEL 3.64, EXC 3.43, ED 3.29, **VST 3.11**, WEC 2.87, PEG 2.75, AWK (water) 2.35, PCG 2.31, AEE 2.26, ATO (gas) 2.13, … **NRG 1.55**. **IPPs (CEG+VST+NRG) = 10.4%.** TLN not in XLU (not in S&P 500).
- **VPU, holdings as of 2026-10-31 (stockanalysis.com/Finnhub; prices 12-11) — SECONDARY:** 75 holdings; NEE 11.51, SO 6.97, DUK 6.55, **CEG 5.41**, AEP 4.67, D 3.86, SRE 3.71, ETR 3.39, XEL 3.29, EXC 3.11, **VST 3.08**, … top-10 = 52.5%. NRG and TLN are below the top-25 cutoff (<1.43%). Estimated IPP share ≈ CEG 5.4 + VST 3.1 + NRG ~1.4 + TLN ~1.0 ≈ **~11%** (NRG/TLN weights ASSUMED from market-cap scaling vs CEG).
- Remaining ~89%: regulated vertically-integrated electric utilities (NEE/FPL, SO, DUK, AEP, D, ETR, XEL…), wires-only T&D utilities (EXC, PCG, CNP, ES, FE, EIX ≈ 13% of XLU), gas LDCs (ATO, NI…), water (AWK). PEG and NEE also own some competitive generation (PEG merchant nuclear; NEE's NextEra Energy Resources contracted renewables) — not counted above.
- **Hooman's look-through:** VPU $12.6k × ~11% ≈ **$1.4k of IPP exposure (~0.2% of portfolio)**. The sleeve is ~89% regulated "rate-base compounders", not a generation bet. (ASSUMED portfolio ≈ $630k, implied by VPU $12.6k ≈ 2.0%.)
- **NLR (holdings 2026-12-11, stockanalysis.com — SECONDARY):** nuclear *generators* PEG 11.0 + CEG 9.8 + Fortum 8.5 + CGN Power 7.4 ≈ **37%**; rest = uranium miners/fuel (CCJ 7.7, NXE 5.8, KAP 5.3, DML 3.9, Yellow Cake 3.7, PDN 3.6, UEC, LEU, UUUU…) and reactor tech/SMR (BWXT 7.5, OKLO 3.4, XE 3.1, SMR 1.8, NNE 0.8). So Hooman already has ~$0.7k of CEG via NLR plus 7 CEG shares directly.

### Company fundamentals from primary releases (batch 2)
- **VST Q3-2026 (investor.vistracorp.com, 2026-11-06) — VERIFIED:** 2026 Ongoing Ops Adj. EBITDA guidance raised to $7.1–7.5bn; FCFbG $4.3–4.7bn. **2027 guidance initiated: Adj. EBITDA $7.7–8.5bn; FCFbG $4.3–5.1bn.** Hedged ~100% of 2026, ~98% of 2027, ~78% of 2028 generation. Lotus gas plants acquired; Moss Landing partial impairment. Contracts: AWS 1,200 MW Comanche Peak 20-yr PPA (delivery from Q4-2027, full by 2032) and Meta >2,600 MW 20-yr PPAs across PJM nuclear (World Nuclear News 2026-02-27 — SECONDARY). Derived (my calc): EV ≈ $42.6bn mcap + ~$19bn net debt ≈ $61.6bn → **~7.6× 2027E EBITDA (midpoint $8.1bn)**; 2027 FCFbG midpoint $4.7bn / $42.6bn mcap ≈ **11% FCF yield** (~9× P/FCF). At the 52w high (~$179.5) the same 2027 FCFbG implied ~12.9× → multiple compressed ~30%.
  - Caveat: ERCOT forward prices weak (~$30/MWh "battery glut, mild weather"); management had guided 2027 toward the low end of an earlier range (finviz/Reuters-type preview 2026-10-29 — SECONDARY).
- **CEG Q3-2026 (constellationenergy.com, 2026-11-09) — VERIFIED:** Q3 adj. op EPS $5.06 vs $3.04; **2026 guidance raised/narrowed to $12.50–12.80**; Calpine now consolidated; agreed to acquire Rhode Island State Energy Center; long-term Calvert Cliffs agreement; Google collaboration on new nuclear; new 20-yr 270 MW deal; conditional DOE loan commitment up to $5bn for uprates; nuclear capacity factor 97.2%. 2027 consensus EPS $13.40 (21 analysts; gngresearch 2026-12-11 — SECONDARY) → **P/E 16.9× 2027E**, 17.9× 2026 guidance midpoint. At 52w high ($376) it was ~29.8× the same 2026 guidance → multiple compressed ~40% while earnings guidance went *up*.
- **TLN Q3-2026 (SEC 8-K ex-99, 2026-11-03) — VERIFIED:** 2026 Adj. EBITDA $2.05–2.20bn, Adj. FCF $1.225–1.325bn; **2027 Adj. EBITDA $2.50–2.85bn, Adj. FCF $1.50–1.75bn** (+26%/+27% at midpoints); buyback upsized to $3.0bn through 2028 incl. $1.5bn ASR. Derived: 2027 FCF midpoint $1.625bn / $15.7bn mcap ≈ **10.3% FCF yield**; EV ≈ $15.7bn + ~$9.2bn net debt (yfinance) ≈ $24.9bn → ~9.3× 2027E EBITDA; net debt/2027E EBITDA ≈ 3.4×. Liquidity $1.6bn.
- **NRG Q3-2026 (SEC 8-K ex-99.1, 2026-11-09) — VERIFIED:** **2027 guidance: Adj. EPS $8.05–10.05 (mid $9.05), Adj. EBITDA $5.5–6.0bn, FCFbG $2.9–3.4bn.** Announced $4bn sale of select generation assets; plans $3bn total 2027 debt reduction; 1.2 GW "Bring Your Own Power" data-center project on track. Dividend $1.90/yr. Derived: **P/E 10.7× 2027E; FCFbG yield ≈ 15.5%**. But Q2-2026 EPS miss (−16.7% day) on LS Power interest/D&A, weaker Texas load/prices, Winter Storm Uri-related costs (investing.com 2026-08-04 — SECONDARY). Business is retail-heavy (Reliant/Direct Energy/Vivint) → lower generation purity.
- **Capital Power (CPX.TO) — VERIFIED via multiple outlets (investing.com 2026-12-03; gazewire 2026-12-04):** agreed all-cash take-private by Apollo Funds + CPP Investments at **C$85.00/sh** (EV ≈ C$21bn; 33% premium to 30-day VWAP; no financing condition). Price C$82.62 = 2.8% below deal price. **No longer an investable growth name — merger-arb only. DROP.** Read-across: private capital paying ~33% premiums for contracted IPPs = valuation support for listed IPPs.
- **TransAlta (TA.TO) Q3-2026 (SEC 6-K, 2026-11-03) — VERIFIED:** Adj. EBITDA C$264m (+11%), FCF C$0.29/sh; 9M Adj. EBITDA −11% y/y; production −14%. Data-centre at Keephills is still an **MOU** (Feb-2026: ~230 MW initial PPA, up to 1 GW, with CPP + Brookfield) — no definitive agreement found. Fwd P/E 32.5 (yfinance). Stock +18.8% in 60d, 95.7% of 52w high (likely sympathy with CPX take-private — ASSUMED). **Not compelling on quality or price.**
- **Brookfield Renewable (BEP/BEPC) Q3-2026 (bep.brookfield.com, 2026-11-03/04) — VERIFIED:** Q3 FFO $0.51/unit (+11%); LTM FFO **$2.18/unit (+12%)**; part of FFO came from asset-sale gains (Maine hydro, Colombia). Derived: BEP **P/FFO ≈ 15.4×; yield 4.68%**. Owns stake in Westinghouse (nuclear). ND/EBITDA high at consolidated level (asset-level non-recourse debt). BEP issues a US K-1 (partnership) → BEPC (corporation) is the cleaner vehicle (ASSUMED tax-admin preference; verify with tax adviser).
- **NEE / Dominion merger — VERIFIED (joint press release 2026-05-18):** all-stock; D holders get 0.8138 NEE/sh; NEE holders 74.5%; close 12–18 months, needs FERC, NRC, HSR, shareholder votes. NEE fell 5 straight sessions to $80.04 on 12-11 amid merger/regulatory uncertainty and an equity-dilution worry; Q3 revenue miss (AInvest 2026-12-12 — SECONDARY). NEE = 11.5% of VPU; D = 3.9%.
- **Cameco Q3-2026 (cameco.com quarterly report) — VERIFIED:** avg realized uranium price C$91.76/lb (+8%); Westinghouse share of adj. EBITDA $143m in Q3; US–Korea non-binding framework up to US$120bn for up to 8 large reactors incl. 6 Westinghouse AP1000s. Long-term contracting at "three-digit" escalated base prices on small volumes (call transcript 2026-10-30 — SECONDARY).
- **SMR/OKLO:** −87%/−82% over 1y. NuScale Q2-2026 revenue $75k, 365m shares + $750m ATM; Oklo Q2 revenue $1.2m, net loss $48.5m (Yahoo/Motley Fool 2026-08 — SECONDARY). Pre-revenue, dilutive → fail quality gate.

### Demand / policy / market context (batch 2)
- EIA (press release 2026-01-13 — VERIFIED): US electricity use +1% in 2026 and **+3% in 2027**, first 4 consecutive years of growth since 2007, driven by large computing facilities. EIA: highest load growth in ERCOT (~10%/yr avg 2025–27) and PJM (~3%/yr).
- Deloitte 2027 Power & Utilities Outlook (2026-12-08 — SECONDARY): data-center IT capacity +26% to 38 GW (Q3-25→Q3-26); planned +47% to 102 GW; utility capex record $276bn in 2027 (+38% vs 2025); residential bills record $222/mo (Jul-2026); record $4.6bn rate-increase requests in Q3-2026; 334 state affordability actions in one quarter → **affordability backlash is the regulated-utility risk.**
- PJM 2028/29 BRA (pjm.com 2026-07-14 — VERIFIED): cleared at the **FERC-approved cap $325/MW-day** (third consecutive capped auction), **6,831 MW short of reliability requirement**; only 525 MW new generation cleared. → scarcity is real but capacity revenue is **capped by a political collar** (upside limited, downside floored).
- Fidelity sector note (2026-12-11 — SECONDARY): MSCI US IMI Utilities 25/50 (VPU's index) +3.83% YTD through Nov-30 vs S&P 500 +8.41%.
- AI-credit wobble: AI-related bonds sold off since October; Oracle spreads +178bp in 3 months vs +15bp for GOOGL/AMZN/META/MSFT; >$500bn AI debt issued YTD (Reuters/CNA 2026-12-02 — SECONDARY). CEG management (Q3 call) acknowledged "debt market concerns have rattled the AI and power thematic"; its counterparties are investment-grade hyperscalers.
- Political: Sen. Hawley bill (reported 2026-12-11, KCUR) proposes a 1-year data-center moratorium unless operators pay full utility costs, etc.; separate GRID Act S.3852 would push new data centers off-grid. (SECONDARY; passage odds not assessed → UNVERIFIED impact.)

### AI-correlation and volatility (yfinance, 2025-12-01 → 2026-12-11 daily returns) — VERIFIED (reproducible calc)
Correlation vs equal-weight AI basket (NVDA, MSFT, ORCL, AVGO) | vs ADBE | vs SPY | annualized volatility %

| Ticker | AI basket | ADBE | SPY | Vol % |
|---|---|---|---|---|
| VST | 0.41 | −0.26 | 0.42 | 53.8 |
| CEG | 0.38 | −0.17 | 0.40 | 50.2 |
| TLN | 0.46 | −0.27 | 0.47 | 58.9 |
| NRG | 0.36 | −0.31 | 0.39 | 53.9 |
| BEPC | 0.30 | −0.12 | 0.38 | 33.3 |
| BEP | 0.33 | −0.15 | 0.38 | 28.1 |
| VPU | −0.05 | −0.20 | 0.16 | 15.4 |
| NEE | −0.17 | −0.15 | 0.07 | 21.5 |
| SO | −0.33 | −0.02 | −0.15 | 17.8 |
| DUK | −0.42 | −0.02 | −0.22 | 16.6 |
| FTS | −0.39 | −0.08 | −0.23 | 14.7 |
| NLR | 0.57 | −0.18 | 0.63 | 44.4 |
| CCJ | 0.53 | −0.12 | 0.61 | 51.1 |
| GEV | 0.48 | −0.31 | 0.53 | 56.6 |

Max drawdown since 2026-10-01: VST −32.3%, CEG −24.7%, TLN −17.2%, NRG −25.5%, BEPC −7.1%, VPU −6.3%, NLR −30.1%, NVDA −47.5%, ORCL −34.4%, ADBE −24.6%, SPY −11.5%.

Other pulled facts (yfinance .info 2026-12-12, SECONDARY): VPU yield 2.77%, ER 0.09%, TTM P/E 18.2; XLU yield 2.78%, ER 0.08%; IDU ER 0.37%; NUKZ ER 0.85%; URNM ER 0.75%; NLR ER 0.52%. VST shares 339.4m, 50d avg $137.48, 200d $148.58, mean target $197.49; CEG shares 351.6m, 50d $261.55, 200d $274.98, mean target $336.86; BEPC 50d $30.79, 200d $34.95, target $37.71.
VST investment grade: S&P upgrade 2025-12-02; Fitch BBB- 2026-03-17 (investor.vistracorp.com — VERIFIED).
Talen–AWS: 1,920 MW Susquehanna PPA (Jun-2025), restructured to front-of-meter after FERC rejection; ramp to full by 2032; revised PPA transition Apr-2026 (dealflow.energy; fjordjournal citing Talen 10-Q — SECONDARY).

### Open gaps (not found / not verified)
- ROIC for all candidates: not found from a reliable source (ROE shown instead).
- Exact NRG/TLN weights in VPU: not found (estimated).
- Historical forward P/E / EV/EBITDA series for each name: not compiled; "vs own history" uses current guidance applied to the 52-week-high price (a price-implied compression measure).
- BEP Microsoft framework agreement status in 2026: UNVERIFIED.
- Canadian withholding / US tax treatment of BEPC in an RRSP for a California resident: ASSUMED; confirm with a tax adviser.
