# Deep dive — Brian Belski (Humilis Investment Strategies): tech & media names + guest track record

**Episodes:** In the Money with Amber Kanwar, full interview `jJiUTFx-y-k` ("Canada vs. America: The Tables Are About to Turn") and Pro Picks short `GCYuVD6FQ3I` ("3 Stocks I'm Betting on for 2027"), both published 2026-12-03 (VERIFIED, YouTube `publishDate`; see `data/picks/batch1.md`).
**Scope of this file:** SHOP and PANW (Top Pro Picks), SPOT, NFLX, AAPL and NBIS (held names), NVDA (held; short card for Hooman's position), GOOGL and MSFT (reference only). Shake Shack and the consumer/health names are in the companion file by `dd-belski-consumer`. **This file owns Belski's guest track record (§3).**
**Prepared:** 2026-12-05 from 2026-12-04 closes. Research only. **Not financial advice; nothing was traded.**
**Labels:**
- **VERIFIED:** read from a primary filing or reproducible price data.
- **SECONDARY:** consensus, vendor or press.
- **ASSUMED:** my arithmetic or judgment.
- **UNVERIFIED:** could not confirm.

**Reproducible work:** all in `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/belski_tech/`.
- **Scripts:** `pull_yf.py`, `xbrl_ttm.py`, `hist_mult.py`, `valuation.py`, `track_record.py`, `claims_px.py`.
- **Outputs:** `yf_raw_latest.json`, `xbrl_ttm.json`, `hist_mult.json`, `valuation.json`, `track_record.json`, `claims_px.json`, and filing text in `raw/`.
- **Correction to the raw helper:** `xbrl_ttm.json` built PANW's TTM income-statement items from the wrong prior-year quarter. They were recomputed by hand as FY26 − Q1 FY26 + Q1 FY27 in `valuation.py`. Its cash-flow items are correct.

**Holdings overlap:**
- Hooman holds **SHOP.TO** and **NVDA**.
- JQUA, VHT and IEMG may hold some names indirectly. JQUA's holdings were not checked here (UNVERIFIED).

**Market yardsticks:**
- S&P 500 ≈ 17.1x forward earnings (FactSet, Nov 20, as quoted in the MSFT/GOOGL summary; SECONDARY).
- S&P 500 ≈ 23x trailing earnings (AInvest, 2026-11-22; SECONDARY).
- SPY 2026 YTD: +7.6% (VERIFIED, yfinance, `claims_px.json`).

---

## 1. Comparison table

Each company is valued in one currency. SPOT is in EUR, rebuilt from its 6-K and converted at EURUSD 1.0813 (2026-12-04, yfinance). Every other company is in USD. "Fwd P/E" is yfinance consensus (SECONDARY).

| Company (ticker) | Price & date | Valuation screen (one currency) | Quality | Guest claim check | Verdict + gate |
|---|---|---|---|---|---|
| **Shopify** (SHOP Nasdaq / SHOP.TO TSX) — Top Pro Pick; **Hooman holds SHOP.TO** | $141.67 / C$201.59, 2026-12-04 | Mcap $182.3B (A+B shares); EV $177.0B. TTM GAAP P/E 86.9x. EV/EBIT 85.6x. P/S 12.9x. FCF yield 1.46% (1.18% after SBC). Fwd P/E 57.6x. | **High**: revenue +32% in Q3; FCF margin 22%; zero debt; GAAP operating profit only since 2023 | Growth "near 30%" **VERIFIED** (+32%). "¾ of BFCM orders outside top-100 categories" **UNVERIFIED** (not in the BFCM 8-K). Drawdowns of 84% and ~50% **VERIFIED** (−84.8%, −46.7%). | **Expensive × High → WATCH (hold, no add).** Gate for adds: ≤ $100 (≈9x sales, ≈2.1% FCF yield) or FCF yield ≥ 2.5% (ASSUMED) |
| **Palo Alto Networks** (PANW Nasdaq) — Top Pro Pick | $466.61, 2026-12-04 (≈52-wk high) | Mcap $383.1B; EV $375.9B. TTM GAAP P/E ≈ 933x (EPS $0.50). ≈109x FY27 non-GAAP EPS guide. EV/sales 30.2x. FCF yield 1.11% (0.59% after SBC). | **Medium-High**: NGS ARR +66% and RPO +35%, but GAAP operating margin 3.9% TTM, SBC 16% of revenue and diluted shares +18% (CyberArk) | "Up ~400% since 2022" **VERIFIED** (+414% from 2022-01-03). "CRWD super expensive vs PANW" **VERIFIED** on forward P/E (161x vs 95x). "Integrates acquisitions well": **too early** (CyberArk closed in 2026; GAAP margins fell). | **Expensive × Medium-High → WATCH (no entry).** Gate: ≤ ~$260 (≈60x FY27 non-GAAP EPS, ≈2% FCF yield), or GAAP operating margin back above 10% (ASSUMED) |
| **Spotify** (SPOT NYSE) — held; Apr-2026 bonus pick | $630.52, 2026-12-04 (≈52-wk high) | Mcap €119.8B; EV €110.0B (net cash €9.9B). LTM P/E ≈ 41x. EV/EBIT 40.1x. FCF yield 2.66%. Fwd P/E 36.7x. | **High and improving**: gross margin 33.0% (record Q3); operating margin 13.5%; revenue +14% constant currency; no debt after the exchangeable notes were repaid | "+30% since April" **VERIFIED** (+29.6%). Not in the S&P 500 **VERIFIED** (foreign private issuer; ASSUMED reason). | **Expensive × High → WATCH.** Gate: ≤ 30x LTM EPS ≈ $460 (near April's $487 entry), or a sustained 15%+ operating margin (ASSUMED) |
| **Netflix** (NFLX Nasdaq) — held; added to value book | $57.98, 2026-12-04 (52-wk low $56.73) | Mcap $238.1B; net debt $6.9B; EV $245.0B. TTM P/E 16.8x, or **19.8x excluding the $2.8B WBD break fee**. EV/EBIT 15.7x. FCF yield 4.8% (3.6% excluding the fee). Fwd P/E 15.4x. | **High**: operating margin 31.5% (FY26 guide); revenue +13%; buybacks of $12.9B over 9 months; modest leverage | "Broken growth" **VERIFIED**: −43.8% over 1 yr; 2026 ad revenue guide cut to $2.7B from $3B. "Will make an acquisition" is an **ASSUMED forecast**; it walked away from WBD in Feb-2026. | **Fair (cheapest in ≥5 yrs) × High → WATCH, nearest SHORTLIST in this set.** Gate: hold the Q4 letter (≈Jan 2027) to a 2027 guide of ≥10% revenue growth with a margin ≥ 31.5%, then ≤ $60; or ≤ $50 (≈17x ex-fee EPS) regardless (ASSUMED) |
| **Apple** (AAPL Nasdaq) — held; Apr-2026 pick | $345.87, 2026-12-04 | Mcap $5.03T; net cash $58.8B; EV $4.97T. FY26 P/E 38.5x, the **top of its 5-yr range** (24.6–38.0x). EV/EBITDA 29.0x. FCF yield 2.7%. Fwd P/E 32.7x. | **High**: revenue +15% and EPS +20% in FY26; Services at a record | "+35% since April" **VERIFIED** (+33.1%). "≈37x earnings" **VERIFIED** (38.5x). "New CEO is a hardware person" **VERIFIED** (John Ternus, ex-SVP Hardware Engineering, CEO from 2026-09-01). "A value stock on EV/cash flow" **REVISE**: richest P/E in 5 yrs and a 2.7% FCF yield. | **Expensive × High → WATCH.** Gate: ≤ 30x FY26 EPS ≈ $270, near its 5-yr median of 31x (ASSUMED) |
| **Nebius Group** (NBIS Nasdaq) — held in small/mid book | $101.65, 2026-12-04 | Mcap $29.8B; net debt $6.8B (leases excluded); EV $36.5B. ≈2.9x EV / 2027 revenue guide midpoint ($12–13B). Negative GAAP earnings. 9M FCF −$11.2B. | **Low-Medium (early)**: revenue +571% in Q3; adjusted EBITDA $466M; GAAP operating income $50M; $10.1B of converts and ~$3.9B of stock sold in 9M; Microsoft concentration | "60–70% of capex funded by client backlog" **REVISE**: the company says 2027 capex of $40–45B will be **75–85% funded by prepayments *and* asset-backed financing**; prepayment-only coverage was 50–60% on Q2 deals and >100% on Q3 deals. "More conservative than CoreWeave" **broadly VERIFIED** (CRWV EV/mcap ≈3.3x vs NBIS ≈1.2x). | **SPECIAL SITUATION.** High-dispersion AI-capex bet. Evidence gate: pre-tax breakeven tracking to end-2027, the New Jersey/Microsoft tranches delivered in 2Q27, and share count growth < 10%/yr (ASSUMED) |
| **NVIDIA** (NVDA Nasdaq) — **Hooman holds**; short card | $138.81, 2026-12-04 (−25.5% vs Nov 6) | Mcap $3.35T; net cash ≈$21B; EV $3.33T. TTM GAAP P/E 14.9x (non-GAAP 16.5x). EV/EBITDA 13.7x. FCF yield 4.4%. Fwd P/E 8.4x. | **High operations, governance flag**: revenue +103% in Q3. **Material weaknesses in internal control over financial reporting; 10-Q late (NT 10-Q filed Dec 4); board investigation ongoing.** | "≈15x earnings" **VERIFIED** (14.9x). "Godfather of AI", ecosystem leader: opinion. | **Cheap × High-ops / governance-impaired → SPECIAL SITUATION (hold-and-verify; no add until the 10-Q is filed).** Gate: 10-Q filed with no restatement or new non-reliance; investigation findings disclosed; the export-control review closes without material charges (ASSUMED) |
| Alphabet (GOOGL) — reference | $285.39 | **FAIR**: ~26–27x core trailing earnings; 0.6% FCF yield (msft_googl SUMMARY) | High | "Only lemon": −10.3% since 2026-04-09 **VERIFIED** | **FAIR → wait.** Gate ~$235–255 (SUMMARY) |
| Microsoft (MSFT) — reference | $450.00 | **FAIR**: 23.5x trailing GAAP; 1.8% FCF yield (SUMMARY) | High | Named a tech "winner" | **FAIR.** Gate ~$395–420 (SUMMARY) |

**Bottom line (ASSUMED judgment):**
- Belski's tech list is a **quality-growth list, not a value list**. Only NVDA and NFLX screen inexpensive on earnings.
- NVDA's discount is a governance and legal-risk discount, so it is not clean cheapness.
- NFLX is the one name that is **both high quality and cheapest versus its own 5-yr history**, and it fits Hooman's quality-first value frame best.
- The two Top Pro Picks are **expensive**:
  - **SHOP:** ~87x earnings and a 1.5% FCF yield.
  - **PANW:** ~109x FY27 non-GAAP earnings guide, a 1.1% FCF yield and the 52-week high. Both are WATCH at best for a value investor.

---

## 2. Company evidence

### 2.1 Shopify (SHOP / SHOP.TO) — Top Pro Pick · Hooman holds SHOP.TO

**Business.** Commerce operating system for merchants. Revenue comes from subscriptions plus merchant solutions such as payments (Shop Pay) and capital.

**Ticker traps:**
- SHOP (Nasdaq, USD) and SHOP.TO (TSX, CAD) are the same Class A shares.
- 78.07M Class B shares (founder voting) are not in yfinance `sharesOutstanding`. Market cap must use A + B.

**Valuation (USD; 10-Q for Q3 2026 plus the 2026-11-03 release; price 2026-12-04):**

| Item | Value | Label / source |
|---|---|---|
| Shares | 1,208.46M A + 78.07M B = 1,286.5M (Oct 30, 2026) | VERIFIED, 10-Q cover [S1] |
| Market cap | $182.3B | ASSUMED arithmetic × $141.67 (yfinance) |
| Cash + marketable securities + LT investments | $1,868M + $2,859M + $524M = $5,251M. Debt: 0. Equity and other investments of $3,205M are excluded. | VERIFIED [S1] |
| EV | $177.0B | ASSUMED arithmetic |
| TTM revenue / operating income / net income | $14,167M / $2,069M / $2,126M. Net income includes $463M of other income. | VERIFIED, XBRL TTM [S1] |
| EV/EBIT · P/E · P/S | 85.6x · 86.9x (EPS $1.63) · 12.9x | ASSUMED arithmetic |
| TTM FCF (OCF $2,682M − capex $21M) | $2,661M → 1.46% yield; after SBC ($515M) 1.18% | VERIFIED inputs [S1]; ASSUMED arithmetic |
| Forward P/E | 57.6x | SECONDARY, yfinance |

**Own history** (FY-end P/S; `hist_mult.json`, ASSUMED arithmetic on VERIFIED inputs):

| Year | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Now |
|---|---|---|---|---|---|---|---|
| P/S | 47.7x | 38.0x | 7.8x | 14.3x | 15.6x | 18.2x | **12.9x** |

SHOP is cheaper than its last three year-ends on sales, but nowhere near the 2022 trough.

**Peers** (forward P/E, SECONDARY yfinance 2026-12-04): MELI 27.9x, AMZN 23.3x, WIX 10.3x. SHOP is at 57.6x, roughly twice MELI.

**Quality.**
- **Q3 2026:** revenue $3,742M (+32%); GMV $119.1B; operating income $568M; FCF $816M (22% margin). VERIFIED [S2].
- **Q4 guide:** revenue growth in the low-thirties percent; FCF margin flat year on year. VERIFIED [S2].
- **Profitability history:** FY operating income was −$822M (2022), −$1,418M (2023), +$1,075M (2024) and +$1,468M (2025). Revenue grew from $5.6B to $11.6B over 2022–25. VERIFIED [S1].
- **Share count:** Class A fell from 1,225.8M to 1,208.3M (net buybacks). VERIFIED [S1].
- **BFCM 2026:** $18.1B of merchant sales (+24%; +25% constant currency); Shop Pay +44%; AI-channel orders up 6.6x. VERIFIED [S3].

**Guest claims:**

| Claim | Check |
|---|---|
| "Portal to small companies" | Opinion |
| Revenue growth "near 30%" (host) | **VERIFIED** (+32% in Q3) |
| "Three-quarters of BFCM orders came from outside the top 100 categories" (FI ≈55:08) | **UNVERIFIED**: not in the BFCM 8-K [S3] |
| Drawdown of 84% in 2021–22 | **VERIFIED**: −84.8%, 2021-11-19 → 2022-10-11 |
| Drawdown of ~50% earlier in 2026 | **VERIFIED approx.**: −46.7%, 2025-10-29 → 2026-05-13 (`claims_px.json`) |
| Owned since 2020; trims to ~1% when extended | Firm-level claim, UNVERIFIED |

**Red team.**
- An 87x P/E leaves no room for a growth slip. TTM net income includes $463M of non-operating gains.
- A 1.5% FCF yield trails a T-bill.
- The fall from $179 to $124 in Oct–Nov 2026 (−31%) shows how violently the multiple can re-rate.
- Founder Class B voting control.

**What changes the verdict:** price ≤ ~$100 (≈9x sales; ~2.1% FCF yield), or FCF compounding fast enough to reach a ≥2.5% yield at the current price.

**Verdict:** **Expensive × High → WATCH.** For Hooman as a SHOP.TO holder: hold if already sized; no add at C$200 (ASSUMED).

### 2.2 Palo Alto Networks (PANW) — Top Pro Pick

**Business.** Platform cybersecurity: network firewalls, Prisma (SASE/cloud), Cortex (SecOps) and, since 2026, CyberArk identity security. The fiscal year ends July 31. Ticker trap: a 2:1 split in Dec 2024 (and 3:1 in 2022), so pre-split EPS in older filings must be adjusted.

**Valuation (USD; Q1 FY27 10-Q/8-K for the quarter ended 2026-10-31; price 2026-12-04):**

| Item | Value | Label / source |
|---|---|---|
| Shares | 821M (cover, Nov 11) | VERIFIED [P1] |
| Market cap | $383.1B | ASSUMED arithmetic |
| Cash + ST + LT investments − CyberArk converts ($1,930M, fair value) | $2,594M + $461M + $6,080M − $1,930M = **$7.2B net cash**. Operating leases of $793M are excluded. | VERIFIED inputs [P1] |
| EV | $375.9B | ASSUMED |
| TTM revenue | FY26 $11,480M − Q1 FY26 $2,474M + Q1 FY27 $3,445M = **$12,451M** | VERIFIED inputs [P1][P2] |
| TTM GAAP operating income / net income / EPS | $695M − $309M + $96M = **$482M**; NI $455M; EPS **$0.50** (FY26 $0.40 − $0.47 + $0.57). The Q1 FY27 tax benefit of $457M flatters NI. | VERIFIED inputs [P1][P2] |
| TTM EBITDA (GAAP operating income + D&A $1,113M) | $1,595M → EV/EBITDA ≈ 236x | ASSUMED |
| P/E | ≈933x GAAP TTM; **≈109x FY27 non-GAAP EPS guide ($4.26–4.30)** | VERIFIED guide [P1]; ASSUMED arithmetic |
| TTM FCF (OCF $4,711M − capex $443M) | $4,268M → 1.11% yield; after SBC ($2,000M) 0.59% | VERIFIED inputs [P1] |
| EV/sales | 30.2x | ASSUMED |

**Own history** (FY-end P/S; `hist_mult.json`):

| FY | FY21 | FY22 | FY23 | FY24 | FY25 | FY26 | Now |
|---|---|---|---|---|---|---|---|
| P/S | 9.0x | 8.9x | 12.4x | 14.3x | 13.3x | 22.1x | **30.8x** |

**PANW is at the most expensive point of its 5-yr history.**

**Peers** (forward P/E, SECONDARY): CRWD 161x, ZS 52.7x, FTNT 45.7x. PANW is at 94.8x.

**Quality.**
- **Q1 FY27:** revenue $3.44B (+39%, including CyberArk); NGS ARR $9.73B (+66%); RPO $21.0B (+35%); non-GAAP operating income $1.1B; adjusted FCF $1.94B. VERIFIED [P1].
- **FY27 guide:** revenue $14.52–14.57B (+26–27%); non-GAAP operating margin 29.5%; adjusted FCF margin 38%. VERIFIED [P1].
- **Concerns:**
  - **GAAP operating margin fell** from 13.5% (FY25) to 6.1% (FY26) and 2.8% (Q1 FY27).
  - SBC is $2.0B (16% of revenue).
  - **Diluted shares rose from 709M to 838M** (+18% year on year) on the stock-funded CyberArk deal.
  - Goodwill is $22.6B.
  - It announced the Applied Compute acquisition.
  
  All VERIFIED [P1][P2]. The organic ARR growth rate is not disclosed separately here (UNVERIFIED).

**Guest claims:**

| Claim | Check |
|---|---|
| "Best ecosystem" | Opinion |
| "Seeing the benefits of CyberArk" | **Partly**: ARR and RPO are up, but GAAP margins and dilution are worse; too early to call it proven (ASSUMED) |
| "CRWD is super expensive relative to PANW" | **VERIFIED**: forward P/E 161x vs 95x |
| "Owned since 2022, up ~400%" | **VERIFIED**: +414% from the first 2022 close ($90.70 adjusted) to $466.61 |

**Red team.**
- +138.5% in one year and +153% YTD (VERIFIED, yfinance) at a 52-week high.
- The consensus mean target of $415 is *below* the price (SECONDARY).
- The valuation already assumes years of 25%+ growth.
- Integration risk from two deals inside 12 months.

**Verdict:** **Expensive × Medium-High → WATCH (no entry).** Gate ≤ ~$260 (≈60x FY27 non-GAAP EPS; ≈2% FCF yield) or proof of GAAP operating margin above 10% (ASSUMED).

### 2.3 Spotify (SPOT) — held; April-2026 bonus pick

**Business.** Audio streaming (music, podcasts, audiobooks): Premium subscriptions (~90% of revenue) plus advertising. Foreign private issuer reporting IFRS in **EUR** on 6-K/20-F, while the NYSE listing trades in USD.

**Valuation (EUR; Q3 2026 6-K; USD price converted at EURUSD 1.0813):**
- **Market cap:** $129.6B (SECONDARY, yfinance) → **€119.8B**.
- **Cash:** cash €6,032M + short-term investments €3,856M = **€9.9B**. Long-term investments of €1,066M are excluded. The exchangeable notes were repaid (€1,304M), so there is **no financial debt**. Leases are €391M. VERIFIED [SP2].
- **EV:** **€110.0B**.
- **LTM** (sum of the last 4 quarters):
  - Revenue €18,810M.
  - Operating income €2,743M → **EV/EBIT 40.1x**.
  - Net income €2,958M (FY25 €2,212M − 9M25 €1,038M + 9M26 €1,784M) → EPS ≈ €14.18 on 208.6M diluted shares → **P/E ≈ 41x**.
  - FCF €3,190M → **2.66% yield**.
  
  VERIFIED inputs [SP1][SP2]; ASSUMED arithmetic.
- **Net-income caveat:** NI includes fair-value gains and finance income, and finance costs swing with the share price.

**Own history:** FY-end P/E was 78x (2024) and 47x (2025); before 2024 it was loss-making. Today's ~41x is the lowest since SPOT became profitable but still a premium multiple (`hist_mult.json`). **Peers:** NFLX 16.8x trailing / 15.4x forward; DIS 23.1x / 15.2x (SECONDARY).

**Quality.**
- **Q3 2026:** revenue €4,969M (+16%; +14% constant currency); gross margin a record 33.0% (+136 bps); operating income €672M (13.5%).
- **Users:** MAU 788M (+11%); Premium subscribers 306M (+9%).
- **FCF:** €735M in Q3, down 9% year on year.

All VERIFIED [SP1]. **Trend:** operating income went from −€446M (2023) to €1,365M (2024) and €2,198M (2025); revenue grew from €7.9B (2020) to €17.2B (2025). VERIFIED, 20-F XBRL.

**Guest claims:**
- "Up 30% since April" (host): **VERIFIED**, +29.6% (2026-04-09 → 2026-12-04).
- "Not in the S&P 500; creates tracking error": consistent with a Luxembourg-domiciled foreign private issuer. The index-eligibility reason is ASSUMED.

**Red team:**
- Q3 FCF fell 9% while operating expenses grew 26%, with marketing and cloud/AI spending temporarily elevated.
- Labels and royalties cap gross margin in the mid-30s.
- ~41x P/E at a 52-week high ($634.80).

**Verdict:** **Expensive × High → WATCH.** Gate: ≤ ~$460 (≈30x LTM EPS) or operating margin sustained at 15%+ (ASSUMED).

### 2.4 Netflix (NFLX) — held; added to Humilis value portfolio

**Business.** Global subscription video streaming, with ads, live events and sports growing. Ticker trap: a **10:1 split in Nov 2025**, so pre-split EPS figures are 10x.

**Valuation (USD; Q3 2026 letter + 10-Q; price 2026-12-04):**

| Item | Value | Label / source |
|---|---|---|
| Market cap | 4,106.3M shares × $57.98 = $238.1B | VERIFIED shares [N1]; ASSUMED arithmetic |
| Net debt | ST debt $2,475M + LT debt $12,658M − cash $8,194M − ST investments $29M = **$6.9B**. Operating leases of $2.25B are excluded. | VERIFIED [N1] |
| EV | $245.0B | ASSUMED |
| TTM revenue / operating income | $49,735M / $15,565M (31.3%) | VERIFIED [N1] |
| EV/EBIT | 15.7x. EV/EBITDA of 15.4x adds PP&E D&A only; content amortization is treated as an operating cost. | ASSUMED |
| TTM net income / EPS | $14,767M / $3.46 → **P/E 16.8x** | VERIFIED [N1] |
| One-off | 9M-2026 "interest and other income" of $2,947M vs $127M a year earlier, mostly the **$2.8B WBD termination fee** paid in Q1 2026 after Netflix declined to match Paramount Skydance | VERIFIED line item [N1]; fee amount SECONDARY [N2][N3] |
| P/E excluding the fee | After-tax fee ≈$2.34B at the 16.6% TTM effective rate → EPS ≈ $2.93 → **≈19.8x** | ASSUMED |
| TTM FCF | $11,375M (OCF $12,308M − capex $933M) → **4.8% yield; ≈3.6% excluding the fee cash** | VERIFIED [N1]; ASSUMED |
| Forward P/E | 15.4x; mean target ≈$84.5 | SECONDARY, yfinance |

**Own history** (FY-end P/E; `hist_mult.json`):

| Year | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Now |
|---|---|---|---|---|---|---|---|
| P/E | 89x | 54x | 30x | 41x | 45x | 37x | **16.8x (19.8x ex-fee)** |

On the ex-fee basis it is **below the 2022 trough**, the cheapest in at least 6 years. **Peers:** DIS 23.1x trailing / 15.2x forward; SPOT ~41x (SECONDARY / §2.3).

**Quality.**
- **Q3 2026:** revenue $12.87B (+12%); operating margin 34.6%; diluted EPS $0.87 (+49%). VERIFIED [N1].
- **FY26 guide:** revenue $51.1B (+13%); operating margin 31.5%; FCF ≈$12.0B. VERIFIED [N1].
- **Q4 guide:** operating margin 26.0%, including ~120 bps of headcount-reduction costs. VERIFIED [N1].
- **Buybacks:** $4.8B in Q3 (record) and $12.9B over 9 months; $22.3B of authorization left. VERIFIED [N1].
- **Balance sheet:** gross debt $15.3B, conservative for $16B of EBIT.

**Why the stock fell 44% (SECONDARY, [N2][N3]):**
- A sell-off around the Dec-2025 WBD bid.
- A soft Q2 guide in July.
- The Q3 cut of 2026 ad revenue to ~$2.7B from ~$3B (VERIFIED in the letter).
- More than 20 target cuts.

**Guest claims:**
- "Broken growth stock": **VERIFIED** framing (−43.8% over 1 yr; growth slowing to ~12%).
- "Will make an acquisition": **ASSUMED forecast**. It walked from WBD on price discipline (SECONDARY [N3]), which supports Belski's "cash, content, consolidation" framing but is no evidence of a deal.
- "Not focused on subscriber growth": consistent with Netflix's stated metrics, revenue and operating margin. VERIFIED [N1].
- "Thanksgiving NFL game drew 16.5M viewers" (host): **UNVERIFIED**; not checked.

**Red team:**
- Growth is decelerating (+12%), and the ad business is behind plan.
- A large debt-funded acquisition (Belski's own forecast) would raise risk.
- YouTube competes for engagement.
- Q4 margin dips to 26%.
- The trailing multiple flatters by ~3 turns because of the fee.

**Verdict:** **Fair (cheapest in ≥5 yrs) × High → WATCH, nearest to SHORTLIST of all names here.**
- **Gate:** hold the Q4 FY26 letter (≈Jan 2027) to a 2027 guide of ≥10% revenue growth with an operating margin ≥ 31.5% and no large levered acquisition. That makes ≤ $60 a SHORTLIST entry, ≈20x ex-fee EPS.
- **Or** ≤ $50 (≈17x ex-fee EPS) regardless (ASSUMED).

### 2.5 Apple (AAPL) — held; April-2026 Pro Pick (short card)

**Valuation (USD; FY ended 2026-09-26; Q4 8-K [A1] + 10-K XBRL):**
- **Market cap:** 14,532M shares × $345.87 = $5.03T.
- **Net cash:** cash $36.3B + current securities $20.4B + non-current securities $80.2B − debt $78.1B = **$58.8B**.
- **EV:** $4.97T.
- **Earnings:** FY26 EBITDA $171.5B (EBIT $158.1B + D&A $13.4B) → **EV/EBITDA 29.0x**. EPS $8.98 → **P/E 38.5x**.
- **FCF:** $136.1B → **2.7% yield**.

VERIFIED inputs; ASSUMED arithmetic. Forward P/E 32.7x (SECONDARY).

**Own history:** FY-end P/E was 26.2x (FY21), 24.6x, 27.9x, 37.5x, 34.2x and 38.0x (FY26). The median is ≈31x, so **today is the top of the range**.

**Quality.**
- **FY26:** revenue $478.8B (+15%); EPS +20% ($7.46 → $8.98); Services $123.3B (record).
- **Q4:** revenue $114.5B (+12%); gross margin 47.9%, including ~1 pt from tariff refunds.
- **Capital return:** buybacks of $86.4B in FY26.

All VERIFIED [A1].

**Guest claims:**

| Claim | Check |
|---|---|
| "+35% since April" (host) | **VERIFIED**: +33.1% |
| "≈37x earnings" (host) | **VERIFIED**: 38.5x |
| "New CEO is a hardware person" | **VERIFIED**: John Ternus, previously SVP Hardware Engineering, CEO from 2026-09-01; Tim Cook is executive chairman [A2] |
| "Conservative AI spend" | Consistent with capex of only $9.0B vs OCF of $145.1B (VERIFIED) |
| "Can be called a value stock on EV, cash flow and earnings consistency" | **REVISE**: consistency is real, but the P/E is at a 5-yr high and the FCF yield is 2.7% |

**Verdict:** **Expensive × High → WATCH.** Gate ≤ ~$270 (≈30x FY26 EPS; near the 5-yr median) (ASSUMED).

### 2.6 Nebius Group (NBIS) — held in Humilis small/mid strategy

**Business.** Amsterdam-based "neocloud": GPU AI-cloud capacity under multi-year contracts, including Microsoft. It also holds stakes in Avride, TripleTen and Toloka (equity method), and it is the former Yandex N.V. Reports under US GAAP in USD on 6-K.

**Valuation (USD; Q3 2026 6-K [NB1][NB2]):**
- **Shares:** 292.9M (259.6M Class A + 33.3M Class B) → **market cap $29.8B**.
- **Debt:** current $187.5M + non-current $14,003.3M (includes converts). **Cash:** $7,425.6M. **Net debt:** **$6.8B**; operating leases of $1.77B are excluded.
- **EV:** **$36.5B**. yfinance shows $38.4B, SECONDARY.
- **Q3:** revenue $980.8M (+571%); adjusted EBITDA $465.8M; GAAP operating income $50.4M; net loss −$37.5M.
- **9M:** OCF +$4,231M, inflated by customer prepayments (deferred revenue of $9.4B); capex $15,431M; **FCF −$11.2B**.

VERIFIED [NB1].

**Guidance:**
- **2026 revenue:** at the low end of $3.0–3.4B, with an adjusted EBITDA margin of ~40%.
- **2027:** revenue of **$12–13B**; capex of **$40–45B**; pre-tax breakeven by end-2027.
- **Slippage:** the ARR guided for December now arrives in February, and the remaining Microsoft New Jersey tranches slipped to 2Q27.

VERIFIED [NB2]. **EV/2027 revenue midpoint ≈2.9x** (ASSUMED).

**Financing and dilution in 9M-2026:** $10.1B of convertible notes, $3.9B of treasury shares sold (≈$1.0B via the at-the-market program in Q3) and a $3.5B Citi secured facility in October. VERIFIED [NB1][NB2].

**Guest claims:**
- **"60–70% of capex is funded by backlog from existing clients": REVISE.** Management's own figure is broader: prepayments **plus asset-backed financing** of investment-grade contracts are expected to fund **75–85%** of 2027 capex. Prepayment-only coverage was 50–60% on Q2 deals and >100% on Q3 deals [NB2]. Directionally right, but not all client cash.
- **"More conservatively funded than CoreWeave": broadly VERIFIED.** CRWV EV $88.7B vs market cap $26.7B (EV/mcap 3.3x) against NBIS 1.2x (SECONDARY, yfinance).

**Red team:**
- Execution slippage (NJ power, ARR timing).
- Customer concentration.
- Heavy dilution.
- GPU obsolescence risk on $15B+ of capex.
- Down 65% from its 52-week high ($286.69).
- The founder holds Class B shares; their per-class voting weight is UNVERIFIED here.

**Verdict:** **SPECIAL SITUATION** (not quality-cheap; a binary AI-infrastructure scaling bet). It is outside Hooman's quality-first frame unless the evidence gates in §1 are met.

### 2.7 NVIDIA (NVDA) — Hooman holds · short card (governance)

**Numbers (USD; Q3 FY27 8-K release 2026-11-17 [V1]; the 10-Q is NOT yet filed):**
- **Q3:** revenue $115.8B (+103%); GAAP operating income $77.5B; NI $65.3B.
- **TTM:** revenue $361.8B; GAAP EPS $9.31 (non-GAAP $8.39); EBITDA ≈$243.3B; FCF ≈$148.7B. TTM NI includes **$25.5B** of 9M equity-securities gains.
- **Balance sheet:** net cash ≈$21B. Non-marketable stakes of $65.5B are excluded.

At $138.81: **P/E 14.9x GAAP / 16.5x non-GAAP; EV/EBITDA 13.7x; FCF yield 4.4%; forward P/E 8.4x** (SECONDARY). Own history at FY-end P/E: 75x, 59x, 120x, 51x, 48.5x, 38.3x (FY21–FY26). **The cheapest in ≥6 years by far.**

**Q4 guide:** $130B ±3%, including an extra week; no China data-center revenue; gross margin 71–72% [V1]. Capital return: $28.1B in Q3; $227.3B of buyback authorization remaining [V1].

**Governance timeline:**

| Date | Event | Label / source |
|---|---|---|
| 2026-11-08 | The board opened an independent investigation, overseen by independent directors with outside counsel. Scope: CEO Jensen Huang's relationship with a former Megaspeed International executive; Huang's relationships with NVIDIA employees; former EVP Ajay Puri's relationship with a former Supermicro sales leader; and **possible export-control violations**. | VERIFIED [V2] |
| 2026-11-11 | Huang resigned as CEO; CFO Colette Kress became interim CEO; Harvey Jones became Chair. | VERIFIED [V3] |
| 2026-11-20 | NVDA closed at $125.33, −32.7% from $186.34 on Nov 6. | VERIFIED, yfinance |
| 2026-11-22/23 | Huang reinstated; the stock rose 31% to $164.79 on Nov 23. | VERIFIED [V4]; SECONDARY [V5] |
| 2026-12-04 | **NT 10-Q filed.** It disclosed **material weaknesses in ICFR**: control environment and tone at the top, undisclosed senior-management relationships, and escalation of Speak Up hotline reports. NVDA says these "did not result in a misstatement" of prior statements, but could. The stock fell 7.8% to $138.81 that day. | VERIFIED [V2]; price VERIFIED |
| 2026-12-03 (disclosed in the Dec-4 NT 10-Q) | After consulting the Audit Committee, NVIDIA determined that these should **no longer be relied upon**: management's FY2026 10-K ICFR conclusion, **PwC's ICFR opinion**, and the disclosure-controls conclusions in the FY26 10-K and the Q1/Q2 FY27 10-Qs. It is also re-evaluating shipments of controlled products in Taiwan for US export-control compliance. | VERIFIED [V2] |

**Guest claims:**
- "Trades at ≈15x" (host): **VERIFIED** (14.9x).
- "Godfather of AI", "defines the ecosystem": opinion.
- Belski would turn cautious if big funds or customers walk away: UNVERIFIED trigger, nothing observed yet.
- The interview did **not** test the governance or export-control risk in depth.

**Verdict:** **Cheap × High operations, with governance/legal impairment → SPECIAL SITUATION.**
- **For Hooman's existing position (ASSUMED, not advice):** no add until the 10-Q is filed. NVDA said it is expected within the 5-day NT extension.
- **Then check:**
  1. No restatement or new non-reliance (8-K Item 4.02).
  2. The investigation findings and any export-control self-disclosure.
  3. PwC's status.
  4. Whether Q4 guidance is reaffirmed.
- **Reconsider** if the 10-Q slips past the extension, an auditor change occurs, or the export-control findings are material.

### 2.8 GOOGL and MSFT — reference only (not re-analysed)

Per `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/msft_googl_cheapness_2026-12/SUMMARY.md` (Dec-4 closes):
- **GOOGL $285.39: FAIR, not a cheap quality add.** About 26–27x core trailing earnings and a 0.6% FCF yield; gate ~$235–255.
- **MSFT $450: FAIR, modestly cheap on earnings.** 23.5x trailing GAAP; expensive on FCF (1.8%); gate ~$395–420.

Belski's "Alphabet is the only lemon" (host) is **VERIFIED**: −10.3% from 2026-04-09 to 2026-12-04. He would put new money into GOOGL over MSFT. The SUMMARY's evidence does not support "cheap" for GOOGL at today's price.

---

## 3. Guest track record — Brian Belski

### 3.1 Credentials and firm

| Item | Finding | Label / source |
|---|---|---|
| Firm | **Humilis Investment Strategies, LLC**, SEC-registered investment adviser, CRD/IARD 338310, SEC# 801-134344, Naples FL. IA registration active; no disclosures flagged. | VERIFIED, IAPD API 2026-12-04 [T1] (`raw/iapd_firm_humilis_20261204.json`) |
| Ownership / roles | Belski owns 75%+ and is CEO and CCO; also CIO per the video description. | SECONDARY, Form ADV summary [T2] |
| AUM | **$117M regulatory AUM** (discretionary) plus $41M under advisement in the last ADV (2026-02-20). The host's "close to US$1B AUM" is **UNVERIFIED**; it may include later growth, model or SMA assets, or the ETF. Nine months of growth is not visible in the ADV. | SECONDARY [T2][T3] |
| Individual | Brian G. Belski, CRD 2414185. Broker registration inactive; no disclosures flagged. Career: BMO Capital Markets chief investment strategist, Oppenheimer, Merrill Lynch, Piper Jaffray. | VERIFIED registration [T4]; career SECONDARY [T5] |
| Founded | 2025-10-29 (firm press release) | SECONDARY [T5] |
| Public fund | **Humilis US Focused Opportunities ETF (HIS, Nasdaq)**, inception 2026-05-18 (EA Series Trust). The price return from the first close on 2026-05-19 to 2026-12-04 was **+2.2% vs SPY −0.3%** (same dates). AAII shows a similar since-inception NAV return of +2.2%. | VERIFIED price (yfinance, `track_record.json`); SECONDARY [T6][T7] |

**Conflicts:**
- Humilis owns every Pro Pick and past pick discussed (stated on air).
- The host, Amber Kanwar, discloses owning CRWV, NFLX, NKE, GOOGL, MSFT and AAPL.
- No director or insider relationship with any pick was found (ASSUMED from the on-air disclosures; not searched in proxy filings).

### 3.2 Dated pick sets → total return to 2026-12-04

Method:
- First close on or after the appearance date (yfinance auto-adjusted) → 2026-12-04 close.
- Benchmark: SPY over identical dates.
- Equal weights are illustrative.
- Script: `track_record.py`; output: `track_record.json`.

| Appearance (source) | Picks → return | EW basket | SPY | Excess |
|---|---|---|---|---|
| **2025-06-19 In the Money Pro Picks** (BMO era; themes with named examples). Start 2025-06-20 because Jun 19 was a holiday. Sources: [T8], YouTube `hgU1dq86YiI` | Cybersecurity: **PANW +134.2%**, CHKP −16.7%. US financials: JPM +19.0%, GS +31.9%, BAC +5.6%. Small-cap value: IWN +38.5%. | **+35.4%** | +24.2% | **+11.2 pts** |
| **2026-04-09 In the Money Pro Picks** [T9] | COST +10.6%, **GOOGL −10.3%**, **AAPL +33.1%**, SPOT (bonus) +29.6% | **+15.7%** | +7.6% | **+8.1 pts** |
| **2026-04-17 Ticker Take "The High 5"** (YouTube `u83vallqWpk`) | COST +14.1%, GOOG −16.9%, **NFLX −40.4%**, ATZ.TO +4.2% in USD (+8.6% local), ATD.TO +4.5% in USD (+8.9% local) | **−6.9%** | +3.0% | **−9.9 pts** |
| **2026-12-03 Pro Picks** (baseline only) | SHOP $140.92, PANW $461.91, SHAK $77.50 at the Dec-3 close; 1-day move not meaningful | — | — | — |

**Host's on-air recap of the April picks:**
- Through the Dec-3 close: AAPL +33.5% (host said +35%), SPOT +29.4% (+30%), COST +9.6% (+7%), GOOGL −8.3% ("lemon").
- **All approximately VERIFIED.** The host slightly overstated AAPL and understated COST.

**Macro claim:** "the market bottomed on Nov 20 after an official correction." SPY peaked at $779.09 on 2026-10-06 and closed at $689.81 on 2026-11-20 (−11.5%). The **correction is VERIFIED**. SPY was $728.08 on Dec 4. Whether it marks *the* bottom is a forecast (ASSUMED).

**Other appearances found, with names not retrievable:**
- BNN Bloomberg 2025-12-17 ("Gold remains the darling…", YouTube `yNjQp6lpfMY`).
- BNN 2026-02-02 and 2026-02-12.
- BNN 2026-11-20 (YouTube `EXyQMj9LR8w`).
- A Jan-2026 podcast titled "winning stock picks for 2026".

The pick names from these were not verified and are excluded.

### 3.3 Interpretation (ASSUMED)

- **Over three dated, name-level sets, Belski beat SPY in 2 of 3. The illustrative EW excess was +11.2, +8.1 and −9.9 pts.**
  - The best call is the long-held **PANW** (+134% since June 2025; +414% since 2022, consistent with his claim).
  - The worst is **NFLX** from the April "High 5" (−40%), which he has since *added* to his value book.
  - The small sample and overlapping names (COST and GOOGL appear twice) limit statistical meaning.
- **Style:** a **low-turnover, quality-growth / large-cap ecosystem** investor ("momentum is not a strategy"). His picks are rarely cheap on conventional multiples: SHOP, PANW, AAPL and SPOT are all at or near 5-yr-high multiples. His "value" calls are mostly "broken growth" (NFLX, LULU, NKE), which has a mixed record (NKE sold; NFLX −40%).
- **Credibility:** a long sell-side strategist record, but **Humilis is young** (founded Oct 2025). The verifiable AUM is ~$117M versus the ~$1B claimed. The public ETF has a 6.5-month record (+2.2 pts vs SPY). Treat his picks as **idea sources, not validated alpha**.

---

## 4. Sources

**Primary filings (SEC EDGAR; text saved in `belski_tech/raw/`):**
- [S1] Shopify 10-Q Q3 2026: https://www.sec.gov/Archives/edgar/data/1594805/000159480526000068/shop-20260930.htm (filed Nov 2026; XBRL companyfacts https://data.sec.gov/api/xbrl/companyfacts/CIK0001594805.json, pulled 2026-12-04)
- [S2] Shopify Q3 2026 release (8-K Ex. 99.1, 2026-11-03): https://www.sec.gov/Archives/edgar/data/1594805/000159480526000067/exhibit991pressreleaseq320.htm
- [S3] Shopify BFCM 2026 release (8-K, 2026-12-01): https://www.sec.gov/Archives/edgar/data/1594805/000159480526000075/a2026bfcmpressrelease.htm
- [P1] Palo Alto Networks Q1 FY27 release (8-K Ex. 99.1, 2026-11-18): https://www.sec.gov/Archives/edgar/data/1327567/000132756726000030/ex991q127earningsrelease.htm
- [P2] PANW XBRL companyfacts (FY26 10-K filed 2026-09-10; Q1 FY27 10-Q): https://data.sec.gov/api/xbrl/companyfacts/CIK0001327567.json
- [SP1] Spotify Q3 2026 shareholder deck (6-K Ex. 99.1): https://www.sec.gov/Archives/edgar/data/1639920/000114036126040435/ef20084028_ex99-1.htm
- [SP2] Spotify Q3 2026 interim financial statements (6-K): https://www.sec.gov/Archives/edgar/data/1639920/000162828026066889/spot-20260930x6xk.htm; 20-F XBRL https://data.sec.gov/api/xbrl/companyfacts/CIK0001639920.json
- [N1] Netflix Q3 2026 shareholder letter (8-K Ex. 99.1): https://www.sec.gov/Archives/edgar/data/1065280/000106528026000290/ex991_q326.htm; XBRL https://data.sec.gov/api/xbrl/companyfacts/CIK0001065280.json
- Netflix 8-Ks:
  - 2026-06-04 (annual meeting): https://www.sec.gov/Archives/edgar/data/1065280/000106528026000189/nflx-20260604.htm
  - 2026-07-20 ($1B 5.25% notes due 2036): https://www.sec.gov/Archives/edgar/data/1065280/000119312526312575/d171951d8k.htm
  - 2026-07-26 (director resignation): https://www.sec.gov/Archives/edgar/data/1065280/000106528026000214/nflx-20260726.htm
- [A1] Apple Q4 FY26 release (8-K Ex. 99.1): https://www.sec.gov/Archives/edgar/data/320193/000032019326000024/a8-kex991q4202609262026.htm; XBRL https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json
- [NB1] Nebius Q3 2026 release (6-K Ex. 99.1, 2026-11-12): https://www.sec.gov/Archives/edgar/data/1513845/000110465926126008/tm2629571d1_ex99-1.htm
- [NB2] Nebius Q3 2026 shareholder letter (6-K Ex. 99.2): https://www.sec.gov/Archives/edgar/data/1513845/000110465926126008/tm2629571d1_ex99-2.htm; financial statements https://www.sec.gov/Archives/edgar/data/1513845/000110465926126238/nbis-ex99d1.htm
- [V1] NVIDIA Q3 FY27 release (2026-11-17): https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm; CFO commentary https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm; Q4 FY26 release https://www.sec.gov/Archives/edgar/data/1045810/000104581026000019/q4fy26pr.htm
- [V2] NVIDIA NT 10-Q (2026-12-04): https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm
- [V3] NVIDIA 8-K 2026-11-11 (CEO resignation / interim CEO): https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm
- [V4] NVIDIA 8-K 2026-11-22 (Item 5.02, reinstatement): https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm

**Press / secondary:**
- [V5] CNBC, "Jensen Huang reinstated as Nvidia CEO. Stock skyrockets 31%", 2026-11-23: https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html
- [N2] AInvest, "The $2.8 Billion Check Behind Netflix's Cheap-Looking Stock", 2026-11-22: https://www.ainvest.com/news/2-8-billion-check-netflix-cheap-stock-2611/
- [N3] Yahoo Finance, "Netflix Stock Is Down 41% in a Year. How Much Did Warner Bros. Cost It?", 2026-10-25: https://finance.yahoo.com/markets/stocks/articles/netflix-stock-down-41-much-193322821.html
- [A2] Apple Newsroom, "Tim Cook to become Apple Executive Chairman; John Ternus to become Apple CEO", 2026-04: https://www.apple.com/cf/newsroom/2026/04/tim-cook-to-become-apple-executive-chairman-john-ternus-to-become-apple-ceo/
- Prices and consensus: yfinance (Yahoo Finance), closes 2026-12-04, pulled 2026-12-04/05 (`yf_raw_latest.json`, `track_prices.csv`, `hist_mult.json`, `claims_px.json`); EURUSD=X 1.0813 on 2026-12-04.
- GOOGL/MSFT reference: `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/msft_googl_cheapness_2026-12/SUMMARY.md`

**Track record and credentials:**
- [T1] SEC IAPD, Humilis Investment Strategies (CRD 338310): https://adviserinfo.sec.gov/firm/summary/338310
- [T2] Radient Analytics Form ADV summary: https://radientanalytics.com/firm/adv/humilis-investment-strategies-llc-338310
- [T3] Rialytix RIA profile: https://www.rialytix.com/crd/338310/humilis-investment-strategies-llc
- [T4] SEC IAPD / FINRA BrokerCheck, Brian G. Belski (CRD 2414185): https://adviserinfo.sec.gov/individual/summary/2414185
- [T5] Humilis launch press release (2025-10-29): https://cdn.nwe.io/files/x/fb/a3/d028b4046e9be7710c8979e6b258.pdf
- [T6] AAII ETF page, HIS: https://www.aaii.com/etf/ticker/HIS
- [T7] Newswire, HIS ETF launch, 2026-05-20: https://www.newswire.com/newsroom/en/banking-and-financial-services/humilis-investment-strategies-announces-launch-of-the-humilis-us-focused-o-1167757
- [T8] In the Money Pro Picks, "Belski's top ideas", 2025-06-19: https://inthemoneypod.com/propick/pro-picks-belskis-top-ideas/; YouTube https://www.youtube.com/watch?v=hgU1dq86YiI and https://www.youtube.com/watch?v=e5m9dx05aGw (full interview, 2025-06-19)
- [T9] In the Money Pro Picks, "Bullish Brian Belski's 3 top stock picks + 1 bonus pick", 2026-04-09: https://inthemoneypod.com/propick/bullish-brian-belskis-3-top-stock-picks-1-bonus-pick/
- Ticker Take "The High 5", 2026-04-17: https://www.youtube.com/watch?v=u83vallqWpk
- BNN Bloomberg appearances: https://www.youtube.com/watch?v=yNjQp6lpfMY (2025-12-17), https://www.youtube.com/watch?v=EXyQMj9LR8w (2026-11-20)
- Current episodes: https://www.youtube.com/watch?v=jJiUTFx-y-k and https://www.youtube.com/watch?v=GCYuVD6FQ3I (2026-12-03)
