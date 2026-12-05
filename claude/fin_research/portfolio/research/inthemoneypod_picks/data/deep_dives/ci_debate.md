# Deep dive: CI debate, Kevin McSweeney (Canada) vs Matthew Strauss (the world)

**Episode:** "The Great Investment Showdown: Canada vs. The World", In the Money with Amber Kanwar.
- Video: H8yMnDGlO5s, https://www.youtube.com/watch?v=H8yMnDGlO5s
- Published 2026-10-27; recorded in Vancouver.
- **Sponsor: CI Global Asset Management.** Both guests are CI co-heads of equities. Read every call as sponsored content.

**Basis:** research only; NOT financial advice; no trades. Written 2026-12-05 under `data/DEEP_DIVE_SPEC.md`.

**Inputs:**
- Extraction: `data/picks/batch6.md` (Pair B)
- ASR transcript: `data/transcripts/H8yMnDGlO5s.txt`

**Working files** are in `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/ci_debate/`:
- `pull_yf.py` produces `yf_raw_latest.json`.
- `dump.py` prints TTM statement summaries.
- `track_record.py` produces `track_prices.csv` and `track_record.json`.
- `raw/*.txt` holds primary-filing text; line 1 of each file is its source URL.
- `CHECKPOINT.md` holds working notes.

**Price dates:** yfinance closes as of 2026-12-04 for TSX and B3 listings and 2026-12-03 for US/EU listings. These are SECONDARY.

**Label key:**
- VERIFIED: taken from the issuer's primary release in `raw/`.
- SECONDARY: from yfinance or the press.
- ASSUMED: my own arithmetic or judgment.

Each company uses one currency throughout its section.

**Investor context (from the spec):**
- Hooman is a Canadian citizen living in California.
- Adobe is about 57% of his net worth.
- Holdings that matter for overlap: NVDA, LRCX, ANET (AI hardware), CGY.TO, IEMG (his EM vehicle) and JQUA.
- His developed-ex-US sleeve was already flagged as overweight.

---

## Comparison

| Company (ticker) | Price (date) | Valuation screen (one currency) | Quality | Guest-claim check | Verdict + gate |
|---|---|---|---|---|---|
| Celestica (CLS.TO / CLS) | US$230.19 (12-03); C$291.99 | EV ≈ US$25.9B. ≈15× TTM EBITDA; ≈23× TTM adj EPS; **10.7× FY27 guided adj EPS ($21.50)**. FCF yield ≈1.6% on FY26 guide. | High return on capital (adj ROIC 64.7% in Q3), but 3 customers ≈66% of revenue and the FY26 FCF guide was cut | "15× one year out, below Royal Bank": **VERIFIED-ish**, ≈12.9× FY27 guide at the 10/27 price vs RY ≈15× forward. "Margin tripled": REVISE (8.5% adj op margin; exact base not checked) | **WATCH** (Cheap on guidance × High, but the forecast is the whole thesis). Gate: Q4 print (late Jan 2027) reaffirms FY27 ≥$21.50 adj EPS **and** price ≤US$258 (≤12× FY27). Overlaps heavily with NVDA/ANET/LRCX AI-capex exposure |
| Keyera (KEY.TO) | C$55.60 | EV ≈ C$24.4B, ≈10.8× pro forma EBITDA; ≈16.5× Q3 run-rate distributable cash flow; 4.0% yield; TTM FCF negative | Medium-High. Fee-based midstream, but leverage 3.6× vs a 2.5–3.0× target and 28% dilution from the Plains deal | "Volume-sensitive, preferred": VERIFIED as positioning; the synergy and EBITDA-per-share growth targets are ASSUMED forecasts | **WATCH** (Fair × Medium-High). Gate: ≤C$50 (≈10× pro forma EBITDA) or net debt/EBITDA ≤3.2× |
| TC Energy (TRP.TO) | C$95.47 | EV ≈ C$171B, ≈14.4× 2026E comparable EBITDA; ≈24× forward P/E; 3.7% yield | High. 98% of EBITDA regulated or take-or-pay | "Attractive after pullback": VERIFIED at the time (−10% from the July high on 10/27); now +8% and near its 52-week high | **WATCH** (Fair-Expensive × High). Gate: ≤C$85 (≈13× EBITDA, ≥4.1% yield) |
| Capital Power (CPX.TO) | C$82.84 | **Under a C$85.00 cash takeover** (Apollo + CPP Investments, announced 2026-12-03; EV ≈ C$21B ≈ 12.6× 2026 EBITDA midpoint) | Medium-High. About 75% of 2026 EBITDA contracted | "Hyperscaler PPAs will re-rate it toward infrastructure": **VERIFIED by outcome** (Meta 250MW deal, then the takeover; +32.9% since the episode) | **PASS** (merger-arb only: 2.6% gross spread to C$85, close expected 2H27) |
| TransAlta (TA.TO) | C$20.76 | EV ≈ C$10.7B, ≈10.7× 2026 EBITDA guide; FCF-guide yield ≈6.1%; ≈33× forward P/E (SECONDARY) | Medium-Low. Merchant Alberta exposure, 4.1× leverage, 9M EBITDA down y/y | Data-centre re-rating: **UNVERIFIED**. Only a Feb-2026 MOU with CPP/Brookfield (230MW initial); no definitive PPA | **SPECIAL SITUATION** (Fair × Medium-Low). Gate: a signed definitive Boreal Hub PPA |
| Stantec (STN.TO) | C$131.13 | EV ≈ C$16.1B, ≈12.6× TTM adj EBITDA; 21.6× TTM adj EPS (27.8× GAAP); ≈18.8× forward | High. Organic growth 5.3%, record 20.2% Q3 margin, backlog +11.6% | "Not off the mat after the AI scare": REVISE. +32% since the episode on a Q3 beat and raised guidance | **WATCH** (Fair × High). Gate: ≤C$115 (≈19× TTM adj EPS) |
| WSP Global (WSP.TO) | C$206.32 | EV ≈ C$34.5B, ≈11.5× TTM adj EBITDA; 18.9× TTM adj EPS (28× GAAP); ≈15.9× forward; FCF yield 5.1% | High. Backlog C$20.3B, organic growth 5.1%, leverage 2.2× | "Not off the mat": VERIFIED (−14% over 1 year, though +12.9% since the episode) | **WATCH**, the closest Canadian name to SHORTLIST (Fair-Cheap × High). Gate: ≤C$190 (≈17× TTM adj EPS, FCF yield ≥5.5%) |
| Société Générale (GLE.PA) | €68.45 | **P/TBV 0.90**, P/NAV 0.80, ≈7.8× annualized 9M EPS, ≈7.3× forward | Medium. 9M ROTE 12.3% (target ~11%), CET1 13.4%; a turnaround | "French banks below 1× book": **VERIFIED** (P/NAV 0.80); "turnaround": VERIFIED (ROTE above target) | **WATCH** (Cheap × Medium). Gate: FY26 ROTE ≥11.5% and CET1 ≥13% at P/TBV ≤0.9, **and only as a swap** inside the overweight developed-ex-US sleeve |
| UniCredit (UCG.MI) | €78.25 | **P/TBV 1.80**, ≈8.8× forward (SECONDARY), ≈7.8× FY28 ambition; distributes 80% of profit | High. 9M RoTE 24.3%, CET1 15.0% | "Almost double SocGen's multiple, still cheaper than Canadian/US banks": **VERIFIED** (1.80 vs 0.90 P/TBV; RY 2.79× book) | **WATCH** (Cheap × High; open question on Commerzbank control and dilution). Gate: Commerzbank settlement terms plus FY26 results (Feb 2027) confirm >€11.5B net profit; swap-only for the sleeve |
| Alibaba (BABA / 9988.HK) | US$87.26 | Net cash ≈ RMB230B, EV ≈ RMB1.19T. ≈10× annualized 6M adj EBITA; ≈17.6× annualized 6M non-GAAP EPS (vs a 9.3× consensus forward P/E, SECONDARY); 6M FCF −RMB79B | Medium. Cloud +49% but AI capex is burning cash; VIE structure; EU fine | "Full-stack China AI": VERIFIED (cloud +49%, adj EBITA +260%); e-commerce drag: VERIFIED (quick-commerce losses narrowing) | **SPECIAL SITUATION** (Fair × Medium). No direct add; IEMG already holds China internet. Gate: FCF turns positive |
| WEG (WEGE3.SA) | R$49.59 | EV ≈ R$206B, ≈20× TTM EBITDA; 33× trailing P/E, 27× forward; FCF yield 1.4% | High. ROIC 33.2%, 21.6% EBITDA margin, net cash | Mention resolved as WEG (ASSUMED). "Globally competitive": VERIFIED (US/Mexico/Colombia transformer plants, US data-centre generators) | **WATCH** (Expensive × High). Gate: ≤R$37 (≈20× forward EPS) |
| Argentine shale producer (likely **Vista Energy, VIST**) | US$50.95 | EV ≈ US$8.4B, ≈3.1× LTM adj EBITDA (≈2.5× 2027 guide at $80 Brent); 7.1× trailing / 4.4× forward P/E; TTM FCF yield ≈12% | Medium-High operator (68% EBITDA margin, 1.0× leverage), but Argentina risk and pure oil beta | Not named on air. Resolution is ASSUMED, high-probability VIST, because Strauss named VIST explicitly in his 2026-02-19 Pro Picks. "Discount for jurisdiction": VERIFIED | **SPECIAL SITUATION** (Cheap × Medium). −28.8% since the episode on Brent. Gate: hold off unless willing to size as an Argentina/oil option; 2027 EBITDA ≥$3B at Brent ≥$80 |
| Enbridge (ENB.TO), Canadian Natural (CNQ.TO), Cenovus (CVE.TO) | Reference only | ENB is carded in `stein.md` (dd-stein). CNQ is in `baldwin.md` (WATCH, gate ≤C$58). CVE is in `energy_gervais_currie.md` (WATCH, gate ≤C$33) | — | ENB "pullback": VERIFIED at the time (−14% from its July high on 10/27) | See those files |

**Net read (ASSUMED):**
- **McSweeney's Canadian list.** The cheapest high-quality names are WSP and CLS:
  - CLS is cheap only on guidance, and it would stack more AI-capex risk on Hooman's existing NVDA/ANET/LRCX.
  - CPX is no longer investable for upside because of the takeover.
- **Strauss's names.** UCG is the best quality-at-a-price idea in the episode, but it would land in a sleeve that is already overweight.
- **EM names vs IEMG.** BABA and WEG are largely available through IEMG, so direct positions mainly add concentration. VIST is the only EM name with exposure IEMG largely lacks: Argentina is not in MSCI EM (ASSUMED: MSCI classes Argentina as a standalone market).

---

## Company evidence

### 1. Celestica (CLS.TO / CLS), McSweeney's top idea. Currency: USD (reports in US$)

**Business and tickers**
- An electronics manufacturing services company that has become an AI data-centre hardware maker.
- Two segments:
  - CCS (Connectivity & Cloud Solutions): 800G/1.6T switches and hyperscaler compute; Q3 revenue $4.87B at an 8.9% margin.
  - ATS (Advanced Technology Solutions): A&D, industrial and health tech; Q3 revenue $0.96B at a 6.6% margin.
- Dual-listed: CLS.TO in C$ and CLS on NYSE in US$. Do not confuse it with the CLS ETF or Celsius (CELH).

**Valuation (VERIFIED from the Q3 press release `raw/cls_q3_2026.txt` dated 2026-10-26, unless marked)**
- Market cap: 126.1m shares × $230.19 ≈ **$29.0B**. The share count rose from 115.0m after an 11.1m-share offering on Aug 7, 2026 ($3.45B gross).
- Net cash: cash $3,961.3m minus borrowings $818.8m = **≈ $3.14B net cash**, excluding leases.
- EV: **≈ $25.9B**.
- EV/EBITDA: on yf TTM EBITDA of $1,714m (SECONDARY), about **15×**.
- P/E:
  - ≈23× TTM adj EPS of ≈$9.9 (ASSUMED: 9M $8.03 plus the Q4-25 run-rate).
  - **19.9× FY26 guided adj EPS ($11.55)**.
  - **10.7× FY27 guided adj EPS ($21.50, on $40B revenue and a 9.0% adj op margin)**.
  - 10.3× on the yf consensus $22.30 (SECONDARY).
- FCF: 9M $412.5m (operating cash flow $1,156.9m minus capex $744.4m). The FY26 FCF guide was cut from $600m to $460m for working capital, so the FCF yield is **≈1.6%**.
- Peers (yf forward P/E, SECONDARY): FLEX 9.4×, JBL 11.1×. CLS is priced in line with generic EMS on guided numbers, despite a much higher ROIC.
- Own history: 52-week range C$272.9–652.8. The stock is −35% over 1 year and −55% from its June 2 high of C$652.82.

**Quality**
- Adj ROIC was 64.7% in Q3 and 56.7% for 9M (VERIFIED).
- Revenue grew 83% and adj EPS 109% in Q3.
- **Red flags:**
  - The top 3 customers were ≈66% of Q3 revenue (investing.com 2026-11-25, SECONDARY).
  - The equity raise caused ~10% dilution.
  - The FCF guide was cut.
  - Results depend on hyperscaler capex timing.

**Guest claims**

| Claim | Check |
|---|---|
| "15× P/E one year out, below Royal Bank" (14:20) | At the 10/27 close of US$276.54, the price was 12.9× FY27 guidance. RY.TO trades at ≈15× forward (yf, SECONDARY). **VERIFIED.** |
| "Margin only eight… triple what it used to be" (24:36) | 8.5% adj op margin is VERIFIED. "Triple" is UNVERIFIED (the history was not rebuilt). |
| "Capital markets day next week" | It was held on 2026-10-27 (VERIFIED in the release). |
| Defence contracts | UNVERIFIED. |

**Red team**
- The stock fell 16% on 2026-11-20 in an AI selloff tied to reports of an Nvidia SEC probe. Bernstein cut its target from 495 to 340 (SECONDARY).
- The FY27 numbers are management forecasts, so they are ASSUMED. A single hyperscaler pause would break the 10.7× multiple.
- Since the episode the stock is **−24.8%** (C$388.33 → C$291.99).

**What changes the verdict**
- Upgrade toward SHORTLIST: the Q4 FY26 print reaffirms the FY27 guide and FCF turns toward ≥$1B run-rate.
- Downgrade to PASS: FY27 revenue guidance is cut, or top-customer share rises.

**Verdict: WATCH (Cheap on guidance × High).**
- Gate: ≤US$258 / ≤12× the reaffirmed FY27 adj EPS, after the late-January Q4 print.
- Overlap: this is the same AI-capex factor as NVDA, ANET and LRCX, so size it as part of that bucket, not as diversification.

### 2. Keyera (KEY.TO). Currency: C$

**Business:** Alberta NGL midstream (gathering and processing, fractionation, storage, marketing). The Canadian NGL business bought from Plains closed on 2026-05-12 for C$4.7B, and the remaining 50% of KAPS was bought for C$1.215B.

**Valuation (VERIFIED from `raw/key_q3_2026.txt` unless marked)**
- Market cap: 293.5m shares × 55.60 ≈ C$16.3B.
- Net debt C$8,120.2m (net debt/adj EBITDA 3.6×), giving EV ≈ C$24.4B.
- Pro forma EBITDA implied by that leverage ≈ C$2.26B, so EV/EBITDA ≈ **10.8×** (ASSUMED).
- Distributable cash flow per share: Q3 C$0.84 × 4 = C$3.36, so price/DCF ≈ **16.5×** (ASSUMED annualization).
- Dividend C$0.56/quarter, a **4.0%** yield.
- yf TTM operating cash flow 273 vs capex 854 (SECONDARY) means negative FCF in the acquisition year.
- P/E: trailing 66× is distorted by deal costs; forward 19× (yf, SECONDARY).

**Quality**
- Q3 adj EBITDA C$466m excluding Plains costs; 9M C$1,006.3m.
- Share count rose from 229.3m to 293.5m (**+28% dilution**) to fund the deal.
- Leverage is above the 2.5–3.0× target, and management guides a return to range by 2028.
- Operational issues: an Alberta EnviroFuels heat-exchanger outage and a Line 5 disruption.
- Targets (ASSUMED forecasts): fee-based adj EBITDA per share CAGR of 16–18% for 2025–27; ≈C$115m of synergies.

**Guest claim:** he prefers KEY because it is volume-sensitive (the Canadian basin growth thesis). Directionally VERIFIED by the Plains NGL scale-up; the per-share accretion is an ASSUMED forecast.

**Red team:** integration of a large deal, temporarily high leverage, refinery/AEF outages, and NGL price exposure in the marketing segment.

**Verdict: WATCH (Fair × Medium-High).**
- Gate: ≤C$50, or Q4/Q1 showing net debt/EBITDA ≤3.2× with synergies on track.
- Overlap: none direct (Hooman holds CGY.TO and no midstream).

### 3. TC Energy (TRP.TO). Currency: C$

**Business:** natural-gas pipelines in Canada, the US and Mexico, plus power (Bruce Power, nuclear). The liquids business was spun off as South Bow in 2024 (ticker trap: SOBO).

**Valuation (VERIFIED from `raw/trp_q3_2026.txt` plus yf balance sheet)**
- Guidance: 2026 comparable EBITDA C$11.8–12.0B; 2027 C$12.3–12.5B; 5–7% EBITDA CAGR for 2026–31.
- EV ≈ C$171B, built from:
  - market cap ≈ C$99.5B;
  - debt C$63.0B minus cash C$1.25B;
  - book non-controlling interests C$9.77B (ASSUMED treatment).
- EV/2026E EBITDA ≈ **14.4×**.
- Forward P/E ≈ 24× (yf, SECONDARY). Dividend C$0.8775/quarter, a **3.7%** yield.
- Peers (yf forward P/E, SECONDARY): ENB 22.2×, PPL 23.2×.

**Quality**
- 98% of EBITDA is regulated or take-or-pay (VERIFIED).
- Debt/EBITDA is below 4.75×.
- 9M comparable EPS C$2.88 vs C$2.53.

**Guest claim:** "Pretty attractive valuation after a pullback."
- At 10/27 the stock was C$88.27, −10.4% from the July 24 high of C$98.54 (track_record.py, SECONDARY), so **VERIFIED at the time**.
- It has since risen +8.2% to near its 52-week high, so the claim is **stale now**.

**Red team:** long-dated capex, regulated returns capped, and rate sensitivity.

**Verdict: WATCH (Fair-Expensive × High).** Gate: ≤C$85 (≈13× 2026E EBITDA, ≥4.1% yield).

### 4. Capital Power (CPX.TO). Currency: C$. Now a takeover target

**Business:** gas-fired and renewable power producer in Alberta and the US.

**Event (SECONDARY: Apollo, CPP Investments and Torys releases)**
- On 2026-12-03, Apollo Funds and CPP Investments agreed to acquire CPX for **C$85.00 cash per share**:
  - equity ≈ C$14B, EV ≈ C$21B;
  - a 23% premium to the 12/02 close and 33% to the 30-day VWAP.
- Approvals: 66⅔% of the shareholder vote (meeting expected Feb 2027) plus court and regulatory approvals.
- Expected close: **2H27**. Reverse termination fee C$576m.
- The buyer can walk, paying the fee, if two rating agencies cut CPX notes below investment grade within 60 days.

**Pre-deal valuation (VERIFIED from `raw/cpx_q3_2026.txt`)**
- 2026 guidance: adj EBITDA C$1,565–1,765m; AFFO C$890–1,010m.
- The deal EV of ≈C$21B is ≈12.6× the EBITDA midpoint (ASSUMED).
- About 75% of 2026 EBITDA is contracted. The Meta 250MW energy supply agreement was signed in July 2026.

**Guest claim:** a hyperscaler PPA would re-rate CPX toward an infrastructure multiple. **VERIFIED by outcome:** +32.9% since the episode (C$62.31 → C$82.84).

**Verdict: PASS for value purposes.**
- Upside is capped at C$85. The gross spread is 2.6% plus dividends over about 9–12 months, with deal-break and rating-trigger risk.
- This is merger arbitrage only, which is not Hooman's framework.

### 5. TransAlta (TA.TO; NYSE TAC). Currency: C$

**Business:** Alberta-heavy merchant power producer (gas, hydro, wind), plus Centralia (WA, coal) and recently acquired Colorado gas assets.

**Valuation (VERIFIED from `raw/ta_q3_2026.txt` unless marked)**
- 2026 guidance: adj EBITDA C$950–1,050m; FCF C$350–450m.
- Adjusted net debt C$4,121m (4.1×). Market cap C$6.57B (yf). EV ≈ C$10.7B, so ≈**10.7×** the guidance midpoint.
- FCF-guide yield ≈ **6.1%**.
- Forward P/E ≈ 33× (SECONDARY; earnings are noisy).

**Quality**
- 9M adj EBITDA C$759m vs C$857m: Alberta merchant prices are weak.
- Centralia Unit 2 is under a US DOE must-run order to Dec 12.

**Guest claim:** data-centre contracts would re-rate the stock.
- The Keephills site is now the "Boreal Technology Hub". There is a **memorandum of understanding (Feb 2026)** with CPP Investments and Brookfield for an initial ≈230MW PPA, potentially 1,000–1,600MW (marketscreener 2026-02-27; e2gold 2026-11-04; SECONDARY).
- **No definitive PPA was found, so the claim is UNVERIFIED.**
- The stock is +15.4% since the episode. Part of that is likely sympathy with CPX's takeover (ASSUMED).

**Red team:** merchant price exposure, coal and must-run regulatory noise, and leverage above 4×.

**Verdict: SPECIAL SITUATION (Fair × Medium-Low).** Gate: a signed, definitive Boreal Hub PPA with disclosed economics.

### 6. Stantec (STN.TO; NYSE STN). Currency: C$

**Business:** engineering and design consultancy (water, infrastructure, buildings, environment). It is asset-light.

**Valuation (VERIFIED from `raw/stn_q3_2026.txt`, the SEC 6-K exhibit)**
- TTM adj EBITDA C$1,280.5m (9M C$997.0m plus Q4-25 C$283.5m).
- Net debt ≈ C$1.57B excluding C$716m of leases (1.2×). EV ≈ C$16.1B, so **12.6×**.
- P/E: TTM adj EPS C$6.08 gives **21.6×**; GAAP C$4.71 gives 27.8×; forward 18.8× (yf, SECONDARY).
- FCF ≈ C$737m (yf), a 5.1% yield. This is overstated because lease principal is excluded.
- Peers (yf forward P/E, SECONDARY): TTEK 20.6×, J 16.5×, WSP 15.9×.

**Quality**
- Q3 organic growth 5.3%; adj EBITDA margin a record 20.2% (+120bp).
- Backlog C$9.2B (+11.6%, ≈13 months of work).
- FY26 adj EPS growth guidance raised to 17–19%.

**Guest claim:** "Not off the mat after the AI scare" (AI threatening engineering hours; engineers must still sign off).
- True at 10/27 (−0.2% over 1 year).
- **REVISE:** the stock rose +32.1% since, including +13.5% on 2026-11-13 after a Q3 beat (Motley Fool, SECONDARY).

**Red team:** AI productivity could shrink billable hours (UNVERIFIED either way), plus acquisition-driven growth.

**Verdict: WATCH (Fair × High).** Gate: ≤C$115 (≈19× TTM adj EPS).

### 7. WSP Global (WSP.TO). Currency: C$

**Business:** global engineering consultancy (transport, buildings, environment, power). Recent acquisitions are TRC (Feb 2026) and Ricardo.

**Valuation (VERIFIED from `raw/wsp_q3_2026.txt`)**
- TTM adj EBITDA C$2,995.9m (pro forma C$3.11B).
- Net debt C$6.70B excluding ≈C$1.19B of leases; leverage 2.2×. EV ≈ C$34.5B, so **≈11.5×**.
- P/E: TTM adj EPS C$10.94 gives **18.9×**; GAAP ≈C$7.33 gives 28.1×; forward 15.9× (yf, SECONDARY).
- TTM FCF C$1.41B, a **5.1%** yield.

**Quality**
- Backlog C$20.3B; organic growth 5.1%.
- A strong integration record (ASSUMED).

**Guest claim:** "Not off the mat."
- VERIFIED: −14.2% over 1 year, though +12.9% since the episode.
- The stock is cheaper than STN on every metric, with similar quality.

**Red team:** acquisition-dependent growth, high leverage after TRC, and the same AI-hours debate as STN.

**Verdict: WATCH, the nearest Canadian name to SHORTLIST (Fair-Cheap × High).**
- Gate: ≤C$190 (≈17× TTM adj EPS, FCF yield ≥5.5%), or the Q4 print showing organic growth ≥5% with leverage falling toward 2.0×.

### 8. Société Générale (GLE.PA). Currency: EUR. Bank metrics

**Business:** French universal bank (retail, corporate and investment banking, Boursorama, Ayvens leasing). Ticker trap: GLE on Euronext Paris; the OTC ADR is SCGLY.

**Valuation (VERIFIED from `raw/gle_q3_2026.txt`)**
- Net tangible asset value €76.4/share and NAV €85.8/share, so **P/TBV 0.90** and P/NAV 0.80.
- 9M EPS €6.56; annualized ≈€8.75, giving ≈**7.8×**. Forward 7.3× (yf, SECONDARY).
- Market cap ≈ €49.1B (716.67m shares).
- Peers (yf P/B, SECONDARY): BNP 0.84, ACA 0.60, ISP 1.45, UCG 1.57 (yf book basis; 1.80 on TBV).

**Quality**
- Q3 net income €1,888m at 13.0% ROTE; **9M ROTE 12.3%** vs a ~11% target.
- **CET1 13.4%**, about 320bp above requirement. 9M cost of risk 27bp.
- Capital returns: a €1.5B extraordinary buyback completed 2026-09-30, and a 9M distribution accrual of €3.42/share.
- Earnings yield on tangible book ≈ ROTE/P/TBV ≈ 13.7% (ASSUMED).

**Guest claims**
- "French banks below 1× book": **VERIFIED**.
- "Not the most exciting, small, turnaround": VERIFIED (ROTE above target, but medium quality vs UCG).

**Red team**
- French political and fiscal risk (OAT spreads).
- Lower ROTE than peers.
- The 9M result benefits from cost cuts that may not repeat.

**Verdict: WATCH (Cheap × Medium).**
- Gate: FY26 ROTE ≥11.5% and CET1 ≥13% at P/TBV ≤0.9.
- **Sleeve note:** developed-ex-US is already overweight, so this only works as a swap for existing exposure, never as an add.

### 9. UniCredit (UCG.MI). Currency: EUR. Bank metrics

**Business:** pan-European bank (Italy, Germany via HVB, CEE). It is consolidating Commerzbank.

**Valuation (VERIFIED from `raw/ucg_3q26.txt`)**
- Tangible book value per share €43.50, so **P/TBV 1.80**.
- Management ambitions (ASSUMED forecasts): FY26 net profit "well above €11.5B"; FY28 EPS "well above €10", which would be ≈7.8× FY28.
- Forward P/E 8.8× (yf, SECONDARY). Distribution policy: 80% of net profit.

**Quality**
- 3Q26 net profit €3.3B at **RoTE 25.5%**; 9M €9.4B at RoTE 24.3%.
- **CET1 15.0%** vs a 12.5–13% target. That is surplus capital.
- Earnings yield on tangible book ≈ 24.3/1.80 ≈ 13.5% (ASSUMED), about the same as GLE but at far higher quality.

**Commerzbank**
- Exchange offer at 0.485 new UCG shares per Commerzbank share. 17.60% was tendered, taking UCG's total position to **47.59%**.
- Settlement and control were expected late November 2026 to Q1 2027.
- Dilution of ≈6% is ASSUMED. German political pushback adds execution risk.

**Guest claims**
- "Almost double SocGen's multiple": **VERIFIED** (1.80 vs 0.90).
- "Still cheaper than Canadian/US banks": VERIFIED (RY P/B 2.79, RY forward P/E 15.1 vs UCG 8.8; yf, SECONDARY).
- "Consolidation, UCG as acquirer": VERIFIED.

**Red team**
- Integration of Commerzbank, an Italian sovereign-spread shock, and peak-rate net interest income fading.
- CEO-centric strategy (key-person risk, ASSUMED).

**Verdict: WATCH (Cheap × High). This is the best quality-at-a-price name in the episode.**
- Gate: Commerzbank settlement terms disclosed, and FY26 results (Feb 2027) confirm >€11.5B with a 2027 distribution ≥80%.
- Swap-only because the developed-ex-US sleeve is overweight. If Hooman wants one European bank, prefer UCG over GLE.

### 10. Alibaba (BABA ADS = 8 ordinary shares; 9988.HK). Currency: RMB for fundamentals, US$ for price

**Business:** China e-commerce (Taobao/Tmall), quick commerce, international commerce, and "AI Cloud and Compute Services" (Cloud Intelligence plus T-Head chips).

**Valuation (VERIFIED from `raw/baba_sep_q_2026.txt` unless marked; FX US$1 = RMB6.705 from the release)**
- Market cap: US$212.4B (yf, SECONDARY), ≈ RMB1,424B.
- Cash and other liquid investments: **RMB487.9B**.
- Debt: bank borrowings, senior notes and convertible notes total RMB258.4B. That gives **net cash ≈ RMB230B** (ASSUMED; current notes, if any, are excluded) and **EV ≈ RMB1.19T**.
- Sep-quarter results:
  - Revenue RMB271.5B (+10%).
  - Adj EBITA RMB32.6B (+260%); 6M RMB60.0B, so EV/annualized adj EBITA ≈ **10×** (ASSUMED).
  - Non-GAAP EPS per ADS RMB8.10; 6M RMB16.62, annualized ≈RMB33.2 ≈ US$4.96, so **≈17.6× P/E**.
- Note the mismatch: yf forward P/E is 9.3× (SECONDARY), so consensus expects a large step-up.
- GAAP Q3 net income of RMB64.5B is inflated by investment gains; ignore it.
- **FCF: Q3 −RMB34.5B; 6M −RMB79.1B**, driven by AI capex (Q3 capex RMB50.5B, +60%).
- Buyback: only US$221m in Q3.

**Quality**
- Cloud revenue +49%, cloud EBITA margin 14.5%.
- Quick-commerce losses are narrowing. There is an EU Digital Services Act fine of €550m.
- Capital allocation has swung from buybacks to capex.

**Structure (Hooman is Canadian)**
- The ADS represents a Cayman holding company. It has **contractual (VIE) claims**, not equity, on the PRC licensed entities.
- PRC enforceability and HFCAA delisting risk remain (ASSUMED; standard 20-F risk factors).
- The OFAC NS-CMIC list is not the issue: Alibaba is not an SOE/military-listed name (ASSUMED; not re-checked here).
- Owning 9988.HK instead of the ADS removes US-delisting risk but not VIE risk.

**Guest claims**
- "Go-to China full-stack AI": VERIFIED by cloud growth and T-Head integration.
- "E-commerce is the drag": VERIFIED.
- The host said BABA was "down 33% since last time". The prior appearance was 2026-02-19 at US$152.87, so on 10/27 (US$100.24) it was −34%: **VERIFIED**. It is now −42.9%.

**Red team:** negative FCF for several quarters, the AI price war in China, regulatory and geopolitical risk, VIE structure.

**Verdict: SPECIAL SITUATION (Fair × Medium).**
- **No direct add:** IEMG already carries large China-internet weights (BABA is a top-10 IEMG holding, ASSUMED/UNVERIFIED weight).
- Gate for any direct position: two consecutive quarters of positive FCF, or EV/adj EBITA ≤8×.

### 11. WEG (WEGE3.SA; ASSUMED resolution). Currency: BRL

**Resolution:** at 28:42 Strauss mentions "in Brazil, a vehicle that's more on the turbine side, very, very globally competitive". The ASR likely mangled "WEG" (pronounced "veg").
- WEG fits: electric motors, generators, transformers and wind turbines; Brazil's global industrial champion.
- **ASSUMED** (plausible). The only alternatives would be Embraer (aircraft, not turbines) or a hydro utility; neither fits "globally competitive turbine".
- Ticker trap: WEGE3 on B3; the OTC ADR WEGZY is ASSUMED to exist (not verified here).

**Valuation (3Q26 from `raw/wege_3q26.txt`, VERIFIED; balance sheet and TTM from yf, SECONDARY)**
- 3Q26: net revenue R$10,860.8m (+5.7%); EBITDA R$2,345.2m (21.6% margin); net income R$1,665.2m; **ROIC 33.2%**.
- Market cap ≈ R$208.1B. Net cash ≈ R$1.8B (cash plus short-term investments R$6,339m minus debt R$4,547m). EV ≈ R$206B.
- TTM EBITDA R$10.1B gives **≈20×**.
- P/E: **33× trailing, 27× forward**. FCF TTM ≈R$3.0B gives a **1.4%** yield.
- Own history (ASSUMED, from yf year-end closes ÷ annual EPS): about 35× (2022), 25× (2023), 34× (2024), 32× (2025). Today is the upper half of its range.
- Peers (yf, SECONDARY): SIE.DE 20× forward, ABB 33× forward.

**Quality**
- High: ROIC above 30% and net cash.
- But 9M EPS is down (R$1.116 vs R$1.141), with solar weak, US tariffs and copper costs.
- It is investing R$840m in North American generators for data-centre backup power.

**Guest claim:** "globally competitive": VERIFIED (plants in the US, Mexico and Colombia; data-centre exposure).

**Verdict: WATCH (Expensive × High).**
- Gate: ≤R$37 (≈20× forward EPS).
- Likely already held inside IEMG (Brazil weight, UNVERIFIED), so direct exposure is marginal.

### 12. Argentine shale producer, likely Vista Energy (VIST, NYSE; VISTA on BMV). Currency: USD

**Resolution**

Transcript 11:13–11:58: "interesting company in Argentina that we love… shale oil… they actually move from shale gas purely to shale oil… very well run… jurisdiction… trades at a discount… should trade at a premium". It was **not named on air**.

Evidence for VIST:
- Strauss's 2026-02-19 Pro Picks were Samsung, Alibaba and **Vista Energy** ("fast-growing Argentine shale producer… break-even ~$45"; podcastaddict episode notes, SECONDARY).
- VIST is 96.8% oil by net revenue (Q3, VERIFIED).

Evidence against:
- "Moved from gas to oil" fits Vista's history imperfectly. Vista has been oil-weighted since inception (ASSUMED).
- Pampa Energía (PAM), a gas and power company adding shale oil, matches that phrase better but not "purely oil".

**Resolution: ASSUMED, VIST at high probability.** PAM is the alternate. YPF is integrated and state-controlled, so it is unlikely.

**Valuation (VERIFIED from `raw/vist_q3_2026.txt`, the SEC 6-K, unless marked)**
- Q3: production 169,023 boe/d (oil 147,126 bbl/d, +34%); adj EBITDA $841.5m (**68% margin**); FCF $334.2m.
- Net debt $2,857.2m; pro forma LTM adj EBITDA $2,740m, so **net leverage ≈1.0×**.
- Market cap ≈ $5.6B (yf). EV ≈ $8.4B, so **≈3.1× LTM EBITDA**.
- 2027 guidance: 185 kboe/d and $3.3B adj EBITDA at $80 Brent (investing.com, SECONDARY), so ≈2.5×.
- P/E: trailing 7.1×, forward 4.4× (yf, SECONDARY). yf TTM OCF−capex ≈$662m, a **≈12%** FCF yield.
- Peers (yf forward P/E, SECONDARY): YPF 5.5×, PAM 5.2×.

**Quality**
- Lifting cost $4.7/boe; 73% of crude exported at export parity.
- Oil sensitivity: ±$1 Brent moves EBITDA by about $45–50m.
- Country risk: capital controls and the peso.

**Since the episode:** **−28.8%** (US$71.53 → US$50.95), mostly in Nov 2–5 as Brent fell ≈20% in November (ainvest 2026-12-04, SECONDARY). The Q3 EPS of $2.52 missed $2.66 (investing.com, SECONDARY).

**Guest claims**
- "Discount for jurisdiction": VERIFIED (3× EBITDA vs US shale, ASSUMED ~5–6×).
- "Very well run": VERIFIED by margins and growth.
- "Should trade at a premium": ASSUMED opinion.

**Red team:** Argentine policy reversal (2027 elections), oil beta (a "$60 world halves the equity", per ainvest, SECONDARY), and heavy growth capex.

**Verdict: SPECIAL SITUATION (Cheap × Medium).**
- Not in MSCI EM, so it is not in IEMG (ASSUMED). This is the only Strauss name that adds exposure Hooman doesn't already have.
- Gate: size only as an explicit Argentina/oil option; confirm 2027 EBITDA ≥$3.0B at the Q4 print, with Brent ≥$80.

### Reference only: ENB, CNQ, CVE

| Name | What McSweeney said | Where it is carded |
|---|---|---|
| ENB.TO | Pipelines, "pretty attractive" after the rate pullback. At 10/27, ENB was C$67.05, −14% from its July high: **VERIFIED pullback** | Full card by dd-stein (`stein.md`). Q3 inputs are in `stein/CHECKPOINT.md`: 2026 adj EBITDA guide C$20.2–20.8B; DCF/share C$5.70–6.10; D/EBITDA 5.1× |
| CNQ.TO | Energy positive | `baldwin.md`: WATCH, gate ≤C$58 |
| CVE.TO | Energy positive | `energy_gervais_currie.md`: WATCH, gate ≤C$33 |

---

## Do the direct EM / international names add anything to Hooman's portfolio? (ASSUMED judgment)

- **Developed-ex-US sleeve (GLE, UCG).** The sleeve is already flagged overweight, so a direct bank position would deepen it.
  - If Hooman wants a European-bank tilt, **UCG is the single name to swap in**, replacing broad developed-ex-US exposure rather than adding.
  - EUFN (European financials ETF; 11.7× P/E, SECONDARY) is a diversified alternative.
- **EM sleeve (IEMG).**
  - BABA and WEG are largely represented in IEMG (index constituents; exact weights UNVERIFIED), so direct positions only concentrate.
  - **VIST adds Argentina**, which MSCI EM excludes (ASSUMED), but it is an oil and country-risk option, not a quality compounder.
  - None of the Strauss EM names clears the quality-and-cheap bar strongly enough to replace IEMG.

---

## Guest track records

Method: yfinance auto-adjusted closes as a total-return proxy, local currency, equal-weighted and illustrative. Source: `ci_debate/track_record.py` and `track_record.json`, run 2026-12-05 (SECONDARY). Judgments are ASSUMED.

### Matthew Strauss: SVP, Portfolio Manager and Lead, Global Equities; Co-Head of Equities, CI GAM

**Credentials**
- His role is per the In the Money episode notes from 2026-02-19 (SECONDARY).
- He has invested in EM "since the 1990s" (SECONDARY).
- A CI article dated 2025-06-27 (cifinancial.com) shows him naming TSMC, SK Hynix, Alibaba and MercadoLibre, with India and Argentina as favoured markets.
- Fund-level AUM and returns for his mandates are **UNVERIFIED**. A CI Emerging Markets Fund profile exists, but PM attribution was not confirmed.
- No registration lookup was done (UNVERIFIED).

**Performance**

| Dated call | Picks | Pick returns to 12-03/04 | Equal-weight | Benchmark | Excess |
|---|---|---|---|---|---|
| 2026-02-19 In the Money Pro Picks ("The Great Rotation", YouTube OT8ZtgoHRXk) | Samsung 005930.KS, BABA, VIST | +1.4%, −42.9%, −13.7% | **−18.4%** | IEMG −0.7% | **−17.7pp** |
| 2026-10-27 this episode | GLE, UCG, BABA, WEGE3, VIST (ASSUMED) | +11.1%, +9.5%, −12.9%, +7.4%, −28.8% | −2.7% | ACWX −2.4% | ≈−0.3pp |
| 2025-06-27 CI article (named examples, not formal picks) | TSMC, SK Hynix, BABA, MELI | not computed (not explicit picks) | — | — | — |

**One-liner:** only one formal dated pick set was found (fewer than the target of 3). It badly lagged EM, because Alibaba and Vista both fell hard; the European bank calls since the episode are working. The sample is too thin to judge.

### Kevin McSweeney: SVP, Portfolio Manager, Lead Canadian Equity Alpha; Head of Global Infrastructure; Co-Head of Equities, CI GAM

**Credentials**
- He has 17 years at CI (started in high-yield credit; equities since 2016).
- He oversees ≈C$1.2B in infrastructure funds. CI Global Infrastructure Fund and Private Pool won 2023 Lipper awards.
- Sources: Assante interview 2025-10-09 and ainvest 2026-05-28 (both SECONDARY).
- Fund returns are UNVERIFIED for his attribution.
- His BNN Market Call Top Picks archive could not be retrieved; a stockchase search returned no expert page. **Past BNN picks are UNVERIFIED.**

**Performance**

| Dated call | Picks | Pick returns | Equal-weight | Benchmark | Excess |
|---|---|---|---|---|---|
| 2025-10-09 Assante interview ("recently added" golds) | IMG.TO, EQX.TO | +48.6%, −9.4% | +19.6% | XGD.TO +18.1% | +1.5pp |
| 2026-05-28 ainvest (infra names he expects to benefit; ASSUMED picks) | DG.PA, CSX, AIA.NZ, FER.MC | −4.1%, +16.0%, +12.7%, +0.7% | +6.3% | ACWI −2.5% | +8.8pp |
| 2026-10-27 this episode | CLS, KEY, TRP, CPX, TA, STN, WSP | −24.8%, +2.0%, +8.2%, +32.9%, +15.4%, +32.1%, +12.9% | **+11.2%** | XIC.TO −1.7% | **+13.0pp** |

**One-liner:** positive across three dated sets, with +13pp vs XIC over 5 weeks on this episode. That result is helped by one takeover (CPX) and one earnings beat (STN), while his top idea CLS fell 25%. Some "picks" are mentions rather than formal Top Picks, so the evidence is ASSUMED-weak.

**Conflicts:**
- **CI GAM sponsored this episode**, and both guests run CI money that likely holds the names (fund-level, ASSUMED).
- No director, founder or insider roles in any pick were found.

---

## Sources

Primary filings: text saved under `ci_debate/raw/`; full URL on line 1 of each file.

| Company | Filing | Date | URL |
|---|---|---|---|
| Celestica | Q3 2026 press release | 2026-10-26 | https://www.sec.gov/Archives/edgar/data/1030894/000103089426000049/cls-20260930prcondensedfs.htm |
| TC Energy | Q3 2026 release | 2026-11-05 | https://www.tcenergy.com/announcements/2026/2026-11-05-tc-energy-reports-strong-third-quarter-2026-operating-and-financial-results/ |
| Keyera | Q3 2026 and 2027 guidance | — | https://www.keyera.com/news-and-stories/news-releases/keyera-announces-2026-third-quarter-results-and-2027-guidance/ |
| Capital Power | Q3 2026 | — | https://www.capitalpower.com/media/media_releases/capital-power-reports-third-quarter-2026-results/ |
| TransAlta | Q3 2026 | — | https://www.sec.gov/Archives/edgar/data/1144800/000114480026000048/q32026newsreleasecombined.htm |
| Stantec | Q3 2026 (6-K) | — | https://www.sec.gov/Archives/edgar/data/1131383/000117184326007404/exh_991.htm |
| WSP | Q3 2026 | — | https://www.wsp.com/en-gl/news/2026/wsp-reports-strong-q3-2026-results |
| Société Générale | Q3 2026 | — | https://investors.societegenerale.com/sites/default/files/resultats-publication/en/2026-10/q3-2026-press-release-en.pdf |
| UniCredit | 3Q26 | — | https://www.unicreditgroup.eu/content/dam/unicreditgroup-eu/documents/en/investors/group-results/2026/3Q26/3Q26_UniCredit_PR_ENG.pdf |
| Vista Energy | Q3 2026 (6-K) | — | https://www.sec.gov/Archives/edgar/data/1762506/000119312526436174/d167189dex1.htm |
| Alibaba | September-quarter 2026 | — | https://data.alibabagroup.com/ecms-files/1532295521/332cda08-6a83-4bf7-86af-2ef3b348596d/Alibaba%20Group%20Announces%20September%20Quarter%202026%20Results%20and%20Interim%20Results%20for%20the%20Six%20Months%20Ended%20September%2030%2C%202026.pdf |
| WEG | 3Q26 results (mirror) | — | https://static.poder360.com.br/uploads/2026/10/resultados-weg.pdf |

Deal, news and track-record sources (SECONDARY):

| Topic | Source | Date | URL |
|---|---|---|---|
| CPX takeover | Apollo release | 2026-12-03 | https://www.apollo.com/insights-news/pressreleases/2026/12/capital-power-announces-agreement-to-be-acquired-by-apollo-funds-and-cpp-investments-in-14-billion-all-cash-transaction |
| CPX takeover | CPP Investments release (PDF) | — | https://cdn1.cppinvestments.com/wp-content/uploads/attachments/Capital-Power-disclosure-press-release-3-Dec-2026-vF-ENG.pdf |
| CPX takeover | Torys | — | https://www.torys.com/work/2026/12/941b6249-8d4e-4c0b-8d50-cf70b30324bb |
| CPX takeover | WSJ | — | https://www.wsj.com/business/deals/capital-power-agrees-to-9-8-billion-takeover-by-apollo-cpp-investments-f8e59a02 |
| TA data-centre MOU | MarketScreener | 2026-02-27 | https://www.marketscreener.com/news/transalta-signs-data-centre-deal-with-cpp-investments-and-brookfield-ce7e5cdfdb8ef22c |
| TA data-centre MOU | e2gold | 2026-11-04 | https://e2gold.ca/news/2026/11/transalta-partners-plan-alberta-data-centre-near-keephills-generating-station/ |
| STN Q3 beat | Motley Fool | 2026-11-13 | https://www.fool.com/investing/2026/11/13/why-stantec-stock-soared-on-friday/ |
| STN Q3 | FT announcement | — | https://markets.ft.com/data/announce/full?dockey=1330-9876720en-004MIQD1IP14A8A1ERCGOFRKIP |
| VIST Q3 slides | investing.com | 2026-10-29 | https://ca.investing.com/news/stock-market-news/vista-oil-q3-2026-slides-production-surges-33-eps-misses-target-93CH-4915052 |
| VIST selloff | ainvest | 2026-12-04 | https://www.ainvest.com/news/vista-energy-the-oil-price-broke-the-stock-argentina-explains-the-discount-2612/ |
| VIST ratings | MarketBeat | 2026-11-15 | https://www.marketbeat.com/instant-alerts/analyst-vista-energy-nyse-vist-stock-gets-downgrade-from-wall-street-zen-2026-11-15/ |
| Strauss 2026-02-19 Pro Picks | podcastaddict | — | https://podcastaddict.com/in-the-money-with-amber-kanwar/episode/217484170 |
| Strauss 2026-02-19 Pro Picks | YouTube | — | https://www.youtube.com/watch?v=OT8ZtgoHRXk |
| Strauss CI article | cifinancial.com | 2025-06-27 | https://www.cifinancial.com/ci-gam/ca/en/expert-insights/articles/the-next-wave-in-emerging-markets.html |
| McSweeney infra names | ainvest | 2026-05-28 | https://www.ainvest.com/news/kevin-mcsweeney-infrastructure-picks-transportation-utilities-telecom-stocks-2605/ |
| McSweeney interview | Assante | 2025-10-09 | https://www.assantevancouver.com/canadian-equity-alpha-overcoming-the-headwinds/ |
| Episode summary | Podcast Rex | — | https://podcastrex.com/shows/in-the-money-with-amber-kanwar/the-great-investment-showdown-canada-vs-the-world |

**Other inputs:**
- CLS customer concentration and analyst target: investing.com, 2026-11-25 (SECONDARY, captured in `CHECKPOINT.md`).
- Prices and multiples: yfinance via `ci_debate/pull_yf.py`, as of 2026-12-03/04 (SECONDARY).
