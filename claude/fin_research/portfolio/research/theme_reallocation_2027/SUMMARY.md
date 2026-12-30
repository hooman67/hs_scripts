# 2027 Theme Reallocation — AI drug discovery, electricity generation, grid equipment, materials

**Status:** Wave 1 is complete and the Wave 2 synthesis is written (2026-12-12). The plan below is a **[PROPOSAL — NOT YET CONFIRMED]**. Research only: no trades and no edits to the live-sheet targets.
**As of:** prices to the 2026-12-11 close.

## Contents
1. [Decision and scope](#1-decision-and-scope)
2. [Method](#2-method)
3. [Results](#3-results)
   - [3.1 Bottom line](#31-bottom-line)
   - [3.2 Proposed target changes](#32-proposed-target-changes)
   - [3.3 Starter orders now](#33-starter-orders-now-proposal)
   - [3.4 Confirmation tranches and gates](#34-confirmation-tranches-and-gates)
   - [3.5 Per-theme findings](#35-per-theme-findings)
   - [3.6 Red team for the whole plan](#36-red-team-for-the-whole-plan)
   - [3.7 Decisions needed from Hooman](#37-decisions-needed-from-hooman)
   - [3.8 Wave 2 deep dives (2026-12-15)](#38-wave-2-deep-dives-2026-12-15)
4. [File index](#4-file-index)

## 1. Decision and scope

**Decision:** how to deploy up to 6 points of the 15% Global equity core target, and how to implement the newly accepted copper (4%) and grid (≥2.5%) targets. Decisions are in `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/DECISIONS.md` (2026-12-12 entries).

**USER-CONFIRMED inputs (2026-12-12):**
- **Theses:** MSFT at the right price; AI-assisted drug discovery; electricity generation and its build-out (copper, steel, transformers, other grid equipment).
- **Exposure and vehicles:** limit general AI exposure, counting ADBE; ETF core plus a few direct leaders.
- **Drug discovery:** mostly large enablers plus a small pure-play basket.
- **Target changes:** DBE 2% → 0%, with copper 2% → 4%. Grid at least 2.5%. Utilities (2.5% VPU) undecided.

**Constraints carried forward:**
- Quality first, with a 2% single-company cap.
- Stagflation playbook: cash is dry powder; stage entries with valuation gates.
- Account placement: RRSP for US dividend payers; taxable accounts for loss-harvest and VXUS.
- Canadian citizen resident in California.

**Out of scope:** new general-AI names other than MSFT, GOOGL and AMZN at their gates. MSFT, GOOGL and AMZN gates come from `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/msft_googl_cheapness_2026-12/SUMMARY.md`.

## 2. Method

Wave 1 runs four independent evidence streams in parallel. Raw notes go to `data/wave1_*.md`:
- (A) AI-assisted drug discovery
- (B) Power generation and the Utilities question
- (C) Grid equipment: transformers, switchgear, turbines, cables, EPC
- (D) Materials: copper, steel, electrical steel, aluminum

For each candidate, each stream records: what it is; theme purity; quality metrics; valuation versus its own history; liquidity, cost and listing; and an entry gate. Every claim carries a confidence label.

Wave 2 is central synthesis in this file: sleeve targets, vehicles, starter sizes, gates and a red team.

## 3. Results

### 3.1 Bottom line

Use **4.5 of the 6 available points** from the Global equity core (15% → 10.5%) and keep 1.5 points in reserve. Together with the confirmed DBE → copper switch, the funding goes as follows:

- **Grid equipment 1.5% → 3.0%**: GRID ETF core, plus HUBB as a new direct leader. Hold GEV, ETN and BDGI.
- **New power-producers (IPP) sleeve, 2.0%**: VST 1.0%, CEG +0.5% and BEPC 0.5%. 0.5 point of this comes from cutting **Utilities 2.5% → 2.0%**. Keep VPU as the recession/AI-bust hedge; no sale is needed.
- **AI-assisted drug discovery, 1.5%**, on top of Healthcare: AZN 0.6%, Roche (RHHBY) 0.6%, and SDGR 0.2% gated on an event. Optionally RXRX ≤0.1%. **No ETF.**
- **Copper 4%** (confirmed): COPX + ICOP core, the Sprott Physical Copper Trust (COP.U) while it trades at a discount, FCX and Lundin as direct leaders, and hold NCX. **No steel or aluminum sleeve.** Nucor is optional, but only inside the existing 1% industrial-metals target at ≤ $215.
  - **Copper buy sizes and gates (set 2026-12-30 at Hooman's request)**

    - Sleeve size: 4.0% ≈ $24.4k (portfolio $609.3k on the sheet). Held ≈ $8.4k: ICOP $4.7k, NCX $2.45k,
      COP.U $1.2k. To buy ≈ $16.0k.
    - Prices are the 2026-12-30 close (yfinance, SECONDARY), except the COP.U discount (VERIFIED: Sprott,
      2026-12-29).
    - The weights come from `data/wave1_materials.md` §8. The price thirds are new and reflect Hooman's
      "buy cheaper, expect another leg down" preference.

    | Name | End weight | Add ≈ $ | Last | Buy in thirds at (shares) | Extra condition | Account (ASSUMED) |
    |---|---:|---:|---:|---|---|---|
    | COPX | 1.6% with ICOP | +$5.0k | $58.64 (52-week low $56.33; 3-year median $45.26) | ≤ $56 (30) / ≤ $52 (32) / ≤ $48 (35) | Backstop: buy remaining thirds if COPX closes above a *rising* 50-day average (now $65.9 and falling); time stop 2027-06-30, in two monthly halves | Ameritrade |
    | ICOP | (in the 1.6%) | 0 | $39.59 | Hold; no adds | Contains BHP; a later swap to COPX is a tax question | — |
    | COP.U | 0.6% | +$2.45k | $9.66; NAV $10.89; **discount −11.35%** | ≤ $9.75 (84) / ≤ $9.00 (91) / ≤ $8.40 (97) | Every buy needs a **discount ≥ 8% to NAV**. Sprott says the trust is a PFIC (VERIFIED) | QT Cash (PFIC filing; confirm with the tax preparer) |
    | FCX | 0.8% | +$4.9k | $50.02 (forward P/E 12.3; 52-week low $45.99) | ≤ $48 (34) / ≤ $45 (36) / ≤ $42 (39) ≈ 11.8× / 11.1× / 10.3× forward EPS | Q4 results (late Jan): 2027 copper sales guide not cut > 10% and Grasberg ramp reaffirmed | QT RRSP |
    | LUN.TO | 0.6% | +C$5.3k (~$3.65k) | C$25.51 (forward P/E 13.3; 52-week low C$22.56) | ≤ C$24.5 (72) / ≤ C$22.5 (78) / ≤ C$20.5 (86) ≈ 12.8× / 11.7× / 10.7× forward EPS | 2027 guidance (Feb) ≥ 2026 production | QT RRSP |
    | NCX | 0.4% | 0 | — | Hold; no adds | Speculative exception | — |

    - **First buys are near now** for COPX (−4.5% away) and COP.U (its first third, ≤ $9.75, is already
      met).
    - FCX and Lundin first need their late-January / February results.
    - **Pause rule (all names):** ICSG April-2027 surplus forecast > 500kt plus visible inventory rebuild
      outside the US, or an FCX/Lundin guidance cut > 15%.
    - Arithmetic: the forward multiples use yfinance forward P/E. Implied forward EPS is FCX ≈ $4.07 and
      LUN ≈ C$1.92 (ASSUMED arithmetic).
- **Critical metals ex-China 2.25%** (the sheet's `industrial_metals` row; **[CONFIRMED BY USER] 2026-12-30**):
  Lynas + 5N Plus, hold MXI. No iron ore (BHP/RIO), no Indonesia nickel, no REXC, no Neo, no Glencore.
  Why: `research/analyst_tracking/SUMMARY.md` §7.1–7.2 and the Q&As after it (health table).

    | Name | End weight | Add ≈ $ | Last (12-30) | Buy in thirds at (shares) | Extra condition | Account |
    |---|---:|---:|---:|---|---|---|
    | MXI | 0.67% | 0 | $99.67 | Hold; no adds | — | As held |
    | Lynas (LYSDY) | 1.00% | +$6.1k | $10.93 | ≤ $10.25 (198) / ≤ $9.25 (219) / ≤ $8.25 (246) | 2nd and 3rd thirds after the Dec-quarter report (late Jan 2027): no equity raise | Schwab/Ameritrade (OTC ADR) |
    | 5N Plus (VNP.TO) | 0.58% | +C$2.2k | C$35.96 | ≤ C$32 (23) / ≤ C$29 (25) / ≤ C$26 (28) | February 2027 outlook not cut | Questrade |

    - Gap ≈ $7.6k. Nothing triggers on 12-30. No time stop: unfilled money stays in cash.
    - **Pause rule:** China permanently lifts rare-earth export controls *and* the non-China NdPr premium closes;
      Lynas loses its Malaysian licence; or either company raises equity at a discount.
    - Watchlist only: Neo (until operating cash flow is positive for two quarters), MP (below ~$30), Iluka (after
      refinery commissioning), REXC (≤ $10.50 only if Hooman changes his mind).
- **MSFT**: no new target. Buy it **inside Quality by swapping JQUA dollar for dollar** (existing rule), with a 3-share starter now and limit orders at $420 and $395. GOOGL and AMZN stay gated (≈$235–255; ≈$225, ASSUMED).

**Staging:** about **$18.7k (~3.0%) of cash** goes into starters now. The rest waits for the Jan–Feb 2027 results and the price gates. Cash would fall from about 35.7% to about 32.7%.

**Confidence:** MEDIUM on the vehicles and quality. LOW on near-term timing. LOW that "AI drug discovery" will trade as a distinct 2027 theme.

### 3.2 Proposed target changes

| Sleeve | Current target | Proposed | Change | Status |
|---|---:|---:|---:|---|
| Global equity core | 15.0% | **10.5%** | −4.5 | Proposal (≤6 points authorized) |
| ref_oil_prod (DBE) | 2.0% | **0%** | −2.0 | **USER-CONFIRMED** |
| Copper | 2.0% | **4.0%** | +2.0 | **USER-CONFIRMED** |
| Grid/electrification | 1.5% | **3.0%** (floor 2.5%, ceiling 3.5%) | +1.5 | ≥2.5% USER-CONFIRMED; 3.0% is a proposal |
| Power producers / IPP (new) | — | **2.0%** | +2.0 | Proposal |
| Utilities (VPU) | 2.5% | **2.0%** | −0.5 | Proposal |
| AI drug discovery (new, on top of Healthcare) | — | **1.5%** | +1.5 | Proposal |
| Uranium/nuclear | 3.5% | 3.5% | 0 | Unchanged |
| **Net** | | | **0.0** | Reserve: 1.5 points of core remain available |

**Direct power complex:** Utilities 2.0 + uranium 3.5 + grid 3.0 + IPP 2.0 = **10.5%**, up from the 7.5% cap. **Hooman must approve the higher cap.**

### 3.3 Starter orders now (proposal)

Prices are the 2026-12-11 closes (yfinance). Total portfolio ≈ $627.5k; 1% ≈ $6.3k.

| Theme | Order | ≈ $ | Account (ASSUMED) |
|---|---|---:|---|
| Grid | BUY 15 GRID @ ~$152.29 | 2,284 | Ameritrade |
| Grid | BUY 4 HUBB @ ~$429.44 | 1,718 | RRSP (US dividend payer) |
| IPP | BUY 25 VST @ ~$125.45 | 3,136 | RRSP |
| IPP | BUY 7 CEG @ ~$225.93 | 1,582 | RRSP (existing lot) |
| IPP | BUY 47 BEPC @ ~$33.61 | 1,580 | RRSP |
| Drug discovery | BUY 10 AZN @ ~$184.69 | 1,847 | Ameritrade |
| Drug discovery | BUY 22 RHHBY @ ~$56.64 | 1,246 | Taxable (Swiss withholding recovery; ASSUMED) |
| Copper | BUY 52 COPX @ ~$60.99 | 3,171 | Ameritrade |
| Copper | BUY 220 COP.U @ ~US$9.60, only while the discount to NAV is ≥ 8% | 2,112 | QT Cash (PFIC filing; see 3.6) |
| Quality | BUY 3 MSFT @ ~$439.91, funded by SELL ~18 JQUA (~$1,305) | 1,320 | Ameritrade |
| **New cash total** (excluding the MSFT/JQUA swap) | | **≈ 18,676** | |

Also: SELL 350 UROY (thesis broken, ≈ $669), which can fund part of the CEG top-up.

### 3.4 Confirmation tranches and gates

| Name | Remaining to target | Add when (all must hold unless stated) | Stop/exit if |
|---|---|---|---|
| GRID | ~15 sh | ≤ $140, **or** by 2027-02-15 if no stop fires | Two or more hyperscalers cut 2027 capex; GEV Q4 gas orders < 13 GW |
| HUBB | ~3 sh | ≤ $400, **or** Q4 utility organic sales ≥ +5% | Same as GRID |
| GEV | ≤ $1.5k | Q4 gas orders ≥ 15 GW **and** price ≤ $600 | Same |
| ETN | — | Only ≤ $290 | — |
| VST / CEG / BEPC | +0.5 / +0.25 / +0.25% | Feb 2027: VST 2027 EBITDA ≥ $7.7bn; CEG 2027 guide ≥ $13.00; VST ≤ $152 and CEG ≤ $281; hyperscaler capex not cut > 15%; no federal data-center moratorium | Guide cut > 10%; VST loses investment grade; hyperscaler PPA cancelled; any IPP > 1.5% → trim |
| AZN | +0.3% | ≤ $169 (15× forward) or FY26 results (Feb 2027) | — |
| RHHBY | +0.4% | ≤ $53.4 (16× forward) or late-Jan results show revenue growing again | — |
| SDGR | 0.2% | Feb 2027 ACV within $222–232M guidance **and** ≤ ~$24 | — |
| RXRX (optional) | ≤ 0.1% | Only with a public, FDA-agreed late-stage trial path for REC-4881 | — |
| FCX / LUN.TO | ~$4.4k | US refined-copper tariff decided; Q4 guidance not cut > 10%; copper ≥ $4.80/lb | ICSG April 2027 surplus forecast > 500kt **and** inventories outside the US rebuilding → pause |
| Copper completion | ~$6.3k | COPX ≤ $54 or copper ≤ $4.80, **or** COPX closes above a rising 50-day average (~$71.55), **or** time stop June 30, 2027 (invest in two monthly halves) | Same pause rule |
| IVN | ≤ 0.4% | Feb 2027 confirms 300–350kt with no new cut **and** (holds above C$6.07 for a quarter **or** closes above its 50-day average, ~C$8.47) | Another guidance cut |
| MSFT | 6 more sh | Limit orders at $420 and $395, or the late-January FY27-Q2 evidence gate | OpenAI cuts its Azure commitments; Azure growth < 35%; FCF turns negative |

**Change from the December 11 chat:** an IVN starter is **not** recommended now. It fails the quality-first test: 2027 guidance cut 19%, costs raised, negative FCF, DRC risk.

### 3.5 Per-theme findings

Evidence, sources and full tables are in the Wave 1 files listed in §4.

- **Generation (`data/wave1_generation.md`)**
  - VPU is about 89% regulated utilities, wires, gas and water, and only about 11% IPPs. It behaves like a bond: about −0.48% per +10bp in the 10-year yield, beta 0.33, correlation with AI stocks −0.05. **Its role is a hedge, not a generation bet.**
  - VST: about 7.6× 2027 EBITDA and an 11% FCF yield, with 2027 output 98% hedged (SECONDARY/VERIFIED as labelled there).
  - CEG: about 16.9× 2027E, 40% below its 52-week high.
  - BEPC: about 15.4× FFO, 4.7% yield, Google hydro framework.
  - CPX.TO is being taken private at C$85; TA.TO, OKLO, SMR, NRG and TLN are watch-only or rejected.
- **Grid (`data/wave1_grid.md`)**
  - The transformer shortage is real through 2027 for large power units: Wood Mackenzie's ~15% US deficit, power-transformer lead times averaged about 128 weeks in Q2-2025 (SECONDARY). Distribution-transformer lead times have normalized. Relief comes mostly in 2028–29.
  - US utility capex is forecast to flatten after 2027.
  - GRID is the only liquid, equipment-heavy ETF (0.56% fee). Most "electrification" ETFs are 41–80% utilities.
  - HUBB: ~55% of revenue from utilities; 18.7× forward, below its own median.
  - Korean transformer makers are not reachable via Schwab/Questrade.
- **Drug discovery (`data/wave1_drug_discovery.md`)**
  - AI-designed drugs are about 1–2% of all drugs in clinical trials. One computationally designed approval so far (lirafugratinib, 2026-09-23).
  - AZN, Roche, NVS, SNY and LLY had near-zero correlation with NVDA over the year; the pure-plays ran 0.18–0.36 and ARKG 0.40.
  - LLY, MRK, AMGN and TMO are at or above their own valuation ranges.
  - The pure-play winners rallied on single-drug data, not AI.
- **Materials (`data/wave1_materials.md`)**
  - COP.U is the **Sprott Physical Copper Trust**: −11.7% discount to NAV on Dec 11, 1.63% fee, PFIC.
  - ICOP holds BHP, Anglo and 5.9% Newmont; an ICOP→COPX switch is a possible tax-loss swap (tax preparer to confirm).
  - FCX: net cash cost about $1.90/lb, but EV/EBITDA 9.2× is near the top of its range. Lundin: net cash, ~$2.0/lb.
  - The 2027 copper balance is contested: ICSG expects a +368kt surplus; Goldman expects a 220kt deficit outside the US.
  - Steel is a poor expression of the grid thesis: electrical steel is about 4% of CLF shipments, and Nucor is highly cyclical. Aluminum looks set for a 2027 surplus.

### 3.6 Red team for the whole plan

1. **One driver behind several sleeves.**
   - Grid 3.0 + IPP 2.0 + uranium 3.5 + copper 4.0 + utilities 2.0 = **14.5%** tied to the electrification/AI-capex cycle.
   - IPPs have a correlation of about 0.4 with AI stocks and a beta of 1.5–1.75. Many grid leaders get their fastest growth from data centers.
   - So "less AI exposure" is only **partly** achieved. The hedges are BEPC, VPU, HUBB's utility mix and the copper floor from non-AI demand.
   - Over the past year these power names moved opposite to ADBE (correlation −0.17 to −0.31), which is a diversification benefit against the main concentration.
2. **Hiking-cycle and stagflation regime.** The Fed hiked to 4.00–4.25% on Dec 9, and the 10-year yield is about 4.88% (`data/wave1_generation.md`). That hurts utilities, small caps and cyclical metals. Staging and gates are the defense; do not front-load.
3. **Priced-in risk.** PWR trades at 52× trailing earnings and GEV at 25.8× forward. Redburn and JPM see the gas-turbine cycle peaking. COPX is still 36% above its 3-year median.
4. **Drug discovery may not "win" in 2027.** Readouts in 2027 are mostly early-phase; approvals at scale are 2028–31. The AZN/Roche core is a quality-healthcare holding first, so the downside is mostly opportunity cost.
5. **Tax and account frictions (ASSUMED; for the tax preparer):**
   - COP.U is a PFIC for a US tax resident (QEF/Form 8621).
   - Roche ADR dividends carry Swiss withholding.
   - Watch US wash-sale and Canadian superficial-loss rules on any ICOP→COPX or UROY loss sales.
6. **Data limits.** ROIC was not found for the IPPs. Data-center revenue shares are mostly undisclosed. VPU's NRG/TLN weights are estimates. Copper futures quotes differed slightly between pulls ($5.39–5.48).

### 3.7 Decisions needed from Hooman

1. Approve the **target table** in §3.2, including the power-complex cap rising to about 10.5% and Utilities moving from 2.5% to 2.0%.
2. Drug discovery **on top of Healthcare** (recommended; matches "take from overall market") or inside the 5.5% Healthcare gap?
3. The **1.5-point reserve**: keep it in the core, or assign it, for example to MSFT/GOOGL/AMZN above the JQUA swap?
4. Which starters to place now (§3.3), and the account for each.
5. Should I update the live `FR_Portfolio` targets after approval? This changes fin-check's gap math.

### 3.8 Wave 2 deep dives (2026-12-15)

Hooman confirmed **VPU → 2.0%** and **grid → 3.0%** on 2026-12-15 (`DECISIONS.md`). He asked for three deep dives. This section **supersedes the matching rows of §3.3–3.4 where they differ**; those sections are kept unchanged for the record. Prices are 2026-12-14 closes.

**Power producers** (`data/wave2_power_producers_canada.md`)
- **Revised 2.0% sleeve: VST 1.0%, BEP Inc. 0.75% (up from 0.5%), CEG +0.25% (down from +0.5%,** to limit nuclear overlap with the uranium sleeve).
- **Starter:** 25 VST + 67 BEP + 4 CEG ≈ **$6,480**.
- **Canada:** there is no listed Canadian equivalent of VST or CEG.
  - Capital Power is being taken private at C$85; Boralex and Innergex are already private.
  - **BEP is the Canadian slot.** On 2026-12-22, BEPC and the BEP partnership units merge 1:1 into BEP Inc., a Canadian corporation with no K-1 tax form (VERIFIED, company release 2026-12-09). Buy "BEP" after about 12-24.
  - Caveat: it pays in USD from mostly non-Canadian assets.
- **Watch:**
  - TransAlta: up to 0.5% swapped in from VST, gated. It is mostly exposed to Alberta spot power prices and its data-centre deal is only an MOU (memorandum of understanding).
  - Northland: up to 0.25%.
- **Tax:** California taxes RRSP income every year, so RRSP placement saves federal tax only (ASSUMED; confirm with the CPA).

**Grid equipment** (`data/wave2_grid_deep_dive.md`; the agent crashed twice, so the main session wrote the synthesis from its saved evidence)
- **Plan confirmed:** 15 GRID + 4 HUBB now (≈ **$3,964**). Hold GEV, ETN and BDGI. The total at target is ≈ $19.4k (3.09%).
- **Why GRID:** it is the only liquid ETF that is mostly grid equipment.
- **Why HUBB:** it is the most utility-weighted quality maker and trades near its 10-year median P/E.
- **Watchlist:**
  - Siemens Energy: about 21× FY27 earnings vs GEV ~26.5× forward. It is the same bet as GEV, so own one, not both.
  - **Valmont (VMI):** 14.8× vs a 25.4× 10-year median. Needs a mini-review.
  - Hammond Power: below its C$175 gate, but its FCF is negative, so gate it on Q4.
  - Also POWL and Prysmian.
- **Caveat:** GRID has the highest correlation with the AI basket of any vehicle tested (weekly 0.56). The sleeve diversifies ADBE but not AI.

**AI drug discovery** (`data/wave2_drug_discovery_deep_dive.md`)
- **AZN 0.6% and Roche 0.6% stay the core, narrowly.** Neither is in VHT.
- **Starter:** 10 AZN + 22 RHHBY ≈ **$3,028**.
- **SDGR** price gate tightened to ≤ $20.
- **RXRX** gate moved to Phase 3 first patient dosed (the FDA-agreed trial path was already met on 2026-11-18).
- **Evidence:** a 2026 peer-reviewed review found AI-designed drugs pass Phase 1 more often (77.8%) but show **no Phase 2 advantage** (19.5% vs an industry norm of ~28%). So there should be no bigger speculative basket.
- **Honest alternative:** skip the sleeve, because VHT already owns pharma using AI.
- **Lilly:** it stays in the existing gated **1% Healthcare** slot, not this sleeve.
  - Its AI is infrastructure, and the stock is driven by obesity drugs.
  - At 26.7× FY27 consensus EPS it is not a buy.
  - New rolling gate: half at ≤ 22× forward EPS (≈ $1,125 today) and half at ≤ 20× (≈ $1,020). Reset after the late-January guidance.
  - Total Lilly exposure stays at or below ~1.5%.

**Revised starter total** (supersedes the §3.3 total):

| Theme | Starter | ≈ $ |
|---|---|---:|
| Power producers | 25 VST, 67 BEP, 4 CEG | 6,480 |
| Grid | 15 GRID, 4 HUBB | 3,964 |
| Drug discovery | 10 AZN, 22 RHHBY | 3,028 |
| Copper | 52 COPX, 220 COP.U (discount ≥ 8%) | 5,283 (12-11 prices) |
| **Total new cash** | | **≈ 18,755 (~3.0%)** |
| MSFT | 3 sh, funded by selling ~18 JQUA | swap, not new cash |

**Still open for Hooman:**
1. Raise the power-complex cap from 7.5% to about 10.5%?
2. Should drug discovery sit on top of Healthcare (→ 7.0% total)?
3. The 1.5-point reserve.
4. Which starters to place, and in which accounts.
5. Whether to edit the live `FR_Portfolio` targets.
6. New: a VMI mini-review?

## 4. File index
- `SUMMARY.md`: this canonical synthesis.
- `data/wave1_drug_discovery.md`, `data/wave1_generation.md`, `data/wave1_grid.md`, `data/wave1_materials.md`: Wave 1 evidence, full candidate tables and source URLs, one per theme. Non-canonical; open these for the detail behind §3.5.
- `data/wave1_grid_raw/`: price/fundamental CSVs and scripts that reproduce the grid numbers.
- `data/wave2_power_producers_canada.md`, `data/wave2_grid_deep_dive.md`, `data/wave2_drug_discovery_deep_dive.md`: Wave 2 deep dives (2026-12-15), with full comparison tables, red teams and sources.
