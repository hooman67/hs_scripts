# Deep dive — Brian Belski (Humilis Investment Strategies) consumer & healthcare picks, In the Money 2026-12-03

Research only — **not financial advice**; nothing here is an order or allocation change. Prepared 2026-12-05 under
`data/DEEP_DIVE_SPEC.md`. Episodes: Pro Picks short `GCYuVD6FQ3I` and full interview `jJiUTFx-y-k` (both published
2026-12-03). Guest claims come from `data/picks/batch1.md` (lines 16–86) and the ASR transcripts
`data/transcripts/GCYuVD6FQ3I.txt` / `jJiUTFx-y-k.txt`. Scope of this file: SHAK (Top Pro Pick), COST, HUM, JNJ, TGT,
LULU, CHWY, plus a screen note on GILD/ABBV. **Belski's tech picks (SHOP, PANW, GOOGL, AAPL, NVDA, NBIS …) and his guest
track record are covered by agent `dd-belski-tech`** (see `data/deep_dives/belski_tech.md` — path ASSUMED); this file
does not duplicate that section.

Scripts and raw pulls are in `data/deep_dives/belski_consumer/`:
- `pull_yf.py` → `yf_raw_latest.json` (price, info, consensus, statements)
- `hist_px.py` → `hist_px.json` (unadjusted fiscal-year-end closes, 2026-04-09 and YTD high/low)
- `edgar.py` → `raw/cf_<T>.json`, `raw/sub_<T>.json` (SEC XBRL companyfacts + filing index)
- `ttm.py` → `ttm_latest.json` (TTM = FY + YTD − prior YTD, latest instants, annual series)
- `fetch_pr.py` → `raw/pr_<T>*.txt` (8-K Item 2.02 EX-99.1 earnings releases)
- `cover.py` → `raw/10q_<T>.txt` (latest 10-Q text; share counts, debt notes)
- `valuation.py` → `valuation.json` (all multiples below)
- `raw/shak_q3_letter.txt`, `raw/misc_checks.txt` (TGT 2-yr high, WEN EV)

**Confidence labels**
- **VERIFIED**: read in a primary issuer release or SEC filing (cited by [S#]).
- **SECONDARY**: yfinance or a third-party aggregator/news site, not reconciled to a filing.
- **ASSUMED**: my arithmetic or judgment built on the cited inputs.
- **UNVERIFIED**: not found in any source.

Prices are yfinance closes on **2026-12-04** [S30] (SECONDARY). Every company is in **USD** (all report in USD).
Multiples are ASSUMED arithmetic on VERIFIED filing inputs + SECONDARY price. Market cap uses the latest 10-Q/10-K
cover (or balance-sheet) share count, *including* exchangeable/Class B units where they share economics (SHAK, LULU,
CHWY). Net debt **excludes operating leases** unless stated; lease-inclusive EV is shown for retailers/restaurants.
Forward P/E uses yfinance consensus `forwardEps` (SECONDARY; basis — GAAP vs adjusted — not confirmed).

**Disclosures that matter**
- Humilis owns the Pro Picks (SHOP, PANW, SHAK) and still owns past picks COST, GOOGL, AAPL, SPOT (episode description; batch1.md).
- On air he says Humilis holds HUM (≈4% of the small/mid strategy), JNJ, TGT, LULU (small, "short leash"), CHWY. GILD/ABBV
  were called "favorites" with ownership implied, not stated.
- Host Amber Kanwar discloses NKE (among others); none of this file's carded names.
- **Overlap with Hooman's holdings:** no direct position. VHT (US healthcare ETF) almost certainly holds JNJ, ABBV, GILD and
  HUM, and JQUA (quality factor) plausibly holds COST/JNJ/TGT — ASSUMED, holdings files not checked.

**Belski's own value screen** (FI, batch1.md): debt/equity < 1, P/E below the market, earnings growth above the market.
Applied to his picks (ASSUMED arithmetic; SPY trailing P/E 22.1× [S30], SECONDARY):

| Ticker | Debt/equity (book) | TTM GAAP P/E vs 22.1× | EPS growth | Passes his screen? |
|---|---|---|---|---|
| SHAK | 0.44 ($248.5M converts / $564M) | 71.5× ✗ | FY26 guide implies growth | **No** (P/E) |
| COST | 0.17 | 53.2× ✗ | ≈ +11% FY26 | **No** (P/E) |
| HUM | 0.66 | 41.9× ✗ (23.1× fwd) | FY26 adj. EPS guide −45% | **No** |
| JNJ | 0.55 | 40.8× ✗ (24.2× adj.) | adj. EPS growing | **No** on GAAP; borderline on adj. |
| TGT | 0.83 | 16.4× ✓ (20.5× ex-refunds) | ex-refund EPS ≈ flat | Borderline |
| LULU | 0.0 | 8.4× ✓ | FY26 EPS falling | **No** (growth) — the value-trap leg |
| CHWY | 1.60 | 31.1× ✗ (10.8× fwd adj.) | rising from low base | **No** (D/E, P/E) |
| GILD | 2.0 | n/m (IPR&D loss) | — | **No** |
| ABBV | negative equity | 49.8× ✗ | — | **No** |

None of the seven consumer/healthcare names cleanly passes the screen he says he uses for value. TGT comes closest. LULU is
cheap but fails the growth leg by design: it is his "broken growth" sleeve.

---

## 1. Comparison (USD; multiples ASSUMED arithmetic on cited inputs)

| Company (ticker) | Price 2026-12-04 | Valuation screen | Quality | Guest-claim check | Verdict + gate |
|---|---|---|---|---|---|
| **Shake Shack (SHAK)** — Top Pro Pick | $74.34; −8% YTD; 52-wk 52.34–104.69 | Mkt cap $3.18B; net cash $70M ex-leases (EV $3.11B; $3.82B with leases). EV/TTM adj. EBITDA 14.3× (GAAP 16.5×; 13.5× on FY26 guide mid). P/E 71.5× GAAP, ≈62× adj., 51× fwd. FCF −$22M | Revenue CAGR ≈18% (2021–25), but operating margin 3.6% and ROE 7.7%; capex > OCF; share count +13% since 2020 | Beef "implosion" VERIFIED; "> Wendy's" VERIFIED on mkt cap, REVISE on EV; "cash not debt" **REVISE** | **Expensive × Medium → WATCH.** Gate: EV/adj. EBITDA ≤ 10× (≈ $52) **and** a year of positive FCF |
| **Costco (COST)** | $1,105.04; at 52-wk high | Mkt cap $489.7B; net cash $15.1B. P/E 53.2× (5-yr FYE range 38.8–53.9×, median ≈43×); fwd 44.1×; EV/EBITDA 33×; FCF yield 1.9% | Elite: ROE 26%, rising op. margin 3.4→3.9%, sales +10% FY26, 939 warehouses | "+7% since April" VERIFIED (+6.1% to 12-03, +7.1% to 12-04) | **Expensive × High → WATCH (quality only).** Gate: P/E ≤ 35× (≈ $727) — not reached in 5 yrs |
| **Humana (HUM)** | $429.61; +68% YTD (low $163.67, 2026-03-12) | Mkt cap $51.6B; P/E 41.9× TTM, ≈45× on FY26 adj. guide ≥ $9.50; 23.1× fwd (peers UNH 15.4×, ELV 12.8×, CNC 11.7×, CVS 9.9×); P/B 2.74; ROE 6.6% | ROE fell 18% (2021–22) → 7%; EPS 25.31 (2020) → 9.84 (2025); 2027 Stars rebound (95% of members in 4+ stars) is real | "Won assets from UNH" VERIFIED-ish; "best cash-managed insurer" **REVISE** | **Expensive × Medium → WATCH.** Gate: 2027 guidance ≥ $18 adj. EPS **and** fwd P/E ≤ 16× (≈ $300) |
| **Johnson & Johnson (JNJ)** | $268.29; +30% YTD | Mkt cap $645.9B; net debt $27.4B; P/E 40.8× GAAP (talc), 24.2× on 2026 adj. guide $11.10, fwd 23.2× (MRK 16.1×, ABBV 17.9×, PFE 9.8×); FCF yield 3.2% | High: ROE 20%, sales +5.9% despite Stelara erosion; $5.5B talc resolution pending | "long-term holders" n/a; healthcare "barbell" opinion | **Expensive × High → WATCH.** Gate: ≤ 16× adj. EPS (≈ $180) or talc deal closed + 2027 adj. EPS guide ≥ $12 |
| **Target (TGT)** | $176.84; +81% YTD; 2-yr high | Mkt cap $80.1B; net debt $10.9B (EV $90.9B; $94.3B with leases); EV/EBITDA ex-refunds 10.5×; P/E 16.4× GAAP, **20.5× ex-tariff-refunds**, fwd 18.1× (WMT 39×, COST 44×, BJ 20×, DG 16.5×); FCF yield 5.2% | ROE 27%, but ex-refund op. margin ≈5.0% vs 8.4% FY21; ex-refund EPS ≈ $8.62 ≈ FY23–25 level | "operations improving" VERIFIED (comps +5.6%, traffic +5.0%); "near 2-yr high" VERIFIED | **Fair × Medium-High → WATCH.** Gate: ≤ 14× ex-refund EPS (≈ $121) or FY27 guide showing ex-refund EPS ≥ $10 |
| **Lululemon (LULU)** | $102.56; −51% YTD; 52-wk 91.88–215.88 | Mkt cap $11.35B; **net cash $1.39B**, no debt (EV $9.97B; $12.1B with leases). EV/TTM EBITDA ex-refund 4.2×; P/E 8.4× TTM, ≈11.7× FY26 guide ex-refund; FCF yield 11.9%; buybacks $1.16B TTM | ROE 30%, op. margin 17.8% (peak 23.7%), but revenue now shrinking (FY26 guide −5% to −7%; Q3 guide −10% to −11%); Americas comps −12% | "Chip Wilson agreed" UNVERIFIED; "expected the turn too early" VERIFIED by price | **Cheap × High-but-deteriorating → SPECIAL SITUATION.** Gate: Q3 print 2026-12-08 shows Americas comps better than −12% and FY guide held |
| **Chewy (CHWY)** | $20.21; −39% YTD; 52-wk 17.51–35.37 | Mkt cap $8.11B; net cash ≈$20M (EV $8.09B; $8.66B with leases). EV/adj. EBITDA 9.8×, **15.4× after SBC**, 17.1× GAAP; P/E 31× GAAP, 10.8× fwd (adjusted basis); FCF yield 7.0% (3.3% after SBC) | Op. margin −1.3% → 2.5%; Autoship 84.6% of sales; SBC ≈ $300M/yr; BC Partners ≈44% of shares | "Gen Z theme" UNVERIFIED (no data offered) | **Fair × Medium → WATCH.** Gate: FCF − SBC yield ≥ 5% (≈ $13) or Q3 (≈ 2026-12-09) adj. EBITDA margin ≥ 7% with GAAP margin rising |
| GILD / ABBV (screen note) | $174.92 / $289.55 | Fwd 17.3× / 17.9×; GILD ≈19.7× FY26 non-GAAP ex-IPR&D; ABBV 20.7× FY26 guide; net debt $19.8B / $70.1B | High-margin but levered; ABBV negative book equity | "Big cash balance" **REVISE** for both | **Not carded — PASS** for this value lens (not cheap vs own history; fails his own D/E < 1) |

Ranking for Hooman's "good companies that are cheap" lens (ASSUMED): **LULU** (cheapest, high-but-fading quality, binary
near-term evidence) > **TGT** (reasonable, but the YTD rerating removed the discount) > **CHWY** > **JNJ** ≈ **HUM** >
**COST** > **SHAK**. Nothing reaches SHORTLIST today.

---

## 2. Company evidence

### 2.1 Shake Shack (SHAK) — Top Pro Pick

**Business.** A US "better burger" chain (company-operated plus licensed Shacks); Q3 2026 revenue $423.3M (+15.2%). Shack
sales were $408.0M and licensing revenue $15.3M [S1][S2] (VERIFIED). Ticker SHAK (NYSE), with an Up-C structure: Class A
shares plus Class B/LLC units that can be exchanged into Class A. Market cap must therefore include the 2.38M Class B
units [S3].

**Valuation (rebuilt).**
- **Shares.** 40,421,151 Class A + 2,380,789 Class B = 42.80M (10-Q cover 2026-10-28) [S3] (VERIFIED).
- **Market cap.** At $74.34 ≈ $3,182M. On the 44.31M fully-exchanged diluted weighted share count it is ≈ $3,294M (ASSUMED).
- **Balance sheet (2026-09-30)** [S3] (VERIFIED):
  - Cash $319.0M, down from $360.1M at FY25 year-end.
  - $250M of **0% convertible senior notes due 2028-03-01** (carrying value $248.5M).
  - Operating leases $709.7M; finance leases $14.8M.
  - Tax-receivable-agreement liability $244.0M (debt-like; ASSUMED treatment).
- **Net debt and EV.** Net debt ex-leases ≈ −$70M (net cash). EV ≈ $3,111M, or $3,821M with leases. yfinance shows $3.69B
  (SECONDARY).
- **EBITDA.** TTM adjusted EBITDA = FY25 $209.9M + 9M26 $161.0M − 9M25 $153.8M = **$217.1M** [S1][S4] (VERIFIED inputs). FY25 had
  53 weeks, so this slightly overstates. TTM GAAP EBITDA = $188.5M (ASSUMED arithmetic).
  - **EV/adjusted EBITDA 14.3×.**
  - EV/GAAP EBITDA 16.5×.
  - On the FY26 adjusted EBITDA guide of **$225–235M** [S2] (VERIFIED): 13.5× at the midpoint.
  - Adding the TRA to EV: ≈15.5×.
- **P/E.** TTM GAAP: net income $43.7M, diluted EPS $1.04 → **71.5×** [S25] (VERIFIED). Adjusted pro-forma EPS is ≈ $1.20 TTM
  (from FY25 and 9M reconciliations [S1][S4]) → ≈62×. Forward 51.2× on consensus $1.45 [S30] (SECONDARY).
- **FCF.** TTM OCF $199.2M − capex $221.6M = **−$22M** [S25] (VERIFIED). The company spends all of its operating cash flow
  and more on new Shacks: 54 company openings YTD vs 30 a year earlier, and an FY26 guide of 60–65 [S2].
- **Own history.** At the FY24 close of $129.80, EV/sales was ≈4.4×; now it is ≈1.9×. GAAP P/E at year-end was 154× (2023),
  541× (2024) and 74.5× (2025) (ASSUMED, [S25][S31]). The multiple is lower than it was, but it is still a growth multiple.
- **Peers (forward P/E, SECONDARY [S30]).** CMG 29.2×, CAVA 84×. WEN: market cap $1.86B, but EV $5.54B because of its debt.

**Quality.**
- **Growth.** Revenue went from $740M (2021) to $1,445M (2025), ≈18% CAGR, driven by unit growth. Same-Shack sales were
  +2.5% in Q3, the 23rd consecutive positive quarter, and traffic has been positive for 5 quarters. But average weekly
  sales were $75K, −3.8% YoY [S2] (VERIFIED).
- **Margins.** GAAP operating margin was −2% to 0.5% in 2021–24, 4.3% in FY25 and 3.6% TTM. Restaurant-level margin was
  22.5% in Q3 (22.8% a year earlier). Labor is 25.4% of Shack sales, +50 bp [S2].
- **Returns and dilution.** ROE 7.7%. Diluted shares rose ≈37M → 42M over 2020–25 [S25] (VERIFIED). SBC is ≈ $20M/yr [S2].
- **Governance.** Danny Meyer's interests are held through Class B units (UNVERIFIED). The Up-C TRA transfers part of the
  tax savings to the LLC holders.

**Guest thesis check (PP 10:00–12:31).**
- "Imploded on beef this year" — **VERIFIED.** On 2026-05-07 the stock fell ≈28–29% after Q1 delivered the first GAAP loss in
  years and beef costs up "high teens" [S5] (SECONDARY). The 2026 low was $52.34 (2026-06-05) [S31]. By Q3, beef (≈35% of
  the food-and-paper basket) was up only low single digits, and food & paper fell to 28.3% of Shack sales from 29.3% [S1][S2]
  (VERIFIED). The recovery is real.
- "Market cap bigger than Wendy's" — **VERIFIED on market cap** ($3.18B vs $1.86B). **REVISE on enterprise value**: WEN's
  $5.54B EV is larger than SHAK's $3.1–3.8B [S30] (SECONDARY).
- "Number two to Five Guys" (better-burger scale) — **UNVERIFIED/REVISE.** By US location count, Five Guys has 1,500+ and
  SHAK and In-N-Out each have 400+ [S6] (SECONDARY). SHAK is a distant follower, not a close number two.
- "Expansion funded with cash, not debt" — **REVISE.** TTM FCF is negative and cash fell $41M YTD. The company carries $250M of
  converts plus $710M of leases [S3]. The converts carry a 0% coupon, so the cash cost is low, but expansion is not
  self-funded on a TTM basis.
- "Gen Z's Chipotle / app & loyalty" — **UNVERIFIED** (no demographic data in the filings). "Baby company" — ASSUMED opinion.
  Management's long-term goal is 1,500 company Shacks [S2] (VERIFIED).

**Red team.**
- Paying ≈14× adjusted EBITDA (which excludes SBC) for a 3.6% operating margin and negative FCF is a growth bet, not value.
- Average weekly sales are falling as new, lower-volume suburban/drive-thru units open.
- Beef is cyclical: the Q1 shock can recur.
- The TRA and leases sit ahead of equity.

**What changes the verdict.** Sustained positive FCF with 60+ openings a year; operating margin ≥ 6%; or a price of ≈ $52
(≈10× adjusted EBITDA, the 2026 low).

**Verdict: Expensive × Medium → WATCH.** Gate: EV/adjusted EBITDA ≤ 10× **and** positive TTM FCF. No overlap with
Hooman's holdings.

### 2.2 Costco (COST) — short card

**Business.** Membership warehouse club. FY26 (ended 2026-08-30) [S7] (VERIFIED):
- Revenue $303.2B; net sales +10.1%; total comps +8.4% (adjusted +6.6%); digital +20.9%; membership fees $5.91B; 939 warehouses.

**Valuation.**
- 443.13M shares → market cap $489.7B; cash plus short-term investments $21.3B vs debt $6.2B → **net cash $15.1B**
  (ex-leases) [S7].
- P/E: net income $9.23B, EPS $20.76 (incl. $0.15 one-off IEEPA tariff refund) → **53.2×**. Forward 44.1× [S30]
  (SECONDARY).
- EV/EBITDA 33.0× (EBITDA $14.36B). FCF $15.8B − $6.4B = $9.4B → **1.9% yield**.
- Own 5-year history of fiscal-year-end P/E: 40.4×, 39.7×, 38.8×, 53.9×, 51.8×, 45.5× [S25][S31] (ASSUMED).
  Today is at the top of the range.

**Quality.**
- ROE 25.8%; operating margin edged up 3.4% → 3.9%. EPS has risen every year since FY21 ($11.27 → $20.76).
- Net cash; no control issues.

**Guest/host claim check.**
- "+7% since April" — **VERIFIED**: $1,032.03 (2026-04-09) → $1,095.26 (12-03) = +6.1%; +7.1% to 12-04 [S31].
- "Subscription ecosystem" — VERIFIED in substance (fees $5.9B ≈ 50% of operating income).
- "Lazy stock" — fair: SPY was +8.7% to 12-03 (+7.1% to 12-04) over the same window [S31].

**Red team.** At 53× trailing with a 1.9% FCF yield, any comp slowdown compresses the multiple. Q1 FY27 reports in mid-December.

**Verdict: Expensive × High → WATCH (quality only).** Gate: P/E ≤ 35× (≈ $727), which has not been seen in 5 years, so
it is effectively out of scope for a value book.

### 2.3 Humana (HUM)

**Business.** US Medicare Advantage (MA)-centric health insurer, plus CenterWell (primary care, pharmacy, home health).
Ticker HUM (NYSE). Financial-style metrics are used here: P/E, P/B, ROE.

**Valuation.**
- **Shares and market cap.** 120.10M shares → market cap $51.6B [S8][S25].
- **Equity.** $18.8B (≈ $156.7/share) → **P/B 2.74**. Debt $12.5B [S25] (VERIFIED).
- **P/E** [S8] (VERIFIED inputs):
  - TTM GAAP EPS $10.25 → **41.9×**.
  - FY26 guidance was *raised* to adjusted EPS ≥ $9.50 (FY25 $17.14) → ≈45×.
  - GAAP ≥ $15.09, inflated by an $11.42 put/call valuation gain.
- **Forward.** 23.1× on consensus 2027 EPS $18.62 [S30] (SECONDARY), i.e. the market prices a near-doubling of EPS in 2027.
- **Own history.** Year-end GAAP P/E 20.5–26.0× in 2021–25 [S25][S31] (ASSUMED).
- **Peers (forward, SECONDARY [S30]).** UNH 15.4×, ELV 12.8×, CNC 11.7×, CVS 9.9×. HUM is the most expensive managed-care
  name on forward earnings.
- **FCF.** TTM FCF $3.14B (6.1%), but insurer OCF is timing-noisy: FY25 OCF was only $921M [S25].

**Quality.**
- **Earnings and returns.** GAAP EPS: 25.31 (2020) → 22.67 → 22.08 → 20.00 → 9.98 → 9.84 (2025). ROE fell from ≈18% (2021–22)
  to 6.6% [S25] (VERIFIED/ASSUMED).
- **Medical costs.** Q3 2026 insurance benefit ratio 93.7%; Q3 adjusted EPS −$0.70 [S8].
- **Stars and membership.** The 2027 Star Ratings (CMS, 2026-10-08) put ≈95% of HUM MA members in 4+ star plans, up from ≈20%
  [S9][S10] (SECONDARY; HUM press release via BusinessWire). That restores bonus payments in 2027. 2026 individual MA
  membership grew ≈25% (≈1M) [S11][S12] (SECONDARY).
- **Balance sheet.** Debt/equity 0.66.

**Guest thesis check (FI 36:45–37:31).**
- "Won assets during UNH's 2026 problems" — **VERIFIED in substance**: HUM added ≈1M MA members while UNH shed >1.1M [S11].
- "One of the best cash-managed insurers" — **REVISE.** FY25 OCF collapsed to $921M, EPS halved in 2024, and 2026 adjusted
  EPS is guided down ≈45%.
- "Owned 4–5 years; trimmed as it outgrew mid-cap" — consistent with the price path: market cap ≈ $19.7B at the 2026-03-12
  low vs $51.6B now [S31] (ASSUMED). Holding period UNVERIFIED.

**Red team.**
- The stock is +68% YTD and already discounts the Stars recovery.
- MA cost trend (benefit ratio 93.7%) and CMS rate notices are the swing factors. The 2028 rate notice and any risk-adjustment
  changes could cut EPS.
- Membership growth bought at low margins can hurt, as it did in 2024.

**Verdict: Expensive × Medium (recovering) → WATCH.** Gate: Q4 call (≈ Feb 2027) guides 2027 adjusted EPS ≥ $18 **and**
forward P/E ≤ 16× (≈ $300). Overlap: likely a small weight inside VHT (ASSUMED).

### 2.4 Johnson & Johnson (JNJ) — short card

**Business.** Innovative Medicine plus MedTech. Q3 2026 sales $25.4B (+5.9%) despite a ≈690 bp Stelara drag [S13]
(VERIFIED).

**Valuation.**
- 2,407.3M shares → market cap $645.9B; net debt $27.4B (debt $44.7B − cash and securities $17.2B) [S25] (VERIFIED).
- TTM GAAP EPS $6.58 → 40.8×. GAAP is depressed by the talc charge and IPR&D (Q3 GAAP EPS $0.09 vs adjusted $2.59) [S13].
- 2026 adjusted EPS guide $11.10 → **24.2×**; forward 23.2× [S30] (SECONDARY).
- Year-end GAAP P/E: 22.6–31× (2021–25, excluding 2023, when the Kenvue gain made it 11.4×) [S25][S31] (ASSUMED).
- Peers forward [S30]: MRK 16.1×, ABBV 17.9×, PFE 9.8×.
- FCF $26.2B − $5.6B = $20.6B → **3.2% yield**.

**Quality.** High: ROE ≈20%, AAA-type balance sheet (rating UNVERIFIED), dividend payer.

**Key risk.** Talc: proposed $5.5B ovarian-talc resolution (2026-07-27), with a first payment of ≤ $3B in 2027, conditional on
95% claimant participation [S14] (VERIFIED). The stock is +30% YTD.

**Guest claim.** "Long-term holders; healthcare a growth/value barbell" — opinion, not testable.

**Verdict: Expensive × High → WATCH.** Gate: ≤ 16× adjusted EPS (≈ $180), or talc resolution finalized plus 2027 adjusted EPS
guide ≥ $12. Overlap: VHT (ASSUMED) and possibly JQUA (ASSUMED).

### 2.5 Target (TGT)

**Business.** US general-merchandise and food discount retailer. Michael Fiddelke
became CEO in 2026 [S15] (VERIFIED name).

**Valuation (rebuilt).**
- **Shares and market cap.** 452.74M shares → market cap $80.1B [S25].
- **Net debt.** Debt $15.3B − cash $4.46B = **$10.9B**; EV $90.9B, or $94.3B with $3.3B of non-current operating leases [S25]
  (VERIFIED).
- **The trap.** TTM results include **$1.3B pretax (≈ $2.14 EPS) of IEEPA tariff refunds** over 9 months [S15] (VERIFIED).
  - TTM GAAP EPS $10.76 → 16.4×; **ex-refunds ≈ $8.62 → 20.5×** (ASSUMED).
  - TTM operating income $6,747M; ex-refund $5,447M + D&A $3,208M = EBITDA $8,655M → **EV/EBITDA 10.5×**.
- **Forward.** 18.1× on consensus $9.77 [S30] (SECONDARY).
- **FCF.** OCF $8.80B − capex $4.65B = $4.16B → 5.2% yield, which is lower ex-refunds. The 2027 capex plan of $5–6B [S15]
  will absorb more.
- **Own history.** Fiscal-year-end GAAP P/E 21.0×, 15.6×, 28.8×, 15.6×, 15.6×, 13.0× (FY20–FY25) [S25][S31] (ASSUMED);
  median ≈15.6×. Today's 20.5× ex-refunds sits above its own norm.
- **Peers (forward [S30]).** WMT 39×, COST 44×, BJ 20×, DG 16.5×. TGT is still the cheapest big-box name.

**Quality.**
- **Returns.** TTM after-tax ROIC 16.5%, of which refunds add 3.0 pp [S15]. ROE 27%.
- **Margins.** Operating margin ex-refunds ≈5.0% vs 8.4% in FY21 and 6.2% guided for FY26 *including* refunds [S15].
- **EPS path.** EPS has been flat at ≈ $8–9 for FY23–25 (8.94, 8.86, 8.13) [S25].
- **Balance sheet.** Debt/equity 0.83; investment-grade (rating UNVERIFIED).
- **Q3 2026** [S15] (VERIFIED): sales +7.1%; comps +5.6%; traffic +5.0%.

**Guest thesis check (FI 39:46–41:15).**
- "New CEO cleaned up stores; operations improving" — **VERIFIED** on comps and traffic.
- "Refocused on grocery" — UNVERIFIED in the release (not quantified). Belski's cultural/political characterization of the
  CEO's repositioning is an opinion and not assessed here.
- "Close to a two-year high" (host) — **VERIFIED**: the 2026-12-04 close of $176.84 is the highest since at least
  2024-12-01, but still 34% below the 2021-11-16 high of $266.39 [S31].
- "One of the three best staples" — opinion. "Value play" — **REVISE partially**: cheap vs peers, not vs its own history,
  after the +81% YTD move.

**Red team.**
- Tariff refunds are one-off and flatter FY26.
- Consensus FY27 EPS ($9.77) is *below* TTM GAAP: the market already expects normalization.
- Strong comps are lapping a weak 2025 base. Margin recovery to FY21 levels is unproven.

**Verdict: Fair × Medium-High → WATCH.** Gate: ≤ 14× ex-refund EPS (≈ $121), or FY27 guidance (≈ March 2027) showing
ex-refund EPS ≥ $10 with an operating margin ≥ 6%. Overlap: possibly JQUA (ASSUMED).

### 2.6 Lululemon (LULU)

**Business.** Premium athletic apparel (women's, men's, accessories); ≈ $11B revenue. Ticker LULU (NASDAQ). It is a
Canadian-headquartered company that reports in USD under US GAAP.
- **Ticker trap.** 5.12M exchangeable shares (Lulu Canadian Holding) must be counted [S16][S17] (VERIFIED).

**Valuation (rebuilt).**
- **Shares and market cap.** 105,594,064 common + 5,115,961 exchangeable = 110.71M (cover 2026-08-28) → market cap
  **$11.35B** [S17] (VERIFIED). yfinance shows $11.88B (stale share count).
- **Balance sheet.** Cash $1,389.7M, **no funded debt**; operating leases $2,141M [S17].
- **EV.** $9.97B ex-leases; $12.1B with leases.
- **EBITDA.** TTM operating income $1,979M (incl. a $134.5M Q2 IEEPA tariff refund) + D&A $540M → EBITDA ex-refund $2.38B →
  **EV/EBITDA 4.2×** (ex-leases; ASSUMED).
- **P/E (trailing).** TTM EPS $12.15 → 8.4× (9.1× ex-refund) [S25].
- **P/E (forward).** FY26 guide EPS $9.48–9.73 incl. $0.86 refund [S16] → ex-refund ≈ $8.75 → **11.7×**. Consensus forward
  12.1× [S30] (SECONDARY).
- **FCF.** TTM FCF $1.98B − $0.63B = **$1.35B → 11.9% yield**; buybacks $1.16B TTM [S25] (VERIFIED).
- **Own history.** Fiscal-year-end GAAP P/E 73×, 45×, 46×, 37×, 28×, 13× (FY20–FY25) [S25][S31] (ASSUMED). Today is the
  lowest of these six year-end multiples.
- **Peers.** NKE $34.74 on consensus $1.37 → 25× [S30] (SECONDARY).

**Quality.**
- **Returns and margins.** ROE 30% TTM; operating margin 17.8% TTM vs 23.7% at the FY24 peak. Operating income $820M (FY20)
  → $2,506M (FY24) → $2,211M (FY25) [S25] (VERIFIED). Still a high-quality P&L.
- **The trend is negative** [S16] (VERIFIED):
  - Q2 revenue −4%; comps −9% (Americas −12%).
  - Q3 guide: revenue −10% to −11%, EPS $0.93–0.98.
  - FY26 revenue guide $10.35–10.50B (−5% to −7%).
- **Governance.**
  - Founder proxy fight settled on 2026-05-27: two Chip Wilson nominees joined the board; Wilson owns ≈8.6% [S18][S19]
    (SECONDARY).
  - Elliott held a ≈ $1B stake in 2025 [S18] (SECONDARY).
  - Incoming CEO Heidi O'Neill (2026-09) [S16] (VERIFIED name/timing per release).

**Guest thesis check (FI 42:45–45:46).**
- "Product is good; needs to simplify and return to athletic" — opinion, consistent with the founder's public campaign [S18].
- "Chip Wilson agreed with me / called me" — **UNVERIFIED.**
- "Not Under Armour" — **VERIFIED in substance on financial quality.** LULU still has a 17.8% operating margin, net cash and
  an 11.9% FCF yield (UA comparison data not pulled).
- "I expected the turnaround too early" — **VERIFIED** by price: $207.81 (2025-12-31) → $102.56 (−51%) [S31].
- Broken-growth framing — VERIFIED: it fails his own "earnings growth > market" leg.

**Red team.**
- Americas comps of −12% with Q3 guided to −10% to −11% revenue means the decline is accelerating, not stabilizing.
- Low multiples on peak-ish TTM EBITDA can be a value trap if margins mean-revert toward 12–15%.
- Brand risk is real (NKE shows how long apparel resets take).
- A new CEO plus board changes means a likely "kitchen-sink" FY27 guide.

**What would make it SHORTLIST.**
- The **2026-12-08 Q3 print** [S20] (VERIFIED date) shows Americas comps better than −12%, holds or raises the FY26 EPS guide,
  and holds gross margin.
- Buybacks continue at ≥ $1B a year (≈9% of market cap).
- Even at 12–15% operating margins on ≈ $10.4B revenue, EV/EBIT would be ≈6–8× (ASSUMED).

**Verdict: Cheap × High-but-deteriorating → SPECIAL SITUATION (turnaround).** Gate: the evidence above from the 12-08 print
(or a further washout to ≈ $90 with the guide intact). No overlap with Hooman's holdings.

### 2.7 Chewy (CHWY)

**Business.** US online pet-supplies and pharmacy retailer. Q2 FY26 [S21] (VERIFIED):
- Net sales $3.33B (+7.3%; +5.7% organic ex-SmartPak/Modern Animal acquisitions).
- Autoship 84.6% of sales; active customers 21.705M (+3.8%).
- Ticker CHWY (NYSE).

**Valuation (rebuilt).**
- **Shares and market cap.** Class A 224.99M + Class B 176.48M (BC Partners) = 401.47M → market cap **$8.11B** [S22] (VERIFIED).
- **Balance sheet** [S22] (VERIFIED):
  - New $600M seven-year senior secured term loan (2026-06-23, matures 2033); cash $611.0M → net cash ≈ $20M ex-leases.
  - EV $8.09B; $8.66B with $569.5M of leases.
- **EBITDA.**
  - TTM adjusted EBITDA = 719.2 + 479.8 − 376.0 = **$823M** [S21][S23] (VERIFIED inputs) → **9.8×**.
  - Adjusted EBITDA excludes ≈ $298M/yr SBC; after SBC → **15.4×**.
  - GAAP EBITDA (operating income $328M + D&A $144M) $472M → 17.1× [S25].
- **P/E.** TTM GAAP EPS $0.65 → 31×; forward 10.8× on consensus $1.86, which is almost certainly the adjusted (ex-SBC) basis
  [S30] (SECONDARY).
- **FCF.** OCF $717.2M − capex $149.1M = **$568M → 7.0% yield**; after SBC, ≈ $270M → 3.3% [S25] (ASSUMED). Buybacks of $510M
  TTM roughly offset SBC dilution.
- **Own history.** Fiscal-year-end prices: $101.82 (Jan 2022) → $20.21 now [S31]. EV/sales is now ≈0.62×. FY26 sales guide
  and adjusted EBITDA guide: UNVERIFIED (not in the 8-K exhibit; secondary summaries not reconciled).

**Quality.**
- **Margins.** GAAP operating margin −1.3% (FY20) → 2.5% TTM; gross margin 30.4% (flat) [S21][S25]. Improving, but thin.
- **Equity.** Book equity is only $370.5M after buybacks, with goodwill of $334M, so ROE is not meaningful.
- **Control.** BC Partners holds ≈44% of shares via Class B (ASSUMED from the share split; voting terms UNVERIFIED). It sold down
  via secondaries in 2024–25 (UNVERIFIED), which creates an overhang risk.

**Guest thesis check (PP ≈12:00; FI ≈61:00).** "We own Chewy too — same Gen Z theme as Shake Shack." **UNVERIFIED**: no
demographic data was offered or found. Ownership is a disclosure (ASSUMED accurate).

**Red team.**
- SBC is ≈2.3% of sales and ≈36% of adjusted EBITDA.
- Amazon/Walmart price competition; vet-clinic expansion (Modern Animal) is capital-hungry.
- Sponsor supply overhang.
- The forward P/E of 10.8× is flattered by the adjusted basis.

**Verdict: Fair × Medium → WATCH.** Gate: FCF-after-SBC yield ≥ 5% (≈ $13 at TTM levels, or FCF − SBC rising to ≥ $400M), or Q3 (≈ 2026-12-09,
date UNVERIFIED) showing an adjusted EBITDA margin ≥ 7% with the GAAP operating margin ≥ 3%. No overlap with Hooman's holdings.

### 2.8 GILD and ABBV — screen note only (no full card)

Both were called "favorites" because of a "big cash balance". Neither is cheap versus its own history for this lens, and both
fail Belski's own debt/equity < 1 test.

- **GILD (NASDAQ)** — $174.92, market cap $217.0B [S30].
  - FY26 non-GAAP EPS is guided to −$1.20 to −$0.85 because of a $12.4B ($9.88/share) IPR&D charge for the Arcellx, Tubulis,
    Ouro and PepStar deals [S24] (VERIFIED). Ex-IPR&D ≈ $8.9 → ≈19.7×; forward 17.3× [S30].
  - Year-end GAAP P/E 14.7–23.6× in 2021–25 (ex-2024) [S25][S31].
  - Cash $6.4B vs debt $26.2B → **net debt $19.8B**. Cash fell from $10.6B after $11.3B of deals.
  - FCF $13.8B TTM (6.4% yield).
  - "Big cash balance" → **REVISE**.
- **ABBV (NYSE)** — $289.55, market cap $511.8B.
  - 2026 adjusted EPS guide $13.95–13.99 → 20.7×; forward 17.9× [S26][S30].
  - Debt $80.9B vs cash $10.8B → **net debt $70.1B**; book equity −$4.6B [S26] (VERIFIED).
  - FCF $18.9B (3.7% yield).
  - "Big cash balance" → **REVISE**.

**Verdict: PASS (not carded)** for "good companies that are cheap"; both are reasonable quality compounders at market-ish
multiples. Overlap: VHT (ASSUMED).

---

## 3. Guest track record

Owned by agent **dd-belski-tech** (see `data/deep_dives/belski_tech.md`, path ASSUMED). One local data point relevant to these
names: the host-stated past pick **COST** (2026-04-09) returned +6.1% to 2026-12-03 vs SPY +8.7% over the same dates
($679.91 → $739.18) [S31] (price-only, SECONDARY).

---

## 4. Sources (all accessed 2026-12-04/05)

- [S1] Shake Shack Q3 2026 earnings release (8-K EX-99.1, 2026-11-05) — https://www.sec.gov/Archives/edgar/data/1620533/000162053326000040/shak-20261105_exhibit991.htm
- [S2] Shake Shack Q3 2026 shareholder letter (8-K exhibit, 2026-11-05; FY26 guidance table p.13) — https://www.sec.gov/Archives/edgar/data/1620533/000162053326000040/a3q26shareholderletter.htm
- [S3] Shake Shack 10-Q for quarter ended 2026-09-30 (cover shares, Note 6 convertible notes, leases, TRA) — https://www.sec.gov/Archives/edgar/data/1620533/000162053326000041/shak-20260930.htm
- [S4] Shake Shack FY2025 earnings release (8-K EX-99.1, 2026-02-26) — https://www.sec.gov/Archives/edgar/data/1620533/000162053326000013/shak-20260226_exhibit991.htm
- [S5] MarketWatch via Morningstar, "Beef is very expensive right now, and Shake Shack just lost money for the first time in years" (2026-05-07) — https://www.morningstar.com/news/marketwatch/20260507189/beef-is-very-expensive-right-now-and-shake-shack-just-lost-money-for-the-first-time-in-years
- [S6] CREHQ, "Top 20 Burger Chains by US Location Count (2026)" — https://crehq.com/data/top-20-burger-chains-by-us-location-count/
- [S7] Costco FY2026 Q4/annual results (8-K EX-99.1, 2026-09-24) — https://www.sec.gov/Archives/edgar/data/909832/000090983226000084/costex9918-k92426.htm
- [S8] Humana Q3 2026 earnings release (8-K EX-99.1, 2026-11-06) — https://www.sec.gov/Archives/edgar/data/49071/000004907126000064/hum-2026q3xex99x1briefxsep.htm
- [S9] Humana 2027 Star Ratings press release (BusinessWire via FT/Markit, 2026-10) — https://markets.ft.markitdigital.com/data/announce/detail?dockey=600-202610090610BIZWIRE_USPRX____20261006_BW712100-1
- [S10] CompareMedicareAdvantagePlans, Humana MA plan ratings — https://www.comparemedicareadvantageplans.org/humana-medicare-advantage-plan-ratings/
- [S11] Healthcare Dive, Humana Medicare Advantage 2026 growth — https://www.healthcaredive.com/news/humana-medicare-advantage-2026-growth/811917/
- [S12] Humana Q1 2026 results press release — https://humana.gcs-web.com/news-releases/news-release-details/humana-reports-first-quarter-2026-financial-results-affirms-full
- [S13] Johnson & Johnson Q3 2026 earnings release (8-K EX-99.1, 2026-10-13) — https://www.sec.gov/Archives/edgar/data/200406/000020040626000189/a2026q3exhibit991.htm
- [S14] J&J, "Proposed resolution of ovarian talc litigation" (2026-07-27) — https://www.jnj.com/media-center/press-releases/johnson-johnson-announces-a-proposed-resolution-of-ovarian-talc-litigation
- [S15] Target Q3 2026 earnings release (8-K EX-99, 2026-11-18) — https://www.sec.gov/Archives/edgar/data/27419/000002741926000051/a2026q3ex-99.htm
- [S16] Lululemon Q2 2026 earnings release (8-K EX-99.1, 2026-09-03) — https://www.sec.gov/Archives/edgar/data/1397187/000139718726000126/lulu-20260802xex991.htm
- [S17] Lululemon 10-Q for quarter ended 2026-08-02 (cover shares, balance sheet) — https://www.sec.gov/Archives/edgar/data/1397187/000139718726000127/lulu-20260802.htm
- [S18] CNBC, "Lululemon settles proxy battle with founder Chip Wilson" (2026-05-27) — https://www.cnbc.com/2026/05/27/lululemon-settles-proxy-battle-with-founder-chip-wilson.html
- [S19] Investing.com, "Lululemon shareholders back board slate after truce with founder" — https://www.investing.com/news/stock-market-news/lululemon-shareholders-back-board-slate-after-truce-with-founder-4762440
- [S20] Lululemon IR, Q3 2026 results date announcement (2026-11-24) — https://corporate.lululemon.com/newsroom/press-releases/2026/11-24-2026-113020277
- [S21] Chewy Q2 FY2026 earnings release (8-K EX-99.1, 2026-09-09) — https://www.sec.gov/Archives/edgar/data/1766502/000162828026061011/chwyq22026exhibit991.htm
- [S22] Chewy 10-Q for quarter ended 2026-08-02 (shares, Note 8 term loan, leases) — https://www.sec.gov/Archives/edgar/data/1766502/000162828026061018/chwy-20260802.htm
- [S23] Chewy FY2025 Q4 earnings release (8-K EX-99.1) — https://www.sec.gov/Archives/edgar/data/1766502/000176650226000033/chwyq42025exhibit991.htm
- [S24] Gilead Q3 2026 earnings release (8-K EX-99.1) — https://www.sec.gov/Archives/edgar/data/882095/000088209526000037/exhibit991earningspressrel.htm
- [S25] SEC XBRL companyfacts (TTM/annual/instant figures via `ttm.py`): SHAK https://data.sec.gov/api/xbrl/companyfacts/CIK0001620533.json ; COST https://data.sec.gov/api/xbrl/companyfacts/CIK0000909832.json ; HUM https://data.sec.gov/api/xbrl/companyfacts/CIK0000049071.json ; JNJ https://data.sec.gov/api/xbrl/companyfacts/CIK0000200406.json ; TGT https://data.sec.gov/api/xbrl/companyfacts/CIK0000027419.json ; LULU https://data.sec.gov/api/xbrl/companyfacts/CIK0001397187.json ; CHWY https://data.sec.gov/api/xbrl/companyfacts/CIK0001766502.json ; GILD https://data.sec.gov/api/xbrl/companyfacts/CIK0000882095.json ; ABBV https://data.sec.gov/api/xbrl/companyfacts/CIK0001551152.json
- [S26] AbbVie Q3 2026 earnings release (8-K EX-99.1) — https://www.sec.gov/Archives/edgar/data/1551152/000155115226000033/abbv-20260930xexhibit991.htm
- [S30] yfinance quote/info snapshot, closes 2026-12-04 (price, consensus forward EPS, peers, SPY P/E, WEN EV) — https://finance.yahoo.com/quote/SHAK (same pattern per ticker); raw in `belski_consumer/yf_raw_latest.json`, `raw/misc_checks.txt`
- [S31] yfinance unadjusted daily closes 2019-06 → 2026-12-04 (fiscal-year-end, 2026-04-09, YTD hi/lo, TGT 2-yr high) — `belski_consumer/hist_px.json`, `raw/misc_checks.txt`
- Transcripts: https://www.youtube.com/watch?v=GCYuVD6FQ3I and https://www.youtube.com/watch?v=jJiUTFx-y-k (ASR in `data/transcripts/`)
