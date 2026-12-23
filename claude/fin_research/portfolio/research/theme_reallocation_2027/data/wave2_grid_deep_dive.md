# Wave 2 — Grid/electrification sleeve deep dive (GRID, HUBB, GEV, ETN, BDGI + alternatives)

**Status:** COMPLETE 2026-12-15. Synthesis was written by the main session from the saved raw batches after two agent crashes. Research only: no trades, no allocation edits. Prices are 2026-12-14 closes unless noted; CAD/USD is 0.6931.
**Builds on:** `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/theme_reallocation_2027/data/wave1_grid.md`

## Progress log (crash recovery)
- [x] Batch 1: prices, 52w high, 1y correlations, yfinance fundamentals for all names
- [x] Batch 2: own-history valuation (EDGAR EPS / FCF)
- [x] Batch 3: GRID holdings + alternative ETFs
- [~] Batch 4 (4a done; 4b gap-fill saved): company primary sources (HUBB, ETN, GEV, BDGI, PWR, others)
  - 2026-12-15 resume (after crash): 4a already covers GEV orders/backlog, ETN segment mix, HUBB segments. Remaining 4b = Siemens Energy, Prysmian, Hammond, Schneider, ABB/Hitachi refresh + any news since 2026-12-12 (GEV Dec investor update, ETN/HUBB). Wave 1 (2026-12-12) already holds VERIFIED snippets for these; reuse + spot-check only.
- [x] Batch 5: synthesis, sleeve, red team (main session, 2026-12-15)


## 1. Bottom line

- **The proposed sleeve stands, with small changes.** It is GRID ETF + HUBB, plus your existing GEV, ETN and BDGI, for about **3.0% (≈ $19.4k)**. None of the ~40 alternatives tested is clearly better than one of these names after quality, valuation versus its own history, AI dependence and broker access are all counted.
- **GRID is the only liquid ETF that is mostly grid *equipment*.** It holds about 54% equipment, 21% utilities, 11% contractors and 10% tech, across 121 names. It has $10.2B in assets and a 0.56% fee.
  - The others don't fit:
    - Most alternatives are mostly utilities: POWR 53%, ZAP 80%, ELFY 41%.
    - PAVE is broad US infrastructure with 20% materials and only ~4% utilities.
    - XLI is general industrials.
    - AIPO is explicitly AI-labelled.
    - VOLT and POW are tiny and cost 0.75%.
    - SGRD.TO simply holds GRID and adds a 0.15% fee on top.
  - GRID also gives you access to ABB, Schneider, Prysmian, National Grid and the Korean transformer makers (~2.1%), which you otherwise cannot buy easily.
- **HUBB earns the one new direct slot.** It is the most *utility-weighted* quality equipment maker: 55% of Q3 sales came from utility products.
  - It trades at about its 10-year median trailing P/E (24.9× vs 24.1×).
  - Its FCF yield of 4.2% is above its 2023–25 range of 3.6–4.0%.
  - ROIC is about 16% and FCF conversion about 99%.
  - Weakness: leverage rose after the $3B NSI deal.
- **Keep GEV and ETN; add to them only at the price gates.** Both are world-class, but both are now heavily data-center driven:
  - ETN's data-center revenue grew 65% and its trailing P/E is above its 10-year median.
  - GEV's Power segment (gas turbines) is 48% of revenue and still trades at ~26.5× forward earnings.
- **BDGI is the weakest *grid* fit, but a fine holding.** It is a Canadian hydrovac (excavation) service business.
  - Only part of its 30% utilities segment is electric grid; construction is 46%.
  - TTM FCF is negative because it is buying trucks.
  - It has the lowest correlation with the AI basket of any name here (weekly 0.08).
  - Keep it as a Build Canada / infrastructure diversifier; don't add.
- **Best alternatives (watchlist, not buys now):**
  - **Siemens Energy:** strongest grid growth, at ~21× FY27 net income versus GEV's ~26.5× forward earnings. It overlaps GEV, so own one, not both.
  - **Hammond Power (HPS-A.TO):** Canadian transformer maker at C$171.69. That is below the C$175 gate, but TTM FCF is negative and backlog fell 3.8% quarter on quarter, so wait for Q4.
  - **Valmont (VMI):** trailing P/E 14.8× vs a 25.4× 10-year median; low AI correlation. Its segment mix is unverified.
  - **Powell (POWL):** ≤ $135.
- **Honest caveat:** this sleeve does **not** escape AI. GRID has the *highest* weekly correlation with the AI basket of any vehicle tested (0.56). Data centers drive much of ETN, HUBB's Electrical segment, Schneider and GEV.
  - What it *does* do is diversify ADBE: almost every name here moved opposite to ADBE over the past year.

## 2. Value chain: where each name sits

| Link in the chain (plain English) | What gets built | Names (★ = proposed/held) |
|---|---|---|
| **Generation equipment** | Gas turbines, grid-scale generators, wind turbines | ★GEV (Power 48%, Wind 22%), Siemens Energy, Mitsubishi Heavy |
| **Transmission** (high-voltage "highways") | HV cable, towers/poles, HVDC converters, line construction | Prysmian, Nexans, Valmont (poles), ★GEV Electrification, Siemens Energy Grid Tech, Hitachi Energy, PWR, MYRG (construction) |
| **Substations and transformers** (step voltage up and down) | Power and distribution transformers, switchgear, protection | ★ETN, ★HUBB (Utility), ABB, Schneider, Hammond, Powell, HD Hyundai/LS/Hyosung (Korea) |
| **Distribution** ("local roads") | Poles, connectors, meters, fittings, grid automation | ★HUBB (Grid Infrastructure/Automation), PLPC, AZZ (galvanizing), Itron |
| **Behind the meter / buildings / data centers** | Low-voltage switchgear, UPS, busway, cooling, enclosures | ★ETN (Electrical Americas/Global), ★HUBB (Electrical), Schneider, Legrand, NVT, VRT, GNRC |
| **Field services** | Locating and safely excavating buried lines | ★BDGI |
| **Basket of all of the above + utilities** | — | ★GRID ETF |

## 3. Master comparison table

Sources: batches 1, 1b, 2 and 4 below (2026-12-14/15).
- Correlations are 1-year weekly; weekly is fairer for foreign listings.
- **"AI corr"** = correlation with an equal-weight NVDA/MSFT/ORCL/AVGO basket.
- **"vs own history"** = trailing GAAP P/E vs its 10-year median (FCF yield noted where helpful).

| Name | What it is | Grid vs data-center tilt | Fwd P/E | vs own history | ROIC (proxy) | FCF | Off 52w high | AI corr / ADBE corr | Access | Verdict |
|---|---|---|---:|---|---:|---|---:|---|---|---|
| **★GRID** | 121-stock global smart-grid ETF | Equipment 54 / util 21 / EPC 11 / tech 10% | 25.7 (fund P/E) | n/a | — | — | −24% | 0.56 / −0.04 | Schwab | **Core: KEEP PLAN** |
| **★HUBB** | Utility T&D components + electrical products | Utility 55% / Electrical 45% (DC-led) | 18.4 | 24.9 vs 24.1 med (≈ median); FCF yield 4.2% vs 3.6–4.0% | ~16% | 4.2% yield, 99% conversion | −23% | 0.31 / −0.19 | Schwab | **BUY (new direct)** |
| **★GEV** | Gas turbines, grid equipment, wind | Power 48 / Electrif. 31 / Wind 22% | 26.5 | 2025 P/E 36.9; too young for a median | ~9% (rising) | Down-payment-inflated | −40% | 0.23 / −0.23 | Held | **HOLD; add ≤ $600** |
| **★ETN** | Electrical equipment + aerospace | Elec. Americas 47 / Global 30 / Aero 13 / Mobility 10% (being sold); DC revenue +65% | 19.3 (23.1× 2026 adj. guide) | 31.7 vs 27.8 med (above) | ~15% | 3.3% yield, 87–93% conversion | −31% | 0.43 / −0.17 | Held | **HOLD; add ≤ $290** |
| **★BDGI** | Hydrovac excavation services (Canada/US) | Construction 46 / Utilities 30% | 18.2 | 31.1 trailing (no clean median) | ~10–14% | Negative TTM (fleet capex) | −25% | 0.08 / −0.06 | Held | **HOLD, no add** |
| PWR | Largest US grid contractor | Electric 82% | 27.1 | **53.3 vs 38.6 med (far above)** | ~8% | 3.6% | −25% | 0.24 / −0.19 | Schwab | Own via GRID (9.1%) |
| Siemens Energy | Turbines + Grid Technologies + wind | Grid Tech FY27 +22–24%, 21–23% margin | **~21** (calc) | n/a (turnaround) | ~35% FY26 (spiking) | Down-payment-inflated | −34% | 0.24 / −0.17 | Frankfurt or OTC ADR (UNVERIFIED) | **Best alternative to *adding* GEV; watch** |
| Schneider | Electrical equipment + software | Data center "driving growth" | 18.0 | n/a | ~13% | 110% conversion | −27% | 0.39 / −0.05 | Paris | Via GRID (6.6%) |
| ABB | Electrification + motion | Diversified | 22.6 | n/a | ~18% | 94% conversion | −22% | 0.36 / −0.13 | Swiss only | Via GRID (7.5%) |
| Hitachi | Conglomerate incl. Hitachi Energy | Mixed | 30.4 | — | ~11% | — | −7% | 0.43 / +0.36 | Tokyo | Pass (near high, ADBE-correlated) |
| Prysmian | HV/sub-sea cable | Transmission + Power Grid ≈ 35% | 15.9 | n/a | ~10% | €1.37B | −35% | 0.35 / −0.19 | Milan / OTC | Satellite ≤ €90; via GRID (3.65%) |
| Nexans | Cable | Grid-weighted | 11.1 | — | — | — | −38% | 0.28 / +0.05 | Paris | Watch (cheap, smaller) |
| Legrand | Building electrical, DC | Buildings/DC | 18.6 | — | ~10% | — | −17% | 0.34 / −0.14 | Paris | Pass (near high) |
| NVT | Enclosures, liquid cooling | DC-heavy | 15.5 | 23.7 vs 17–24 range | ~9% | 3.6% | −41% | 0.48 / −0.19 | Schwab | Reject (AI) |
| VRT | Data-center power/cooling | DC pure play | 17.3 | — | — | — | −55% | 0.42 / −0.19 | Schwab | Reject (AI mandate) |
| POWL | Custom switchgear | Oil & gas, utility, DC | 15.4 | (history distorted) | ~24% | 7.8% yield, net cash | −54% | 0.08 / −0.40 | Schwab | Satellite ≤ $135 |
| HPS-A.TO | Canadian dry-type/power transformers | DC + industrial + utility | 12.6 | — | ~19–26% (pre-deal) | **Negative TTM** | −52% | 0.49 / −0.03 | Questrade | Watch; Q4 gate (see §6) |
| VMI | Utility poles/towers + irrigation | Utility T&D (mix UNVERIFIED) | 15.1 | **14.8 vs 25.4 med (well below)** | — | 4.1% | −32% | 0.22 / −0.04 | Schwab | **Watch: verify segment mix** |
| PLPC | Utility line hardware | Utility | — | 22.3 vs 12.3 (far above) | — | — | −45% | 0.43 / +0.02 | Schwab | Pass (rich vs own history) |
| AZZ | Galvanizing / coil coating | Partial | 15.6 | ≈ median | — | — | −23% | 0.29 / −0.16 | Schwab | Pass (indirect) |
| WCC | Electrical distributor | Mixed | 13.2 | 18.1 vs 15.4 (above) | — | — | −24% | 0.41 / −0.07 | Schwab | Pass (levered, low margin) |
| GNRC | Backup generators | Residential + DC | 14.5 | 40.3 trailing | — | — | −31% | 0.22 / −0.11 | Schwab | Pass |
| EME | Electrical/mechanical contractor | DC-heavy | 15.5 | ≈ median | ~32% | 5.3% | −32% | 0.41 / −0.18 | Schwab | Pass (DC/AI tilt) |
| MYRG | T&D line contractor | Utility T&D | 17.5 | 22.4 vs 24.5 (below) | — | — | −45% | 0.18 / −0.22 | Schwab | Watch (cheaper PWR alternative) |
| MTZ / PRIM | Diversified contractors | Pipeline/telecom/solar | 13.6 / 11.9 | — | — | — | −62% / −69% | low | Schwab | Pass (broken charts, low quality) |
| WSP / STN / ATRL | Canadian engineering consultants | Some power & nuclear | 15.8 / 18.1 / 19.1 | — | ~10–11% | Good | −25% / −7% / −13% | 0.21 / **+0.31**, 0.05 / +0.21, 0.19 / +0.10 | Questrade | Not grid equipment; WSP/STN co-move *with* ADBE |
| ARE / BDT | Canadian construction | Infrastructure | 24.3 / 18.2 | — | low margins | — | −7% / −10% | low | Questrade | Pass (+84% / +180% in 1 year, near highs) |
| Korean transformer makers | HD Hyundai Electric, LS, Hyosung | Transformers | 16–27 | — | — | — | −54% to −64% | 0.22 / −0.17 | IBKR only | Excluded; ~2.1% via GRID |
| ACA, ATKR | — | — | — | — | — | — | — | — | No price data since Oct | Excluded (likely acquired; UNVERIFIED) |

## 4. Deep dives on the five names

### GRID: First Trust NASDAQ Clean Edge Smart Grid Infrastructure ETF
- **What you own** (holdings as of 2026-12-11, VERIFIED):
  - 121 stocks; the top 10 make up 57.6%.
  - Largest holdings: PWR 9.1, JCI 8.7 (HVAC/building controls, the least "grid" of the big holdings), ABB 7.5, ETN 7.4, Schneider 6.6, National Grid 4.8, E.ON 4.7, Prysmian 3.7, HUBB 2.7.
  - By country: US 45.6%, Switzerland 9, France 8.9, Germany 7.5, Italy 6.1, UK 5.0, Canada 2.5, Korea 2.9.
- **Overlap with your direct names:** ETN 7.4%, HUBB 2.7%, GEV 0.86%. A 0.72% GRID weight adds only about 0.05% of look-through ETN, so overlap is negligible.
- **AI content:** NVDA 1.34% + ORCL 0.95% ≈ 2.3%. On a 0.72% sleeve weight that is about 0.02% of the portfolio, which is immaterial.
  - The bigger AI exposure is *indirect*, through data-center-driven equipment makers. That is why GRID's correlation with the AI basket (0.56 weekly) is the highest in the set.
- **Cost and trading:** 0.56% fee, about $107M/day traded, 0.13% average spread (SECONDARY).
- **Why it beats the alternatives:**
  - It is the only liquid fund where equipment is more than half the weight.
  - Competitors are utility-dominated (POWR, ZAP, ELFY, ICLN), broad (XLI, PAVE), AI-labelled (AIPO, MTRX.TO), tiny and costly (VOLT, POW), or a wrapper (SGRD.TO).
  - It also gives clean access to European and Korean leaders (ABB, Schneider, Prysmian, HD Hyundai Electric, LS Electric) that are awkward to buy directly.
- **Weaknesses:**
  - 21% utilities (rate-sensitive).
  - 10% tech.
  - JCI as the #2 holding.
  - −1.13% median tracking difference.
  - It is 24% below its 52-week high but still on a ~26× fund P/E: not cheap, just less expensive.

### HUBB: Hubbell
- **What it does:**
  - **Utility Solutions** (55% of Q3 sales): connectors, insulators, arresters, meters and grid-automation gear that utilities buy for distribution and transmission.
  - **Electrical Solutions** (45%): wiring devices, fittings and enclosures for buildings, industry and data centers.
  - It acquired NSI, a $570M-revenue contractor-channel fittings maker, for $3.0B on 2026-06-09.
- **Q3 2026 results** (VERIFIED, 8-K):
  - Sales +25%: organic +11%, acquisitions +13%.
  - Utility organic growth was only ~+5%: Grid Infrastructure +13%, Grid Automation −4%.
  - Electrical organic growth was +22%, "led by strong datacenter markets".
  - Adjusted operating margin 25.5%.
  - FY26 adjusted EPS guidance $20.40–20.60; FCF ~90% of adjusted net income.
- **Quality:** ROIC ~15–17% across 2022–25; FCF conversion 83–104% (SECONDARY).
- **Valuation:**
  - 18.4× forward and 20.7× the 2026 adjusted EPS midpoint.
  - Trailing GAAP P/E of 24.9 is roughly its 10-year median (24.1) and below its 5-year median (26.9).
  - FCF yield of 4.2% is above its 2023–25 range.
  - Fair to slightly cheap versus its own history.
- **Risks:**
  - Net debt is about 3.1× EBITDA on yfinance figures after NSI, up from 1.4× (SECONDARY).
  - Utility organic growth is only mid-single-digit, so its growth now leans on data centers.
- **Why it earns the slot:**
  - It is the purest listed way to own *utility distribution/transmission spending* at a quality level.
  - It has low AI correlation (0.31) and moves opposite to ADBE (−0.19).

### GEV: GE Vernova (held, 8.013 sh ≈ $5.64k ≈ 0.90%)
- **What it does:**
  - **Power** (48% of Q3 revenue): gas turbines and services. This is the largest heavy-duty gas-turbine franchise.
  - **Electrification** (31%): grid equipment, HVDC, transformers, switchgear and software. Q3 orders were $5.37B and equipment backlog $42.2B.
  - **Wind** (22%): still loss-making; −$400–500M segment EBITDA expected in FY26.
- **Momentum** (VERIFIED, 8-K):
  - Q3 orders $29.3B (+96% organic); backlog $197B.
  - At Goldman Sachs on Dec 3, management pointed to a ≥$250B backlog by year-end 2027, ≥150 GW of contracted gas capacity, and "at least 13 GW" of Q4 gas contracts (SECONDARY-high).
- **Quality:** net cash of $12.6B; ROIC rising from negative to ~9%.
  - The FY26 FCF guide of $16–17B is inflated by customer down-payments and slot reservations, so it is not recurring.
- **Valuation:** ~26.5× forward (SECONDARY), 40% below its 52-week high.
- **Verdict: HOLD.**
  - Gas turbines are the most AI-linked part of this sleeve. Data centers are a key buyer, although utilities are the main customers.
  - **Gate correction:** Wave 1's "add if Q4 gas orders ≥15 GW" is *above* the company's own 13 GW floor. That is deliberate (require a beat), but be aware of it.
  - Add up to $1.5k only if Q4 gas orders are ≥15 GW **and** the price is ≤ $600.

### ETN: Eaton (held, 9 sh ≈ $2.86k ≈ 0.46%)
- **What it does:**
  - **Electrical Americas** 47% (29.8% margin) and **Electrical Global** 30%: switchgear, UPS, power distribution, transformers (via acquisitions) and, through Boyd, data-center thermal.
  - **Aerospace** 13%.
  - **Mobility** 10%, being sold to Dana for ~$1.1B.
- **Q3 2026 results** (VERIFIED):
  - Sales +28%, organic +19%.
  - Electrical backlog of more than $20B (+46%).
  - **Data-center revenue +65%** and DC orders +101% (SECONDARY).
  - FY26 adjusted EPS guidance $13.70–13.80.
- **Quality:** ROIC ~15%, rising; FCF conversion 87–93%.
  - Net debt is rising with the Boyd ($1.9B revenue) and COL Group (€810M) deals.
- **Valuation:**
  - Trailing P/E 31.7 vs a 10-year median of 27.8: **above its own history**.
  - About 23× the 2026 adjusted guide.
  - FCF yield 3.3%, slightly above its 2021–25 levels.
- **Verdict: HOLD; add only ≤ $290** (≈ 21× 2026 adjusted EPS).
  - Best-in-class operator, but it is now more of an AI data-center electrical play than a utility-grid play.

### BDGI: Badger Infrastructure (held, 65 sh ≈ C$4,908 ≈ US$3.40k ≈ 0.54%)
- **What it does:** runs about 1,882 hydrovac trucks. They use pressurised water and vacuum to safely expose buried pipes and cables.
  - End markets (2025 annual information form): construction 46%, utilities 30% (electric, gas, water, telecom), transportation/other 19%, industrial 5%.
  - It builds its own trucks and is planning a second US factory.
- **Q3 2026 results** (VERIFIED): revenue +21%, adjusted EBITDA margin 29.1%, debt 1.5× EBITDA.
  - 9-month capex of $153M nearly matches cash flow, so FCF is about zero or negative.
- **Valuation:** 18.2× forward; yfinance's EV/EBITDA of 20.2× may mix CAD and USD figures (UNVERIFIED).
- **Why keep it:**
  - Lowest correlation with the AI basket (0.08) and almost none with ADBE.
  - A Canadian company with a growing US share.
  - A real infrastructure-maintenance franchise.
- **Why not add:** it is not grid *equipment*, its electric-grid revenue share is unknown, and its FCF is consumed by fleet growth.

## 5. Alternatives: why not, or why yes

- **PWR (Quanta):** the best grid contractor (82% electric, $63.7B backlog). But its trailing P/E of 53× is far above its own 10-year median (38.6×) and ROIC is only ~8%. It is already GRID's #1 holding at 9.1%. *Own it via GRID.*
- **Siemens Energy:**
  - Grid Technologies is guided to +22–24% growth at a 21–23% margin in FY27, with a €52B grid backlog.
  - The group trades at ~21× FY27 net income, versus GEV's ~26.5× forward (my calculation; yfinance's 13.9× looks wrong).
  - Strongest pure-growth alternative. But it is the same business mix as GEV (turbines + grid + loss-making wind), trades only in Frankfurt or via OTC ADRs, and holding both doubles the gas-turbine bet.
  - *Watch. Consider it as a **swap target** if GEV ever runs back above ~$900 while Siemens Energy stays near 20× (ASSUMED trigger).*
- **ABB / Schneider:** top-tier quality (ABB ROIC ~18%), but neither trades on a US exchange, and both are already about 14% of GRID combined. *Via GRID.*
- **Prysmian / Nexans:** cable is a genuine transmission bottleneck. Prysmian is at 15.9× forward and 35% off its high; Nexans at 11.1×. *Satellite: Prysmian ≤ €90 (now €101.65). Nexans watch.*
- **Hammond Power (Canadian):**
  - The only listed Canadian transformer pure play, at 12.6× forward and 52% off its high.
  - At C$171.69 it is already **below the Wave 1 C$175 gate**.
  - But TTM FCF is negative, the AEG integration is early, backlog fell 3.8% quarter on quarter, and its AI correlation is high (0.49).
  - *Build Canada candidate, gated on Q4 results (§6).*
- **Valmont (VMI):**
  - Steel and concrete poles for utility T&D, plus irrigation.
  - Trailing P/E of 14.8× is far below its own 25.4× 10-year median. FCF yield 4.1%, AI correlation 0.22, ADBE correlation about 0.
  - **The most interesting value find in this pass.** But its segment mix and the reason for the low multiple are not yet verified.
  - *Watchlist; run a mini-review before buying.*
- **POWL:** high ROIC (~24%), net cash, 7.8% FCF yield, 54% off its high. But it is small, customer-concentrated (oil and gas, data centers), and its quarterly orders swing. *Satellite ≤ $135 (now $149.27).*
- **NVT / VRT / EME / GNRC:** heavy data-center or AI tilt (VRT is a DC pure play). *Rejected under the AI-limit mandate.*
- **PLPC / WCC / LFUS / Legrand / Hitachi:** either expensive versus their own history (PLPC 22× vs 12× median), lower quality (WCC levered, 6% margin) or near highs (Legrand, Hitachi). *Pass.*
- **MYRG:** a cheaper, utility-focused alternative to PWR, at 22.4× trailing vs a 24.5× median, 45% off its high, AI correlation 0.18. But quality is lumpier (FCF has been negative in some years). *Watch.*
- **Canadian engineering and construction (WSP, Stantec, AtkinsRéalis, Aecon, Bird):**
  - These are *services*, not grid equipment.
  - WSP and Stantec correlate **positively** with ADBE (+0.31 / +0.21). One possible reading, ASSUMED: the market treats knowledge-work consultancies as AI-disruption risks, just as it does ADBE. If so, they would *add* to your main risk.
  - Aecon and Bird are up 84% and 180% in a year, near their highs.
  - *Not for this sleeve.*
- **Korean transformer makers:** 54–64% below their highs, so possibly the best value in the sector. But they need Interactive Brokers. *Keep the exclusion; ~2.1% look-through via GRID.*

## 6. Final recommended 3.0% sleeve (proposal; prices as of 2026-12-14)

| Name | Shares now | Value now | Target | Starter **now** | Add the rest when | Stop/pause |
|---|---:|---:|---:|---|---|---|
| GEV | 8.013 | $5,638 | hold (~0.9%) | — | Add ≤ $1.5k only if Q4 gas orders ≥ 15 GW **and** price ≤ $600 | Sleeve pause rule below |
| ETN | 9 | $2,857 | hold (~0.46%) | — | Add ~$1.5k only ≤ $290 | — |
| BDGI.TO | 65 | US$3,401 | hold (~0.54%) | — | No add | Sell if adjusted EBITDA margin < 24% for 2 quarters (ASSUMED trigger) |
| **GRID** | 0 | — | ~0.72% (30 sh) | **15 sh ≈ $2,269** | +15 at ≤ $140, **or** by 2027-02-15 if no pause rule fires | — |
| **HUBB** | 0 | — | ~0.47% (7 sh) | **4 sh ≈ $1,695** | +3 at ≤ $400, **or** Q4 Utility organic growth ≥ +5% (late Jan) | Utility organic growth < +2% for 2 quarters → stop adding |
| Optional satellite (≤ 0.4%) | 0 | — | 0–0.4% | — | **HPS-A.TO** (~10 sh ≈ $1.2k) only after Q4 results (~early March 2027) show positive FCF **and** quarter-on-quarter backlog growth; **or** POWL ≤ $135; **or** Prysmian ≤ €90 | — |
| **Total** | | **$11,896 (1.90%)** | **≈ $19.4k (3.09%)** | **$3,964** | | |

**Sleeve-wide pause rules:**
- Pause all adds if **two or more hyperscalers cut 2027 capex guidance**, or if GEV's Q4 gas contracts come in **below its 13 GW floor**.
- Pause all adds if WoodMac's next survey shows large-transformer lead times **falling** sharply. That signals the shortage is ending, which would favour HUBB/MYRG-type names over transformer makers.

**Watchlist reviews to run before any further change:**
1. **VMI mini-review:** segment mix and why the multiple is low.
2. **Siemens Energy:** confirm US ADR access and liquidity.

## 7. Red team

1. **"Grid ≠ AI" is only partly true.**
   - Data centers now drive the fastest growth at ETN (+65% DC revenue), HUBB Electrical (+22% organic), Schneider, Eaton/Boyd and GEV's gas orders.
   - GRID's AI correlation of 0.56 is the highest of all vehicles tested.
   - The real AI hedges in this space are HUBB Utility, BDGI, VMI and MYRG.
2. **Utility capex may flatten after 2027** (Wave 1). This sleeve is a 2027 thesis, not a decade-long one.
3. **Leverage is creeping up** at HUBB (NSI) and ETN (Boyd, COL). Integration risk sits on top of a cyclical peak.
4. **FCF at GEV and Siemens Energy is flattered by down-payments.** If orders slow, cash flow reverses quickly.
5. **None of these is cheap in absolute terms.** HUBB sits at its median; ETN and PWR are above theirs; GRID trades at ~26×. They are 20–40% off their highs mostly because the AI trade de-rated, not because the businesses weakened.
6. **Data gaps:**
   - No free source for forward-P/E history.
   - ROIC figures are proxies (SECONDARY).
   - BDGI's EV/EBITDA may be currency-mixed.
   - VMI's segment mix is unverified.
   - ACA and ATKR status is unverified.

## 8. What would change the recommendation

- **GRID → swap** to a cheaper or purer fund only if a liquid equipment-majority ETF with a fee below 0.5% appears.
- **HUBB → drop** if Utility organic growth turns negative, or net debt stays above 3× EBITDA after FY27.
- **GEV → trim** above 1.5% of the portfolio, or if Q4 gas contracts are below 13 GW. Consider swapping into Siemens Energy if their valuation gap widens.
- **ETN → add** at ≤ $290. Reconsider if data-center orders fall for two quarters.
- **VMI → promote** to a direct slot if the mini-review confirms that T&D poles are at least 40% of sales and the low multiple reflects irrigation cyclicality, not broken economics.
- **HPS-A → buy** the satellite if Q4 FCF is positive and backlog grows.

## 9. Sources

- Primary filings and releases are linked inline in batches 3, 4a and 4b below: HUBB, ETN, GEV and PWR 8-Ks; BDGI Q3 release and annual information form; Siemens Energy, Prysmian, Schneider and Hammond releases; First Trust GRID holdings.
- Market data: yfinance pulls in batches 1, 1b and 2. Valuation history: EDGAR companyfacts (batch 2).
- Wave 1 sources: `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/theme_reallocation_2027/data/wave1_grid.md` §Sources.

---

# Appendix — raw evidence batches

## RAW batch 1 (2026-12-15) — prices & correlations (yfinance, last close 2026-12-14 US/TSX; 2026-12-11 for Paris/Milan/Frankfurt rows; 2026-12-15 Tokyo/Seoul)
Window 2025-12-15→2026-12-15. d = daily-return corr; w = weekly (Fri) corr (better for non-US listings due to time zones). AI = equal-weight NVDA/MSFT/ORCL/AVGO.
```
t last 52wH pct52wH r1y cAI_d cADBE_d cSPY_d cAI_w cADBE_w cSPY_w
GRID 151.26 198.22 76.3 -0.8 0.66 -0.27 0.80 0.56 -0.04 0.78
HUBB 423.76 552.52 76.7 -3.6 0.42 -0.27 0.54 0.31 -0.19 0.46
GEV 703.58 1174.17 59.9 3.5 0.50 -0.33 0.55 0.23 -0.23 0.43
ETN 317.45 458.55 69.2 -3.6 0.53 -0.36 0.61 0.43 -0.17 0.56
BDGI.TO 75.50 100.73 75.0 -2.4 0.34 -0.09 0.39 0.08 -0.06 0.30
ENR.DE 123.02 187.62 65.6 3.1 0.42 -0.29 0.53 0.24 -0.17 0.46
SU.PA 226.00 311.00 72.7 -5.4 0.46 -0.24 0.51 0.39 -0.05 0.45
ABBN.SW 68.76 88.56 77.6 18.4 0.43 -0.31 0.52 0.36 -0.13 0.52
6501.T 5420 5840 92.8 11.6 0.19 -0.04 0.14 0.43 0.36 0.49
PRY.MI 101.65 156.90 64.8 21.7 0.47 -0.27 0.52 0.35 -0.19 0.46
NEX.PA 102.80 164.88 62.3 -16.7 0.30 -0.16 0.34 0.28 0.05 0.41
LR.PA 131.25 157.54 83.3 6.0 0.41 -0.29 0.43 0.34 -0.14 0.41
NVT 109.32 183.79 59.5 7.2 0.59 -0.35 0.61 0.48 -0.19 0.56
VRT 170.58 375.86 45.4 5.6 0.56 -0.31 0.59 0.42 -0.19 0.48
POWL 149.27 321.60 46.4 36.8 0.44 -0.38 0.53 0.08 -0.40 0.26
HPS-A.TO 173.50 358.80 48.4 -0.1 0.51 -0.17 0.51 0.49 -0.03 0.57
6503.T 4858 6522 74.5 2.2 0.14 -0.16 0.20 0.33 -0.01 0.50
GNRC 204.16 295.54 69.1 28.9 0.37 -0.25 0.50 0.22 -0.11 0.33
ACA last print 2026-10-22 149.15 (no data since; likely acquired — see text)
VMI 397.31 581.82 68.3 -2.9 0.41 -0.20 0.54 0.22 -0.04 0.47
PLPC 265.01 480.52 55.2 16.3 0.50 -0.25 0.55 0.43 0.02 0.49
AZZ 123.67 159.61 77.5 15.1 0.32 -0.34 0.55 0.29 -0.16 0.56
ATKR last print 2026-10-16 94.96 (no data since; likely acquired — see text)
WCC 292.08 383.45 76.2 13.6 0.50 -0.27 0.64 0.41 -0.07 0.59
LFUS 362.00 487.15 74.3 40.0 0.49 -0.35 0.59 0.38 -0.28 0.48
MRN.PA 38.08 43.96 86.6 76.9 0.35 -0.21 0.41 0.44 -0.01 0.56
PWR 589.16 784.99 75.1 35.3 0.48 -0.36 0.54 0.24 -0.19 0.37
MYRG 275.84 501.13 55.0 25.1 0.41 -0.33 0.52 0.18 -0.22 0.37
MTZ 167.91 437.51 38.4 -23.8 0.41 -0.30 0.46 0.16 -0.25 0.40
EME 638.39 942.76 67.7 2.5 0.52 -0.35 0.57 0.41 -0.18 0.47
PRIM 63.42 202.53 31.3 -51.3 0.33 -0.19 0.38 0.20 -0.06 0.28
WSP.TO 203.99 270.58 75.4 -15.0 0.13 0.22 0.27 0.21 0.31 0.38
STN.TO 128.86 139.16 92.6 1.0 0.08 0.20 0.23 0.05 0.21 0.26
ATRL.TO 92.41 105.85 87.3 4.9 0.36 -0.03 0.48 0.19 0.10 0.46
ARE.TO 56.34 60.35 93.4 84.2 0.44 -0.11 0.47 0.13 0.11 0.32
BDT.TO 77.13 85.25 90.5 179.5 0.33 -0.07 0.37 0.07 -0.11 0.29
267260.KS 507000 1411059 35.9 -38.2 0.15 -0.18 0.16 0.22 -0.17 0.39
010120.KS 145600 318500 45.7 51.3 0.15 -0.10 0.12 0.24 -0.02 0.37
298040.KS 2078000 4601000 45.2 9.8 0.15 -0.10 0.16 0.22 -0.12 0.34
PAVE 50.93 59.88 85.0 4.8 0.46 -0.25 0.74 0.31 -0.11 0.62
ELFY 35.08 45.37 77.3 -0.6 0.58 -0.33 0.73 0.42 -0.14 0.64
CNRG 68.27 125.06 54.6 -25.1 0.61 -0.26 0.71 0.51 -0.02 0.64
ICLN 14.43 23.69 60.9 -12.1 0.56 -0.23 0.69 0.47 0.01 0.60
IGF 64.54 68.41 94.3 6.8 0.13 -0.14 0.43 -0.02 -0.06 0.35
XLI 162.15 186.01 87.2 4.5 0.44 -0.19 0.75 0.36 -0.01 0.73
POWR 23.37 28.04 83.3 -0.9 0.45 -0.37 0.61 0.28 -0.15 0.49
VOLT 31.59 42.05 75.1 7.9 0.54 -0.43 0.67 0.31 -0.31 0.55
ZAP 30.19 34.66 87.1 4.3 0.32 -0.37 0.52 0.16 -0.17 0.42
AIPO 21.64 34.77 62.2 -3.9 0.70 -0.35 0.75 0.56 -0.15 0.71
NVDA 123.62 238.86 51.8 -29.6 | MSFT 428.19 -9.1 | ORCL 98.60 -46.0 | AVGO 348.12 3.2 | ADBE 204.93 357.53 57.3 -41.6 | SPY 697.43 3.6
```
## RAW batch 1b — yfinance `info` fundamentals pulled 2026-12-15 (SECONDARY). FCFttm = sum of last 4 quarterly "Free Cash Flow" rows. Values in financial currency (fin). TSX EV/EBITDA may mix CAD mcap with USD financials (BDGI) — treat with care.
```
t cur fin mcap_bn fPE tPE EV/EBITDA opM ebitdaM ROE revG D/E netDebt_bn EBITDA_bn FCFttm_bn yfFCF divY adv3m
HUBB USD USD 22.4 18.4 24.9 17.1 20.1 24.3 23.4 24.6 129 4.95 1.60 0.93 0.55 1.43 587k
GEV USD USD 186.2 26.5 18.5 34.6 8.2 11.5 93.0 26.8 30 -12.62 5.05 17.11(SUSPECT) 22.10(SUSPECT) 0.28 3.39M
ETN USD USD 123.3 19.3 31.7 20.3 17.7 22.1 19.5 28.0 100 20.10 7.06 4.09 3.03 1.39 2.74M
BDGI.TO CAD USD 2.5 18.2 31.1 20.2 8.9 14.9 18.8 20.7 110 0.35 0.14 -0.01 -0.02 1.03 119k
ENR.DE EUR EUR 104.9 13.9 28.6 15.0 11.5 14.6 36.9 23.0 25 -8.18 6.48 7.99 6.51 0.57
SU.PA EUR EUR 133.5 18.0 27.5 16.9 17.9 20.3 18.6 9.8 84 16.29 8.52 NaN 5.37 1.85
ABBN.SW CHF USD 124.0 22.6 31.3 17.3 17.7 19.9 31.3 14.3 51 2.38 7.37 4.91 2.04 1.37
6501.T JPY JPY 23992 30.4 32.6 12.7 11.9 16.1 12.3 14.8 15 -939 1838 1150 1048 1.09
PRY.MI EUR EUR 31.1 15.9 25.8 16.7 6.7 9.2 16.8 NaN 67 2.95 2.05 1.68 0.13 0.87
NEX.PA EUR EUR 4.5 11.1 NaN 7.5 5.9 8.7 9.8 19.1 116 1.04 0.74 NaN -0.00 2.78
LR.PA EUR EUR 34.7 18.6 25.9 16.7 19.1 22.1 19.0 33.3 97 5.37 2.39 1.46 1.16 1.80
NVT USD USD 17.7 15.5 26.5 16.2 17.7 22.0 17.4 43.7 57 1.22 1.17 0.64 0.50 0.77
VRT USD USD 65.7 17.3 31.9 20.5 21.1 24.3 46.6 61.2 61 -0.35 3.19 3.11 2.96 0.17
POWL USD USD 5.4 15.4 24.7 16.7 21.1 21.8 29.9 33.1 0 -0.86 0.27 0.42 0.34 0.24
HPS-A.TO CAD CAD 2.1 12.6 28.7 14.7 11.3 13.1 19.1 104.4 133 0.41 0.17 0.08 0.03 0.67
6503.T JPY JPY 9868 29.4 19.3 13.3 8.6 11.2 12.1 14.7 7 -618 702 334 98 1.25
GNRC USD USD 12.0 14.5 40.3 21.0 8.6 13.4 10.6 16.2 47 1.02 0.62 0.41 0.34 0.00
ACA USD USD 7.3 30.4 36.8 15.3 12.3 18.8 8.0 1.7 51 1.08 0.55 0.13 0.06 (stale)
VMI USD USD 7.6 15.1 14.8 11.7 14.4 16.6 30.2 5.5 51 0.77 0.71 0.31 0.13 0.78
PLPC USD USD 1.3 NaN 22.3 12.2 10.2 13.4 12.0 17.6 13 -0.03 0.10 0.04 0.02 0.32
AZZ USD USD 3.7 15.6 22.3 11.0 16.7 22.1 12.3 16.7 40 0.56 0.39 0.21 0.16 0.78
ATKR USD USD 3.2 14.9 NaN 12.9 9.7 10.0 -11.9 8.1 72 0.57 0.29 0.06 0.31 (stale)
WCC USD USD 14.2 13.2 18.1 11.7 5.9 6.6 15.4 16.6 125 5.93 1.71 0.42 0.39 0.68
LFUS USD USD 9.2 16.0 294.3 14.3 18.1 23.1 1.4 22.7 26 -0.11 0.64 0.53 0.45 0.88
MRN.PA EUR EUR 0.9 11.0 62.2 8.4 9.0 14.3 1.8 0.2 63 0.46 0.17 NaN 0.01 2.34
PWR USD USD 88.8 27.1 53.3 25.2 7.1 10.0 18.0 57.4 71 5.20 3.74 3.16 3.14 0.09
MYRG USD USD 4.3 17.5 22.4 13.4 6.1 7.9 26.9 32.5 34 0.26 0.34 0.14 0.05 0.00
MTZ USD USD 13.5 13.6 27.3 12.9 4.9 7.9 14.5 29.9 112 4.22 1.37 0.40 0.14 0.00
EME USD USD 27.9 15.5 18.5 12.8 9.9 11.0 40.6 28.8 13 -0.21 2.17 1.48 1.29 0.25
PRIM USD USD 3.3 11.9 35.8 15.1 2.5 4.1 6.1 -10.4 81 1.06 0.29 0.04 0.04 0.50
WSP.TO CAD CAD 27.5 15.8 28.1 13.9 10.7 12.7 10.1 16.6 80 7.89 2.55 1.81 1.72 0.74
STN.TO CAD CAD 14.3 18.1 27.4 15.3 12.6 15.5 16.2 9.4 81 2.28 1.08 0.74 0.68 0.76
ATRL.TO CAD CAD 14.6 19.1 34.7 15.0 6.8 8.6 8.2 10.7 33 0.89 1.04 0.44 0.73 0.09
ARE.TO CAD CAD 3.9 24.3 NaN 17.7 2.5 3.3 -5.4 25.5 88 -0.18 0.21 0.60 0.62 1.37
BDT.TO CAD CAD 4.5 18.2 54.3 30.0 3.3 3.6 16.6 36.7 79 0.04 0.14 0.27 0.31 1.09
267260.KS KRW KRW 18248 16.0 NaN 14.4 25.5 27.2 41.2 18.5 8 -641 1230 359 333 1.78
010120.KS KRW KRW 21668 26.6 NaN 27.3 10.5 12.8 19.9 54.4 60 689 811 -61 -364 0.42
298040.KS KRW KRW 19350 17.5 NaN 20.2 13.1 14.6 25.1 7.2 20 -0.34 956 1184 916 0.36
```

## RAW batch 2 (2026-12-15) — own-history valuation & quality
**A. EDGAR XBRL companyfacts (VERIFIED reproducible calc):** fiscal-year-end close (yfinance, split-adjusted, not dividend-adjusted) ÷ FY diluted GAAP EPS from 10-K; FCF yield = (CFO − capex) ÷ (price × diluted weighted shares). GAAP EPS, so amortization-heavy acquirers look expensive. Forward-P/E and EV/EBITDA *history* were not available from a free reproducible source → own-history comparison uses trailing GAAP P/E and FCF yield (gap noted).
```
HUBB PE 2016-25: 22.3 30.8 15.2 20.2 24.4 28.6 23.3 23.7 29.1 26.9 | med10 24.1 med5 26.9 | FCFy 5.3 4.0 7.7 6.2 6.6 – – 4.0 3.6 3.7
ETN  PE 2016-25: 16.0 11.8 14.0 18.0 34.4 32.4 25.6 30.0 34.9 30.5 | med10 27.8 med5 30.5 | FCFy 6.8 6.1 7.0 7.2 5.3 2.3 3.1 3.0 2.7 2.9
GEV  PE 2024 58.9, 2025 36.9 | FCFy 1.9, 2.1
PWR  PE 2016-25: 27.7 19.6 15.8 14.9 23.5 34.3 42.9 43.2 52.4 62.1 | med10 38.6 med5 43.2 | FCFy – 2.1 1.4 4.4 8.2 1.2 3.3 3.6 3.1 2.5
EME  PE 2016-25: 23.8 21.4 12.3 15.0 38.1 18.0 18.3 16.2 21.1 21.7 | med10 19.6 med5 18.3 | FCFy 5.1 6.8 6.5 6.3 15.0 4.1 6.0 8.0 6.3 4.3
NVT  PE 2018-25: 17.5 19.8 – 23.6 16.2 17.5 34.6 23.7 | FCFy 7.5 6.7 7.7 5.2 5.5 4.7 5.0 2.2
MYRG PE 2016-25: 30.6 27.9 15.1 14.4 17.3 22.3 18.8 26.8 81.3 29.0 | med10 24.5 | FCFy 4.4 -6.8 7.3 1.3 12.9 4.5 5.8 -0.6 0.5 6.8
VMI  PE 2016-25: 18.5 32.5 24.0 22.3 26.2 26.9 28.5 34.4 17.8 24.6 | med10 25.4 | FCFy 5.5 2.1 3.3 6.4 5.7 -0.8 3.3 4.3 7.9 3.8
WCC  PE med10 15.4 med5 13.9 (2025 18.7) | GNRC med10 28.3 med5 39.5 (2025 50.7) | PLPC med10 12.3 med5 10.6 (2025 29.0) | PRIM med10 14.1 (2025 24.7) | MTZ med10 20.7 | AZZ med10 22.3 | LFUS med10 33.7 | VRT 2021-25 75.7 40.4 88.8 47.5
POWL: EPS history distorted by 2025 split restatement — not used.
```
Current trailing P/E vs own history (yfinance TTM, 2026-12-15): HUBB 24.9 (≈10y median 24.1; below 5y 26.9) · ETN 31.7 (above 10y 27.8; ≈5y 30.5) · PWR 53.3 (above 10y 38.6 and 5y 43.2) · EME 18.5 (≈ medians) · VMI 14.8 (well below 25.4) · WCC 18.1 (above 15.4) · GNRC 40.3 · PLPC 22.3 (well above 12.3) · MYRG 22.4 (below 24.5) · PRIM 35.8 (far above 14.1, depressed EPS) · AZZ 22.3 (≈22.3).
Current TTM FCF yield (FCFttm ÷ mcap, batch 1b): HUBB 4.2% (vs 3.6–4.0% 2023–25) · ETN 3.3% (vs 2.3–3.1% 2021–25) · PWR 3.6% (vs 2.5–3.6%) · EME 5.3% · VMI 4.1% · NVT 3.6% · POWL 7.8% · BDGI ≈ −0.5% (negative) · GEV not computed (yfinance FCF suspect; see GEV section).

**B. yfinance annual statements (SECONDARY; ROIC proxy = operating income × (1 − tax rate) ÷ yfinance "Invested Capital"; ASSUMED definition). FY order newest→oldest.**
```
HUBB 2025-22: FCF $0.87/0.81/0.72/0.45B conv(FCF/NI) 99/104/95/83% ND/EBITDA 1.4/1.1/1.7/1.3 ROIC~16/17/16/15%
ETN  2025-22: FCF $3.55/3.52/2.87/1.94B conv 87/93/89/79% ND/EBITDA 1.6/1.6/1.9/2.2 ROIC~15/14/12/10%
GEV  2025-22: FCF $3.71/1.70/0.44/-0.63B conv 76/110/–/– ND/EBITDA net cash ROIC~9/3/-9/-19%
BDGI 2025-22: FCF $0.04/0.04/0.02/0.00B conv 66/92/50/10% ND/EBITDA 1.6/1.3/1.5/1.7 ROIC~10/14/11/8%
PWR  2025-22: FCF $1.62/1.48/1.14/0.70B conv 158/163/153/143% ND/EBITDA 2.3/1.7/1.8/2.4 ROIC~8/9/8/7%
ENR.DE FY26-23: FCF €7.99/4.10/1.38/0.39B ND/EBITDA net cash ROIC~35/10/-1/-20%
SU.PA 2025-22: FCF €4.59/4.16/4.54/3.26B conv 110/97/113/94% ND/EBITDA 1.5/1.0/1.3/0.9 ROIC~13/11/11/12%
ABB  2025-22: FCF $4.47/3.88/3.52/0.53B conv 94/99/94/21% ND/EBITDA 0.6/0.6/0.9/0.9 ROIC~18/17/17/13%
PRY  2025-22: FCF €1.37/1.14/0.79/0.58B ND/EBITDA 1.2/2.6/0.8/1.4 ROIC~10/9/11/9%
LR.PA 2025-22: FCF €1.33/1.28/1.58/1.03B ND/EBITDA 1.9/1.4/1.0/1.2 ROIC~10/10/10/9%
HPS  2025-22: FCF C$-0.01/0.02/0.02/0.03B conv -12/34/37/62% ROIC~19/23/26/25%
WSP  2025-22: FCF C$2.09/1.22/0.81/0.65B ND/EBITDA 1.3/2.5/2.1/2.5 ROIC~10/8/9/7%
STN  2025-22: FCF C$0.79/0.50/0.42/0.23B ND/EBITDA 2.0/2.0/1.7/2.6 ROIC~11/11/11/9%
Hitachi FY26-23: FCF ¥1170/781/571/416B ROIC~11/9/8/9%
POWL FY26-23: FCF $0.42/0.15/0.10/0.17B net cash ROIC~24/26/28/14%
EME  2025-22: FCF $1.19/1.33/0.82/0.45B net cash ROIC~32/33/26/18%
NVT  2025-22: FCF $0.37/0.57/0.46/0.35B ND/EBITDA 1.8/3.1/3.1/1.9 ROIC~9/7/8/7%
```

## RAW batch 3 (2026-12-15) — GRID holdings (primary) and alternative ETFs
**GRID holdings, First Trust holdings page as of 2026-12-11 (VERIFIED primary):** https://www.ftportfolios.com/Retail/Etf/EtfHoldings.aspx?Ticker=GRID — 121 holdings ex-cash (129 rows incl. cash/FX); sum of market value ≈ $9.9B; top-10 = 57.6%.
Top 25: PWR 9.13 · JCI 8.74 · ABB 7.52 · ETN 7.41 · Schneider 6.62 · National Grid 4.76 · E.ON 4.66 · Prysmian 3.65 · HUBB 2.72 · NVT 2.35 · CSCO 2.31 · TSLA 2.21 · Terna 2.01 · Hydro One 1.86 · NVDA 1.34 · IBM 1.29 · TXN 1.25 · SAP 1.21 · Belimo 1.17 · SPIE 1.17 · HD Hyundai Electric 1.14 · Elia 1.12 · Siemens 1.10 · Red Eléctrica 1.08 · Equatorial 0.98. Others of note: LS Electric 0.98 · ORCL 0.95 · GEV 0.86 · Hitachi 0.84 · NKT 0.80 · Nexans 0.62 · MYRG 0.50 · Itron 0.49 · Mitsubishi Electric 0.35 · Legrand 0.21 · Hammond 0.16 · WCC 0.07 · GNRC 0.06 · MTZ 0.06. Not held: POWL, VRT, Siemens Energy, BDGI, WSP, Stantec.
My bucket mapping of First Trust's ICB-style classification (ASSUMED mapping, reproducible): electrical/industrial equipment 54.0% (incl. JCI 8.7%, which is HVAC/building controls) · utilities 20.8% · EPC/contractors 11.0% · tech (semis/software/IT) 10.1% (CSCO, NVDA, IBM, TXN, SAP, ORCL, ADI, IFX, NXPI…) · autos/consumer 2.8% (TSLA, BYD, Panasonic) · renewables equipment 1.2%.
Country (by listing suffix): US 45.6 · Switzerland 9.0 · France 8.9 · Germany 7.5 · Italy 6.1 · UK 5.0 · Brazil 3.2 · Korea 2.9 · Japan 2.8 · Canada 2.5 · Spain 1.9 · Taiwan 1.3 · other ~3.
Look-through of the AI basket inside GRID: NVDA 1.34 + ORCL 0.95 = 2.3% (plus CSCO/IBM/SAP AI-adjacent).
ETF.com (crawled 2026-12-13, SECONDARY): GRID AUM $10.3B, avg $ volume ~$108M/day, avg spread 0.13%, median 12-mo tracking difference −1.13%, ER 0.56%, 122 holdings.

**Alternative ETFs — yfinance `info`/`funds_data`, pulled 2026-12-15 (SECONDARY); ADV$ = 3-month mean of close×volume:**
```
GRID  AUM 10.21B ER 0.56% PE 25.7 ADV $106.8M | PWR 8.9 JCI 8.9 ETN 7.5 ABB 7.5 SU 6.5 NG 4.7 | ind 65 util 21 tech 11
POW   AUM 0.06B  ER 0.75% PE 24.3 ADV $0.9M   | PWR 5.9 ETN 4.5 Delta 4.2 PRY 4.2 POWL 3.9 BELFB 3.8 | ind 59 util 26 tech 15
VOLT  AUM 0.64B  ER 0.75% PE 23.1 ADV $9.6M   | APH 6.7 BELFB 6.6 NEE 5.9 PWR 5.7 AEP 5.6 POWL 5.4 | ind 42 util 34 tech 14
POWR  AUM 0.41B  ER 0.39% PE 16.8 ADV $6.0M   | NEE 6.5 PWR 6.0 GEV 5.2 ETN 5.0 EQT 4.7 SO 4.6 | util 53 ind 28 energy 13
ELFY  AUM 0.16B  ER 0.50% PE 19.9 ADV $1.4M   | equal-weight ~116 | util 41 ind 26 energy 15 tech 14
ZAP   AUM 0.47B  ER 0.50% PE 19.5 ADV $6.4M   | DUK D NEE ED XEL EXC ~4.3 each | util 80 ind 20
AIPO  AUM 0.72B  ER 0.69% PE 24.9 ADV $41.0M  | PWR 9.2 GEV 7.9 ETN 7.7 VRT 5.9 ANT 5.3 BE 4.4 | ind 51 tech 21 util 15
PAVE  AUM 13.14B ER 0.47% PE 24.4 ADV $88.1M  | FAST EMR DE NUE CRH UNP ~3.3–3.8 | ind 73 materials 20 util 4
XLI   AUM 30.36B ER 0.08% PE 25.6 ADV $1.4B   | GE 6.5 RTX 5.1 CAT 5.0 GEV 3.9 UNP 3.4 | ind 93
IGF   AUM 10.92B ER 0.37% PE 19.2 ADV $60.1M  | Transurban, Aena, NEE, Iberdrola, PAC… | util 40 ind 40 (toll roads/airports) energy 19
ICLN  AUM 1.82B  ER 0.38% PE 18.3 ADV $89.4M  | NXT FSLR IBE Three Gorges BE | util 52 tech 27 ind 19
CNRG  AUM 0.15B  ER 0.45% PE 14.0 ADV $0.8M   | TA.TO AES NEE CIG CEG | util 35 ind 32 tech 26
MTRX.TO (Global X Canada AI Infrastructure) AUM C$0.06B ER 0.60% ADV C$0.3M | ANET 7.2 APH 6.5 SCCO 5.2 TECK 5.2 ABB 5.0 | AI-labelled → exclude
SGRD.TO (First Trust Canada) — holds GRID itself; mgmt fee 0.15% ON TOP of GRID's 0.56% (First Trust Canada fact sheet 2026-11-12, https://www.firsttrust.ca/ContentFileLoader.aspx?ContentGUID=2efd4da2-d6db-41a1-9010-57961c46e034); AUM C$46.7M (TipRanks 2026-12-10, SECONDARY)
```
1y price return (batch 1): GRID −0.8, PAVE +4.8, XLI +4.5, IGF +6.8, POWR −0.9, VOLT +7.9, ZAP +4.3, ELFY −0.6, CNRG −25.1, ICLN −12.1, AIPO −3.9. 1y weekly corr with AI basket: GRID 0.56, AIPO 0.56, CNRG 0.51, ICLN 0.47, ELFY 0.42, XLI 0.36, VOLT 0.31, PAVE 0.31, POWR 0.28, ZAP 0.16, IGF −0.02.

## RAW batch 4a (2026-12-15) — primary company evidence (VERIFIED unless labelled)
- **HUBB Q3-26 8-K Ex.99.1 (2026-10-27)** https://www.sec.gov/Archives/edgar/data/48898/000162828026067421/exhibit991_10272026.htm : net sales +25% (organic +11%, M&A +13%); Utility Solutions $1,028M (+9%, organic ~+5%; Grid Infrastructure ~+13%, Grid Automation ~−4%; adj. op margin 26.0%); Electrical Solutions $845M (+51%; organic +22% "led by strong datacenter markets"; acquisitions +29%; adj. op margin 24.8%). Q3 mix: Utility 54.9% / Electrical 45.1%. GAAP op margin 21.8%, adj 25.5%. FY26 guide: sales +18–19% (organic +10–11%), GAAP EPS $17.30–17.50, adj EPS $20.40–20.60 (excludes ~$2.50 amortization); FCF conversion ~90% of adj NI. Q3 FCF $280M. Balance sheet 2026-09-30: LT debt $4,506M (vs $2,036M at 2025-12-31), cash $334.5M; goodwill $4,368M + intangibles $3,143M.
- **HUBB–NSI**: $3.0B cash, ~15.5x 2026E EBITDA; NSI ~$570M 2026 revenue (electrical fittings/connectors/wire management — contractor channel, not utility). Closed 2026-06-09; financed with $0.9B term loan + $1.9B notes + CP. Sources: Hubbell release https://hubbell.gcs-web.com/news-releases/news-release-details/hubbell-acquire-nsi-industries (VERIFIED snippet) and 10-Q digest https://www.stocktitan.net/sec-filings/HUBB/10-q-hubbell-inc-quarterly-earnings-report-cdd493b1cda4.html (SECONDARY).
- **ETN Q3-26 8-K Ex.99 (2026-11-03)** https://www.sec.gov/Archives/edgar/data/1551182/000155118226000037/etn09302026exhibit99.htm : sales $8.9B +28% (organic +19%, acq +8%). Segments: Electrical Americas $4.2B (≈47%; organic +22%; margin 29.8%; 12-mo orders +39%; backlog +33%) · Electrical Global $2.7B (≈30%; organic +27%, Boyd Thermal +31pts; margin 21.1%; orders +51%; backlog +121%) · Aerospace $1.2B (≈13%; margin 24.9%) · Mobility $0.85B (≈10%; 17.2%). Electrical book-to-bill 1.2. Segment margin 25.3%. FY26 guide: organic +13–15%, GAAP EPS $10.39–10.49, adj EPS $13.70–13.80. Q3 OCF $1.31B, FCF $1.03B. New: agreed to buy COL Group (European MV distribution, "data center and utility markets").
- **GEV Q3-26 8-K Ex.99 (2026-10-28)** https://www.sec.gov/Archives/edgar/data/1996810/000199681026000162/gevpressrelease3q26.htm : revenue $12.6B (Power $6.07B 48% · Electrification $3.86B 31% · Wind $2.74B 22%); orders $29.3B +96% org (Power $21.8B +178%); backlog $197B; gas backlog+slots 122 GW → ≥130 GW YE26. Electrification Q3 orders $5.37B (−9% org on synchronous-condenser comp; book-to-bill ~1.4), revenue +51% (+16% org), seg EBITDA 19.1%; equipment backlog $42.2B. **Raised FY26 guide: revenue $46.5–47.5B, adj EBITDA margin 13.5–14.5%, FCF $16–17B** (Q3 FCF $5.4B "primarily due to higher positive benefits from working capital" — i.e., customer down-payments/slot reservations, not recurring earnings). Cash $16.8B; buyback authorization raised to $20B. Wind: −$400–500M seg EBITDA FY26. → yfinance FCF TTM $17.1B is consistent with guidance (not an error) but is deposit-inflated.
- **PWR Q3-26 8-K Ex.99.1 (2026-10-29)** https://www.sec.gov/Archives/edgar/data/1050915/000119312526436949/d77812dex991.htm : revenue $12.01B vs $7.63B (+57%); Electric segment 81.6% of revenue (op margin 12.6%), Underground & Infrastructure 18.4% (9.4%); GAAP EPS $4.55, adj $6.06; FCF $1.2B; RPO $41.8B, total backlog $63.7B; "demand broadening across utility, power generation, industrial and technology customers"; CEO sees "strong double-digit adjusted EPS growth in 2027".
- **BDGI Q3-26 release (2026-11-05)** https://s201.q4cdn.com/142671057/files/doc_earnings/2026/q3/earnings-result/Earnings-Release-Q3-2026.pdf (US$): revenue $286.5M +21% (all organic per headline); adj EBITDA $83.4M +25%, margin 29.1%; RPT $51,895 +8%; fleet 1,882 (+11%); 9M capex $153.2M vs 9M cash flow before WC $187.5M; Total Debt/Compliance EBITDA 1.5x; revised 2026 total capital spend $203–222M incl. $18–22M tariffs; second US factory being planned; end markets named incl. "utility and infrastructure networks… airports, data centers, sports facilities, LNG plants… re-shoring". No backlog (service business).
- **BDGI end-market mix, 2025 AIF** https://s201.q4cdn.com/142671057/files/doc_earnings/2025/q4/generic/Annual-Information-Form-2025.pdf : Construction 46% · Utilities 30% (electric & gas, water & sewer, telecom, infrastructure) · Transportation/Other 19% · Industrial 5% (management estimate). → Electric-grid share is a subset of the 30% (UNVERIFIED size).

## RAW batch 4b (2026-12-15, resumed after crash) — gap-fill company evidence
- **GEV, Goldman Sachs conference 2026-12-03** (transcript digest, SECONDARY-high: https://ca.investing.com/news/stock-market-news/ge-vernova-at-goldman-sachs-conference-growth-backlog-and-margins-93CH-4993430 ; Motley Fool 2026-12-10 https://www.fool.com/investing/2026/12/10/ge-vernova-expects-250-billion-in-orders-waiting-to-be-filled-by-the-end-of-2027-heres-what-that-could-mean-for-the-stock/): FY26 revenue ~$47B "maybe a little more", mid-teens organic; organic growth to "materially accelerate in 2027"; total backlog ≥$250B by YE27 "at expanded margins" (vs $197B Q3-26); ≥150 GW contracted gas by YE27 (≥90 GW backlog + slot reservations); Q4-26 gas contracts "at least 13 GW" (company's own floor — note the wave-1 add gate of ≥15 GW is ABOVE guidance); Electrification "largest orders quarter of the year in Q4"; Electrification 2026 orders price index up high single digits. Spring-2027 capital markets update to give 2030 targets and 2027–30 cumulative FCF.
- **Siemens Energy Q4 FY26 release (2026-11-11), VERIFIED primary** https://www.siemens-energy.com/global/en/home/press-releases/earnings-release-q4-fy-2026--siemens-energy-reports-a-record-yea.html : FY26 orders €68.1B (+18.8% comp), revenue €44.2B (+15.5% comp), backlog €164B record; FY26 profit margin before special items 12.4%; net income €4,129M; FCF pre-tax €8,799M. **FY27 guide:** revenue +14–16% comp, margin 14–16%, net income ~€5B, FCF pre-tax ~€10B. Grid Technologies FY26 growth 26.2%, margin 18.9% → FY27 guide +22–24%, margin 21–23%; Q4 GT book-to-bill 1.30, GT backlog €52B; Gas Services backlog €74B (b-t-b 1.26); Gamesa b-t-b 0.82, backlog €31B. 2030 group margin target 20–22%.
  - Valuation cross-check (ASSUMED calc): mcap €104.9B (batch 1b) ÷ FY27 NI ~€5B ≈ **21x forward P/E** — yfinance's 13.9x fwd P/E looks wrong; use ~21x. FY27 pre-tax FCF €10B ≈ 9.5% of mcap but FCF is down-payment-inflated (same caveat as GEV).
- **Prysmian Q3-26 (2026-10-29), VERIFIED primary** https://na.prysmian.com/sites/na.prysmian.com/files/media/documents/PR_Prysmian%20to%20Exceed%202028%20Financial%20Targets%20Two%20Years%20Early%2C%20Raises%202026%20Guidance%20Again%20After%20its%20Best%20Quarter%20to%20Date.pdf : group adj EBITDA €851M (+32.1%), margin 16.8%, organic +13.1%. Transmission revenue €1,088M (+23.1% org), margin 20.0%; Power Grid €1,179M (+7.5%), margin 13.8%; Industrial & Construction 9M €7,120M (+9.6%), margin 14.7%; Digital Solutions €566M (+17.3%), margin 25.0% (data-center fibre exposure). → Transmission+Power Grid ≈ 35% of Q3 revenue (€2,267M of ~€6.4B; ASSUMED denominator from wave-1 €6.42B).
- **Schneider Electric Q3-26 revenue (2026-10-16), VERIFIED primary** https://www.se.com/ww/en/assets/pdf/release-Q3-revenues-2026 : revenue €11,460M +16.9% org; Systems +22% org "Data Center driving growth"; pure Data Center demand "up triple-digit globally"; North America 40% of revenue, +19.9% org; FY26 guide revenue +12–14% org, adj EBITA +18–21% org. DC share of sales not disclosed in this release (UNVERIFIED; commonly cited ~25%).
- **Hammond Power Q3-26 (2026-10-29), VERIFIED primary** https://www.hammondpowersolutions.com/-/media/Project/HPS/shared/Investor-Relations/2026-YEAR-ITEMS/Q3-2026/Quarter-3-2026-Financial-Results.pdf : sales C$446.3M +104.4% (AEG acquisition); gross margin 34.4% (+430 bp); Power Magnetics backlog +61.1% y/y but −3.8% q/q (bookings up q/q but shipments ex-AEG +12%); CEO: "exceptional cash generation"; AEG integration "early stages"; SG&A rising (acquisition, interest, FX).
- **Eaton Q3-26 call (2026-11-03)** (Zacks digest 2026-11-04, SECONDARY: https://www.zacks.com/stock/news/3023058/eaton-q3-earnings-call-highlights-stronger-2027-growth-outlook ; Benzinga 2026-11-03 https://www.benzinga.com/markets/large-cap/26/11/62833997/eaton-reports-record-orders-as-data-center-demand-drives-growth): data-center revenue +65%, DC rolling-12-mo orders +101%; electrical backlog >$20B +46%; Boyd Thermal 2026 revenue raised to $1.9B ($1.6B inside Eaton) and Boyd backlog ~tripled; end markets to grow ≥11% in 2027 (no formal guide); Mobility sale to Dana to close in first 4 months of 2027 (~$1.1B cash); COL Group €810M.
