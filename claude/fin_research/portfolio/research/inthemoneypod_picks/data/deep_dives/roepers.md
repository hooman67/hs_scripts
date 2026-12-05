# Deep dive — Alex Roepers (Atlantic Investment Management): APTV · WFRD · KEX · XRAY · ELIS

**Sources:** In the Money episodes `aCyj46oR_kg` (short) and `FXR4AE8ob8Q` (full), both published 2026-11-24.
The picks were extracted into `data/picks/batch2.md` (lines 112–196). This review was built on
2026-12-05, using prices as of the 2026-12-04 close (Elis: the 2026-12-03 close, because yfinance's 12-04 Paris row is NaN).
This is research only and is **not financial advice**. Nothing here was traded.

Scripts and raw pulls are in `data/deep_dives/roepers/`:
- `valuation.py` → `raw/valuation.json`
- `f13.py`, `f13sum.py`, `f13pos.py`, `f13ret.py` → the Atlantic 13F history
- `final_px.py`, `picks_ret.py` → price paths and pick returns
- `raw/*.txt` → text extracts of the 10-Qs, earnings releases and Elis reports

**Labels:**
- **VERIFIED**: taken from a primary filing or issuer report, or computed by our own script from one.
- **SECONDARY**: from a third-party source, such as yfinance consensus or press coverage.
- **ASSUMED**: our own estimate or judgment.
- **UNVERIFIED**: a claim we could not confirm.

Each company is shown in one currency: USD for the four US-listed names and **EUR** for Elis.

## Comparison

| Company (ticker) | Price & date | Valuation screen (one currency) | Quality | Guest claim check | Verdict + gate |
|---|---|---|---|---|---|
| **Aptiv** (APTV, NYSE; post-Versigent spin) | **$37.98**, 2026-12-04 | EV $12.4B; **5.3x** FY26-guided adj. EBITDA ($2.31–2.37B); **6.7x** guided adj. EPS ($5.60–5.80); 9.4x guided GAAP continuing EPS; FCF-guide yield **8.5%**; net debt/EBITDA 2.0x | **Medium.** 18% adj. EBITDA margin but 9.7% GAAP op. margin, goodwill-heavy (ROIC ~7%, ASSUMED). 9M-26 continuing FCF ≈ **$0**, so the guide relies on Q4. Intelligent Systems EBITDA −11% | "~10x P/E" → **REVISE**: cheaper, 6.7x adj. "Bloomberg comps show EPS down ~25%" → **VERIFIED** (old FY25 $7.82 vs new FY26 guide $5.70, −27%). Insider buying → **UNVERIFIED** (only tax-withholding and gift Form 4s found) | **WATCH**: cheap, with a fixable question. **Gate:** FY26 continuing FCF ≥ $600M actually reported in the FY26 10-K, *and* price ≤ ~$50 (≈6.3x EV/EBITDA) |
| **Weatherford** (WFRD, Nasdaq) | **$78.26**, 2026-12-04 | EV $6.0B; **6.0x** TTM adj. EBITDA ($1,001M); P/E 14.0x TTM GAAP / 11.7x fwd (SEC.); **FCF yield 10.6%** adj. (10.2% GAAP CFO − capex); net debt 0.28x | **Medium** (cyclical). 21–22% adj. EBITDA margin; pre-tax-ish ROIC ~19% (ASSUMED 25% tax); revenue −7% YoY in Q3; Russia 8% of revenue; Mexico 19% of receivables | "$5B revenue / 29–30% margins / now ~$110" → **REVISE** ($4.69B TTM; 21.3% margin; $74.54 on the publish date). "~80% non-US" → **VERIFIED** (79%). Venezuela → **VERIFIED direction**: first revenue in Q3-26, mgmt says "triple-digit" millions in 2027 | **WATCH** (cheap, medium quality, cyclical). **Gate:** Q4-26 adj. EBITDA ≥ $270M (low end of guide) *and* revenue back to YoY growth by 1H-27; add ≤ ~$80 (≤6x EBITDA) |
| **Kirby** (KEX, NYSE) | **$136.96**, 2026-12-04 | EV $8.2B; **10.0x** TTM EBITDA ($815.5M); P/E 19.7x TTM / 16.0x fwd (SEC.); FCF yield **5.5%**; net debt/EBITDA 1.3x | **Medium-High.** #1 inland tank barge fleet (~28% share); op. margin 14.2%; after-tax ROIC ~8.7% (ASSUMED 24% tax); revenue CAGR 9% (2020–25); share count −4% YoY | "~1,100 barges, ~28%" → **VERIFIED**. "98%+ utilization" → **REVISE** (inland in the low-90%s). "~300 towboats" → **REVISE** (266). Newbuild ~$4.5M vs rates needing +40% → **SECONDARY** (COO quote via third party). Marine "~75% of earnings" → **REVISE** to ~70% of Q3 segment op. income | **WATCH** (good, not cheap). **Gate:** ≤ ~$115 (≈8.6x EBITDA, ~13.4x fwd EPS) *or* evidence of term-rate renewals rising ≥10% YoY |
| **Dentsply Sirona** (XRAY, Nasdaq) | **$8.10**, 2026-12-04 (at its 52-wk low) | EV $3.6B; **6.0x** TTM adj. EBITDA ($600M; **6.4x** on $561M underlying); 6.5x guided adj. EPS ($1.20–1.30); GAAP loss; FCF yield 6.4% ($103M); **net debt/adj. EBITDA 3.3–3.6x** | **Low.** Sales −7.6% in Q3; TTM GAAP op. loss; FCF $103M vs $649M in 2020; covenant relief amendment (Sep-26); CAO resigned (Dec-26); Byte write-off and class actions | Bought ~$10–10.50, now ~$8.50 → **VERIFIED direction** (13F first shows it at the 2026-03-31 qtr-end, $11.60; now $8.10). Dividend cut → **VERIFIED** (eliminated Feb-26). "Path to ~2x leverage / CMD by March" → **UNVERIFIED** | **SPECIAL SITUATION** (lean PASS for a quality-first book). **Gate:** two quarters of ≥0% organic growth, run-rate FCF ≥ $250M and net debt/EBITDA < 3x |
| **Elis SA** (ELIS.PA, Euronext Paris) | **€24.72**, 2026-12-03 | Lease-consistent EV (incl. €700M IFRS 16 leases) €9.8–10.2B; **5.6–5.9x** TTM IFRS 16 adj. EBITDA (€1,740M); 6.1x pre-IFRS 16 (ASSUMED); headline P/E **13.1x** TTM / 11.4x fwd (SEC.); FCF yield (after leases & interest) **5.8–6.6%**; NFD/EBITDA 2.09x | **High.** 35% adj. EBITDA margin; pre-tax ROCE 14.7% (FY25); organic growth +3.5% in Q3-26; record FCF €358.6M; multi-year contracts. Capex-heavy (net capex ~18–19% of sales); Mexico tender loss | "5–6x EBITDA" → **VERIFIED** (lease-consistent). "~10x earnings" → **REVISE** (11–13x headline). "~10% FCF yield" → **REVISE** (6–7%). "US peers ~3x the multiple" → **REVISE** (CTAS ~5x; UNF ~1.8x). "~400k customers / 98% retention" → **UNVERIFIED** | **SHORTLIST** (good + cheap). **Gate:** ≤ €26 (≈12x fwd headline EPS) *and* FY26 FCF ≥ ~€370M confirmed (Mar-27). Adds to Hooman's already-overweight developed-ex-US sleeve |

The common thread is that Atlantic itself owns all five. On 2026-09-30, APTV was 18% of the 13F book, KEX 17%, WFRD 13% and XRAY 10%. Elis is held in Atlantic's non-US funds. So this is a fund manager talking his own book, not a set of independent picks.

---

## Company evidence

### 1) Aptiv (APTV) — full depth

**Business.** "New Aptiv" makes connectors, electrical architecture, sensors and software, mainly for autos, plus commercial vehicles, aerospace/defense and telecom/datacom. It has two segments: Engineered Components and Intelligent Systems.

**Ticker traps:**
- On **2026-04-01**, the EDS/wire-harness business was spun off as **Versigent (VGNT)**, at 1 VGNT share per 3 APTV shares. Any APTV price, multiple or EPS from before April 2026 includes EDS. yfinance did **not** spin-adjust APTV's history (it shows an unadjusted $69.44 → $62.09 drop on 2026-04-01). The ASR transcript also renders "Aptiv" as "Active".
- Source: VERIFIED, APTV Q3-26 10-Q.

**Valuation, post-spin continuing operations (USD; VERIFIED unless labeled):**
- **Shares and market cap:**
  - 202,430,074 shares at 2026-10-30.
  - Market cap $7,688M at $37.98.
- **Net debt:**
  - Debt is $24M short-term plus $5,332M long-term, against $670M of cash, so net debt is **$4,686M**.
  - This excludes about $0.3B of operating leases.
  - The $1,269M of equity-method investments is shown separately: EV less these is $11.1B, or **4.7x** guided EBITDA.
- **EV:** $12,374M.
- **Adj. EBITDA:**
  - FY26 guide is $2,310–2,370M.
  - The 9M-26 actual is $1,729M (9M-25: $1,754M). This "New Aptiv" pro-forma figure adds back stranded EDS overhead.
  - TTM ≈ $2,292M is **ASSUMED**: the Q4-25 continuing EBITDA (≈$563M) is rebuilt from the old segment table and is not stranded-cost consistent.
  - EV/EBITDA is **5.3x** on the guide and 5.4x on TTM.
- **EPS:**
  - FY26 guide is $5.60–5.80 adjusted and $3.95–4.15 GAAP continuing. That gives P/E of **6.7x** adjusted and 9.4x GAAP.
  - Consensus forward EPS of $6.03 gives 6.3x (SECONDARY, yfinance).
- **Free cash flow:**
  - FY26 continuing-ops guide is CFO $1,154–1,204M and **FCF $625–675M**, a yield of **8.5%**.
  - The 9M-26 actual is CFO $402M less capex $404M ≈ **−$2M**, because of a working-capital build. The guide therefore needs about $650M of FCF in Q4 alone. That is the key open question.
- **Buybacks:**
  - $558M year-to-date, plus $58M from 1 Oct to 2 Nov.
  - $1,499M of authorization remains.
  - Diluted weighted shares fell to 206.3M in Q3-26 from 217.4M in Q3-25 (−5%).
  - Aptiv used the $1,893M Versigent dividend to redeem $1,847M of notes in April 2026.
- **History:** a post-spin 5-year multiple history does not exist. The EDS-inclusive price is $162 (Dec-2021) → $38 today, or $53 per old share including the VGNT distribution (−20%/yr, VERIFIED via yfinance).
- **Peers (SECONDARY, yfinance 2026-12-04):**
  - TE Connectivity: 14.4x fwd P/E, 13.2x EV/EBITDA.
  - Amphenol: 21.6x / 19.1x.
  - Allison: 11.4x fwd P/E.
  - Aptiv is at roughly 30–50% of the connector peers' multiples.

**Quality:**
- **Margins and returns:** 9M-26 adjusted EBITDA margin was 18.1%. GAAP continuing operating margin was 9.7% ($922M on $9,505M of revenue), with 2025 depressed by a $648M goodwill impairment. ROIC is roughly 7% (ASSUMED: about $1.23B annualized operating income × 0.8, over equity of $8,788M plus net debt). It is low because of acquisition goodwill.
- **Segments:** Engineered Components (9M EBITDA $1,144M) is the better business. Intelligent Systems ($585M) is down 11%.
- **Revenue:** 9M revenue was +2% ($9,505M vs $9,313M).
- **Cyclicality:** it depends on global light-vehicle production.
- **Governance:** Kevin Clark is chair and CEO.
- **Insider trading:** the Form 4s we found for Clark show only share-withholding ("F") and a gift ("G"), not open-market buying. Source: [Form 4](https://www.sec.gov/Archives/edgar/data/1248750/000119312526088110/xslF345X05/ownership.xml).

**Guest claims (transcripts: short 00:34–04:13, full 35:06–38:40):**
- "~10x earnings" → **REVISE**: about 6.7x guided adjusted EPS at today's price, cheaper than he said.
- "Bloomberg comps still include the spun business, EPS looks down ~25%" → **VERIFIED**:
  - The old Aptiv's FY25 adjusted EPS was $7.82 ([Q4-25 release](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000009/aptv-20251231.htm), 10-K filed 2026-02-06).
  - The new Aptiv's FY26 guide is $5.60–5.80, a 26–28% drop.
- "Management buying shares and buying back stock" → buybacks **VERIFIED**; insider purchases **UNVERIFIED**.
- "Non-auto ~12% of sales, growing 10–15%" → **UNVERIFIED**. The Q3 release only says "strong non-automotive revenue and bookings growth" and gives no percentage.
- "Traded 20–30x P/E in 2020–23, outgrew auto production ~5%, ~20% EPS growth" → **UNVERIFIED** (not rebuilt; EDS-inclusive anyway).
- Versigent "+60% in 3 months; exited" → **largely VERIFIED**:
  - VGNT went from $27.78 on 2026-04-01 to $41.90 on 2026-06-30, +51% (yfinance, adjusted).
  - The Atlantic 13F shows 121k VGNT shares on 2026-06-30 and none on 2026-09-30.

**Red team:**
1. 9M FCF ≈ 0 means the "8.5% FCF yield" is a forecast, not a record. A Q4 miss would also challenge the earnings quality.
2. The stock is down another ~40% since the spin, from $62 to $38. The market may be pricing in auto-production cuts, China price-downs, or an EV/ADAS content slowdown that the guide does not yet reflect.
3. Leverage is 2.0x net debt/EBITDA while buybacks continue.
4. Without EDS, the stranded costs have to be removed. The pro-forma EBITDA adds them back.

**What changes the verdict:** FY26 FCF ≥ $600M and a FY27 guide with adjusted EBITDA growth would upgrade it to SHORTLIST. A Q4 FCF miss or a FY27 EBITDA guide below $2.3B would downgrade it to PASS.

**Overlap:** no direct overlap with Hooman's holdings. It adds US auto-cyclical exposure.

### 2) Weatherford International (WFRD) — full depth

**Business.** Oilfield services and equipment: drilling and evaluation, well construction and completions, production and intervention. About 79% of revenue is international.

**Ticker traps:** the old ticker was WFT (before the 2019 Chapter 11). The company is redomesticating from Ireland to Delaware, effective in Q4-26.

**Valuation (USD; VERIFIED from the Q3-26 10-Q and release unless labeled):**
- **Shares and market cap:** 72,470,284 shares at 2026-10-15, up after the NCS Multistage stock-and-cash deal. Market cap is $5,672M.
- **Net debt:**
  - Total debt is $1,480M and cash is $1,198M (including $37M restricted), so net debt is **$282M**.
  - Operating leases of $148M are excluded. That is consistent with US GAAP EBITDA, which already bears the lease cost.
  - Minority interest is $36M.
- **EV:** $5,990M.
- **EBITDA and revenue:**
  - TTM adj. EBITDA (issuer) is **$1,001M**, so EV/EBITDA is **6.0x**.
  - TTM revenue is $4,689M (Q4-25 $1,289M + 9M-26 $3,400M), a margin of **21.3%**. Q3 alone was 22.2%.
  - XBRL TTM operating income is $582M.
- **P/E:** **14.0x** TTM on diluted EPS of $5.61, and **11.7x** forward on consensus of $6.70 (SECONDARY).
- **Free cash flow:**
  - Adjusted FCF is $601M (Q4-25 $222M + 9M-26 $379M), a yield of **10.6%**.
  - GAAP CFO of $771M less capex of $192M gives **$579M, a 10.2% yield**.
- **History:** FY2021–25 operating income was $116M, $412M, $820M, $938M and $756M. Net income went from −$450M to $431M. FY25 revenue was $4,918M vs $5,513M in FY24 (−11%), and the decline continued in 2026.
- **Price path (yfinance):** about $50 (early 2023) → $134 (2024-07-16) → $39 (2025-04-08) → $111 (2026-05-18) → $78. That is a 24%/yr 5-year CAGR, vs XLE at 22%.
- **Peers (SECONDARY, fwd P/E / EV/EBITDA):** SLB 15.7x / 11.1x, HAL 10.8x / 7.9x, BKR 17.3x / 12.3x. WFRD trades at about a 25–50% discount on EV/EBITDA.

**Quality:**
- **Returns:** pre-tax-ish ROIC is about 19% ($582M × 0.75 over equity of $1,956M + minority interest of $36M + net debt of $282M; ASSUMED tax rate).
- **Balance sheet:** it was transformed after 2021. The remaining $236M of 8.625% 2030 notes is being called. S&P rates it BB (positive), Moody's Ba2 (positive).
- **Shareholder returns:** $113M in 9M-26 (dividends of $0.275/qtr plus $54M of buybacks).
- **Negatives:**
  - Revenue has fallen two years running.
  - Q3 Middle East/North Africa/Asia revenue was −16% YoY (Iran conflict, end of a Saudi contract).
  - **Russia is 8–9% of revenue**, a sanctions and asset risk.
  - The largest Mexico customer (Pemex) is **14% of net receivables** and has a history of paying late (10-Q).

**Guest claims (short 04:13–08:28):**
- Bought ~$50 in 2023, ran to ~$130, fell to ~$40 → **VERIFIED by the price path**. The 13F first shows the position at the 2023-06-30 quarter-end (~$64 adjusted).
- "Now ~$110" → **REVISE**: $74.54 on the publish date and $78.26 now. The comment appears dated to around May 2026.
- "~$5B revenue" → **REVISE**: $4.69B TTM.
- "29–30% margins near SLB" → **REVISE**: 21–22% adjusted EBITDA.
- "~80% non-US" → **VERIFIED**: Q3 international revenue was $907M of $1,143M = 79%.
- Venezuela "0 → $100M → ~$300M" → **direction VERIFIED**. Management on the Q3 call: first revenue in Q3, "triple-digit revenues" possible in 2027, "perhaps close to prior peak" later. Source: [Motley Fool transcript, 2026-10-21](https://www.fool.com/earnings/call-transcripts/2026/10/21/weatherford-wfrd-q3-2026-earnings-call-transcript/) (SECONDARY). The $300M figure is **UNVERIFIED**.
- "Pemex ~15% of sales" → **UNVERIFIED** as a revenue share. Receivables concentration of 14% is VERIFIED.
- "Possible takeout by SLB/HAL" → **ASSUMED** speculation.

**Red team:**
1. An oil-capex down-cycle is already under way in the Middle East and North America.
2. The Q4 guide is revenue of $1.28–1.33B and adj. EBITDA of $270–290M ("modestly down" margin). That relies on NCS, Venezuela startup and lumpy product deliveries.
3. Possible forced exit from Russia.
4. A history of value destruction before 2020. Management is new and has been in place since 2021.

**Overlap:** none direct. It fits Hooman's "energy underinvestment" conviction, and partly overlaps his Canadian E&P and CGY energy exposure (oil-capex beta).

### 3) Kirby Corporation (KEX) — standard depth

**Business.** The largest US inland tank-barge operator (petrochemicals and refined products), with some coastal marine. Its Distribution & Services segment covers engines, transmissions, oilfield equipment and power-generation packages, including behind-the-meter and backup power for data centers.

**Valuation (USD; VERIFIED, XBRL TTM to 2026-09-30):**
- **Market cap:** $7,122M (52.0M shares at 2026-11-05, vs 54.2M a year earlier).
- **Net debt:** debt of $1,071.8M less cash of $38.3M = **$1,033.5M**. Operating leases of $180M are excluded (US GAAP).
- **EV:** $8,155M.
- **EBITDA:** **$815.5M** (operating income $510.6M + D&A $278.0M, plus other items), so EV/EBITDA is **10.0x**.
- **P/E:** **19.7x** TTM on diluted EPS of $6.95; **16.0x** forward on consensus of $8.57 (SECONDARY).
- **Free cash flow:** CFO $625.6M less capex $236.3M = $389.3M, a yield of **5.5%**. Buybacks were $325.8M.
- **History, FY2020–25:**
  - Revenue went from $2,171M to $3,364M (9.2%/yr).
  - Operating income went from −$421M to $496M (2020–21 losses include impairments).
  - EPS went from −$4.55 to $6.33.
  - The 5-year price CAGR is 20%/yr.
- **Peer (SECONDARY):** MATX trades at 10.9x fwd P/E and 8.5x EV/EBITDA, so KEX is at a premium.

**Quality:**
- **Fleet:** 1,105 inland tank barges (24.5M barrels, average age 17.8 years), about **28%** of the industry, plus 266 inland towboats (FY25 10-K).
- **Margins:** Q3-26 marine operating margin was 20%; D&S was 12%.
- **Returns:** after-tax ROIC is about 8.7% (ASSUMED 24% tax). That is modest, but rising as rates firm.
- **Growth from acquisitions:** it is buying fleet at a premium, e.g., 9 towboats + 14 barges + Rockport fleeting for $115M (closing Q4).

**Guest claims (short 08:28–10:33):**
- ~1,100 barges, ~28% share → **VERIFIED**.
- "~300 towboats" → **REVISE**: 266.
- "98%+ utilization" → **REVISE**: inland was in the low-90%s in Q3-26 (coastal high-90%s).
- "Day rates ~40% below new-build parity; ~$4–5M per barge" → **SECONDARY**. A third party cites Kirby's COO on the Q4-25 call: about $4.5M per 30k-barrel barge, and rates need a 40%+ increase ([Ameritank](https://www.ameritank.co/post/barge-fleeting-storage-houston-ship-channel-2026)). Not checked against the call transcript itself.
- Q3 term renewals were up only **low single digits**, so parity is far off.
- "Marine ~75% of earnings" → **REVISE**: about 70% of Q3 segment operating income ($111.9M marine vs $48.4M D&S).
- Data-center power as a "free option" → **VERIFIED direction**. The Q3 release cites strong power-generation orders driven by data-center and behind-the-meter demand; power generation is about 46% of D&S revenue and +8%.
- The VoltaGrid relationship → **UNVERIFIED** in Kirby filings.

**Red team:**
- At 10x EBITDA and 16x forward EPS, the low-90% utilization and low-single-digit renewals already look priced in.
- Gulf Coast petrochemical weakness is a risk.
- D&S oil & gas is shifting to e-frac, so revenue is down there.

**Overlap:** none direct. The data-center power theme overlaps partly with GEV.

### 4) Dentsply Sirona (XRAY) — standard depth

**Business.** Dental consumables, implants, orthodontics (Byte was shut down; the SureSmile/aligner exposure remains) and dental capital equipment (CEREC, imaging).

**Valuation (USD; VERIFIED, Q3-26 10-Q and releases):**
- **Market cap:** $1,605M (198,153,678 shares at 2026-10-23).
- **Net debt:** debt carrying value of $2,200M less cash of $195M = **$2,005M**. About $87M of non-current leases is excluded.
- **EV:** $3,610M.
- **Adj. EBITDA:**
  - TTM is **$600M** ($135M + $129M + $190M + $146M), so EV/EBITDA is **6.0x**.
  - Q3 included a one-time inventory benefit of $39M. On the underlying **$561M**, EV/EBITDA is **6.4x**.
  - Net debt / adj. EBITDA is **3.3–3.6x**.
- **P/E:**
  - TTM adj. EPS of $1.35 gives 6.0x.
  - The FY26 guide is $1.20–1.30 (cut from $1.40–1.50, excluding a $0.17 tariff refund), giving 6.5x.
  - Consensus of $1.22 gives 6.6x (SECONDARY).
  - GAAP shows a net loss of −$121M TTM.
- **Free cash flow:** CFO $272M less capex $169M = **$103M** TTM, a 6.4% yield. FY24 was $281M; FY20 CFO was $649M.
- **History:**
  - Revenue went from $4,231M (2021) to $3,680M (2025), and TTM is $3,575M.
  - The price went from about $64 in 2021 to $8.10 (−29%/yr over 5 years).
- **Peers (SECONDARY):** Henry Schein 14.1x fwd P/E / 13.4x EV/EBITDA; Align 12.6x / 10.3x; Enovis 8.1x fwd P/E.

**Quality:**
- **Low, with balance-sheet stress:**
  - Covenant amendment ([8-K 2026-10-09](https://www.sec.gov/Archives/edgar/data/818479/000081847926000278/xray-20261008.htm)): higher leverage maximums and EBITDA add-backs for Q3–Q4-26, plus temporary limits on liens, subsidiary debt and restricted payments.
  - Note coupons step up at leverage thresholds.
  - The dividend was **eliminated** with the FY25 results in Feb 2026 ([8-K/release](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm); SECONDARY coverage at [StockTitan](https://www.stocktitan.net/sec-filings/XRAY/8-k-dentsply-sirona-inc-reports-material-event-10a85aba578c.html)).
  - The Chief Accounting Officer resigned on 2026-12-04 (no disagreement stated); the CFO is interim PAO ([8-K](https://www.sec.gov/Archives/edgar/data/818479/000114036126047041/ef20087105_8k.htm)).
- **Litigation:** securities class actions and derivative suits over Byte.
- **Restructuring:** CEO Dan Scavilla's "Return-to-Growth" plan targets about $120M of savings.

**Guest claims (short 10:35–13:10):**
- Bought ~$10–10.50, now ~$8.50 → **VERIFIED direction**.
  - Atlantic's 13F first shows XRAY at the 2026-03-31 quarter-end ($11.60) and added heavily in Q2 (610k → 2,203k shares).
  - The price was $9.38 on the publish date and is $8.10 now.
- Byte ~$1B write-off and debt remaining → **VERIFIED in substance** (Byte exited; intangible life shortened; leverage 3.3x+).
- "Path to ~2x debt/EBITDA" and "CMD with 3-year plan by March" → **UNVERIFIED**.
- "Possible tax-loss selling" → **ASSUMED**. Plausible, given the stock is at a 52-week low on 2026-12-04.

**Red team:**
- Sales are still shrinking (−7.6% in Q3) while the guide has been cut.
- FCF of about $100M a year does not de-lever $2B of net debt quickly.
- Any further EBITDA miss tests the amended covenants. An equity raise or asset sales would be the risk.
- A cheap multiple on falling EBITDA is the classic value trap.

**Overlap:** none. Hooman's VHT gives indirect healthcare exposure only.

### 5) Elis SA (ELIS.PA) — full depth (EUR)

**Business.** Europe and Latin America's leading rental-and-laundry service for flat linen, workwear, hygiene and well-being products. It operates in **31 countries** (VERIFIED, H1-26 report) on multi-year service contracts. Its US counterparts are Cintas and UniFirst.

**Ticker traps:**
- The Paris listing is **ELIS.PA**. "ELS" in the US is Equity LifeStyle, which is unrelated.
- The ASR transcript renders the name as "Ellis".
- There is an OTC ADR/ordinary line in the US, but use Paris.

**Valuation (EUR; VERIFIED from issuer reports unless labeled):**
- **Price:** €24.72 (yfinance, 2026-12-03).
- **Shares:**
  - Registered capital was **€238,313,588** on 2026-10-28 (Q3 release). That is 238.3M shares at €1 par; ASSUMED, consistent with the 232,848,588 shares at 2026-06-30 in the H1 report table.
  - Treasury shares were **18.3M** on 2026-07-28 after the €500M buyback (17.8M bought at €26.25 average).
  - Basic shares outstanding ≈ **220.0M** (ASSUMED: treasury may since have been used for OCEANE deliveries).
  - Diluted weighted H1 shares were 250.1M, including the 2029 OCEANE convertible (up to about 23.8M shares; soft call possible from Oct-2026).
- **Market cap:** basic €5,439M; diluted €6,182M.
- **Net financial debt (ex-IFRS 16):**
  - **€3,670.3M** at 2026-06-30, including the €367.1M convertible. The H1 figure is seasonally high: it was €3,020.2M at Dec-25, before the buyback.
  - Lease liabilities are **€699.9M** (€556.1M + €143.8M).
- **Lease-consistent EV (IFRS 16 EBITDA ↔ EV including leases):**
  - Basic: €5,439M + €3,670M + €700M = **€9,809M**.
  - Diluted: €6,182M + (€3,670M − €367M convertible) + €700M = **€10,186M**.
- **Adj. EBITDA (IFRS 16):**
  - TTM = FY25 €1,700.1M + H1-26 €853.8M − H1-25 €813.8M = **€1,740.1M**.
  - EV/EBITDA is **5.6x** basic and **5.9x** diluted.
  - Pre-IFRS 16 (EBITDA less about €185M of lease payments, ASSUMED from FY25 lease payments of €177.9M) vs EV ex-leases gives **6.1x**.
- **P/E:**
  - Headline diluted EPS was €1.85 in FY25 and €0.89 in H1-26 (+5.1%), so TTM ≈ **€1.89** (ASSUMED derivation).
  - That gives **13.1x** TTM, and **11.4x** forward on consensus of €2.17 (SECONDARY).
  - "Headline" EPS excludes PPA amortization, IFRS 2 charges and non-recurring items. GAAP net income was €366.6M in FY25 (+8.6%).
- **Free cash flow:**
  - Elis's FCF is after net capex, leases, interest and tax: **€358.6M** in FY25 (+3.5%).
  - The yield is **6.6%** basic and **5.8%** diluted.
  - H1-26 FCF was −€30.1M (seasonal; net capex was 19.5% of revenue, expected to be ~18% for the full year).
- **Growth:**
  - Revenue was €4,796.8M in FY25 (+4.9%; +3.8% organic). Q3-26 revenue was €1,323.9M (+6.1%; +3.5% organic). TTM ≈ €4,987M (ASSUMED derivation).
  - The 5-year price CAGR is 14.2% (€12.72 → €24.72, adjusted, yfinance).
- **Peers (SECONDARY, yfinance 2026-12-04):**
  - Cintas: 36.1x fwd P/E, 29.2x EV/EBITDA.
  - UniFirst: 21.6x / 10.7x.
  - Elis is at ~0.2x Cintas and ~0.55x UniFirst on EV/EBITDA.

**Quality:**
- **Margins and returns:**
  - FY25 adj. EBITDA margin was **35.4%** (+20bp); H1-26 was 34.7%.
  - Adj. EBIT margin was 16.0%.
  - **Pre-tax ROCE was 14.7%** in FY25 (14.5% in FY24), as defined by the issuer.
- **Leverage:** 2.09x at June-26 (an all-time-low 1.75x at Dec-25, then the buyback). The outlook targets about −0.1x by Dec-26.
- **Shareholders:** the largest is Brazil's BWSA (Kaon), with 18.4% of capital and 23.3% of exercisable votes. CPPIB holds 9.1%.
- **Negatives:**
  - The Mexico federal health-system tender cut volumes.
  - German and UK minimum-wage pressure.
  - Capex-heavy (linen is depreciated over about 2–3 years).
- **2026 outlook (confirmed 2026-10-28):** FCF growth mid-single-digit; diluted headline EPS growth high-single-digit.

**Guest claims (full 32:22–34:01):**
- "Europe's largest" linen/workwear rental → **VERIFIED in substance** (issuer describes itself as a "global leader in circular services"; 31 countries).
- "5–6x EBITDA" → **VERIFIED**: 5.6–5.9x lease-consistent, 6.1x pre-IFRS 16.
- "~10x earnings" → **REVISE**: 13.1x TTM / 11.4x fwd headline.
- "~10% FCF yield" → **REVISE**: 5.8–6.6% on issuer FCF. Roughly 10% only on a pre-growth-capex basis (ASSUMED).
- "US peers at ~3x the multiples" → **REVISE**: Cintas about 5x, UniFirst about 1.8x.
- "~400k customers; ~98% retention; 1–3-year contracts" → **UNVERIFIED** (not in the reports read).
- "Expects ~25% compounding" → **ASSUMED** forecast. FY26 guidance implies high-single-digit headline EPS growth, so 25% would need multiple re-rating.
- "Activism: urging buybacks instead of large M&A" → consistent with the €500M 2026 buyback (VERIFIED). Atlantic's role in it is **UNVERIFIED**.
- Atlantic owns Elis, per the guest and Atlantic's Capitalize-for-Kids [release (2026-11-19)](https://markets.ft.com/data/announce/detail?dockey=600-202611191606PR_NEWS_USPRX____NE03135-1). Elis is not in the 13F, which covers US securities only.

**Red team:**
1. European weakness hurts hospitality and industrial volumes.
2. Wage inflation could outrun price escalators.
3. Mexico.
4. FCF conversion is structurally lower than EBITDA suggests: capex is about 18–19% of sales and leases about 4%. On FCF yield, Elis is good, not screamingly cheap.
5. OCEANE dilution of about 24M shares if the convertible is called rather than redeemed.
6. A controlling-type shareholder (BWSA, 23% of votes).

**Overlap:** none direct. It is EUR exposure, which helps Hooman's USD-hedge thesis. But it adds to the developed-ex-US sleeve, which the portfolio charter shows as overweight (52% vs a 25% target). Size accordingly.

---

## Guest track record — Alex Roepers / Atlantic Investment Management

### Credentials

- **Firm:** Atlantic Investment Management, Inc. Founded **1988** by Roepers, who is President and CIO. New York.
- **SEC 13F filer:** **CIK 1063296**, with 118 13F filings since 2001 ([EDGAR](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001063296&type=13F)). VERIFIED.
- **AUM:** Form ADV discretionary AUM of about **$384M** as of 2026-02-28, in private funds (SECONDARY via [Radient ADV summary](https://radientanalytics.com/firm/adv/atlantic-investment-management-inc-137698)).
  - The latest US 13F book is about **$180M** across 11 names (2026-09-30, filed 2026-11-16, acc. 0001493152-26-052375). VERIFIED.
  - The 13F book shrank from $381M (2018-12) to ~$180M. That reflects outflows and/or performance; the split is unknown.
- **Long-run fund return:** the claim of "Cambrian fund ~16%/yr net 1992–2017 vs S&P ~10%" is **UNVERIFIED** (only a [Grokipedia](https://grokipedia.com/page/atlantic_investment_management) mention; no audited figures found).
- **Style:** concentrated (~10 names per region), mid-cap industrials, "constructive activism" without board seats or proxy fights ([Acquirer's Multiple S08E09](https://acquirersmultiple.com/2026/03/value-after-hours-s08-e09-alexander-roepers-on-constructive-activism-and-concentrated-value-in-kex-axta-and-fls/)). He trades around positions actively.

### Conflicts

- **All five picks are Atlantic holdings.** At 2026-09-30 the 13F shows APTV 18%, KEX 17%, WFRD 13% and XRAY 10%. Elis is held in the non-US funds.
- Roepers is not a director or insider of these companies.
- He does run public "activist" campaigns, so media appearances can serve the campaign.

### Dated public recommendations

Returns are total-return proxies (yfinance adjusted) from the recommendation-date close to the latest close, with equal weights (illustrative). VERIFIED by `picks_ret.py`.

| Date | Venue | Pick | Return | Benchmark | Excess |
|---|---|---|---:|---:|---:|
| 2024-05-15 | London Value Investor Conference ([agenda](https://www.valueinvest.com/london/lvic-2024/); quote "6x EV/EBITDA… 50–60% upside" [LinkedIn](https://www.linkedin.com/posts/investorconferences_alex-roepers-interview-london-value-investor-activity-7232007341515116544-uZXu)) | WFRD $120.89 → $78.26 | **−35.3%** | SPY +41.5% (XLE +44.7%) | **−77pp** |
| ~2026-03-13 (episode dated Mar-2026; date ASSUMED) | Acquirer's Multiple podcast S08E09 | KEX $124.95 → $136.96 | +9.6% | SPY +10.8% | −1pp |
| same | same | FLS $73.63 → $85.89 | +16.6% | SPY +10.8% | +6pp |
| same | same (AXTA discussed as *already exited* Jan–Feb 2026; not scored as a recommendation) | AXTA | (+42.0%) | | |
| 2026-11-19 | Capitalize for Kids 2026 ([release](https://au.marketscreener.com/news/atlantic-investment-management-presents-at-2026-capitalize-for-kids-investors-conference-ce785ed3d989f026)) | KEX / ELIS.PA / Niterra 5334.T | +9.2% / +4.8% / +6.8% | SPY +1.7% / EZU +1.6% / EWJ +4.3% | too recent (+7 / +3 / +3pp) |

- **Scored picks** (excluding the AXTA exit and the two-week-old ones): 1 of 3 beat the benchmark. Equal-weight excess was about **−24pp**, dominated by the WFRD-at-the-top call. The firm's own 13F shows it trimmed WFRD (293k → 243k shares in Q2-24), which partly mitigated the loss.

### 13F holding-episode test (Q4-2018 to Q3-2026)

**Method:**
- Every continuous holding run reaching ≥9% of the 13F book (40 scorable runs).
- Entry = adjusted close on the first quarter-end held. Exit = the first quarter-end absent, or the latest close if still held.
- Compared against SPY over identical dates. VERIFIED by `f13ret.py`.
- APTV is spin-adjusted (+⅓ VGNT at $45.21).
- GTLS uses 13F-implied prices: $144.34 on 2024-06-30 → $200.15 on 2025-09-30, +38.7% vs SPY +24.3%. Baker Hughes then paid $210 cash on 2026-07-16 ([edgar.tools](https://app.edgar.tools/news/0f877221b9e95ef7), SECONDARY).
- Seven runs in acquired or delisted names (W.R. Grace, Univar, WestRock, Berry, CommScope, AXL/Dauch) could not be priced and are excluded. Several were takeovers, so excluding them likely *understates* the record.

**Result:**
- **16 of 40 runs beat SPY.** Mean excess was **−13.0pp** per run; median **−2.4pp**.
- Since 2023 the numbers are 8 of 18, mean −13.4pp, median −2.6pp.
- **Big wins:** Flowserve +56pp, Ralph Lauren +62pp, PVH/ABM/Oshkosh (current) +27–28pp, Chart +14pp.
- **Big losses:** DXC −105pp, O-I Glass −78pp, Huntsman −70pp, Terex −66pp, Capri −55pp.
- **Current picks:** APTV −62pp (entry Q2-24 $70.42), WFRD −49pp (entry Q2-23), XRAY −43pp, KEX +17pp.

**Caveats:** quarter-end proxies ignore his active intra-quarter trading. 13F covers only the US long book. Fees and the non-US funds are not captured.

### Judgment (ASSUMED)

- He is a disciplined, transparent deep-value industrial investor with real 35-year longevity, and his valuation claims are directionally right. On APTV and Elis, the multiple claims check out or he was conservative.
- But he often rounds operating figures up. Examples: WFRD margins and revenue, Kirby utilization, and the Elis FCF yield.
- His measurable US public record over 2019–26 lags SPY in the typical holding run.
- **Treat his picks as idea generation, not as a signal.**

---

## Sources (full URLs; as-of dates in text)

- **Aptiv:**
  - [Q3-26 10-Q](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000075/aptv-20260930.htm) (2026-11-03)
  - [Q3-26 earnings 8-K/Ex-99.1](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000071/aptv-20261103.htm) (2026-11-03)
  - [FY25 10-K](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000009/aptv-20251231.htm) (2026-02-06)
  - [Q1-26 10-Q](https://www.sec.gov/Archives/edgar/data/1521332/000152133226000048/aptv-20260331.htm)
  - [Kevin Clark Form 4](https://www.sec.gov/Archives/edgar/data/1248750/000119312526088110/xslF345X05/ownership.xml)
- **Weatherford:**
  - [Q3-26 10-Q](https://www.sec.gov/Archives/edgar/data/1603923/000160392326000122/wfrd-20260930.htm) (2026-10-21)
  - [Q3-26 earnings 8-K](https://www.sec.gov/Archives/edgar/data/1603923/000160392326000117/wft-20261020.htm) (2026-10-20)
  - [FY25 10-K](https://www.sec.gov/Archives/edgar/data/1603923/000160392326000014/wfrd-20251231.htm)
  - [Q3-26 call transcript (Motley Fool)](https://www.fool.com/earnings/call-transcripts/2026/10/21/weatherford-wfrd-q3-2026-earnings-call-transcript/)
- **Kirby:**
  - [Q3-26 10-Q](https://www.sec.gov/Archives/edgar/data/56047/000119312526451723/kex-20260930.htm) (2026-11-06)
  - [Q3-26 earnings 8-K](https://www.sec.gov/Archives/edgar/data/56047/000119312526436155/kex-20261028.htm) (2026-10-28)
  - [FY25 10-K](https://www.sec.gov/Archives/edgar/data/56047/000119312526054016/kex-20251231.htm)
  - [Ameritank (newbuild cost, SECONDARY)](https://www.ameritank.co/post/barge-fleeting-storage-houston-ship-channel-2026)
- **Dentsply Sirona:**
  - [Q3-26 10-Q](https://www.sec.gov/Archives/edgar/data/818479/000081847926000287/xray-20260930.htm) (2026-11-05)
  - [Q3-26 earnings 8-K](https://www.sec.gov/Archives/edgar/data/818479/000081847926000285/xray-20261105.htm)
  - [Covenant 8-K](https://www.sec.gov/Archives/edgar/data/818479/000081847926000278/xray-20261008.htm) (2026-10-09)
  - [CAO 8-K](https://www.sec.gov/Archives/edgar/data/818479/000114036126047041/ef20087105_8k.htm) (2026-12-04)
  - [FY25 10-K](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm)
  - [Dividend elimination coverage](https://www.stocktitan.net/sec-filings/XRAY/8-k-dentsply-sirona-inc-reports-material-event-10a85aba578c.html)
- **Elis:**
  - [FY25 results](https://fr.elis.com/sites/fr.elis.com/files/2026/03/11/20260311%20-%20Elis%20-%20Full-year%202025%20results.pdf) (2026-03-11)
  - [H1-26 press release](https://fr.elis.com/sites/fr.elis.com/files/2026/07/29/Elis%20-%20H1%202026%20results%20-%20Press%20release.pdf) (2026-07-29)
  - [H1-26 half-year financial report](https://fr.elis.com/sites/fr.elis.com/files/2026/07/30/Elis%20-%202026%20half-year%20financial%20report.pdf)
  - [Q3-26 revenue](https://fr.elis.com/sites/fr.elis.com/files/2026/10/28/Elis%20-%20Q3%202026%20revenue.pdf) (2026-10-28)
- **Versigent:** VGNT prices via yfinance; spin terms from the Aptiv Q3-26 10-Q (above).
- **Atlantic Investment Management:**
  - [13F filings, CIK 1063296](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001063296&type=13F)
  - [Submissions JSON](https://data.sec.gov/submissions/CIK0001063296.json)
  - [Valuesider 13F mirror (SECONDARY)](https://valuesider.com/guru/alex-roepers-atlantic-investment-management/portfolio/2025/3)
  - [Radient Form ADV summary](https://radientanalytics.com/firm/adv/atlantic-investment-management-inc-137698)
  - [Acquirer's Multiple S08E09](https://acquirersmultiple.com/2026/03/value-after-hours-s08-e09-alexander-roepers-on-constructive-activism-and-concentrated-value-in-kex-axta-and-fls/)
  - [Capitalize for Kids 2026 release](https://markets.ft.com/data/announce/detail?dockey=600-202611191606PR_NEWS_USPRX____NE03135-1)
  - [LVIC 2024 agenda](https://www.valueinvest.com/london/lvic-2024/)
  - [LVIC 2024 Roepers interview quote](https://www.linkedin.com/posts/investorconferences_alex-roepers-interview-london-value-investor-activity-7232007341515116544-uZXu)
  - [Chart/Baker Hughes close](https://app.edgar.tools/news/0f877221b9e95ef7)
- **Prices and consensus (yfinance, SECONDARY for consensus):**
  - [APTV](https://finance.yahoo.com/quote/APTV), [WFRD](https://finance.yahoo.com/quote/WFRD), [KEX](https://finance.yahoo.com/quote/KEX), [XRAY](https://finance.yahoo.com/quote/XRAY), [ELIS.PA](https://finance.yahoo.com/quote/ELIS.PA), [VGNT](https://finance.yahoo.com/quote/VGNT)
  - Benchmarks: [SPY](https://finance.yahoo.com/quote/SPY), XLE, EZU, EWJ
  - Peers: CTAS, UNF, TEL, APH, SLB, HAL, BKR, HSIC, ALGN, MATX
- **Transcripts (ASR):** `data/transcripts/aCyj46oR_kg.txt`, `data/transcripts/FXR4AE8ob8Q.txt`. YouTube: https://www.youtube.com/watch?v=aCyj46oR_kg and https://www.youtube.com/watch?v=FXR4AE8ob8Q
