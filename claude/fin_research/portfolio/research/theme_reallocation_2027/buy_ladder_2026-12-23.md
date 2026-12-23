# Price-driven buy ladder — 2026-12-23

**This is research for Hooman's own decisions; it is not advice and places no trades.**

Hooman set up a buy list and wants the buying order to follow price: buy whatever is cheapest relative to its gate. He expects another leg down in the market, so nothing should be rushed. His tiers, in order:
1. Healthcare: AZN, RHHBY, VHT, LLY.
2. A little more oil: XOM or CNQ.
3. Power producers (BEP, VST, CEG) vs grid equipment (GRID, HUBB).
4. MSFT, AMZN and GOOGL, only at the right price.

**Sources:**
- Prices, betas, 52-week ranges: yfinance closes on 2026-12-23 (VERIFIED, reproducible). Script: `/tmp/ladder.py`.
- Valuation fields such as P/E and FCF yield: yfinance `info` (SECONDARY).
- Gates: from `SUMMARY.md` §3.4 and §3.8, plus the Wave 2 files.
- Holdings: the live FR_Portfolio sheet, read on 2026-12-23.

## 1. Rule for using this ladder

- **The starter amounts come from the plan.** Place a starter at market only when the name is **at or below its gate**.
- Otherwise, park a **GTC limit order at the gate** and let the market come to it. That suits the leg-down view.
- When several names are buyable on the same day, go by tier first (healthcare, then oil, then power/grid, then big tech), then by the largest discount to the gate.
- **The gates are on price only.** The fundamental confirmations (February guidance, results, orders) still apply to the *add* tranches, not to the starters.

## 2. The ladder

The table is sorted by distance to the gate; negative means the price is already inside the gate.

| Rank | Name | Tier | Last 12-23 | Gate (buy at or below) | Distance to gate | Fwd P/E | 1-yr beta | Off 52-wk high | Starter (plan) | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **VST** | 3 power | $149.09 | $152 | **−1.9%** | 15.2 | 1.43 | −16.9% | 25 sh ≈ $3.7k | **BUYABLE**. Price is inside the gate, but it is up 29% in a month; the February 2027 EBITDA confirmation is still pending |
| 2 | **CEG** | 3 power | $281.59 | $281 | **+0.2%** | 21.1 | 1.31 | −22.7% | 4 sh ≈ $1.1k | **AT GATE**. You already hold 7 shares in uranium/nuclear; the extra 4 shares are the power_generation part |
| 3 | **AZN** | 1 health | $176.82 | $169 (or ≤ $185 after the February results) | +4.6% / −4.4% | 15.7 | **0.18** | −15.2% | 10 sh ≈ $1.8k | **Near gate.** Cheapest healthcare name on forward P/E |
| 4 | **XOM** | 2 oil | $159.12 | none set; proposed ≤ $150 for the second half | — | 13.1 | **−0.38** | −14.5% | ≈ 17 sh ≈ $2.7k (fills the sleeve) | See §3 |
| 5 | **MSFT** | 4 big tech | $458.67 | $420, then $395 | +9.2% | 19.0 | 0.98 | −17.3% | 3 sh (JQUA swap) | Limits stay at $420 and $395 |
| 6 | **HUBB** | 3 grid | $440.59 | $400 | +10.1% | 19.1 | n/a | −20.3% | 4 sh ≈ $1.8k | Limit at $400 |
| 7 | **RHHBY** | 1 health | $59.24 | $53.4 (or ≤ $57 after the late-January results) | +10.9% / +3.9% | 17.8 | 0.43 | −3.4% | 22 sh ≈ $1.3k | Near its high; wait |
| 8 | **GOOGL** | 4 big tech | $289.07 | $235–255 | +13.4% to $255 | 18.8 | 1.27 | −28.1% | — | Wait |
| 9 | **GRID** | 3 grid | $159.95 | $140, **or** a time backstop on 2027-02-15 | +14.3% | n/a (trailing 27.2) | 1.45 | −19.3% | 15 sh ≈ $2.4k | Wait. It has the highest AI correlation tested (0.56 weekly) |
| 10 | **LLY** | 1 health | $1,332 | ≤ $1,125 (22× FY27 EPS), then ≤ $1,020 (20×) | +18.4% | 26.2 | 0.27 | −7.7% | gated ≤ 1% slot | Wait |
| 11 | **AMZN** | 4 big tech | $272.24 | ≈ $225 | +21.0% | 24.9 | 1.20 | −4.1% | (hold 15 sh) | Wait |
| — | **BEP** (BEP Inc. after the merger) | 3 power | $36.15 | a ≥ 5% pullback (≤ ≈ $34.3) **or** yield ≥ 5% (≤ ≈ $31.2) | +5.3% | n/m | 0.66 | **−0.6% (at its high)** | 67 sh ≈ $2.4k | Wait. Up 25.6% in a month around the 12-22 merger |
| — | **VHT** | 1 health | $334.05 | none set; proposed: buy in thirds, adding on ≥ 5% pullbacks (≤ ≈ $317) | — | trailing 28.8 (ETF) | 0.37 | −4.3% | — | Underweight. Sleeve target 2.5% ≈ $15.2k vs ≈ $8.0k held |

Notes on the table:
- **BEP's dividend** is about $1.56/yr, inferred from yfinance's 4.32% yield (SECONDARY).
- **GOOGL and AMZN forward EPS is below trailing EPS** on yfinance. Trailing EPS likely includes one-off investment gains (UNVERIFIED). Judge them on the gates, not on these P/Es.
- **MSFT, AMZN and GOOGL FCF yields** on yfinance are distorted by AI capex (SECONDARY; not used).
- **The XOM and VHT gates are new proposals** in this file and are not yet confirmed by Hooman.

## 3. Oil: XOM or CNQ?

| Metric (yfinance 12-23, SECONDARY) | XOM | CNQ (US listing) | CNQ.TO |
|---|---|---|---|
| Price | $159.12 | $45.90 | C$65.97 |
| Trailing / forward P/E | 16.1 / 13.1 | **9.4 / 10.8** | 9.7 / 11.0 |
| EV/EBITDA | 8.7 | **4.9** | 6.7 |
| FCF yield | 4.4% | **13.0%** | 9.1% |
| Dividend yield | 2.85% | **3.9%** | 3.9% |
| 1-yr beta to SPY | **−0.38** | −0.25 | — |

**Cheaper: CNQ, clearly, on every measure.** The two CNQ listings disagree on EV/EBITDA and FCF yield (yfinance currency/field mixing), but both put CNQ well below XOM.

**But buy XOM for this add.** The reasons:
- **Concentration.** You already hold **436 CNQ shares ≈ $20.0k ≈ 3.3%** of the portfolio: 314 US shares plus 122 CNQ.TO (live sheet). That is above CNQ's **3.0% name target** (`research/name_targets_energy_uranium.md`, line 32). **XOM's 2.5% name slot is empty** because you sold all 59.17 shares on 2026-11-20 at $160.37 (DECISIONS.md). That sale was at a gain, so buying back raises no wash-sale issue.
- **Fit to your thesis.** An Iran supply shock tends to lift refined-product margins as well as crude. XOM is integrated (it also refines), and that partly replaces the DBE/ref_oil_prod sleeve you just set to 0%. CNQ is a pure upstream, heavy-oil exposure (ASSUMED: the usual industry mechanics, not modelled here).
- **Size.** The oil-companies sleeve is **$33.6k vs a $36.4k target (6%)**, leaving about **$2.8k of room ≈ 17 XOM shares**. That matches "a tiny bit".
- **The case for CNQ instead:** if you would rather own the cheaper company and accept CNQ at about 3.7%, buy CNQ.TO in the RRSP (Canadian dividends; Build Canada fit). That is your call, because it breaches the name target.
- **Suggested execution:** half now as a hedge (a hedge only works if you own it *before* the event), and half at ≤ $150 (about 12.3× forward EPS).

**Thesis check:**
- **SPR:** **263.1 million barrels** in the week ending 2026-12-11, down 4.0 million on the week. That is the lowest weekly level since the series began in 1982, and **36.8% of the 714-million-barrel authorized capacity**. Source: EIA Weekly Petroleum Status Report, released 12-16, via https://www.oilpriceapi.com/data/inventory/spr (SECONDARY relay of EIA). In 2026 the DOE also ran a 40-million-barrel exchange (RFP of Sep 29). **The thesis is supported: the US has less of a buffer than at any point in four decades.**
- **Iran:** Brent fell 7.5% in the week to $84.77 on 2026-12-11, the lowest since August. Drivers: the US House voted 213–208 to bar US military involvement in Iran without congressional authorization, and Israel approved a new government under Gadi Eisenkot. Gulf exports were reported at about 28% of prewar levels, with tanker attacks continuing. Sources: Geneva CSR digest https://genevacsr.com/news/geneva-digest-issue-034-december-2026/ and Invezz https://invezz.com/en-ae/news/2026/12/11/oil-price-falls-4percent-on-iran-peace-hopes-but-a-supply-crisis-is-far-from-over/ (SECONDARY). Brent was **$88.48** on 12-23, against a 1-year range of $59.96–$118.35 (yfinance BZ=F, VERIFIED).
  - **Read:** the market is pricing de-escalation. If fighting restarts, oil has room to rise; if peace holds, the bank forecasts cited by Invezz see Brent at about $75 by Q4 2027. Keep the add small, as planned.

## 4. Power vs grid: which first?

**Power first; grid waits for its gates.**
1. **VST, then CEG:** both are at or inside their price gates today. The grid names are 10–14% above theirs.
2. **AI correlation** (1-yr daily vs an NVDA/MSFT/ORCL/AVGO basket, `data/wave2_power_producers_canada.md` batch 1):
   - VST 0.42, CEG 0.37, BEP 0.31;
   - HUBB 0.31;
   - GRID 0.56 (weekly, highest of anything tested, `data/wave2_grid_deep_dive.md` §1).

   Your stated goal is *less* AI beta, so GRID goes last.
3. **Caveat on VST and CEG:** they carry high market beta (1.43 and 1.31) and are up 29% and 19% in a month. If the leg down comes, they will fall more than healthcare. A good compromise is to place **half the VST starter now and half at ≤ $140**.
4. **BEP** is the lowest-correlation producer with a 4.3% yield, but it is at its 52-week high after the merger. Wait for the ≥ 5% pullback.
5. **HUBB** at ≤ $400, then **GRID** at ≤ $140 or by the 2027-02-15 time backstop.

## 5. Healthcare and big tech

- **Healthcare:** buy **AZN** first. It has the lowest beta (0.18), a 15.7× forward P/E, and sits 15% off its high; it is inside the ≤ $185 gate that applies once the February results confirm. **VHT:** the sleeve is underweight by about $7k, so buy in thirds. **RHHBY** and **LLY** are near their highs, so wait.
- **Big tech:**
  - **MSFT** is closest: 9% above its $420 limit. Keep the $420 and $395 limits.
  - **GOOGL** is 13% above $255.
  - **AMZN** is 21% above $225.

  All three are high-beta and AI-exposed. That is consistent with buying them last and only on a drawdown.

## 6. Action summary (for Hooman to place when cash allows; accounts are his choice)

| Now (at or inside the gate) | Resting limit orders (GTC) |
|---|---|
| VST ~12 sh (half starter) | VST +13 @ $140 |
| CEG 4 sh | AZN 10 @ $169 (or buy after the February results if ≤ $185) |
| XOM ~8 sh (half) | XOM +9 @ $150 |
| VHT ~7 sh (one-third of the $7k gap) | RHHBY 22 @ $53.4 |
| | HUBB 4 @ $400 |
| | GRID 15 @ $140 |
| | BEP 67 @ ≈ $34.3 |
| | MSFT 3 @ $420 / $395 |
| | GOOGL @ $255 |
| | AMZN @ $225 |
| | LLY @ $1,125 / $1,020 |

Total "now" is about **$6.5k**:
- VST ≈ $1.79k
- CEG ≈ $1.13k
- XOM ≈ $1.27k
- VHT ≈ $2.34k

Without VHT it is about $4.2k.

All share counts are approximate at the 12-23 closes. Re-check prices on the day.

## 7. VMI mini-review result (added 2026-12-23)

Full review: `data/wave3_vmi_mini_review.md`.

**Verdict: watchlist, not a buy at about $408.**
- North America Utility (T&D poles, towers, substations) is 41.5% of 2026 year-to-date sales (VERIFIED).
- The 14.8× trailing P/E is flattered by a one-time $3.98/share tax benefit. On adjusted earnings it trades at about 17.9× trailing and 15.5× 2027 estimates, against a 5-year median of about 21.6×. The discount comes from steel-cost and margin pressure.

**Gate (if hit, it replaces HUBB's +3 add):**
- **Price gate:** 4 shares at ≤ $380.
- **Confirmation trigger:** or ≤ $450 if the Q4 report guides 2027 adjusted EPS midpoint ≥ $25.50 and infrastructure backlog ≥ $1.75B.
- **Exit trigger:** North America Utility growth < 5% or infrastructure margin < 14% for two quarters in a row.

**Sleeve note:** after GEV's rally, the planned full grid build (GEV/ETN/BDGI + 30 GRID + 7 HUBB) is about 3.47% at today's prices. The review therefore proposes:
- cancel the HUBB +3 add;
- cut GRID's full-build size from 30 to 28 shares.

This is not yet confirmed by Hooman.
