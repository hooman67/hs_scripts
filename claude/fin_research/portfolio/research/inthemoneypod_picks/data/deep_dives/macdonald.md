# Paul MacDonald (Harvest ETFs, HHL) — US large-cap healthcare picks: deep dive

Research only. Not financial advice. No trades. Written 2026-12-04/05 under `DEEP_DIVE_SPEC.md`.

## Source episodes

- Full interview: <https://www.youtube.com/watch?v=dWs0P7s8AJA>.
- Pro Picks short: <https://www.youtube.com/watch?v=pX6zgWvpHGY>.
- Both were published on 2026-11-05. The recording was probably on 2026-11-04 (ASSUMED).
- The pick extraction is in `data/picks/batch5.md`, Pair A.

## Scope

- **Top Pro Picks:** SYK, UNH, ABBV.
- **Held in HHL and discussed:** BSX, MDT, LLY, BMY, MRK (MRK holding is implied).
- **Reference only:** HUM and JNJ are carded in `belski_consumer.md`.
- **Not carded:** PFE, MRNA, CVS, BHC, ZTS, APTX, ABT. These were avoids or passing mentions.

## Data conventions

**Prices.** Prices are yfinance `regularMarketPrice` on 2026-12-04 (SECONDARY). The 12-04 daily bar was NaN.

**Financials.** All amounts are in USD. They come from SEC XBRL companyfacts. The TTM period runs to the latest 10-Q: 2026-09-30, or 2026-10-30 for MDT.

**Guidance.** Guidance and adjusted EPS come from each issuer's 8-K EX-99.1 release (VERIFIED primary).

**EBITDA.** EBITDA is GAAP: operating income plus D&A, including amortization of intangibles.
- LLY, BMY and MRK do not tag operating income. For them I use pretax income plus interest expense plus D&A.

**Net debt.** Net debt is total borrowings minus cash and short-term investments. Operating leases are excluded throughout.
- UNH's long-term investments of $58.1B are mostly in regulated insurance subsidiaries, so they are not netted.

**Derived multiples.** All derived multiples are ASSUMED arithmetic on cited inputs.

**Scripts and raw data.** Everything is in `data/deep_dives/macdonald/`:
- `ttm.py` produces `ttm_latest.json`.
- `valuation.py` produces `valuation.json`.
- `hist_pe.py` produces `hist_pe.json`.
- `track.py` produces `track.json`.
- `hist_px.py`, `px_1204.py` and `px_events.py` produce the price files.
- `raw/pr_*.txt` holds the issuer releases.

## Overlap with VHT

Hooman holds **VHT**. VHT tracks the MSCI US IMI 25/50 Health Care index and holds about 405 stocks.

Every name below is a VHT constituent (ASSUMED from index membership). Top-10 weights on 2026-11-05 (SECONDARY, [S20]):

| Name | VHT weight |
|---|---|
| LLY | 12.93% |
| JNJ | 8.78% |
| ABBV | 6.45% |
| MRK | 5.01% |
| UNH | 4.65% |

SYK, BSX, MDT and BMY are outside VHT's top 10, so each is below 2.27%.

A direct position therefore only adds a concentrated bet on that company's idiosyncratic story. It adds no new exposure to the sector.

---

## 1. Comparison (USD; price 2026-12-04)

| Company (ticker) | Price | Valuation screen | Quality | Guest-claim check | Verdict + gate |
|---|---|---|---|---|---|
| **Stryker (SYK)**: Top Pro Pick | $316.29; −10% YTD; 52-wk 269.75–387.46 | Mkt cap $120.4B; net debt $11.9B; EV $132.3B; EV/GAAP EBITDA 18.8×; P/E 33.7× GAAP, **21.3× FY26 adj. guide** (FY-end 2021–25: 25.8–29.5×), 19.4× fwd; FCF yield 3.8% | High. Sales CAGR ≈10% 2021–25; adj. EPS CAGR ≈11%; ROE 15%; ND/EBITDA 1.7×; share count flat. But FY26 organic guide was cut to 6.5–7.0% after a cyber incident and ortho weakness | "Lowest multiple since pandemic": VERIFIED for the 5-yr window, pandemic comparison UNVERIFIED. "Solid balance sheet": VERIFIED. "Transient problems": ASSUMED | **Fair × High → WATCH.** Gate: ≤18× 2027 consensus (≈ $293), **plus** a Q4 print with organic growth ≥6% and a FY27 adj. EPS guide ≥ $16 |
| **UnitedHealth (UNH)**: Top Pro Pick | $362.16; +10% YTD; −42% from ATH 625.25 | Mkt cap $324.5B; net debt $45.8B; EV $370.3B; EV/EBITDA 13.1×; P/E 20.7× GAAP, **17.7× FY26 adj. guide ≥$20.50** (FY-end 2021–25: 18.3–26.4×), 15.4× fwd (ELV 12.8×, CVS 9.9×, HUM 23.1×); P/B 3.3; FCF yield 7.0% | Medium and recovering. ROE 16% vs 22–25% in 2020–23; net margin 3.5%; adj. EPS fell from $27.66 (2024) to $16.35 (2025), now ≥$20.50. Debt/capital 41.7% | "≈50M lives": VERIFIED. "Strong quarter, raised guide": VERIFIED. "Fraud probe very low risk": UNVERIFIED, and CMS proposed the "CRUSH" audit rule on 2026-11-16, after the recording | **Cheap vs own history × Medium → SPECIAL SITUATION.** Gate: FY27 guide (Jan 2027) adj. EPS ≥ $23 with price ≤16× (≈ $375), **and** no DOJ charges or final CRUSH rule with contract-wide extrapolation |
| **AbbVie (ABBV)**: Top Pro Pick | $289.55; +27% YTD; ATH 300.28 on 2026-11-24 | Mkt cap $511.8B; **net debt $70.1B**; EV $581.9B; EV/EBITDA 20.1×; ND/EBITDA 2.4×; P/E 49.8× GAAP, **20.7× FY26 adj. guide** (FY-end 2021–25: 10.7→22.8×), 17.9× fwd (MRK 16.1×, BMY 9.7×, PFE 9.8×, JNJ 23.2×); FCF yield 3.7%; **negative book equity** | High franchise quality. Op. margin 32%; Q3 revenue +10%; Skyrizi and Rinvoq more than replaced Humira. Levered, and dividends use 64% of FCF | "Humira $20B+/yr": VERIFIED ($21.2B in 2022). "Lost patent 1.5–2 yrs ago": **REVISE** (US biosimilars Jan 2023, ≈3.8 yrs earlier). "Offset most of loss": VERIFIED. "Still inexpensive": **REVISE** | **Fair-to-Expensive × High (levered) → WATCH.** Agrees with Belski's PASS on today's price. Gate: ≤15× fwd (≈ $243) |
| **Boston Scientific (BSX)**: held | $44.97; **−53% YTD**; 52-wk 41.58–98.65 | Mkt cap $65.2B; net debt $11.3B; EV $76.5B; EV/EBITDA 14.3×; P/E 19.0× GAAP, **14.2× FY26 adj. guide** (27.6× at end-2025 on the Feb guide), 14.4× fwd; FCF yield 5.1% | High but impaired. Sales CAGR ≈14% 2021–25. FY26 organic guide cut **three times**, from 10–11% to ≈3.75%. Q3 organic +1.5%. An August 2026 cyberattack closed plants | "P/E 36×→18×": direction VERIFIED, levels REVISE (now ≈14×). "6 yrs without a miss": UNVERIFIED | **Cheap × High-but-impaired → SPECIAL SITUATION.** Gate: Q4/FY27 guide (≈ Feb 2027) with organic growth ≥5% and adj. EPS ≥ $3.40, while price ≤16× guide |
| **Medtronic (MDT)**: held | $94.06; −10% since 11-04 | Mkt cap $115.4B; net debt $19.6B; EV/EBITDA 11.7×; P/E 18.1× GAAP, 15.8× FY27 guide, 14.7× fwd; FCF yield 6.1%; dividend yield 3.1% | Medium. Revenue growth ≈4%/yr FY21–26, now +6.5% organic; ROE 7–10% historically. Diabetes split-off completed 2026-10-15 | "Took pulsed-field ablation (PFA) share from BSX": VERIFIED (Cardiac Ablation +58%, "7 points of share gain") | **Fair × Medium → WATCH.** Gate: ≤13× fwd (≈ $83), or two quarters of ≥6% organic growth with margin expansion |
| **Eli Lilly (LLY)**: held | $1,424.07; +32% YTD; near ATH | Mkt cap $1.27T; EV/EBITDA 35.5×; P/E 46.2× GAAP, 40.1× FY26 guide (35.5× excluding the Q3 IPR&D charge), 27.9× fwd; FCF yield 1.5% | Elite. Q3 revenue +39%; ROE 69%; pretax margin 40% | "≈15% of the S&P healthcare index": VERIFIED-ish (XLV 14.95%, VHT 12.93%; SECONDARY) | **Expensive × High → WATCH (quality only).** Already 12.9% of VHT. Gate: ≤22× fwd (≈ $1,124) |
| **Bristol-Myers (BMY)**: held, "deep value" | $64.88; +20% YTD | Mkt cap $132.6B; net debt $31.1B; EV/EBITDA 10.3×; P/E 14.4× GAAP, **10.1× FY26 guide** (9.2× excluding IPR&D), 9.7× fwd; FCF yield 7.0%; dividend yield 4.0% | Medium. Revenue flat 2021–25 ($46–48B); growth portfolio +12%, legacy +1%; 2020 and 2024 GAAP losses (acquired IPR&D) | "P/E 7×→9.5×": now ≈9.2–10.1×, VERIFIED-ish. The 7× low is UNVERIFIED | **Cheap × Medium → WATCH** (value-trap risk). Gate: evidence-based — FY27 guide with total revenue growth ≥0% and EPS ≥ $6.5 |
| **Merck (MRK)**: held (implied) | $144.56; +37% YTD | Mkt cap $356.4B; net debt $44.1B; GAAP TTM distorted by acquired IPR&D (P/E 146×). FY26 non-GAAP guide $2.77–2.82 includes **$6.05/sh** of IPR&D: 16.3× excluding it, 16.1× fwd; FCF yield 4.1% | High but concentrated. Keytruda is $8.6B of $18.1B Q3 sales (47%). Revenue CAGR ≈7.5% 2021–25 | "≈45% better than Keytruda alone" (Moderna mRNA-4157): UNVERIFIED here (phase-2 figure). Animal Health $1.7B/quarter VERIFIED | **Fair × High → WATCH.** Gate: ≤13× fwd (≈ $116), or a credible post-Keytruda-LOE revenue bridge |
| HUM / JNJ (reference) | $429.61 / $268.29 | See `belski_consumer.md` §1 | — | — | HUM: Expensive × Medium → WATCH. JNJ: Expensive × High → WATCH (Belski card) |

### Ranking for the "good companies that are cheap" lens (ASSUMED)

From top to bottom:
1. **UNH** and **BSX**, about equal. Both are cheap versus their own history because of fixable or political problems: SPECIAL SITUATIONS.
2. **SYK**: the high-quality name closest to its gate.
3. **MDT**.
4. **BMY**: cheap, but this is where value traps live.
5. **MRK**.
6. **ABBV**: re-rated, and levered.
7. **LLY**: elite, but priced for it.

No name earns **SHORTLIST**. VHT already gives Hooman 4.7–12.9% in UNH, ABBV, MRK and LLY.

A direct position only adds something in UNH or BSX, as a deliberate turnaround bet. In SYK it would add a concentrated quality position bought at a 5-year-low multiple.

---

## 2. Company evidence

### 2.1 Stryker (SYK, NYSE): Top Pro Pick (HHL weight 5.64%, its largest)

**Business.** Stryker sells orthopaedic implants and Mako robotic surgery. Its MedSurg & Neurotech segment covers instruments, endoscopy, medical equipment, neurovascular devices and the emergency/ambulance equipment the guest mentions.
- Ticker trap: none. Single class, NYSE.

**Valuation** (10-Q to 2026-09-30, Q3 release 2026-10-29 [S1]).

*Size and leverage:*
- **Shares and market cap:** 380.69M cover shares × $316.29 = **$120.4B**.
- **Debt:** $15.18B in total (LTD $14.93B plus short-term $0.25B).
- **Net debt:** **$11.9B** after cash of $3.27B. Operating leases of $0.50B are excluded. **EV is $132.3B.**

*Earnings and cash flow (TTM):*
- **Income:** TTM revenue $26.30B, GAAP operating income $5.43B, D&A $1.61B (including $0.72B amortization).
- **EBITDA:** GAAP EBITDA is $7.05B, giving **EV/EBITDA 18.8×** and ND/EBITDA 1.7×.
- **EPS:** TTM GAAP EPS $9.39, a P/E of **33.7×**. GAAP is depressed by amortization and charges. The issuer measure is the relevant one.
- **FY26 adj. EPS guide:** $14.80–14.90 (cut on 10-29 from $14.95–15.10). That is **21.3×**. The 2027 consensus of $16.29 gives 19.4× fwd (SECONDARY).
- **FCF:** OCF $5.45B − capex $0.87B = **$4.57B**, a **3.8%** yield. Dividends were $1.33B and SBC $0.26B. Q3 included a $1.0B buyback and a new $3B authorization [S1].

*Own history* (adjusted P/E at FY-end close; issuer FY adj. EPS [S2]):

| Year | Adj. EPS | FY-end close | Adj. P/E |
|---|---|---|---|
| 2021 | $9.09 | $267.42 | 29.4× |
| 2022 | $9.34 | $244.49 | 26.2× |
| 2023 | $10.60 | $299.46 | 28.3× |
| 2024 | $12.19 | $360.05 | 29.5× |
| 2025 | $13.63 | $351.47 | 25.8× |
| **Now** | **$14.85 (guide)** | **$316.29** | **21.3×** |

- At the 2026-09-24 low of $269.75 the multiple was about 18.0×.
- Before the Q3 print (2026-10-28 close $304.00, July guide midpoint) it was about 20.2×.

*Peers* (forward, SECONDARY):

| Peer | Fwd P/E |
|---|---|
| ZBH (pure ortho) | 12.2× |
| BSX | 14.4× |
| MDT | 14.7× |
| ISRG | 33.8× |

SYK's premium over ZBH reflects about 10% organic growth versus ZBH's lower growth and 6% ROE (computed from XBRL).

**Quality.**
- **Growth:**
  - Sales rose from $17.1B (2021) to $25.1B (2025), a CAGR of about 10%. 2025 organic growth was +10.3% [S2].
  - Adjusted EPS CAGR was about 11%.
  - GAAP ROE has run 13–17% (2021–25) and is 15.4% TTM. This is held down by $19.3B of goodwill.
- **Margins and dilution:** Q3 adjusted operating margin was 26.2%. Diluted shares were flat at 382–386M, so there is no dilution.
- **2026 problems:**
  - Organic growth guide by release: 8.0–9.5% (Jan) → 8.3–9.3% (Jul) → **6.5–7.0% (Oct)** [S1][S2].
  - A cybersecurity incident was first reported 2026-03-11 [S1, risk factors].
  - Zacks / press (SECONDARY) blame the Q3 miss on ortho softness, the cyber incident and an SAP implementation. The stock fell about 11.8% after hours.

**Guest-claim check.**

| Claim | Status |
|---|---|
| "Multiple at lowest since the pandemic, ~12–15-yr lows (pre-earnings)" | VERIFIED within the 5-year window: 20–21× vs 25.8–29.5× at FY-ends 2021–25. The pandemic and 12–15-year comparison is UNVERIFIED (no 2019 adjusted EPS pulled). |
| "Guidance cut, cyberattack, slower ortho, trade-war pressure" | VERIFIED: Oct guide cut and the March 2026 incident. Tariff effect UNVERIFIED. |
| Problems "transient; 1–2 more quarters" | ASSUMED forecast. |
| "Mako moving into soft tissue" | UNVERIFIED here (no product data pulled). |
| "Solid balance sheet" | VERIFIED: ND/EBITDA 1.7× and buybacks resumed. |

**Red team.**
- The guide was cut after three quarters of "maintained". That is the same pattern BSX showed before two more cuts.
- 21× is still a premium to every MedTech peer except ISRG.
- If organic growth settles at 6–7%, a 20–22× multiple is fair, not cheap.
- *What changes the verdict:* a FY27 guide below $16 adjusted EPS (bear), or a ≤18× price with organic growth back at ≥8% (bull).

**Verdict: Fair × High → WATCH.**
- Gate: price ≤18× 2027 consensus (≈ **$293**), **and** a Q4 print (≈ late Jan 2027) with organic growth ≥6% and FY27 adj. EPS ≥ $16.
- Overlap: SYK is a small VHT weight (<2.3%). A direct position is a deliberate quality-at-a-discount bet.

### 2.2 UnitedHealth Group (UNH, NYSE): Top Pro Pick (HHL 4.86%)

**Business.** UnitedHealth is the largest US health insurer (UnitedHealthcare) plus Optum, which covers care delivery, PBM and data. It is treated as an insurer for valuation: P/E, P/B and ROE are shown alongside EV.

**Valuation** (10-Q to 2026-09-30; Q3 release 2026-10-13 [S3]).

*Size and leverage:*
- **Market cap:** 896.02M shares × $362.16 = **$324.5B**.
- **Debt:** $74.3B in total.
- **Cash:** $25.8B, plus $2.7B of short-term investments.
- **Net debt:** **$45.8B**, so **EV is $370.3B**. Debt-to-capital is 41.7%, against a target of about 40% [S3].

*Earnings and cash flow (TTM):*
- **Income:** revenue **$449.7B**, operating income $23.9B, EBITDA $28.2B, giving **EV/EBITDA 13.1×**.
- **Net income:** $15.9B, a **3.5%** net margin. GAAP EPS is $17.52, a P/E of 20.7×.
- **FY26 adj. guide:** raised to **≥ $20.50** (initial >$17.75) [S3]. That is **17.7×**; on the 2027 consensus of $23.47 the stock trades at 15.4× (SECONDARY).
- **Book value:** P/B 3.31 on $98.1B equity excluding NCI. ROE 16.2%.
- **FCF:** OCF $26.2B − capex $3.4B = $22.8B, a 7.0% yield. Insurer OCF includes float timing, so it is an imperfect cash measure (ASSUMED caveat). Dividends were $8.2B and buybacks $5.0B.

*Own history* (FY-end close ÷ FY adj. EPS [S4]):

| Year | Adj. EPS | Adj. P/E |
|---|---|---|
| 2021 | $19.02 | 26.4× |
| 2022 | $22.19 | 23.9× |
| 2023 | $25.12 | 21.0× |
| 2024 | $27.66 | 18.3× |
| 2025 | $16.35 | 20.2× |
| **Now** | **$20.50 (guide)** | **17.7×** |

The current multiple is below the 5-year range, and it sits on an earnings base about 26% below the 2024 peak.

*Peers* (forward, SECONDARY): ELV 12.8×, CVS 9.9×, HUM 23.1×. UNH still trades at a premium to ELV.

**Quality.**
- **ROE:** 22.5–24.7% in 2020–23, then 14.7% (2024), 12.0% (2025) and 16.2% TTM (XBRL).
- **Earnings:** adjusted EPS fell 41% in 2025 (from $27.66 to $16.35) and is now recovering.
- **Medical cost ratio:** improved to 88.4% in Q3 from 89.9%, but that included $610M of favorable reserve development [S3].
- **Leadership:** Stephen Hemsley returned as CEO in May 2025 [S3/press].
- **Regulatory overhang** (SECONDARY):
  - DOJ civil and criminal Medicare Advantage (MA) investigations, confirmed 2025-07-24; no charges as of Nov 2026.
  - The 2027 Stars average fell to 3.57.
  - UNH sued CMS over its 2027 Stars ratings on 2026-11-19 [S21].
  - CMS proposed the "CRUSH" audit rule on 2026-11-16. It would extrapolate sample audits to whole contracts back to 2018 [S22].
  - MA membership was down 935k year-to-date [S21].
- **Price:** about 19% lower in a week (2026-11-13 $407.46 → 11-19 $330.48).

**Guest-claim check.**

| Claim | Status |
|---|---|
| "Insures ≈50M Americans" | VERIFIED: UnitedHealthcare served 49.8M people in 2025 [S4]. |
| "Strong quarter and raised guidance" | VERIFIED: adj. EPS $4.69 vs ≈$4.14 consensus (SECONDARY [S22]); guide raised to ≥$20.50. |
| "Market not giving credit" | Was reasonable at $409 (11-04). The stock then fell to $362. |
| "Fraud probe is very low risk" | UNVERIFIED opinion. Probes continue, and the CRUSH proposal two weeks after the recording sharpened the risk. |
| "New CEO" | REVISE: Hemsley is a returning former CEO (since May 2025). |
| "Broader coverage outweighs premium pressure" | ASSUMED forecast. |

**Red team.**
- MA policy is now openly adversarial: CRUSH, Stars, DOJ, and Medicare for All proposals (SECONDARY).
- The 2026 MCR beat leaned partly on reserve releases.
- Medicaid margins are expected at about −1% in 2026 (SECONDARY).
- *What changes the verdict:* DOJ charges or a CRUSH final rule with contract-wide extrapolation (bear). A FY27 guide ≥ $23 with a clean MCR (bull).

**Verdict: Cheap vs own history, Fair vs peers × Medium (recovering) → SPECIAL SITUATION.**
- Gate: FY27 guide (Jan 2027) adj. EPS ≥ $23 while price is ≤16× (≈ **$375**), and no charges or extrapolating final rule.
- Overlap: VHT already holds about 4.65% UNH. A direct position is a regulatory-outcome bet, not diversification.
- Host disclosure: she owns UNH.

### 2.3 AbbVie (ABBV, NYSE): Top Pro Pick (HHL 4.99%), reconciled with the Belski PASS

**Business.** AbbVie is a biopharma company built on immunology (Skyrizi, Rinvoq, and Humira in decline), neuroscience, oncology and Allergan aesthetics (Botox).

**Valuation** (10-Q to 2026-09-30; Q3 release 2026-10-30 [S5]).

*Size and leverage:*
- **Market cap:** 1,767.6M × $289.55 = **$511.8B**.
- **Debt:** $80.9B (LTD $72.2B + current $8.7B).
- **Net debt:** after cash of $10.8B, **$70.1B**. **EV is $581.9B.** Leases are excluded.

*Earnings and cash flow (TTM):*
- **Income:** revenue $66.0B, operating income $21.2B, D&A $7.7B (amortization $6.9B + depreciation $0.8B, XBRL).
- **EBITDA:** $28.9B, giving **EV/EBITDA 20.1×** and **ND/EBITDA 2.4×**.
- **EPS:** GAAP EPS $5.81, a P/E of 49.8×. GAAP is distorted by amortization and acquired IPR&D.
- **FY26 adj. EPS guide:** **$13.95–13.99** (raised; includes −$0.69 of IPR&D) [S5]. That is **20.7×**; on the 2027 consensus of $16.22 it is 17.9× (SECONDARY).
- **FCF:** OCF $20.1B − capex $1.2B = **$18.9B**, a 3.7% yield. Dividends were **$12.1B (64% of FCF)**. The 2027 dividend rises 5.2% [S5].
- **Book equity:** −$4.6B (negative).

*Own history* (FY-end close ÷ FY adj. EPS [S6]):

| Year | Adj. EPS | Adj. P/E |
|---|---|---|
| 2021 | $12.70 | 10.7× |
| 2022 | $13.77 | 11.7× |
| 2023 | $11.11 | 13.9× |
| 2024 | $10.12 | 17.6× |
| 2025 | $10.00 | 22.8× |
| **Now** | **$13.97 (guide)** | **20.7×** |

The multiple has roughly doubled while the Humira cliff played out.

*Peers* (forward, SECONDARY): MRK 16.1×, BMY 9.7×, PFE 9.8×, JNJ 23.2×, LLY 27.9×.

**Quality.**
- **Through the Humira cliff:**
  - Humira global sales fell from **$21.237B in 2022** [S6] to **$4.540B in 2025** [S7], and were $683M in Q3'26.
  - Even so, total revenue went from $58.1B (2022) to $66.0B TTM.
  - Q3 revenue grew **+10.3%**. Immunology grew +16.3%; Skyrizi was $5.776B (+22.7%) and Rinvoq $2.706B (+23.9%). Neuroscience grew +19.4% and aesthetics fell 1.4% [S5].
  - GAAP operating margin is 32%.
- **Weak points:**
  - Leverage.
  - Negative equity from buybacks, dividends and the Allergan deal.
  - Recurring acquired-IPR&D charges, which the company now includes in adjusted EPS.
  - The Apogee acquisition announced with Q3 [S5].

**Guest-claim check.**

| Claim | Status |
|---|---|
| "Humira sold $20B+/yr" | VERIFIED ($21.2B in 2022 [S6]). |
| "Lost its patent ~1.5–2 years ago" | **REVISE**: the first US biosimilar (Amjevita) launched 2023-01-31 [S23], about 3.8 years before the recording, and Europe about 4 years earlier. |
| "Pre-planned via R&D and M&A; Skyrizi/Rinvoq offset most of the loss" | VERIFIED: revenue is above the 2022 peak. |
| "Better efficacy than Humira" | UNVERIFIED here (no trial data pulled). |
| "Still inexpensive" | **REVISE**: 20.7× guide vs 10.7–13.9× in 2021–23. Above MRK and BMY and below LLY and JNJ, on 17.9× fwd. |
| Host: "near a record high" | VERIFIED: ATH $300.28 on 2026-11-24. |

**Reconciliation with `belski_consumer.md`** (row "GILD / ABBV", PASS):

- **Same facts.** Both cards use $289.55, 17.9× fwd, 20.7× FY26 guide, net debt $70.1B and negative book equity.
- **Different lens.** Belski's PASS tests his own "big cash balance / D/E < 1" claim, which ABBV fails (REVISE), and his card does not rate franchise quality.
- **This card's view.** It rates the franchise High: it absorbed a $17B revenue loss and still grows 10%. It judges price, not balance sheet, to be the binding problem.
- **Net.** Both say **do not buy at about $290**. I label it **WATCH** rather than PASS, because a 15× forward multiple would make the leverage acceptable for a business of this quality (ASSUMED).

**Red team.**
- With ND/EBITDA at 2.4× and the dividend absorbing 64% of FCF, there is little room for another large deal.
- The multiple already prices in Skyrizi/Rinvoq durability. Their exclusivity dates were not checked (UNVERIFIED).
- MFN/IRA drug-price pressure is a sector-wide risk.

**Verdict: Fair-to-Expensive × High (levered) → WATCH.**
- Gate: ≤15× fwd (≈ **$243**), the 2024 level.
- Overlap: VHT already holds about 6.45% ABBV, so a direct position adds nothing distinctive at today's price.

### 2.4 Boston Scientific (BSX, NYSE): held, "painful" (HHL 5.28%)

**Business.** Boston Scientific is a MedTech company in cardiology (Watchman left-atrial-appendage closure, electrophysiology/PFA), endoscopy, urology and neuromodulation.

**Valuation** (10-Q to 2026-09-30; Q3 release 2026-10-28 [S8]).

*Size and leverage:*
- **Market cap:** 1,449.5M × $44.97 = **$65.2B**.
- **Net debt:** debt $11.95B − cash $0.61B = **$11.3B**. **EV is $76.5B.**

*Earnings and cash flow (TTM):*
- **Income:** revenue $21.07B, operating income $3.93B, D&A $1.43B.
- **EBITDA:** $5.36B, giving **EV/EBITDA 14.3×** and ND/EBITDA 2.1×.
- **EPS:** GAAP EPS $2.37, a P/E of 19.0×.
- **FY26 adj. guide:** **$3.16–3.18**, which is **14.2×**. The 2027 consensus of $3.13 gives 14.4× (SECONDARY). That consensus is *below* the 2026 guide, implying the market expects no 2027 growth.
- **FCF:** $3.33B, a 5.1% yield.

*Own history:*
- At end-2025 the stock was $95.35, which is 27.6× the initial FY26 guide ($3.43–3.49 [S9]).
- The ATH was $108.14 on 2025-09-08.
- GAAP P/E at FY-end was 49–103× in 2021–25.

**Quality.** Before 2026 this was a high-quality grower:

| Metric | Value |
|---|---|
| Sales | $11.9B (2021) → $20.1B (2025), CAGR ≈14% |
| GAAP ROE | 6% → 12% |
| GAAP op. margin | 18.7% TTM |

2026 broke the pattern:

| Release | FY26 organic growth guide | FY26 adj. EPS guide |
|---|---|---|
| Feb | 10–11% | $3.43–3.49 |
| Apr | 6.5–8.0% | $3.34–3.41 |
| Jul | 5–6% | $3.28–3.32 |
| Oct | ≈3.75% | $3.16–3.18 |

Sources: [S8][S9].
- Q3 organic growth was +1.5% and adjusted EPS $0.73. Q4 sales are guided down 1–3%.
- A cyberattack detected 2026-08-25 shut plants for about 8 days, costing about $150M of Q3 revenue [S8 / press, SECONDARY].
- Watchman fell 6% and EP 5% while MDT gained PFA share (MedTech Dive, SECONDARY).

**Guest-claim check.**

| Claim | Status |
|---|---|
| "P/E from ~36× to ~18×" | Direction VERIFIED. Levels REVISE: about 28× forward at end-2025, about 14× now. |
| "~6 years without a missed quarter" before this | UNVERIFIED. |
| "About 3 guidance cuts" | VERIFIED: three cuts. |
| "PFA competition from MDT and J&J" | VERIFIED for MDT (MDT Cardiac Ablation +58% [S10]). |
| "15-year innovation record" | ASSUMED opinion. |

**Red team.**
- Three cuts in one year suggest a share-loss problem in the two growth franchises (Watchman and Farapulse), not just a one-off cyber event.
- Consensus already shows no EPS growth in 2027.
- There is no dividend while you wait.

**Verdict: Cheap (vs own history) × High-but-impaired → SPECIAL SITUATION.**
- Gate: the FY27 guide (≈ Feb 2027) shows organic growth ≥5% and adj. EPS ≥ $3.40, while price ≤16× (≈ $54 on $3.40).
- Overlap: a small VHT weight. A direct position is a concentrated recovery bet.

### 2.5 Medtronic (MDT, NYSE): held (HHL 4.95%)

**Business.** Medtronic is a diversified MedTech company in cardiovascular (including PFA), neuroscience and surgical robotics (Hugo). The diabetes split-off was completed 2026-10-15 [S10].

**Valuation** (10-Q to 2026-10-30; Q2 FY27 release 2026-11-24 [S10]).
- **Market cap:** 1,226.4M × $94.06 = **$115.4B**.
- **Net debt:** debt $27.4B − cash and short-term investments $7.7B = **$19.6B**. **EV is $135.0B.**
- **EBITDA:** $11.58B, giving **11.7×**.
- **EPS:** GAAP TTM EPS $5.20, a P/E of 18.1×. Q2 GAAP $2.20 includes a gain.
- **FY27 non-GAAP guide:** $5.94–6.00, which is 15.8×. Forward is 14.7× (SECONDARY).
- **FCF and dividend:** FCF $7.0B, a **6.1%** yield. Dividend yield 3.1%.
- **Price:** fell from $104.96 (11-04, a 52-week high) to $96.13 after the Q2 print, then to $94.06.

**Quality.**
- Revenue grew from $30.1B (FY21) to $36.4B (FY26), about 4%/yr. Q2 organic growth was +6.5%, with Cardiac Ablation Solutions +58% (US +80%) and "7 points of share gain" [S10].
- GAAP ROE has been 7–10% historically (inflated TTM by the gain).
- The FY27 guide was reiterated: organic +7.25–7.75%. Hugo received FDA clearances [S10].

**Guest claim.** "MDT took PFA share from BSX": VERIFIED [S10].

**Red team.** MDT has a long record of low-single-digit growth. The re-acceleration story rests on PFA and Hugo.

**Verdict: Fair × Medium → WATCH.**
- Gate: ≤13× fwd (≈ **$83**), or two more quarters of ≥6% organic growth with operating margin expansion.
- Overlap: a small VHT weight.

### 2.6 Eli Lilly (LLY, NYSE): held, "only GLP-1 exposure" (HHL 5.11%)

**Valuation** (10-Q to 2026-09-30; Q3 release [S11]).
- **Shares:** 890.7M. The cover count of 940.7M includes about 50M employee-benefit-trust shares (ASSUMED treatment).
- **Market cap and EV:** at $1,424.07 the market cap is **$1.27T**; with net debt of $44.6B, **EV is $1.31T**.
- **EBITDA:** pretax $34.8B + interest + D&A $2.2B = $36.9B, giving **EV/EBITDA 35.5×**.
- **P/E:** GAAP 46.2×. FY26 non-GAAP guide $35–36 gives 40.1×, or 35.5× excluding the $4.57 Q3 IPR&D charge. Forward is 27.9× (SECONDARY).
- **FCF:** $19.7B (capex $11.0B), a 1.5% yield.

**Quality.**
- Q3 revenue was $24.4B, +39% [S11]. TTM ROE is 69%.
- Revenue went from $28.3B (2021) to $65.2B (2025).
- The FY26 revenue guide is $91–92B.

**Guest claim.** "LLY ≈15% of the cap-weighted S&P healthcare index": VERIFIED-ish. XLV weight is 14.95% [S24] and VHT 12.93% [S20] (SECONDARY).

**Verdict: Expensive × High → WATCH (quality only).**
- Gate: ≤22× fwd (≈ **$1,124**).
- Overlap: **VHT's largest weight (12.9%)**. A direct position would deepen an existing concentration, so there is no case to add.

### 2.7 Bristol-Myers Squibb (BMY, NYSE): held, "deep value" (HHL 5.26%)

**Valuation** (10-Q to 2026-09-30; Q3 release 2026-10-29 [S12]).
- **Market cap:** 2,044.1M × $64.88 = **$132.6B**.
- **Net debt:** debt $43.6B − cash and short-term investments $12.6B = **$31.1B**. **EV is $163.7B.**
- **EBITDA:** $15.8B, giving **10.3×**.
- **EPS:** GAAP P/E 14.4×. FY26 non-GAAP guide $6.35–6.55 (including −$0.60 IPRD) gives **10.1×**, or 9.2× excluding IPRD. Forward is 9.7× (SECONDARY).
- **FCF and dividend:** FCF $9.3B, a **7.0%** yield. Dividend yield 4.0%.

**Quality.**
- Revenue was flat at $45–48B from 2021 to 2025. GAAP losses in 2020 and 2024 came from acquired IPR&D (Celgene, Karuna).
- Q3 revenue was $13.1B (+7%):
  - Growth portfolio $7.7B (+12%; Opdivo Qvantig, Breyanzi, Reblozyl, Camzyos).
  - Legacy $5.4B (+1%) [S12].
- Cobenfy was $57M in Q3'25 (the year-ago column) [S12]. The latest-quarter figure was not extracted.

**Guest claim.** "P/E from ~7× to ~9.5×, still inexpensive": the current ≈9.2–10.1× is VERIFIED. The 7× low is UNVERIFIED: the 52-week low was $50.65 on 2025-12-09, and its multiple depends on a guide not pulled.

**Red team.**
- The legacy book (Eliquis, Opdivo IV) faces patent expiries. Exact dates were not checked here (UNVERIFIED).
- Cheap multiples have persisted for 5 years. That is the guest's own "value trap" pattern from PFE.

**Verdict: Cheap × Medium → WATCH** (value-trap risk). The price is already about 10× forward, so the gate is evidence-based:
- a FY27 guide (≈ Feb 2027) with total revenue growth ≥0% and non-GAAP EPS ≥ $6.50.

Overlap: a small VHT weight.

### 2.8 Merck (MRK, NYSE): held, implied (HHL 4.91%)

**Valuation** (10-Q to 2026-09-30; Q3 release 2026-10-29 [S13]).
- **Market cap:** 2,465.2M × $144.56 = **$356.4B**.
- **Net debt:** debt $53.8B − cash $9.7B = **$44.1B**. **EV is $400.5B.**
- **Why the GAAP numbers mislead:** the FY26 outlook includes acquired-IPR&D charges of **$9.0B (Cidara) + $5.7B (Terns) + $0.4B (SciBrunch) = $6.05/share** [S13]. As a result:
  - TTM GAAP EPS is $0.99 (P/E 146×).
  - GAAP EBITDA is $10.1B (EV/EBITDA 39.6×). These numbers are **not meaningful**.
- **Normalized:** the FY26 non-GAAP guide of $2.77–2.82 + $6.05 = about $8.85, which is **16.3×**. Forward on the 2027 consensus of $8.96 is 16.1× (SECONDARY).
- **FCF:** $14.7B, a 4.1% yield.

**Quality.**
- Revenue grew from $48.7B (2021) to $65.0B (2025), about 7.5%/yr. GAAP ROE was 32–37% in non-charge years.
- Q3 sales were $18.1B (+5%): Keytruda $8.6B (**≈47%**), Winrevair $694M, Animal Health $1.7B [S13].
- The FY26 sales guide is $66.8–67.3B.

**Guest-claim check.**

| Claim | Status |
|---|---|
| "Lower-risk way to own Moderna's mRNA melanoma upside" | ASSUMED. |
| "≈45% improvement" | Phase-2 figure, UNVERIFIED in this pass. Phase-3 INTerpath-001 data were presented at ESMO 2026 (SECONDARY). |
| "#3 in animal health" | UNVERIFIED. The $1.7B/quarter segment size is VERIFIED. |

**Red team.** Keytruda concentration ahead of its loss of exclusivity (commonly cited as 2028; UNVERIFIED here). Serial multi-billion-dollar IPR&D buys show that the pipeline is being bought rather than built.

**Verdict: Fair × High → WATCH.**
- Gate: ≤13× fwd (≈ **$116**), or a credible post-Keytruda revenue bridge.
- Overlap: VHT already holds about 5.0% MRK.

### 2.9 HUM, JNJ: reference only

Both are carded in `belski_consumer.md` §1:
- HUM: **Expensive × Medium → WATCH**, gate ≈ $300.
- JNJ: **Expensive × High → WATCH**, gate ≈ $180.

MacDonald named JNJ only as a competitor (ortho, PFA). JNJ is a 4.94% HHL holding.

---

## 3. Guest track record: Paul MacDonald

### Credentials

- President & Co-Chief Investment Officer, Harvest ETFs (YouTube description, [S14]).
- BNN describes him as "CIO & Portfolio Manager, Harvest Portfolios Group" [S15][S16].
- HHL has run since 2014-12-18. It is equal-weight with about 20 holdings, a covered-call overlay and a 0.85% management fee.
- AUM is **C$2,142.5M** (2026-12-03) and current yield 9.39% ($0.06/month) [S17]. The guest's "~C$2.2B; 8–9% yield; $0.06/month" is VERIFIED.
- Average portfolio P/E is 19.4× [S17].
- His securities registration (CSA NRD) was not checked (UNVERIFIED).

### Dated top picks

Returns are total-return proxies: yfinance auto-adjusted close on the pick date to the 2026-12-03 close [S18].

| Date / venue | Picks | Returns | Equal-wt | vs SPY | vs XLV |
|---|---|---|---|---|---|
| 2025-01-27 BNN Market Call [S15] | MRK, ABBV, UNH | +54.4%, +70.5%, −30.2% | **+31.5%** | +5.8 pp (SPY +25.7%) | +4.1 pp (XLV +27.4%; VHT +28.6%) |
| 2025-07-29 BNN Market Call [S16] | SYK, ABT, ELV | −20.7%, −17.9%, +37.6% | **−0.3%** | −18.2 pp (SPY +17.9%) | **−39.0 pp** (XLV +38.7%; VHT +40.0%) |
| 2026-11-04 In the Money (this episode) | SYK, ABBV, UNH | −7.7%, −3.1%, −11.3% | −7.4% | −3.8 pp | −3.6 pp (one month; noise) |

- The 2025-01-27 BNN segment also reviewed past picks SYK, ABT and ELV. That implies an earlier, undated (~2024) appearance, which was not found (UNVERIFIED).
- His 2026 BNN appearances (03-19, 04-23, 07-30) were ETF spotlights without dated stock picks (SECONDARY, search results).

### HHL vs passive US healthcare

Annualized to 2026-11-30. HHL.U is the USD class, NAV total return net of fees [S17]. VHT and XLV are yfinance adjusted [S18].

| Period | HHL.U | VHT | XLV |
|---|---|---|---|
| 1Y | **8.87%** | 17.39% | 18.21% |
| 3Y | 10.40% | 14.28% | 13.64% |
| 5Y | 9.17% | 8.09% | 8.92% |
| 7Y | 10.03% | 10.54% | 11.01% |
| 2021 | 23.84% | 20.57% | 26.04% |
| 2022 | 2.04% | −5.60% | −2.08% |
| 2023 | 7.36% | 2.52% | 2.07% |
| 2024 | 4.79% | 2.66% | 2.47% |
| 2025 | 12.62% | 15.46% | 14.50% |

The CAD-hedged HHL class returned 6.87% (1Y), 7.93% (5Y) and 8.98% (10Y) [S17].

### Judgment (ASSUMED)

**Single-name picks: mixed.**
- One strong set (+5.8 pp vs SPY, driven by ABBV and MRK, with UNH −30%).
- One poor set (−39 pp vs XLV).
- His ITM picks are down in their first month.
- Small sample: 3 dated sets, 9 picks.

**HHL as a fund:**
- It *beat* VHT and XLV in the flat or down healthcare years 2022–24, as a covered-call, equal-weight product should.
- It **lagged badly in the 2025–26 rally**: 1Y is about 9 pp behind, and 3Y about 3.5–4 pp a year behind.
- Over 5Y it is roughly in line, and over 7Y slightly behind.
- For a VHT holder, HHL is a lower-upside income alternative, not an improvement (ASSUMED).

**Conflicts to flag:**
- Every pick discussed is a current HHL holding at about 5%, so he is talking his book.
- HHL competes with Hooman's VHT.
- The host disclosed sponsorship talks with Harvest and owns UNH (and LLY, CVS, PFE, MRNA).
- No insider or director conflicts were found in the picks.

---

## Sources

All accessed 2026-12-04/05.

- [S1] Stryker Q3 2026 earnings release, 8-K EX-99.1 (2026-10-29): https://www.sec.gov/Archives/edgar/data/310764/000031076426000059/sykex991earningsq32026.htm (VERIFIED). Q2 2026: https://www.sec.gov/Archives/edgar/data/310764/000031076426000048/sykex991earningsq22026.htm ; Q1 2026: https://www.sec.gov/Archives/edgar/data/310764/000031076426000025/sykex991earningsq12026.htm
- [S2] Stryker Q4/FY releases. FY25: https://www.sec.gov/Archives/edgar/data/310764/000031076426000006/sykex991earningsq42025.htm ; FY24: https://www.sec.gov/Archives/edgar/data/310764/000031076425000005/sykex991earningsq42024.htm ; FY23: https://www.sec.gov/Archives/edgar/data/310764/000031076424000005/sykex991earningsq42023.htm ; FY22: https://www.sec.gov/Archives/edgar/data/310764/000031076423000005/sykex991earningsq42022.htm ; FY21: https://www.sec.gov/Archives/edgar/data/310764/000031076422000008/sykex991earningsq42021.htm
- [S3] UnitedHealth Q3 2026 release (2026-10-13): https://www.sec.gov/Archives/edgar/data/731766/000073176626000255/earningsrelease3q26unh.htm and https://www.sec.gov/Archives/edgar/data/731766/000073176626000255/uhgearnings_q32026vfinal.htm
- [S4] UnitedHealth FY releases. FY25: https://www.sec.gov/Archives/edgar/data/731766/000073176626000025/a991unherq42025.htm ; FY24: https://www.sec.gov/Archives/edgar/data/731766/000073176625000022/a2024q4exhibit991.htm ; FY23: https://www.sec.gov/Archives/edgar/data/731766/000073176624000023/a2023q4exhibit991.htm ; FY22: https://www.sec.gov/Archives/edgar/data/731766/000073176623000003/a2022q4exhibit991.htm ; FY21: https://www.sec.gov/Archives/edgar/data/731766/000073176622000004/a2021q4exhibit991.htm
- [S5] AbbVie Q3 2026 release (2026-10-30): https://www.sec.gov/Archives/edgar/data/1551152/000155115226000033/abbv-20260930xexhibit991.htm
- [S6] AbbVie FY2022 release (Humira $21.237B; FY adj. EPS $13.77): https://www.sec.gov/Archives/edgar/data/1551152/000155115223000006/abbv-20221231xexhibit991.htm ; FY2021: https://www.sec.gov/Archives/edgar/data/1551152/000155115222000003/abbv-20211231xexhibit991.htm ; FY2023: https://www.sec.gov/Archives/edgar/data/1551152/000155115224000007/abbv-20231231xexhibit991.htm ; FY2024: https://www.sec.gov/Archives/edgar/data/1551152/000155115225000011/abbv-20241231xexhibit991.htm
- [S7] AbbVie FY2025 release (Humira $4.540B; adj. EPS $10.00; FY26 initial guide $14.37–14.57): https://www.sec.gov/Archives/edgar/data/1551152/000155115226000004/abbv-20251231xexhibit991.htm
- [S8] Boston Scientific Q3 2026 release: https://www.sec.gov/Archives/edgar/data/885725/000088572526000066/earningsrelease_live.htm
- [S9] Boston Scientific earlier 2026 releases. Q4'25 (Feb guide): https://www.sec.gov/Archives/edgar/data/885725/000088572526000006/q42025earningsrelease.htm ; Q1: https://www.sec.gov/Archives/edgar/data/885725/000088572526000031/q12026earningsrelease.htm ; Q2: https://www.sec.gov/Archives/edgar/data/885725/000088572526000051/q22026earningsrelease.htm
- [S10] Medtronic Q2 FY27 release (2026-11-24): https://www.sec.gov/Archives/edgar/data/1613103/000162828026075604/exhibit991-fy27q2earningsr.htm
- [S11] Eli Lilly Q3 2026 release: https://www.sec.gov/Archives/edgar/data/59478/000005947826000104/q326lillysalesandearningsp.htm
- [S12] Bristol-Myers Squibb Q3 2026 release: https://www.sec.gov/Archives/edgar/data/14272/000001427226000022/a2026q3ex991-filing.htm
- [S13] Merck Q3 2026 release: https://www.sec.gov/Archives/edgar/data/310158/000110465926119825/tm2628203d1_ex99-1.htm
- [S14] In the Money episodes: https://www.youtube.com/watch?v=dWs0P7s8AJA ; https://www.youtube.com/watch?v=pX6zgWvpHGY
- [S15] BNN Bloomberg, "Paul MacDonald's Top Picks: Merck, Abbvie and UnitedHealth Group" (2025-01-27): https://www.bnnbloomberg.ca/video/shows/market-call/2025/01/27/paul-macdonalds-top-picks-merck-abbvie-and-unitedhealth-group/
- [S16] BNN Bloomberg, "Paul MacDonald's Top Picks: Stryker, Abbott Labs & Elevance Health" (2025-07-29): https://www.bnnbloomberg.ca/video/shows/market-call/2025/07/29/paul-macdonalds-top-picks-stryker-abbott-labs-elevance-health/
- [S17] Harvest ETFs HHL page (holdings 2026-11-30, NAV and AUM 2026-12-03, performance to 2026-11-30): https://harvestportfolios.com/etf/hhl/ (transcribed in `macdonald/raw/hhl_facts.txt`)
- [S18] yfinance prices and consensus (SECONDARY): `macdonald/px_1204.json`, `hist_px.json`, `track.json`, `px_events.json`.
- [S19] SEC XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0000310764.json (SYK), CIK0000731766 (UNH), CIK0001551152 (ABBV), CIK0000885725 (BSX), CIK0001613103 (MDT), CIK0000059478 (LLY), CIK0000014272 (BMY), CIK0000310158 (MRK), CIK0001136869 (ZBH), CIK0001156039 (ELV)
- [S20] GNG Research VHT holdings (updated 2026-11-05; SECONDARY): https://www.gngresearch.com/stock/VHT/holdings/
- [S21] Yahoo Finance, "UnitedHealth Is Suing the Government Over Medicare Advantage Star Ratings" (2026-11-21; SECONDARY): https://finance.yahoo.com/healthcare/articles/unitedhealth-suing-government-over-medicare-175839109.html
- [S22] Yahoo Finance, "UnitedHealth Sinks 14% in a Month on a Medicare Advantage Audit Plan" (2026-11-28; SECONDARY): https://finance.yahoo.com/healthcare/articles/unitedhealth-sinks-14-month-medicare-142815416.html
- [S23] BioPharma Dive, Amjevita US launch (2023-01-31; SECONDARY): https://www.biopharmadive.com/news/humira-biosimilar-launch-amgen-abbvie-amjevita/641511/ ; BioProcess Insider, Humira $21.2B in 2022: https://www.bioprocessintl.com/global-markets/the-final-hurrah-humira-sales-hits-21-2-bn-in-2022
- [S24] Nemo, VHT vs XLV holdings (LLY 12.79% / 14.95%; date unclear; SECONDARY): https://explore.nemo.money/en/stocks/compare/vht-vs-xlv
- Cross-reference: `data/deep_dives/belski_consumer.md` (HUM, JNJ cards; GILD/ABBV PASS screen note).
