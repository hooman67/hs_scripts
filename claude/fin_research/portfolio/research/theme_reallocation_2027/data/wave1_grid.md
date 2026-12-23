# Wave 1 (C) — Grid & electrification equipment for 2027

**Status:** COMPLETE (2026-12-12). Research only — no trades, no messages, no allocation edits.
**As of:** prices = 2026-12-11 close (yfinance). Fundamentals = yfinance `info` pulled 2026-12-12 (SECONDARY, reproducible) unless a primary filing is cited.
**Raw pulls/scripts:** `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/theme_reallocation_2027/data/wave1_grid_raw/` (`prices_2026-12-11.csv`, `fundamentals_yf_2026-12-12.csv`, `pull_prices.py`, `pull_fund.py`, `pe_hist.py`, `edgar_pr.py`).
**Confidence labels:** VERIFIED = primary source or reproducible calc; SECONDARY = reputable secondary/aggregator; ASSUMED = my estimate/interpretation; UNVERIFIED/not found = could not confirm.

## Contents
1. [Bottom line](#1-bottom-line)
2. [Plain-English map](#2-plain-english-map)
3. [Candidate table](#3-candidate-table)
4. [ETF analysis](#4-etf-analysis)
5. [Transformer shortage evidence and duration](#5-transformer-shortage-evidence-and-duration)
6. [Red team](#6-red-team)
7. [Recommended implementation](#7-recommended-implementation)
8. [Sources](#8-sources)
9. [Appendix — evidence log](#appendix--evidence-log)

## 1. Bottom line
- **Target 3.0% (~$18.8k) for the grid/electrification-equipment sleeve, up from 1.9% ($12.2k); range 2.5–3.5%.** Reach 2.5% now with a starter, 3.0% on confirmation, and 3.5% only if a satellite hits its gate. Going beyond 3.5% is not justified. ADBE already supplies heavy AI exposure. Every large name in this theme has meaningful, mostly undisclosed, data-center exposure. Rates are rising, and US utility capex is forecast to plateau after 2027 ($276B in 2027 vs $277B in 2028, S&P RRA; SECONDARY).
- **Core vehicle: GRID (First Trust Smart Grid, 0.56%, $10.2B AUM).** It is the only liquid ETF that is mostly equipment and EPC (industrials ~65%) and global (ABB, Schneider, Prysmian, National Grid). Other "electrification/power" ETFs (ELFY, POWR, ZAP) are 41–80% utilities, and AIPO is an AI fund.
- **Best new direct leader: Hubbell (HUBB).** It is the most utility-centric of the quality names: Utility Solutions ≈55% of revenue (SECONDARY). Its trailing P/E of 25.2 is below its own 2019–25 median of ~26.9 (VERIFIED calc). It sits at 77.7% of its 52-week high.
- **Existing holdings:** hold GEV, ETN and BDGI, with no adds now.
  - GEV is mostly a gas-turbine story, which is generation. It has a live downgrade debate (turbine oversupply into the 2030s; "peak orders and FCF") with a dated test in late January: Q4 gas contracts ≥15 GW vs <13 GW.
  - ETN has become more AI-tilted (Boyd liquid cooling; data-center sales +54–65%). It is not cheap against its own history, and GRID already holds ~7.5% ETN.
- **Transformer shortage:** it is real in large power units and GSUs through 2027. WoodMac estimates a 15% US power-transformer deficit in 2026, worsened by EO 14420's ban on Chinese bulk-power gear. Most new US plants start in 2028–29. Distribution transformers have largely normalized. The pricing tailwind is therefore concentrated in large high-voltage (HV) units and fades from about 2028.
- **Overall confidence: MEDIUM.** Company facts are mostly VERIFIED. Data-center shares are largely not disclosed. Valuations come from yfinance (SECONDARY).

## 2. Plain-English map
| Bucket | What it is | Examples | Demand driver | Which sleeve |
|---|---|---|---|---|
| **Generation equipment** | Machines that make electricity: gas turbines, steam/nuclear equipment, wind turbines | GEV Power/Wind segments, Siemens Energy Gas Services, Mitsubishi Heavy (7011.T) | New power plants, mainly gas for data centers plus replacement of retiring coal | **Generation sleeve** (other agent). GEV is a hybrid: Electrification FY26 revenue guide is $14.5–15.0B, and the rest is Power/Wind. Count it once, here, and the generation agent should not add GEV. |
| **Transmission & distribution (T&D) equipment** | Gear that moves and steps voltage up or down: large power transformers, GSUs, distribution transformers, switchgear, breakers, substations, connectors | Hitachi Energy, Siemens Energy Grid Tech, GEV Electrification (incl. Prolec GE), HD Hyundai Electric, Hyosung, LS Electric, Hammond, ABB, Schneider, ETN, HUBB, POWL | Utility T&D capex (aging grid, interconnections), electrification, reshoring, data centers | **Grid sleeve (this file)** |
| **Cables** | HV/EHV land and submarine cables, HVDC links, medium/low-voltage building wire | Prysmian, Nexans, NKT | Offshore wind/interconnectors, grid reinforcement, construction | **Grid sleeve**, with copper overlap (building wire passes copper through; materials agent) |
| **Grid EPC / construction** | Contractors that build lines, substations and hookups | Quanta (PWR), MYR Group, MasTec, Badger (hydrovac digging, more utility-adjacent services) | Utility capex, plus data-center interconnects | **Grid sleeve**. Labor-driven with fewer pricing cycles, but valuations have re-rated (PWR trailing 52x). |
| **Data-center power/cooling** | UPS, PDUs, liquid cooling, white-space power | Vertiv, nVent (increasingly), parts of ETN/Schneider/ABB | Hyperscaler capex | **AI exposure, not grid.** Exclude VRT; flag NVT and ETN. |

## 3. Candidate table
Prices at the 2026-12-11 close. 1y, 60d and %52wH are VERIFIED reproducible calcs from yfinance (`prices_2026-12-11.csv`). Fwd P/E, EV/EBITDA, margins and ROE are yfinance (SECONDARY). Access: "Schwab" = US listing or OTC ADR; "Questrade" = TSX/US; "IBKR" = Interactive Brokers only.

| Ticker / access | What it is | Theme purity / data-center (DC) share | Backlog / orders | Quality (yfinance) | Valuation | Trend 1y / 60d / %52wH | Key risk | Entry gate |
|---|---|---|---|---|---|---|---|---|
| **GEV** (NYSE; Schwab) — HELD 8.013 sh | Gas turbines, wind, Electrification (grid; incl. Prolec GE, closed in 2026) | Hybrid. Electrification $14.5–15.0B FY26 guide (VERIFIED). DC ≈20% of contracted gas GW at midyear (SECONDARY). | Total backlog $197B Q3, >$200B Q4 guide; equipment backlog $42.2B +60% y/y incl. $5B Prolec; gas 122 GW→≥130 GW YE26 (VERIFIED). Electrification Q3 orders −9% org on a tough comp (VERIFIED). Trench Group $9B buy, closing late 2027 (VERIFIED). | ROE 93% (distorted); op margin 8.2%; Electrification seg EBITDA 18–20% (VERIFIED) | Fwd P/E 25.8; EV/EBITDA 33.6; trailing GAAP P/E 2024 58.9 → 2025 36.9 → now 18.0 (TTM one-offs; ASSUMED distortion) | −2.5% / −31.2% / 58.3% | Turbine oversupply into the 2030s (Redburn, PT $590); JPM "peaking orders & FCF"; AI moratorium bill (SECONDARY) | **Hold. No add** unless Q4 gas contracts ≥15 GW (late Jan 2027) AND price ≤ $600 (~22.6x fwd, ASSUMED calc from yfinance fwd EPS ≈ $26.5). Review the thesis if Q4 is <13 GW. |
| **ETN** (NYSE; Schwab) — HELD 9 sh | Electrical distribution, switchgear, UPS, aerospace, Boyd liquid cooling | Electrical Americas ≈48% of sales (SECONDARY, Zacks). DC: EA DC sales +54%, DC revenue +65% on the call; Boyd ≈$1.7B 2026 sales ≈6% of total (SECONDARY). Total DC % not disclosed in sources found (not found). | EA backlog +33%, EA 12-mo orders +39%; total electrical backlog >$20B +46% (VERIFIED/SECONDARY) | Op margin 17.7%; electrical seg margin 26.4%; FCF $3.0B (yf) | Fwd 19.5; trailing GAAP 32.0 vs own 2019–25 annual median ~30.5 (VERIFIED calc) → at history | −7.5% / −24.7% / 69.9% | AI-capex tilt rising (Boyd); not cheap vs history | **Hold, no add.** GRID adds ~7.5% ETN look-through. Add only ≤ $290 (~17.6x fwd). Optional: harvest the small loss (taxable) by swapping into HUBB. |
| **HUBB** (NYSE; Schwab) | Utility T&D components (connectors, insulators, arresters, meters) plus electrical products | Utility Solutions ~55% of Q3 revenue; Grid Infrastructure $808M +13% (SECONDARY, 10-Q digest). DC within Electrical Solutions (+80% org); total DC % not found, ASSUMED ~10%. | "Continued backlog build"; Q3 FCF $280M vs $254M; ~90% FY26 FCF conversion (VERIFIED) | Op margin 20.1%; ROE 23.4%; ROA 8.5% | Fwd 18.7; EV/EBITDA 17.2; trailing 25.2 vs own median ~26.9 (VERIFIED calc) → **slightly cheap** | −6.1% / −9.1% / 77.7% | Utility capex plateau 2027–28; rate-driven regulatory lag | **Starter now** (≈0.25–0.3%); add ≤ $400 (near the 52-week low of $402) or after Q4 results (late Jan/early Feb) with Utility Solutions organic growth ≥5%. |
| **GRID** (Nasdaq; Schwab/Questrade) | Smart-grid infrastructure ETF, 121 holdings | Industrials 64.7% / utilities 20.7% / tech 11.5%; top 10 = 58% | n/a | — | Trailing P/E 25.9 (yf) | −1.1% / −14.6% / 76.8% | Top-heavy (PWR 8.9, JCI 8.9, ETN 7.5, ABB 7.5, SU 6.5); JCI and TSLA are off-theme | **Starter now**; tranche 2 ≤ $140 or after the late-Jan/Feb confirmation window (see §7) |
| **PWR** (NYSE) | Largest US T&D EPC | Mostly utility T&D; DC share not found | Record backlog $63.7B; FY26 FCF guide $2.5–3.0B (VERIFIED) | Op margin 7.1%; ROE 18% | Fwd 27.4; trailing 52.3 vs own 2022–25 43–62 (VERIFIED calc) | +27.8% / −14.2% / 75.9% | Rich multiple | Own via GRID (8.9%). Direct only at fwd P/E ≤ 22 (≈ $480, ASSUMED calc). |
| **MYRG** (Nasdaq) | T&D + C&I electrical contractor, $4.3B LTM revenue (VERIFIED) | T&D majority (ASSUMED); DC is a growing C&I market | n/a this batch | Op margin 6.1%; ROE 26.9% | Fwd 17.3; trailing 22.3 (low end of own range) | +21.0% / −12.5% / 54.7% | Thin margins; fixed-price project risk | Watchlist; cheaper than PWR but lower quality |
| **MTZ** (NYSE) | Diversified infra EPC (comms, pipelines, power) | Low grid purity | — | Op margin 4.9% | Fwd 13.7 | −27.6% / −18.5% / 38.5% | Pipeline/clean-energy cyclicality | Drop (purity and quality) |
| **POWL** (Nasdaq) | Custom switchgear/e-houses for LNG, oil & gas, utilities, DC | Broad. Q4 mega-orders LNG ~$250M and DC ~$85M of $710M orders (≈12% DC that quarter) (VERIFIED) | FY26 orders $2.6B +124%; book-to-bill 2.0x; backlog $2.7B +96% y/y (VERIFIED) | Op margin 21.1%; ROE 29.9%; D/E ~0 | Fwd 15.3; trailing 24.6 | +23.3% / −19.7% / 46.3% | Lumpy mega-orders; $5.4B cap | **Satellite on confirmation**: ≤ $135 (~14x fwd) AND FQ1-27 book-to-bill ≥1.0 (early Feb) |
| **NVT** (NYSE) | Enclosures, connectors, now DC power distribution (Maverick) | DC exposure rising (Maverick acquisition 2026-10-01, VERIFIED) | FY26 sales +48–49% (VERIFIED) | Op margin 17.7% | Fwd 15.7 | +1.9% / −32.0% / 60.1% | Becoming a DC play | Not for this sleeve |
| **VRT** (NYSE) | DC power and thermal | ~pure DC | Orders >+100% (VERIFIED) | Op margin 21% | Fwd 17.4 | −3.4% / −28.0% / 45.8% | AI capex | **Exclude (AI)** |
| **ABBN.SW / ABBNY** (OTC, ~$24M/day) | Electrification, Motion, Automation | Electrification largest; DC orders "triple-digit" growth (VERIFIED); DC % not found | Q3 orders $12.1B +40%; book-to-bill 1.24; op EBITA 20.8%; ROCE 29.9% (VERIFIED) | ROE 31% | Fwd 22.5; EV/EBITDA 17.1 | +18.1% / −14.7% / 77.1% | Swiss withholding on ADR; DC upswing | Own via GRID (7.5%) |
| **SU.PA / SBGSY** (OTC, ~$32M/day) | Electrical distribution, DC solutions, automation | DC "key growth driver", triple-digit DC demand in Q3 (VERIFIED); DC % of 2026 sales not found | Q3 rev €11.46B +16.9% org; FY guide +12–14% (VERIFIED) | Op margin 17.9% | Fwd 18.0; EV/EBITDA 16.9 | −4.0% / −14.8% / 72.7% | DC concentration; French withholding | Own via GRID (6.5%) |
| **6501.T / HTHIY** (OTC, ~$22M/day) | Hitachi conglomerate; Hitachi Energy = #1 transformers/HVDC | Hitachi Energy share of group revenue not found; group also has IT/Lumada (AI-adjacent) | Hitachi Energy backlog $65B+, >4x FY21; EBITA margin target 19–21%; ROIC target 30–40% (VERIFIED) | Group op margin 11.9% | Fwd 29.8 | +11.7% / −6.4% / **90.9%** | Conglomerate dilution; near highs | Watchlist; ≤ ¥4,700 (~−11%) |
| **ENR.DE / SMEGF** (OTC ~$2M/day) | Gas turbines, Grid Technologies, Gamesa wind | Grid Tech FY26 growth 26.2%, margin 18.9% → FY27 guide 21–23% (VERIFIED); rest mostly generation | Group backlog €164B record; FY26 orders €68.1B +18.8% (VERIFIED) | Op margin 11.5% | Fwd 13.9 (yf, looks low; UNVERIFIED) | 0.0% / −16.2% / 65.6% | Same turbine-glut risk as GEV; Gamesa | Generation-agent overlap; not added here |
| **267260.KS** HD Hyundai Electric (**IBKR only**) | Transformers/switchgear; 77–78% exported (US, Middle East) | High purity | Record backlog (SECONDARY) | Op margin 25.5%; ROE 41% | Fwd 16.1; EV/EBITDA 14.4 | −38.9% / −11.9% / 36.2% | Lost US anti-dumping edge (0.00% vs 4.32% rivals, Aug 2026; SECONDARY); extreme volatility | Not accessible via Schwab/Questrade (ASSUMED). Skip unless Hooman opens IBKR. |
| **298040.KS** Hyosung Heavy (IBKR) | Transformers (Memphis 765 kV plant), construction | Mixed (construction arm) | — | Op margin 13.1% | Fwd 17.6 | +5.6% / −7.2% / 45.2% | Same | Skip (access) |
| **010120.KS** LS Electric (IBKR) | Switchgear, transformers | High | — | Op margin 10.5%; FCF negative (yf) | Fwd 26.1 | +44.3% / −22.2% / 44.9% | Same | Skip (access) |
| **HPS-A.TO / HMDPF** (TSX ~C$14M/day; OTC ~$1M/day) | Dry-type/distribution transformers (Canada/US); acquired AEG | High purity; DC share not found | Q3 sales C$446M +104% (acquisition); Power Magnetics backlog +61% y/y but **−3.8% q/q** (VERIFIED) | Gross margin 34.4%; ROE 19% | Fwd 12.8; EV/EBITDA 14.8 | −2.3% / −43.0% / 48.9% | Distribution-transformer normalization; integration; small cap | **Satellite on confirmation** (Build Canada fit, Questrade): Q4-26 report shows q/q backlog growth AND price ≤ C$175 |
| **PRY.MI / PRYMY** (OTC ~$8M/day) | #1 global cables (HV transmission, grid, building wire) | Transmission ~17% of revenue (Q3 €1.09B of €6.42B), +23% org, 20% margin (VERIFIED); DC low (ASSUMED) | "Exceed 2028 targets two years early"; FY26 adj EBITDA €3.075–3.125B (VERIFIED) | Adj EBITDA margin 16.8% | Fwd 15.6; EV/EBITDA 16.4 | +22.0% / −17.0% / 64.8% | Copper pass-through (overlap with copper sleeve) | Own via GRID (3.7%); direct is an alternative to the HUBB add if the copper sleeve stays small |
| **NEX.PA** (OTC illiquid, 52/64 zero-volume days) | Cables | Medium | — | Op margin 5.9% | Fwd 11.0 | −16.9% / −22.1% / 62.3% | Low margin; illiquid ADR | Drop |
| **NKT.CO** (no US line found) | HV cables | High | — | Op margin 15.9% | Fwd 17.6; EV/EBITDA 57.9 (yf, odd) | −6.1% / −13.6% / 67.4% | Access | Drop (access) |
| **WEGE3.SA / WEGZY** (OTC ~$2.7M/day) | Motors, transformers (Brazil) | Medium | — | Op margin 19.3%; ROE 30% | Fwd 25.7 | +1.0% / −7.8% / 88.5% | EM FX; near highs | Watchlist |
| **7011.T** Mitsubishi Heavy | Turbines, defense, nuclear | Generation/defense | — | Op margin 10% | Fwd 32.6 | −25.0% / −17.8% / 58.5% | Defense mix; expensive | Generation agent |
| **BDGI.TO** — HELD 65 sh | Hydrovac excavation for utility/infra digging | Utility-adjacent services, not equipment | — | Op margin 8.9%; FCF ≈ −C$0.02B TTM (yf) | Fwd 20.5; trailing 34.9 | +8.6% / −6.4% / 84.1% | Cyclical construction | **Hold** as Build Canada; no add |

## 4. ETF analysis
| ETF | AUM | ER | Equipment/EPC purity | Utilities | AI/DC tilt | Verdict |
|---|---|---|---|---|---|---|
| **GRID** | $10.2B | 0.56% | **High** (industrials 64.7%) | 20.7% (NG, E.ON) | Medium (PWR, ETN, ABB, SU, JCI all have DC) | **Core** |
| POWR (iShares US Power Infra) | $0.41B | 0.39% | Low–medium | 53.5% | Medium | Overlaps the VPU decision; not grid |
| ELFY (ALPS) | $0.16B | 0.50% | Low (equal-weight ~116) | 41.2%; energy 14.9% | Low | Utilities + midstream; small AUM |
| ZAP (Global X US Electrification) | $0.47B | 0.50% | Low | ~79.5% | Low | A utility fund |
| VOLT (Tema) | $0.64B | 0.75% | Medium | 33.7% | Medium-high (APH, BELFB) | Expensive ER |
| AIPO (Defiance AI & Power) | $0.72B | 0.69% | Medium | 15.4% | **High** (GOOGL, AVGO, NVDA, VRT) | Exclude (AI) |
| PAVE | $13.1B | 0.47% | Low (rails, ag, steel, aggregates) | 3.7% | Low | Infrastructure ≠ grid |
| XLI | $30.4B | 0.08% | Low (GEV 3.9, ETN 2.4) | 0 | Low | Generic industrials |
(Source: yfinance `funds_data` 2026-12-12, SECONDARY. GRID ER cross-checked with the FT.com tear sheet, 2026-12-11.)

**Overlap with the current portfolio:** GRID holds ETN 7.5%. A $4.4k GRID position adds ~$0.33k of ETN look-through, which is immaterial against the 2% cap. GRID's ~21% utilities overlap with any VPU decision (generation agent). GRID's 1y total return is +3.0% to 2026-12-07 (ETFIQ, SECONDARY). It is −23% from its 52-week high, and the $145.16 low is 4.7% below the current price.

## 5. Transformer shortage evidence and duration
- **Size of the deficit (2026):** US power transformers have an estimated ~15% supply shortage, and substations ~8% (Wood Mackenzie, ~Aug 2026; SECONDARY-high). The 100 MVA+ segment is the most acute.
- **New policy shock:** US Executive Order 14420 bans imported bulk-power equipment from China and certain other nations. More than $22B of imports since 2025 are affected. WoodMac says it "will further exacerbate" the shortage, mainly for data centers that had used Chinese units (SECONDARY-high).
- **Lead times** (WoodMac via an aggregator; SECONDARY):
  - Power transformers: 128 weeks average in Q2-2025.
  - GSUs: >160 weeks by Q1-2026, vs 143 in 2024.
  - HV breakers: 125 weeks in H2-2025, vs 77 in 2023.
  - Distribution transformers: down from 2022–24 peaks (pad-mount ~30–46 weeks).
  - So the shortage is in large/HV equipment, not distribution.
- **Capacity response:**
  - Announced capacity is large: Hitachi Energy $9B+ global and $1B+ US; Siemens Energy €2B; GEV $1.3B US; HD Hyundai Montgomery Plant 2 (mid-2027); Hyosung Memphis +50%.
  - Timing is slow. Of six flagship plants, only ~35% of qualified 230–765 kV capacity ships in 2027, with real relief in 2028–29 (ESI audit, 2026-11-24; SECONDARY).
  - Of 7 US transformer-plant announcements in 2026, the dated ones start in 2027 (1 plant), 2028 (3) and 2029 (Hitachi Gallman) (Location Decision, 2026-11-25; SECONDARY).
- **Conclusion (ASSUMED interpretation):**
  - The large-transformer shortage very likely persists through 2027. EO 14420 plus slow ramps outweigh new supply.
  - Pricing power should start fading in 2028–29 as US plants ramp.
  - Distribution-class units are already normalizing. Hammond's backlog fell 3.8% q/q as shipments outran bookings, an early sign.
  - Implication: 2027 earnings for HV-transformer makers are well supported. The multiple you pay should assume margins normalize from 2029, so do not pay peak multiples on peak margins.

## 6. Red team
1. **Are valuations already pricing a supercycle?** Partly.
   - PWR trades at 52x trailing GAAP after re-rating every year since 2019 (14.9x → 62.1x). GEV is at 25.8x forward and 33.6x EV/EBITDA. ETN trades at its own median despite the AI-capex scare.
   - The Korean transformer makers show how far froth can go and how fast it reverses: HD Hyundai Electric is −64% from its 52-week high, and Hyosung and LS Electric are −55%.
   - The 2026 pullbacks (60d: GEV −31%, ETN −25%, GRID −15%) removed some, not all, of the premium. Only HUBB and MYRG are below their own trailing-P/E medians.
2. **Gas-turbine glut.**
   - BNEF (2026-09) says announced expansions lift global turbine output by more than half by 2030. Redburn sees oversupply into the 2030s. JPM sees Power orders and FCF peaking.
   - Counterpoint: GEV expects ≥150 GW under contract by YE27, "effectively sold out through 2032", with prices 10–20% above a year ago (SECONDARY, theinference.org quoting management).
   - This is a generation-sleeve risk, so don't add GEV before the late-January data.
3. **AI-capex cut and order cancellations.**
   - Nscale reportedly paused an Anthropic data center (2026-12-10). Sen. Hawley introduced a one-year AI data-center moratorium bill (2026-12-09).
   - Trackers count 43 projects blocked/denied, 31 withdrawn and 17 delayed, 58 of them since July 2026.
   - DC ≈20% of GEV contracted gas GW. ETN, Schneider, ABB and Vertiv all cite DC as the top growth driver.
   - I found **no evidence of material order cancellations** in Q3 filings (searched only press releases; UNVERIFIED absence). Powell's 8-K explicitly warns that backlog may be cancelled.
   - Mitigant: utility T&D capex (HUBB, PWR, Prysmian transmission, Hitachi Energy HVDC) is rate-base-funded and less AI-dependent.
4. **Utility capex plateau plus rate hikes.**
   - S&P RRA forecasts energy-utility capex of $259B in 2026, $276B in 2027 and $277B in 2028. The level is high, but growth goes to ~0 after 2027, which is second-derivative risk for multiples.
   - The Fed hike to 4.00–4.25% raises utility financing costs and regulatory lag. It also pressures long-duration industrial multiples, which is the stagflation-playbook reason to stage entries.
5. **Policy and trade.** Tariffs and AD duties shift share between suppliers. HD Hyundai lost its 0% vs 16.87% AD edge over LS Electric. Copper and aluminum inflation is offset by pricing so far: Hammond's gross margin rose to 34.4%.
6. **Concentration of hidden AI exposure.** Even the "broad" names have DC as their fastest-growing end market. Look-through DC exposure of GRID is ASSUMED ~20–30% of revenue (not found in disclosures). This sleeve is therefore partly AI-correlated. That is the main reason to cap it at ~3–3.5% rather than 5%.

## 7. Recommended implementation
**Target: 3.0% (~$18.8k). Floor 2.5%, stretch 3.5%.** Sizing assumes a ~$627k portfolio, so 1% ≈ $6.3k. Accounting: count GEV fully in this sleeve. The generation sleeve should not add GEV.

| Position | Now | Stage 1: starter (now / next week) | Stage 2: on confirmation | After Stage 2 |
|---|---|---|---|---|
| GEV | $5.5k (0.87%) | Hold | Add up to $1.5k only if Q4 gas contracts ≥15 GW (late-Jan report) AND price ≤ $600 | 0.87–1.1% |
| ETN | $2.9k (0.46%) | Hold. Optional tax-loss swap into HUBB if in taxable and below cost | Add only ≤ $290 | 0.46% |
| BDGI.TO | $3.8k (0.61%) | Hold (Build Canada) | No add | 0.61% |
| **GRID** (new) | 0 | **~15 sh ≈ $2.3k (0.36%)** | +~15 sh (≈$2.2k) when GRID ≤ $140, OR by 2027-02-15 if none of the stop triggers below fire | ~0.7% |
| **HUBB** (new) | 0 | **~4 sh ≈ $1.7k (0.27%)** | +3 sh (≈$1.2k) when ≤ $400 OR after Q4 results (late Jan/early Feb) show Utility Solutions organic growth ≥5% | ~0.47% |
| Satellite (pick ONE, optional) | 0 | — | POWL ≤ $135 with FQ1-27 book-to-bill ≥1.0, **or** HPS-A.TO ≤ C$175 with Q4-26 backlog growing q/q, **or** PRYMY/PRY.MI ≤ €90 (~−11%) if the copper sleeve is light | ≤0.4% |
| **Sleeve total** | **$12.2k (1.94%)** | **≈ $16.2k (2.58%)** | ≈ $19.6k (3.1%), up to ~3.5% with satellite | |

**Stop/delay triggers for Stage 2.** Delay the confirmation tranches if either of these happens before 2027-02-15:
- Two or more hyperscalers cut 2027 capex guidance in their January/February reports.
- GEV Q4 gas contracts come in <13 GW.

**Placement:** GRID and HUBB pay small dividends (yields ~1.4% or less). Either account works. Keep any tax-loss-harvest swap (ETN→HUBB) in taxable. Korean transformer makers would require opening an IBKR account (IBKR has had KRX access since 2026-05-07; VERIFIED). I do not recommend that for a <0.5% position given −55–64% drawdowns and the eroded tariff edge.

**What would change this:**
- A fresh data-center capex cut cycle → stop at 2.5%.
- GEV Q4 ≥15 GW and the AI moratorium bill dying → allow the 3.5% stretch.
- Evidence that large-transformer lead times are falling in WoodMac's next survey → favor EPC/utility-component names (HUBB, PWR) over transformer makers.

## 8. Sources
All retrieved 2026-12-12 unless noted. Dates are publication dates.
- GE Vernova Q3-26 press release (2026-10-28): https://www.gevernova.com/news/ge-vernova-reports-strong-third-quarter-2026-financial-performance ; PDF https://www.gevernova.com/sites/default/files/gev_webcast_pressrelease_10282026.pdf
- GEV selloff (2026-12-11): https://finance.yahoo.com/markets/stocks/articles/ge-vernova-dropped-18-week-111615397.html ; JPM downgrade (2026-12-07): https://www.nasdaq.com/articles/why-ge-vernova-stock-got-mashed-monday ; Redburn (2026-12-05): https://theinference.org/article/rothschild-redburn-halves-ge-vernova-s-target-to-590-on-turbine-oversupply
- BNEF gas turbine outlook (2026-09-10): https://about.bnef.com/insights/industry-and-buildings/global-gas-turbine-manufacturing-outlook-crunch-for-now/
- Eaton Q3-26: https://www.eaton.com/us/en-us/company/news-insights/news-releases/2026/eaton-reports-record-third-quarter-2026-results.html ; call (2026-11-03): https://www.fool.com/earnings/call-transcripts/2026/11/03/eaton-etn-q3-2026-earnings-call-transcript/ ; highlights (2026-11-04): https://finance.yahoo.com/markets/stocks/articles/eaton-q3-earnings-call-highlights-051410047.html ; Zacks (2026-08-18): https://www.zacks.com/stock/news/2976511/eatons-electrical-americas-is-it-capitalizing-on-power-demand ; Boyd: https://thecoolingreport.com/intel/eaton-boyd-thermal-9-billion-cooling-acquisition.html
- EDGAR 8-K exhibits: PWR (2026-10-29) https://www.sec.gov/Archives/edgar/data/1050915/000119312526436949/d77812dex991.htm ; HUBB (2026-10-27) https://www.sec.gov/Archives/edgar/data/48898/000162828026067421/exhibit991_10272026.htm ; POWL (2026-11-16) https://www.sec.gov/Archives/edgar/data/80420/000008042026000139/ex991-powlq4xfy2026earning.htm ; NVT (2026-10-30) https://www.sec.gov/Archives/edgar/data/1720635/000162828026068391/q32026nvtpressrelease.htm ; VRT (2026-10-28) https://www.sec.gov/Archives/edgar/data/1674101/000162828026067707/q32026exhibit991vrt10282026.htm ; MYRG deck (2026-11-04) https://www.sec.gov/Archives/edgar/data/700923/000070092326000054/myrginvestorpresentation.htm ; XBRL companyfacts https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json
- Hubbell segment mix (2026-11-12): https://www.earningsanatomy.com/blogs/hubbell-q3-2026-10q-analysis-data-center-boom-nsi-buyout
- Wood Mackenzie EO 14420 (≈2026-08): https://www.woodmac.com/press-releases/us-executive-order-banning-chinese-bulk-power-equipment-set-to-worsen-critical-transformer-shortage/
- Lead-time tracker (2026-11-19): https://transformerleadtimes.com/
- ESI factory audit (2026-11-24): https://energy-solutions.co/supply-chain/grid-equipment/grid-equipment-factory-expansion-audit ; Location Decision (2026-11-25): https://locationdecision.com/p/data-transformer-plants-nov-25-2026
- Korean names: fnnews (2026-12-04) https://en.fnnews.com/news/202612041700011053 ; kexportstars (2026-09-27) https://kexportstars.com/energy/hd-hyundai-electric-stock-power-grid-backlog-antidumping-2026/ ; IBKR KRX launch (2026-05-07) https://brokerage.ibkr.com/en/general/about/mediaRelations/5-7-26.php
- Siemens Energy Q4 FY26 (2026-11-11): https://www.siemens-energy.com/global/en/home/press-releases/earnings-release-q4-fy-2026--siemens-energy-reports-a-record-yea.html ; PDF https://assets.siemens-energy.com/dam/23e549e5-fb37-4db4-99d3-b4ff00539ccb/ER_Q4_26_EN_final-pdf_Original%20file.pdf
- Hitachi Energy Investor Day (2026-11-03): https://www.hitachi.com/content/dam/hitachi/global/en/press/files/2026/11/261103/20261103_04_cfo_en.pdf ; https://japanir.jp/en/company/company-6501/ir/6501-20261102-02_wp_corporate_restructuring/
- Schneider Q3-26 (2026-10-16): https://www.webdisclosure.com/press-release/schneider-electric-epa-su-third-quarter-revenues-2026-odiihfxJLgs ; https://www.se.com/ww/en/assets/pdf/presentation-Q3-revenues-2026
- ABB Q3-26 (2026-10-20): https://www.abb.com/global/en/news/139696/q3-2026-results
- Prysmian Q3-26 (2026-10-29): https://www.prysmian.com/sites/www.prysmian.com/files/media/documents/investors/Prysmian%203Q26_Presentation_def.pdf
- Hammond Power Q3-26 (2026-10-29): https://www.hammondpowersolutions.com/news/2026/october/Quarter-3-2026-Financial-Results
- S&P RRA utility capex (2026-04): https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/04/surging-energy-demand-puts-us-utility-capex-forecast-near-1-3t-in-2026-30
- Data-center trackers: https://datacenterfights.com/report-2026-q4 (2026-12-11); https://datacentercensus.com/reports/2026-q4
- ETFs: GRID FT tear sheet (2026-12-11) https://markets.ft.com/data/etfs/tearsheet/summary?s=GRID:NMQ:USD ; ETFIQ GRID (2026-12-07) https://etfiq.com/funds/grid/fact-sheet/grid-fact-sheet.pdf ; ALPS ELFY (2026-12-11) https://www.alpsfunds.com/exchange-traded-funds/elfy ; yfinance funds_data (2026-12-12)
- Prices/fundamentals: Yahoo Finance via yfinance, 2026-12-11 close / pulled 2026-12-12 (scripts in `wave1_grid_raw/`).

## Appendix — evidence log
### Working notes (batch log)
- Batch 1 (done): price trends + yfinance fundamentals for 23 stocks + 5 ETFs + ADRs.

### Batch 2 raw evidence (web, retrieved 2026-12-12)
- GEV Q3-26 (press release 2026-10-28, https://www.gevernova.com/news/ge-vernova-reports-strong-third-quarter-2026-financial-performance and PDF https://www.gevernova.com/sites/default/files/gev_webcast_pressrelease_10282026.pdf): orders $29.3B +96% org; revenue $12.6B +27%; total backlog $197B, expected >$200B in Q4; equipment backlog $42.2B +60% y/y incl. $5B from Prolec GE (=> Prolec acquisition CLOSED); gas backlog+slots 116→122 GW, ≥130 GW by YE26; Electrification FY26 rev guide $14.5–15.0B incl ~$3.1B Prolec, 18–20% seg EBITDA margin; Electrification Q3 orders $5.4B −9% org (tough comp, synchronous condensers), revenue $3.9B +51%; agreed to buy Trench Group for $9.0B, close expected late 2027. VERIFIED (primary).
- GEV selloff (Yahoo/Barchart-style article 2026-12-11, https://finance.yahoo.com/markets/stocks/articles/ge-vernova-dropped-18-week-111615397.html; Nasdaq/Motley Fool 2026-12-07 https://www.nasdaq.com/articles/why-ge-vernova-stock-got-mashed-monday): Redburn cut to Neutral 12-04 (PT $1,200→$590, "substantial oversupply in gas turbine market into 2030s"); JPM cut to Neutral 12-07 (PT $1,000→$950, "peaking Power orders and FCF"); 12-10 Nscale reportedly paused a WV data center for Anthropic; Sen. Hawley bill (12-09) for 1-year AI data-center moratorium; data centers ≈20% of GEV contracted gas GW at midyear. Watch: Q4 gas contracts ≥15 GW (late-Jan report) vs <13 GW. SECONDARY.
- ETN Q3-26 (https://www.eaton.com/us/en-us/company/news-insights/news-releases/2026/eaton-reports-record-third-quarter-2026-results.html; call highlights https://finance.yahoo.com/markets/stocks/articles/eaton-q3-earnings-call-highlights-051410047.html): sales +28%; Electrical Americas sales $4.2B +22% org, 12-mo orders +39%, backlog +33%; Electrical Global backlog +121% (likely acquisition-driven — ASSUMED); total electrical backlog >$20B +46%; EA data-center sales +54%; electrical seg margin 26.4%. VERIFIED (primary for EA; call highlights SECONDARY).
- Transformer shortage: Wood Mackenzie (press release ~2026-08, https://www.woodmac.com/press-releases/us-executive-order-banning-chinese-bulk-power-equipment-set-to-worsen-critical-transformer-shortage/): US power transformers ~15% and substations ~8% supply shortage in 2026; EO 14420 bans imported bulk-power equipment from China etc., >$22B imports since 2025 affected; 100 MVA+ most acute; data centers had used Chinese units. SECONDARY-high (WoodMac press release). Lead times (aggregator https://transformerleadtimes.com/ 2026-11-19 citing WoodMac/Reuters): power transformers 128 wks avg Q2-2025; GSUs >160 wks by Q1-2026 (vs 143 in 2024); HV breakers 125 wks H2-2025 (vs 77 in 2023); distribution transformers down from 2022-24 peaks to ~30–46 wks pad-mount. SECONDARY.
- Capacity additions: ESI audit (2026-11-24, https://energy-solutions.co/supply-chain/grid-equipment/grid-equipment-factory-expansion-audit): Hitachi Energy $9B+ global/$1B+ US, Siemens Energy €2B, GEV $1.3B US, HD Hyundai Montgomery Plant 2 ($200M, mid-2027), Hyosung Memphis +50% ($157M); of six flagship plants only ~35% of capacity ships qualified 230–765 kV in 2027, relief 2028–29. Location Decision (2026-11-25, https://locationdecision.com/p/data-transformer-plants-nov-25-2026): 7 US transformer plant announcements in 2026, ~$980M disclosed; of 5 with dates, one 2027, three 2028, Hitachi Gallman 2029. SECONDARY.
- Korean transformers: fnnews 2026-12-04 (https://en.fnnews.com/news/202612041700011053): HD Hyundai Electric −9.3% to ₩537,000, Hyosung −8.9%, LS Electric −8.0% on 12-04. kexportstars (2026-09-27, https://kexportstars.com/energy/hd-hyundai-electric-stock-power-grid-backlog-antidumping-2026/): HDHE 77% of FY25 revenue exported (78% H1-26) mostly US & Middle East; US AD final margin 0.00% HDHE vs 4.32% LS & Hyosung (LS down from 16.87%) published 2026-08-14 — moat erosion; LS Electric 5:1 split 2026; FY op profit HDHE $737M on $3.02B sales (~24% margin), Hyosung $553M/$4.42B, LS $316M/$3.68B. SECONDARY (blog; numbers not re-verified).
- EDGAR Q3-26 earnings exhibits (retrieved 2026-12-12; script `wave1_grid_raw/edgar_pr.py`), VERIFIED primary:
  - PWR 8-K 2026-10-29 https://www.sec.gov/Archives/edgar/data/1050915/000119312526436949/d77812dex991.htm — record total backlog $63.7B; FY26 FCF guide $2.5–3.0B.
  - HUBB 8-K 2026-10-27 https://www.sec.gov/Archives/edgar/data/48898/000162828026067421/exhibit991_10272026.htm — double-digit organic sales growth; continued backlog build; Q3 FCF $280M (vs $254M); FY26 FCF conversion ~90%.
  - POWL 8-K 2026-11-16 https://www.sec.gov/Archives/edgar/data/80420/000008042026000139/ex991-powlq4xfy2026earning.htm — FY26 orders record $2.6B (+124%), book-to-bill 2.0x; backlog $2.7B (+96% y/y); Q4 mega-orders: LNG ~$250M, data center ~$85M; Q4 revenue $397M +33%.
  - NVT 8-K 2026-10-30 https://www.sec.gov/Archives/edgar/data/1720635/000162828026068391/q32026nvtpressrelease.htm — FY26 reported sales growth guide 48–49% (organic 38–39%); closed Maverick Power acquisition 10-01 "broadening our data center exposure"; Q3 FCF $268M.
  - VRT 8-K 2026-10-28 https://www.sec.gov/Archives/edgar/data/1674101/000162828026067707/q32026exhibit991vrt10282026.htm — Q3 sales $4.31B +61%, organic orders >+100%; FY26 sales guide $14.65B; data-center pure play → AI exposure, EXCLUDE from grid sleeve.
  - MYRG investor deck 2026-11-04 https://www.sec.gov/Archives/edgar/data/700923/000070092326000054/myrginvestorpresentation.htm — LTM revenue $4.31B; T&D + C&I; data centers a growing C&I end market.
- ETF holdings (yfinance funds_data, pulled 2026-12-12; reproducible, SECONDARY vs issuer):
  - GRID: AUM $10.2B, ER 0.56%, trailing P/E 25.9; top: PWR 8.9, JCI 8.9, ETN 7.5, ABB 7.5, SU 6.5, National Grid 4.7, E.ON 4.5, Prysmian 3.7, HUBB 2.7, TSLA 2.6; sectors industrials 64.7 / utilities 20.7 / tech 11.5. FT.com tear sheet (2026-12-11) confirms ER 0.56%; ETFIQ: 121 holdings, top-10 = 58%, 1y TR +3.0% to 2026-12-07.
  - ELFY (ALPS): AUM $0.16B, ER 0.50%, equal-weight ~116 names, utilities 41% / energy 15% → mostly utilities+midstream, not equipment.
  - POWR (iShares US Power Infrastructure): AUM $0.41B, ER 0.39%; utilities 53.5%; top NEE, PWR, GEV, ETN, EQT.
  - ZAP (Global X US Electrification): AUM $0.47B, ER 0.50%, ~80% utilities.
  - VOLT (Tema Electrification): AUM $0.64B, ER 0.75%; APH, BELFB, NEE, PWR, AEP, POWL...
  - AIPO (Defiance AI & Power Infra): ER 0.69%; includes GOOGL, AVGO, NVDA, VRT → AI-heavy, exclude.
  - PAVE: AUM $13.1B, ER 0.47%, US infrastructure broad (FAST, EMR, DE, NUE, CRH, rails) — little grid purity.
  - XLI: AUM $30.4B, ER 0.08%; GEV 3.9, ETN 2.4 — grid purity low.
- Own-history trailing GAAP P/E (year-end price ÷ FY diluted EPS from EDGAR XBRL companyfacts; script `wave1_grid_raw/pe_hist.py`; VERIFIED reproducible calc; GAAP EPS so amortization-heavy names look expensive):
  - ETN: 2019 18.0, 2020 34.4, 2021 32.4, 2022 25.6, 2023 30.0, 2024 34.9, 2025 30.5 → now 32.0 (yf TTM) ≈ own median (~30.5): NOT cheap vs history, fwd 19.5 (yf, adjusted EPS basis).
  - HUBB: 20.2, 24.4, 28.6, 23.3, 23.7, 29.1, 26.9 → now 25.2: slightly below 5y median (~26.9).
  - PWR: 14.9, 23.5, 34.3, 42.9, 43.2, 52.4, 62.1 → now 52.3: steady re-rating; mid of last 3y.
  - NVT: 19.8, –, 23.6, 16.2, 17.5, 34.6, 23.7 → now 25.8: about median.
  - MYRG: 14.4, 17.3, 22.3, 18.8, 26.8, 81.3 (depressed EPS), 29.0 → now 22.3: low end of recent range.
  - MTZ: 12.4, 15.6, 20.7, n/m, n/m, 66.1, 42.9 → now 27.5.
  - GEV: 2024 58.9, 2025 36.9 → now trailing 18.0 (yf; TTM boosted by one-offs e.g. $366M Proficy sale gain — ASSUMED main distortion); fwd 25.8.
  - POWL history distorted by 2025 share split in EPS data → only FY26 = 30.5 at 9/30 price; now trailing 24.6, fwd 15.3.
- Hitachi Energy (Hitachi IR, Investor Day 2026-11-03, https://www.hitachi.com/content/dam/hitachi/global/en/press/files/2026/11/261103/20261103_04_cfo_en.pdf ; summary https://japanir.jp/en/company/company-6501/ir/6501-20261102-02_wp_corporate_restructuring/): backlog $65B+, >4x FY2021; adj EBITA margin target raised to 19–21%; ROIC target 30–40%. VERIFIED (primary deck, snippet). Share of Hitachi Ltd revenue: not found this batch.
- Schneider Q3-26 (https://www.webdisclosure.com/press-release/schneider-electric-epa-su-third-quarter-revenues-2026-odiihfxJLgs ; deck https://www.se.com/ww/en/assets/pdf/presentation-Q3-revenues-2026): Q3 rev €11.46B +16.9% org; data centers "key growth driver", "triple-digit demand growth in the quarter"; NA 40% of revenue +19.9%; FY26 guide +12–14% org. Exact DC % of sales: not found (2024 disclosure ~24% — UNVERIFIED for 2026). VERIFIED for quoted items.
- Prysmian Q3-26 (https://www.prysmian.com/sites/www.prysmian.com/files/media/documents/investors/Prysmian%203Q26_Presentation_def.pdf, 2026-10-29): rev €6.42B, +13.1% org; adj EBITDA €851M (+32%), margin 16.8%; Transmission +23.1% org, 20.0% margin; Power Grid +7.5%; FY26 adj EBITDA guide €3.075–3.125B; "exceed 2028 targets two years early". VERIFIED.
- Hammond Power Q3-26 (https://www.hammondpowersolutions.com/news/2026/october/Quarter-3-2026-Financial-Results, 2026-10-29): sales C$446M +104% (AEG acquisition); gross margin 34.4% (vs 30.1%); Power Magnetics backlog +61.1% y/y but −3.8% q/q (shipments > bookings). VERIFIED.
- Utility capex: S&P Global RRA (2026-04, https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/04/surging-energy-demand-puts-us-utility-capex-forecast-near-1-3t-in-2026-30): US energy utility capex ~$259B 2026, $276B 2027, $277B 2028; ~$1.3T 2026–30 → plateauing growth after 2027 (red-team note). SECONDARY-high. Deluair (2026-04) claims IOU T&D >$170B in 2026 per EEI — SECONDARY-low.
- Data-center friction: datacenterfights.com Q4-26 report (2026-12-11, https://datacenterfights.com/report-2026-q4): 43 projects blocked/denied, 31 withdrawn, 17 delayed; 58 reached that status since 2026-07-01; many local moratoriums into 2027. datacentercensus.com Q4-26: 209 major projects, 148.65 GW published; 59 moratorium actions in 23 states. SECONDARY (tracker sites).
