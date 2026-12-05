# Is MSFT cheap? Is GOOGL cheap? (Quality-sleeve verdict, December 4, 2026)

**Decision addressed:** Hooman's thesis that "MSFT is a very good buy right now because it is cheap", plus the same test for GOOGL. **Verdict only — sizing deferred.** Research, not financial advice; no trades, allocations or project records were changed.
**Market data:** December 4, 2026 close (yfinance, pulled 2026-12-04 16:23 PT). **Fundamentals:** SEC EDGAR XBRL companyfacts and 10-Q/8-K text through the September-2026 quarter (pulled 2026-12-04).
**Labels:** VERIFIED = primary filing or reproducible calculation from primary data + live price; SECONDARY = reputable third-party (consensus estimates, news) — cross-checked where it drives the verdict; ASSUMED = an explicit modelling assumption; UNVERIFIED = single secondary source not independently confirmed.

## Table of contents

1. [Bottom line](#1-bottom-line)
2. [Microsoft (MSFT)](#2-microsoft-msft)
3. [Alphabet (GOOGL)](#3-alphabet-googl)
4. [Side-by-side and peers](#4-side-by-side-and-peers)
5. [Red team](#5-red-team)
6. [What would change the verdict](#6-what-would-change-the-verdict)
7. [Household context (facts only)](#7-household-context-facts-only)
8. [Method, caveats and reproducibility](#8-method-caveats-and-reproducibility)
9. [Sources](#9-sources)

---

## 1. Bottom line

| | **MSFT** | **GOOGL** |
|---|---|---|
| Price (Dec 4 close) | $450.00 | $285.39 (GOOG $281.75) |
| (a) Earnings basis | **CHEAP vs own history / FAIR vs market** — 23.5x trailing GAAP, ~20.6x blended next-12-month consensus; S&P 500 is 17.1x forward | **FAIR (not cheap)** — 14.8x GAAP is an illusion created by investment gains; ~26–27x trailing *core* earnings, ~19.2x 2027 consensus |
| (b) FCF-after-capex basis | **EXPENSIVE** — 1.8% FCF yield (1.2% if finance-lease additions count as capex); 97.5th percentile P/FCF of its 10-year history | **EXPENSIVE** — 0.6% TTM FCF yield; Q3-2026 FCF was −$9.1B; P/FCF at the top of its 10-year range |
| (c) vs own 10-yr history | P/E 2.5th percentile (cheap); P/S 38th (middling); P/FCF 97.5th (expensive) | Core P/E (P/NOPAT) 22nd percentile (slightly below median); P/S 73rd; P/FCF 100th |
| **Overall** | **FAIR, modestly cheap on earnings. Good company at a reasonable price — not a bargain.** "Cheap" holds only on accounting earnings, which are flattered while capex runs ~3.5x depreciation. | **FAIR. Not a "cheap" Quality add now.** Strong operations, but cash returns are currently negative-to-nil and it is issuing stock and debt. |
| Good buy now? | **Reasonable but not compelling; confidence MEDIUM.** The "very good buy because cheap" claim is **only partly supported**. | **Not on cheapness grounds; confidence MEDIUM.** Wait for a price or cash-flow gate. |
| Clear-buy gate | ~**$395–420** (≈22x trailing GAAP EPS = the June-2026 10-yr low; ≈18–19x NTM consensus) **or** late-Jan-2027 FY27-Q2 evidence gate (§6) | ~**$235–255** (≈16–17x 2027 consensus; ≈10th-percentile 10-yr core P/E) **or** capex/OCF back below ~80% with positive FCF (§6) |

**On Hooman's thesis (VERIFIED arithmetic, interpretation):** MSFT *is* the cheapest it has been on trailing earnings in ten years except for June 2026 (when it closed as low as $352.83). But (1) the whole S&P 500 is unusually cheap at 17.1x forward (FactSet, Nov 20), so MSFT still carries a ~20% premium to the market; (2) on free cash flow after capex MSFT is near its *most* expensive in a decade because capex has risen from 22.7% to 42.7% of revenue in eight quarters; and (3) $10.0B of Q1-FY27 revenue (10.8%) came from OpenAI, whose revenue reportedly trails plan. "Cheap" is accurate on P/E history, inaccurate on cash, and only "fair" versus today's market. A reasonable label is **"fair price for top quality, with new capital-intensity and OpenAI risks"**.

---

## 2. Microsoft (MSFT)

### 2.1 Price, size, balance sheet

| Item | Value | Label / source |
|---|---|---|
| Price | $450.00 (Dec 4); −3.7% on the day (Dec 3: $467.11) | VERIFIED — yfinance |
| Shares outstanding | 7,426.19M (yfinance) vs 7,426M on 10-Q cover (as of Oct 22, 2026) | VERIFIED — match |
| Market cap | $3,341.8B | VERIFIED (price × shares) |
| Cash + short-term investments (Sep 30) | $64.5B ($20.3B + $44.2B) | VERIFIED — XBRL |
| Debt (Sep 30) | $35.5B ($31.1B LT + $4.4B current) | VERIFIED — XBRL |
| Finance-lease liabilities | $71.0B (Sep 30) vs $66.6B (Jun 30) | VERIFIED — 10-Q lease note |
| **New notes after quarter-end** | **$25.0B** senior notes issued Nov 4, 2026 (10 tranches, 2028–2066; fixed coupons 4.85%–6.35%) | VERIFIED — 8-K Nov 4 |
| Net cash ex-leases | +$29.0B (the Nov notes add equal cash and debt, so net is unchanged) | VERIFIED calc |
| EV (incl. finance leases, excl. operating leases) | **$3,383.7B** | VERIFIED calc |
| Leases signed, not yet commenced | **$364.6B** (mostly datacenters; commence FY2027–FY2034) | VERIFIED — 10-Q |
| OpenAI stake | ~24% as-converted (10-Q); funded $12.0B of $13.0B commitment; stake valued ~$135B under Oct-2025 terms | 10-Q VERIFIED; $135B SECONDARY |

### 2.2 Valuation now

| Metric | Value | Label |
|---|---|---|
| TTM GAAP diluted EPS (sum of last 4 quarters: 5.16 + 4.27 + 4.81 + 4.92) | $19.16 | VERIFIED — XBRL (FY-Q4 derived as FY − 9M) |
| **TTM GAAP P/E** | **23.5x** (cross-check: market cap / TTM net income $142.6B = 23.4x) | VERIFIED |
| TTM GAAP P/E ex-other income (TTM other income +$14.4B, mostly the Dec-2025 OpenAI gain, taxed at 21%) | 25.5x | VERIFIED data / ASSUMED 21% tax |
| Price / NOPAT (TTM operating income $163.2B × (1 − 18%)) | 25.0x | ASSUMED 18% tax |
| Forward P/E — FY27 (Jun-2027) consensus EPS $20.08 (33 analysts, "normalized" = ex-OpenAI) | **22.4x** | SECONDARY — yfinance; cross-check TGM Charts 23.3x and BusinessQuant 22.6x at the Dec 3 price → consistent |
| Forward P/E — FY28 consensus EPS $24.26 (yfinance `forwardPE` 18.6x uses this) | 18.5x | SECONDARY |
| **Blended next-12-month P/E** (7/12 × FY27 + 5/12 × FY28 = $21.83) | **20.6x** | SECONDARY inputs / ASSUMED blend |
| EV / TTM EBIT | **20.7x** | VERIFIED calc |
| EV / TTM EBIT if the OpenAI stake (~$135B) is treated as a non-operating asset | ~19.9x | ASSUMED sensitivity |
| TTM OCF / capex (cash PP&E) | $195.9B / $135.9B | VERIFIED — XBRL |
| **FCF yield** (OCF − cash capex) | **1.79%** ($60.0B) | VERIFIED |
| FCF yield − finance-lease principal repayments ($3.5B) | 1.69% | VERIFIED |
| FCF yield − finance-lease ROU additions ($20.7B TTM; Microsoft's own "capex incl. finance leases" was ~$45.2B in Q1 vs $39.4B cash) | **1.18%** | VERIFIED XBRL; $45.2B SECONDARY (CNBC) |
| Owner-earnings sensitivity: (OCF − 1.0× / 1.25× TTM depreciation $38.3B) / market cap | 4.7% / 4.4% | **ASSUMED** — treats depreciation as "maintenance capex"; illustrates the upside if growth capex stopped, not a forecast |

Treatment: the headline FCF uses cash "additions to property and equipment", matching Microsoft's release ($58.0B OCF − $39.4B = $18.6B Q1 FCF). Because Microsoft funds a material part of datacenters through finance leases, the 1.18% figure is the more economically conservative one.

### 2.3 Versus its own history (month-end, Dec 2016 – Nov 2026; 120 observations)

| Multiple | Today | 10-yr median | 10-yr range | Today's 10-yr percentile | 5-yr median / percentile |
|---|---|---|---|---|---|
| Trailing GAAP P/E | 23.5x | 33.9x | 22.2x – 55.5x | **2.5th** | 34.2x / 3rd |
| Price / NOPAT | 25.0x | 32.2x | 22.7x – 43.9x | **2.5th** | 33.8x / 3rd |
| Price / sales | 9.7x | 11.0x | 5.6x – 15.0x | 38th | 12.0x / 12th |
| Price / FCF | 55.9x | 36.0x | 18.2x – 58.0x | **97.5th** | 42.6x / 95th |

VERIFIED (reproducible from XBRL + yfinance month-end closes; fundamentals lagged 35 days to avoid look-ahead). The only lower trailing P/E in ten years was June 2026 (22.2x); the 10th percentile is 26.5x. P/E percentile is "cheap"; P/FCF percentile is "expensive" — the gap is the capex surge.

### 2.4 Quality and trajectory (last 8 quarters, VERIFIED from XBRL unless noted)

| Quarter end | Dec-24 | Mar-25 | Jun-25 | Sep-25 | Dec-25 | Mar-26 | Jun-26 | Sep-26 |
|---|---|---|---|---|---|---|---|---|
| Revenue ($B) | 69.6 | 70.1 | 76.4 | 77.7 | 81.3 | 82.9 | 90.0 | 92.3 |
| Revenue growth y/y | 12.3% | 13.3% | 18.1% | 18.4% | 16.7% | 18.3% | 17.7% | 18.8% |
| GAAP operating margin | 45.5% | 45.7% | 44.9% | 48.9% | 47.1% | 46.3% | 45.1% | 49.8% |
| Capex / revenue | 22.7% | 23.9% | 22.3% | 25.0% | 36.8% | 37.3% | 39.8% | **42.7%** |
| Capex / OCF | 71% | 45% | 40% | 43% | 84% | 66% | 65% | 68% |
| Depreciation ($B) | 5.2 | 5.8 | 6.3 | 7.1 | 7.9 | 9.0 | 10.3 | 11.1 |
| Depreciation / revenue | 7.5% | 8.3% | 8.2% | 9.1% | 9.7% | 10.9% | 11.4% | **12.0%** |
| Net PP&E ($B) / y/y | 167 / +49% | 184 / +52% | 205 / +51% | 231 / +51% | 261 / +57% | 283 / +54% | 313 / +53% | 347 / **+50%** |
| Diluted shares (M) / y/y | 7,468 | 7,461 | 7,461 | 7,466 | 7,460 | 7,445 | 7,445 | 7,446 / −0.3% |
| Buybacks ($B) | 5.0 | 4.8 | 4.5 | 5.6 | 7.4 | 4.6 | 4.6 | 4.4 |

- **Growth/margins (VERIFIED):** FY27-Q1 revenue +19%, operating income +21%, Microsoft Cloud $63.9B +30%, Azure +48%, commercial RPO $677B +73%. Guidance: FY27-Q2 revenue $96.0–97.1B; Azure +49–50% cc (SECONDARY — CNBC call coverage).
- **ROIC proxy:** 30.6% (TTM NOPAT at 18% tax / average equity + debt + finance leases − cash & investments, last 5 quarter-ends). ROE 34.3%. VERIFIED data / ASSUMED tax.
- **Depreciation-ramp risk (VERIFIED data; ASSUMED projection):** depreciation grew 56% y/y and already absorbs 12.0% of revenue versus 7.5% eight quarters ago. Net PP&E rose $115.9B in a year; at an assumed ~6-year average life that alone adds roughly $19B a year of depreciation (≈12% of TTM operating income) before the $364.6B of not-yet-commenced leases begin. Margins held at ~46–50% so far because revenue grew ~18%; any revenue deceleration exposes the fixed-cost step-up.
- **Capex outlook (SECONDARY, partly conflicting):** management said FY27-Q2 capex incl. finance leases would exceed $50B and spending would be "around $170B" (reports differ between fiscal 2027 and calendar 2027), while staying FCF-positive through FY2027 and tapping other funding "when attractive" — consistent with the VERIFIED $25B November note issue.
- **Shareholder returns:** buybacks ~$21B TTM (≈0.6% of market cap) only offset employee issuance; share count −0.3% y/y. VERIFIED.

### 2.5 Key risks and news since November 1 (SECONDARY unless marked)

1. **OpenAI concentration.** VERIFIED (10-Q): Q1 revenue from OpenAI arrangements was **$10.0B (10.8% of revenue)**; receivables from OpenAI rose to $7.2B from $6.0B in one quarter. SECONDARY: ~45% of commercial RPO was attributed to OpenAI in January 2026 (FourWeekMBA; not refreshed in the 10-Q — UNVERIFIED for today). **Dec 4:** WSJ reported OpenAI exited November at ~$50B annualized revenue versus an internal Q4 target above $60B; MSFT fell ~2–3% intraday and closed −3.7% (Investing.com, Yahoo/GuruFocus).
2. **Price path.** Record close $555.80 on Nov 4 (day after the US election); −19.0% since; YTD −7.0%; still 27.5% above the June 25 52-week low of $352.83 (VERIFIED, yfinance). Drivers reported: AI/data-center political risk after the Democratic sweep, the Nov 20 Nasdaq drop after Anthropic's IPO, seat-based-software fears (CRM/NOW), new Office competitors from Anthropic and Amazon (Yahoo Finance, Dec 3).
3. **Outage.** A mid-November Outlook/Teams/Copilot outage may cost ~$500M of service credits and 1–2 points of M365 commercial-cloud growth this quarter (Judson Althoff, UBS conference Dec 1, via Yahoo/Investing.com). Small financially (~0.5% of quarterly revenue) but a reliability headline.
4. **AI capex payback.** S&P Global Market Intelligence now estimates $5.8T of hyperscaler AI spend for 2026–2030, up from $5.3T (Investing.com, Dec 4). Microsoft's capex/revenue doubled in two years (VERIFIED).
5. **Governance item (VERIFIED, minor):** director Emma Walmsley will not stand for re-election (8-K Nov 5; "not a result of any disagreement").
6. **Macro (from brief, not re-verified here):** semis −6% on Dec 4; Fed hike on Dec 9 ~92% priced; November payrolls −6k. Higher rates mechanically pressure long-duration multiples.

---

## 3. Alphabet (GOOGL)

### 3.1 Price, size, balance sheet

| Item | Value | Label / source |
|---|---|---|
| Price | GOOGL $285.39; GOOG $281.75 (Dec 4) | VERIFIED — yfinance |
| Shares (10-Q cover, Oct 21, 2026) | Class A 5,888M + Class B 827M + Class C 5,579M = 12,294M; yfinance implied 12,294M | VERIFIED — match |
| Market cap (A+B at GOOGL price, C at GOOG price) | **$3,488.3B** (yfinance $3,508.6B values all classes at GOOGL) | VERIFIED calc |
| Cash + marketable securities (Sep 30) | $265.1B, **including $75.2B of SpaceX shares** under short-term sale restrictions | VERIFIED — 10-Q |
| Non-marketable equity securities (carrying value, Sep 30) | $128.2B (cumulative upward adjustments $88.8B) — excluded from cash | VERIFIED — 10-Q |
| Debt (Sep 30) | $126.1B ($125.1B LT + $1.0B current) — **was $11.9B at Dec 31, 2024** | VERIFIED — XBRL |
| Debt issued after quarter-end | €6B notes (closed Nov 5) and C$6B notes (closed Nov 24; maturities to 2066) | VERIFIED — 8-Ks |
| 6.25% mandatory convertible preferred | $19.25B liquidation preference (385M depositary shares × $50); converts ~May 2029 into ~43–54M common shares | VERIFIED — 10-Q Note 11 |
| Finance-lease liabilities | $3.7B | VERIFIED |
| EV (cash incl. SpaceX; preferred as debt-like) | **$3,372.3B** | VERIFIED calc |
| Anthropic stake | 13.7% post-IPO, ~$125–140B at the $70–78 IPO range (Nov 19 IPO) | SECONDARY (Yahoo Finance on amended S-1; WSJ) |

### 3.2 Valuation now

| Metric | Value | Label |
|---|---|---|
| TTM GAAP diluted EPS (2.82 + 5.11 + 9.11 + 2.12) | $19.16 | VERIFIED — XBRL |
| **TTM GAAP P/E** | **14.9x** (market cap / TTM NI $235.7B = 14.8x) | VERIFIED — but see next line |
| TTM other income (mostly equity-investment gains; Q1 +$37.7B, Q2 +$98.0B, Q3 −$8.2B) | **$130.7B of $157.0B operating income equivalent** | VERIFIED — XBRL |
| **P/E ex-other income** (taxed at 21%) | **26.3x** | VERIFIED data / ASSUMED tax |
| Price / NOPAT (TTM operating income $157.0B × 0.82) | **27.1x** | ASSUMED 18% tax |
| Forward P/E — CY2027 consensus EPS $14.90 (52 analysts, GAAP; −24% y/y as gains roll off) | **19.2x** (yfinance `forwardPE` 18.5x on $15.41) | SECONDARY — cross-checks: Seeking Alpha $14.90; Tenet $14.97 (21 analysts) → consistent |
| CY2026 consensus EPS $19.54 → 14.6x | gain-inflated; not a useful "forward" multiple | SECONDARY |
| EV / TTM EBIT | **21.5x** | VERIFIED calc |
| EV / EBIT treating the $128.2B non-marketable portfolio as non-operating | ~20.7x | ASSUMED sensitivity |
| TTM OCF / capex | $179.6B / $159.8B | VERIFIED |
| **FCF yield** | **0.57%** ($19.7B); 0.46% after finance-lease principal | VERIFIED |
| Q3-2026 FCF alone | **−$9.1B** ($42.3B OCF − $51.4B capex); Q2 was −$5.9B | VERIFIED |
| Owner-earnings sensitivity (OCF − 1.0× / 1.25× TTM depreciation $28.0B) | 4.3% / 4.1% | **ASSUMED** |

### 3.3 Versus its own history (Dec 2016 – Nov 2026; 120 month-ends)

| Multiple | Today | 10-yr median | 10-yr range | Today's percentile (10-yr) | 5-yr median / percentile |
|---|---|---|---|---|---|
| Trailing GAAP P/E | 14.8x | 28.6x | 14.1x – 61.2x | 0.8th — **distorted by gains** | 25.7x / 2nd |
| **Price / NOPAT (core)** | **27.1x** | 33.3x | 18.0x – 48.5x | **22nd** | 27.4x / **43rd** |
| Price / sales | 7.4x | 6.6x | 4.1x – 11.7x | **73rd** | 6.4x / 68th |
| Price / FCF | 177x | 32.2x | 18.5x – 79.5x | **100th** | 29.1x / 100th |

VERIFIED (method §8). The 10-year core-earnings low was 18.0x in December 2022; the 10th percentile is 22.5x (≈$236 today).

### 3.4 Quality and trajectory (VERIFIED from XBRL)

| Quarter end | Dec-24 | Mar-25 | Jun-25 | Sep-25 | Dec-25 | Mar-26 | Jun-26 | Sep-26 |
|---|---|---|---|---|---|---|---|---|
| Revenue ($B) | 96.5 | 90.2 | 96.4 | 102.3 | 113.8 | 109.9 | 119.8 | 127.6 |
| Revenue growth y/y | 11.8% | 12.0% | 13.8% | 15.9% | 18.0% | 21.8% | 24.2% | **24.7%** |
| GAAP operating margin | 32.1% | 33.9% | 32.4% | 30.5% | 31.6% | 36.1% | 34.0% | 31.8% |
| Capex / revenue | 14.8% | 19.1% | 23.3% | 23.4% | 24.5% | 32.5% | 37.5% | **40.3%** |
| Capex / OCF | 37% | 48% | 81% | 50% | 53% | 78% | **115%** | **121%** |
| Depreciation ($B) / y/y | 4.2 / +27% | 4.5 / +32% | 5.0 / +35% | 5.6 / +41% | 6.0 / +44% | 6.5 / +45% | 7.1 / +42% | 8.4 / **+49%** |
| Net PP&E ($B) / y/y | 171 / +27% | 185 / +29% | 203 / +35% | 224 / +39% | 247 / +44% | 281 / +52% | 321 / +58% | 373 / **+67%** |
| Diluted shares (M) / y/y | 12,419 / −2.2% | 12,291 | 12,198 | 12,203 | 12,203 | 12,238 | 12,309 / +0.9% | 12,368 / **+1.4%** |
| Buybacks ($B) | 15.6 | 15.1 | 13.2 | 11.5 | 5.9 | **0** | **0** | **0** |
| Debt issued ($B) | 4.9 | 4.5 | 26.8 | 6.6 | 26.6 | 31.4 | 24.8 | 29.0 |

- **Operations are strong (VERIFIED, Q3 release):** revenue +25%; Search & other $63.35B +12% with the highest query growth in five years; Google Cloud $30.7B **+103%** with operating income $11.1B (**36.2% margin**, vs 23.7% a year earlier); Google Services margin 40.7%. Cloud backlog $561B, ~55% to be recognized within 24 months (SECONDARY — Zacks call summary).
- **Capital intensity is now extreme (VERIFIED):** capex exceeded OCF in each of the last two quarters. 2026 capex guidance $195–205B, "increase significantly in 2027" (SECONDARY — Zacks). Net PP&E +$149B in a year; at an assumed ~6-year life that adds roughly $25B a year of depreciation (≈16% of TTM operating income) — ASSUMED.
- **Funding shift (VERIFIED, 10-Q):** first nine months of 2026: $42.9B common stock issued (June public offering + $10.0B Berkshire Hathaway private placement + ATM sales of $12.4B), $19.1B mandatory convertible preferred, $85.2B of debt proceeds; $27.6B remains on the $40B ATM; **no buybacks since Q4 2025**. Dilution has reversed from ~−2%/yr to +1.4%/yr.
- **ROIC proxy:** 30.2% (same method as MSFT); ROE 45.3% inflated by gains. VERIFIED data / ASSUMED tax.
- **Search disruption evidence (SECONDARY):** StatCounter shows Google at 91.05% worldwide share (Oct 2026), 85.45% in the US; Pew found 8% link-click rate when an AI summary appears vs 15% without; ChatGPT ~52% of AI-chatbot share vs Gemini ~29%. So far revenue and queries are still growing — the risk is monetization per query, not volume.
- **Antitrust (SECONDARY):** ad-tech remedies (Judge Brinkema, unsealed Sept 16, 2026) rejected an AdX divestiture but imposed six years of behavioral remedies; plaintiffs' expert estimated AdX's 20% take rate would fall to ~16.6%. In the Search case, Judge Mehta had rejected Chrome/Android divestitures. Status of appeals not re-verified (UNVERIFIED).
- **Price path (VERIFIED):** 52-week high close $402.62 (May 13); −29.1% since; YTD −8.8%; only 7.6% above the Nov 20 52-week low ($265.29). +2.0% since the Oct 30 sale price of $279.84.

---

## 4. Side-by-side and peers

| Metric (Dec 4 close) | MSFT | GOOGL | AMZN | META | AAPL | ORCL |
|---|---|---|---|---|---|---|
| Forward P/E, next FY consensus (yfinance) | 22.4x FY27 / 18.5x FY28 | 19.2x CY27 | 23.9x | 18.5x | 32.6x | 8.8x |
| TTM FCF yield (OCF − cash capex, XBRL) | 1.8% | 0.6% | **−1.7%** | 1.8% | 2.7% | **−9.4%** |
| TTM capex / OCF | 69% | 89% | 128% | 78% | 6% | 161% |
| TTM revenue growth | 17.9% | 22.2% | 15.4% | 27.5% | 15.1% | 21.6% |
| YTD price | −7.0% | −8.8% | +10.3% | −5.2% | +27.2% | −50.0% |
| From 52-week high | −19.0% | −29.1% | −10.4% | −19.5% | −3.5% | −60.7% |

Peer forward P/Es and FCF yields are SECONDARY (consensus) and VERIFIED (XBRL) respectively; peers' fiscal years differ.

**Market benchmark (SECONDARY, FactSet):** S&P 500 forward 12-month P/E **17.1x** on Nov 20, 2026 (5-yr avg 19.8x, 10-yr 19.1x); trailing 22.9x. On Nov 5 Information Technology traded at 17.3x forward, below its 25-year average (20.0x). S&P 500 Dec 4 close 7,297 (YTD +6.6%, −6.7% from its Oct 6 high; VERIFIED yfinance).

**Reading:** MSFT (~20.6x NTM) and GOOGL (~19.2x CY27) trade at ~12–20% premiums to an unusually cheap market; META is now cheaper on forward earnings with similar FCF yield. Among AI-capex spenders, MSFT has the best cash conversion; GOOGL is middling; AMZN and ORCL are FCF-negative.

---

## 5. Red team

### 5.1 MSFT — "it is not actually cheap" (steelman against Hooman's thesis)

1. **Earnings are flattered by capitalization.** TTM cash capex $135.9B (+$20.7B finance-lease assets) versus $38.3B depreciation. Until depreciation catches up, P/E understates economic cost; on FCF the stock is at its 97.5th-percentile 10-year valuation (VERIFIED).
2. **The business model changed, so history is the wrong anchor.** The 34x median P/E was earned by an asset-light software company with capex ~23% of revenue and a 3–5% FCF yield. Today capex is 43% of revenue, there are $364.6B of uncommenced leases and $71B of finance-lease debt. A more capital-intensive hyperscaler arguably deserves a lower multiple than its own history (interpretation).
3. **OpenAI is a single-counterparty risk inside both revenue and backlog.** 10.8% of quarterly revenue and rising receivables (VERIFIED); a large share of RPO (~45% in Jan 2026, SECONDARY/UNVERIFIED today); WSJ reports OpenAI ~20% below its own Q4 revenue target (SECONDARY).
4. **The market is cheap, so relative "cheapness" is weak.** S&P at 17.1x forward; MSFT ~20% premium; META 18.5x with faster growth (SECONDARY).
5. **It was cheaper five months ago.** June 2026: $352.83 close, 22.2x trailing P/E (VERIFIED). Nothing guarantees the June low is the floor in a hiking cycle.
6. **Funding needs are emerging:** first large note sale ($25B, coupons up to 6.35%) one week after the quarter (VERIFIED).

**Rebuttal (bull case):** 49.8% operating margin, 18.8% growth, 30% ROIC proxy, positive FCF while peers are negative, Azure guided to accelerate to 49–50%, FY28 consensus implies 18.5x, and the OpenAI stake (~$135B, SECONDARY) is a non-operating asset. These support "fair-to-good value for quality" — just not "cheap" on cash.

### 5.2 GOOGL — both directions

**Against buying ("not cheap"):** ~44% of TTM GAAP net income is after-tax investment gains (other income $130.7B × 0.79 / $235.7B), so the 14.8x GAAP P/E is not a real discount; core multiple 26–27x is near its 5-year median; FCF was negative for two quarters; buybacks stopped; equity (common + preferred + ATM) and a ~$114B rise in debt since Dec 2024 (plus €6B and C$6B in November) fund capex that will rise further in 2027; P/S is in the 73rd percentile; consensus 2027 EPS falls 24% (VERIFIED/SECONDARY as labelled).
**For buying ("it is cheap"):** fastest growth of the group (+25%), Cloud +103% at a 36% margin with a $561B backlog, Search still +12% with record query growth, ~$200B+ of SpaceX and Anthropic stakes plus other private holdings (SpaceX VERIFIED; Anthropic SECONDARY), −29% from the high and ~19x 2027 earnings. If capex converts to Cloud profit as quickly as Q3 suggests, today's price could look cheap in hindsight. This is a growth-and-execution bet, not a value purchase.

---

## 6. What would change the verdict

**MSFT → clear buy if any one of:**
- Price **≤ ~$395–420** with unchanged estimates (≈18–19x blended NTM; ≈22x trailing GAAP = June-2026 10-yr low).
- **FY27-Q2 report (late January 2027)** shows: Azure ≥ ~45% (cc), capex ≥ $50B with FCF still positive, operating margin ≥ ~45% despite depreciation, and no deterioration in OpenAI receivables or OpenAI revenue disclosure.
- Disclosure that the OpenAI share of RPO has fallen materially, or OpenAI financing/revenue stabilizes.

**MSFT → downgrade to expensive / avoid if:** OpenAI cuts or renegotiates Azure commitments; Azure growth falls below ~35%; FCF turns negative; FY27 consensus EPS is cut >5%.

**GOOGL → clear buy if any one of:**
- Price **≤ ~$235–255** (≈16–17x 2027 consensus; ≈10th-percentile 10-yr core P/E).
- Two consecutive quarters with capex/OCF < ~80% and positive FCF, or 2027 capex guidance (Q4 report, ~early Feb 2027) that is flat rather than "significantly" higher.
- Search & other growth holding ≥ ~10% and Cloud margin ≥ 30% while dilution stops (ATM unused, buybacks resume).

**GOOGL → downgrade if:** Search growth < ~5%, Cloud margin falls back below ~20%, further common-equity raises, or adverse antitrust appeal outcomes.

**Cheapest next validation step:** re-run `data/fetch_market.py` + `data/analyze.py` after each company's next 8-K earnings release (MSFT ~late Jan 2027; GOOGL ~early Feb 2027) and check the gates above.

---

## 7. Household context (facts only)

- JQUA held **MSFT 2.06%** and **GOOGL 1.47%** on Oct 30, 2026 (prior project report; official JQUA holdings file). Any direct position adds to that look-through.
- Adobe is ~57% of net worth (from brief, not re-verified). MSFT and GOOGL are both software/AI-platform exposures; **MSFT is the closer overlap with Adobe's enterprise-software/AI seat model**, and Adobe itself is −37.5% YTD at $218.60 (VERIFIED, yfinance) — the household is already carrying a large position in the same "seat-based software vs AI" debate that is pressuring MSFT.
- **GOOGL tax lot flag:** 16 GOOGL sold Oct 30, 2026 at $280.9362 for a provisional $257.02 short-term loss. The 30-day after-sale window ended Nov 29, so a Dec 4 or later purchase is outside it. **Confirm** there were no GOOGL or GOOG purchases (GOOG may be treated as substantially identical) in any account — including IRAs and the spouse's accounts — from Sep 30 to Nov 29 before relying on the loss.

---

## 8. Method, caveats and reproducibility

- **Scripts (all in `data/`):** `fetch_sec.py` (EDGAR submissions + companyfacts → `data/raw/`), `fetch_doc.py` (8-K text), `xbrl_quarters.py` (quarterly series → `*_quarterly_xbrl.csv`), `fetch_market.py` (yfinance snapshot → `market_snapshot.json`, monthly/daily closes), `analyze.py` (all multiples, percentiles, trends → `analysis.json`, `*_history_multiples.csv`). Run with `uv run --quiet --with yfinance --with curl_cffi --with pandas --with requests python <script>`.
- **Quarterly flows:** direct 3-month XBRL facts; fiscal-Q4 and cash-flow quarters derived as year-to-date minus prior year-to-date. Small restatement differences are possible.
- **History:** market cap = month-end close (unadjusted for dividends, split-adjusted) × latest diluted weighted shares; fundamentals from the latest quarter ending ≥35 days before the month label. GOOGL pre-2022 diluted shares are not in undimensioned XBRL, so they are derived as net income ÷ diluted EPS and split-adjusted ×20 (3-quarter rolling median). "10-yr" = 120 month-ends Dec 2016–Nov 2026.
- **NOPAT** uses an ASSUMED 18% tax rate for both companies across all periods; it removes investment gains/losses (critical for GOOGL in 2026 and MSFT's OpenAI items).
- **yfinance anomalies (not used):** `freeCashflow` shows $3.0B (MSFT) and −$1.2B (GOOGL), inconsistent with filed OCF − capex; `trailingPE` for GOOGL (14.8x) includes investment gains.
- **Not done:** EV-based history (net-cash history not reconstructed); consensus history; segment-level DCF.

---

## 9. Sources

Primary (SEC EDGAR; accessed 2026-12-04):
- Microsoft FY27-Q1 earnings release (Oct 28, 2026): https://www.sec.gov/Archives/edgar/data/789019/000119312526436122/msft-ex99_1.htm
- Microsoft 10-Q for quarter ended Sep 30, 2026: https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm
- Microsoft 8-K, $25B notes (Nov 4, 2026): https://www.sec.gov/Archives/edgar/data/789019/000119312526447173/d178557d8k.htm
- Microsoft 8-K, director departure (Nov 5, 2026): https://www.sec.gov/Archives/edgar/data/789019/000119312526448357/d177209d8k.htm
- Microsoft 8-K, segment recast (Oct 28, 2026): https://www.sec.gov/Archives/edgar/data/789019/000119312526436149/msft-20261028.htm
- Alphabet Q3-2026 earnings release (Oct 28, 2026): https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm
- Alphabet 10-Q for quarter ended Sep 30, 2026: https://www.sec.gov/Archives/edgar/data/1652044/000165204426000084/goog-20260930.htm
- Alphabet 8-K, €6B notes (Nov 5, 2026): https://www.sec.gov/Archives/edgar/data/1652044/000119312526449835/d174184d8k.htm
- Alphabet 8-K, C$6B notes (Nov 24, 2026): https://www.sec.gov/Archives/edgar/data/1652044/000119312526475973/d91615d8k.htm
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json ; https://data.sec.gov/api/xbrl/companyfacts/CIK0001652044.json ; peers AMZN CIK0001018724, META CIK0001326801, AAPL CIK0000320193, ORCL CIK0001341439 (same URL pattern)
- Submissions: https://data.sec.gov/submissions/CIK0000789019.json ; https://data.sec.gov/submissions/CIK0001652044.json

Market data: Yahoo Finance via yfinance (prices, shares, consensus EPS), pulled 2026-12-04 16:23 PT — saved in `data/market_snapshot.json`.

Secondary (accessed 2026-12-04):
- FactSet Earnings Insight, Nov 20, 2026 (S&P 500 forward P/E 17.1x): https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_112026A.pdf
- FactSet, "Lowest forward 12-month P/E in more than 3 years" (Nov 9, 2026): https://insight.factset.com/lowest-forward-12-month-p/e-ratio-for-the-sp-500-in-more-than-3-years
- Investing.com, "Why is Microsoft stock sliding today?" (Dec 4, 2026): https://www.investing.com/news/stock-market-news/why-is-microsoft-stock-sliding-today-93CH-5067623
- Yahoo Finance/GuruFocus, "Microsoft stocks fall 2.9% as OpenAI revenue report clouds its 27% stake" (Dec 4, 2026): https://finance.yahoo.com/markets/stocks/articles/microsoft-stocks-fall-2-9-192519013.html
- Yahoo Finance, "Microsoft just dropped 10% in a month" (Dec 3, 2026): https://finance.yahoo.com/markets/stocks/articles/microsoft-just-dropped-10-month-225750231.html
- CNBC, Microsoft FY27-Q1 results (Oct 28, 2026): https://www.cnbc.com/2026/10/28/microsoft-msft-q1-earnings-report-2027.html
- Microsoft IR FY27-Q1 press release page: https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast
- Motley Fool, "Down 13%, is Microsoft a buy now?" (Nov 26, 2026): https://www.fool.com/investing/2026/11/26/tech-stock-sell-off-down-13-is-microsoft-a-buy-now/
- FourWeekMBA, OpenAI ~45% of MSFT RPO (Jan 29, 2026): https://fourweekmba.com/microsofts-625b-commercial-backlog-45-from-openai/
- TGM Charts GOOGL vs MSFT (Dec 3, 2026): https://tgmcharts.com/compare/GOOGL-vs-MSFT ; BusinessQuant (Dec 3, 2026): https://businessquant.com/compare/googl-vs-msft/
- Zacks, GOOGL Q3 call highlights (Nov 4, 2026): https://www.zacks.com/stock/news/3023048/googl-q3-earnings-call-highlights-ai-growth-and-spending-pressures
- Zacks, "Alphabet drops 15% in a year" (Nov 26, 2026): https://www.zacks.com/stock/news/3035835/alphabet-drops-15-in-a-year-buy-sell-or-hold-the-stock
- Seeking Alpha GOOGL estimates: https://seekingalpha.com/symbol/GOOGL/earnings/estimates ; Tenet Investing GOOG (Dec 3, 2026): https://tenetinvesting.com/stock/GOOG/analyst
- Yahoo Finance, Anthropic IPO ownership (Nov 17, 2026): https://finance.yahoo.com/markets/stocks/articles/anthropic-ipo-filing-shows-amazon-141838999.html ; WSJ live coverage (Nov 19–20, 2026): https://www.wsj.com/livecoverage/anthropic-ipo-stock-market-today-11-19-2026/card/anthropic-s-giant-shareholders-amazon-and-google-5UXKsjArtzSltPiBXgMD
- National Law Review, ad-tech remedies (Sept 18, 2026): https://natlawreview.com/article/court-declines-order-adx-divestiture-google-ad-tech-case
- Statwharf / Keenverdict search statistics citing StatCounter and Pew (Nov 2026): https://www.statwharf.com/research/google-search-statistics/ ; https://keenverdict.com/search-engine-statistics
- Prior project context (not edited): `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/ai_quality_silver_2026-11-01/SUMMARY.md`
