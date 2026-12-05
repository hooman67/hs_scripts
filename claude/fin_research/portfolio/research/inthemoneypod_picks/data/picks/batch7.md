# In the Money (Amber Kanwar) — pick extraction, batch 7

This file only records what the guests said. It has no valuation work and is not financial advice.
Numbers quoted from the shows are labelled **GUEST CLAIM** or **HOST CLAIM** and have not been checked.

**Source warning:** the transcripts are **local Whisper ASR** of the publisher audio (mlx-whisper
large-v3-turbo), not YouTube captions. Company and person names are often misheard. Examples here:
"Canaxis / Knaxus / Connectus" means Kinaxis, "Synovus" means Cenovus, "Callion" means Calian,
"NFlex" means Enerflex, "Wheelhouse Capital" means Wealhouse Capital Management, "Qopt" means
NVIDIA cuOpt, and "Garobi" probably means Gurobi. I resolved names from context, the
inthemoneypod.com recaps, the YouTube description snippet (via web_search), a Kinaxis press release and
web_search. Anything I could not confirm is marked UNVERIFIED or ASSUMED. Size classes are ASSUMED from
general knowledge. Publish dates come from `publishDate` in the YouTube watch-page HTML (fetched
2026-12-04).

Machine-readable companion: `batch7.json` in the same folder (23 rows; WSP and Stantec are separate rows; context-only names are excluded).

---

## Pair A — Razat Gaurav (Kinaxis CEO): company interview, not a fund-manager pick

### Episode metadata

| Field | Value |
|---|---|
| Episode | "Software Stocks Crashed. This CEO Says the Business Has Never Been Stronger.": https://www.youtube.com/watch?v=6J8iP8-x4fY (about 62 min) |
| Pro Picks short | None. This is a single CEO interview with no Pro Picks segment and no past-pick recap. |
| Publish date | 2026-10-22 05:53 PT. Source: `publishDate` in the YouTube watch-page HTML. The previous Kim Shannon episode (Pair B) ends by promoting this one as "our next episode". |
| Guest | Razat Gaurav, CEO of Kinaxis since January 2026 (on air: started January 8). Before that he was CEO of Planview and LLamaSoft (source: kinaxis.com leadership page via web_search). On air he said he is an Indian citizen and a US permanent resident. |
| Firm | Kinaxis Inc. (TSX: KXS), an Ottawa-based supply-chain planning software company. |
| Other people named | Herb Yeh, CFO and Chief Strategy Officer (effective 2026-07-27, per the Kinaxis press release; the ASR says "Herb"). Scott Morrison of Wealhouse Capital Management, a Kinaxis shareholder and earlier show guest, is quoted by the host. |

### ⚠️ Conflict of interest

**This is the company's own CEO promoting his company. It is not an independent recommendation.**
The CEO is paid in part in equity and says a large share of employees hold equity. He is in a Q3 quiet
period, so he gave no new numbers. Treat everything he says as management messaging, not as a pick
from an independent manager. Kinaxis is listed as a candidate below only so that it reaches the
screen. It has no guest track record to check.

### Pick table

| Company | Ticker (exch) | Country | Size (ASSUMED) | Call | Scope | Thesis (paraphrase) | Timestamps |
|---|---|---|---|---|---|---|---|
| Kinaxis | KXS (TSX) | Canada | mid | **Featured company (CEO interview, conflicted)** | IN | The CEO says the business is stronger than ever even though the stock fell about 30% in the SaaSpocalypse. He says Kinaxis is a system of record and a supply-chain model, with optimisation and machine-learning engines, so LLMs and vibe-coding cannot replace it. Pricing was never per seat; it is consumption-based (Maestro Activity Units). The balance sheet has no debt. A US dual listing is planned, and NVIDIA cuOpt makes optimisation runs faster. GUEST CLAIM: H1 beat consensus and guidance; EBITDA margins of 25–27%; zero debt and more than $300M cash; R&D up 23–25% this year; about 450 customers and nearly $500M ARR; seats are less than 15% of revenue; Canada is less than 5% of revenue; cuOpt runs 12–14× faster; aims to double or triple the business. HOST CLAIM: revenue has doubled since 2023. | 09:12–12:50 (SaaSpocalypse); 14:10–25:13 (LLM moat); 26:02–31:34 (pricing and margins); 38:02–39:46 (balance sheet); 50:32–52:40 (US listing, NVIDIA); 55:16–56:39 (takeover question) |

**Other names mentioned (context only, not recommendations, not in JSON):** customers Unilever, Merck,
Qualcomm, General Motors, ExxonMobil and Ford; partners Google (DeepMind and Gemini), Databricks and
NVIDIA; LLM vendors Anthropic and OpenAI; Shopify and Oracle as examples of companies that hired
investment bankers as CFO. **Takeover angle:** HOST CLAIM, quoting an earlier episode: Scott Morrison
(Wealhouse) said he would not be surprised if Kinaxis were taken over. The CEO said the company is not
for sale but the board would evaluate any offer under its fiduciary duty (55:16–56:39).

### Past-pick review

None. This was not a Pro Picks appearance.

### CEO's macro and industry view

- The market's "SaaSpocalypse" fear is wrong for system-of-record and optimisation software. He
  says LLMs are one layer of the enterprise stack, not the whole stack.
- AI capex is a typical front-loaded technology over-investment, like telecom and the dot-com era. He
  expects bubbles may burst but says fundamentals win in the long run.
- Token pricing is "highly subsidized" by labs that are burning cash. Kinaxis is balancing token
  costs against headcount costs, and token use is still accelerating.
- Tariffs, wars, the Strait of Hormuz and AI-data-center supply constraints raise demand for supply-chain
  scenario planning.
- **Disclosures and admissions:** there was no stock-ownership disclosure on air, but he is the CEO
  and therefore conflicted. He admitted the valuation "suffered" in the SaaSpocalypse and said he is "not
  an expert in stock prices".

---

## Pair B — Kim Shannon (Sionna Investment Managers): value, inflation and Canada

### Episode metadata

| Field | Value |
|---|---|
| Full interview | "Forget the S&P 500. Inflation Could Make Canada the Better Bet": https://www.youtube.com/watch?v=QYdI010V7Bw (about 57 min) |
| Pro Picks short | "3 Canadian Stocks to Buy for the Next Inflationary Era": https://www.youtube.com/watch?v=vyS0fzBPNMU (about 15 min) |
| Pairing | CONFIRMED. The short is a near-verbatim re-cut of the full episode at about 38:51–54:00 (short time ≈ full time − 38:51). The inthemoneypod.com Pro Pick recap and the Spotify description name Kim Shannon and the same three picks. |
| Publish date | Full: 2026-10-20 12:18 PT. Short: 2026-10-20 17:24 PT. Source: `publishDate` in the YouTube watch-page HTML. |
| Guest | Kim Shannon, Founder and Co-Chief Investment Officer, Sionna Investment Managers (per the inthemoneypod.com recap and Spotify). She describes herself as a 40-year value investor and a "relative value manager" who stays within ±5% of the benchmark in every sector. She runs the banking segment. Her previous appearance was 2025-09-16. |
| Fund(s) | Sionna's Canadian-focused and international value strategies (fund names not given on air). She invests in Canadian stocks only. The firm separately owns Berkshire Hathaway. She works with a commodities investor whose name the ASR gives as "Alexey Wojak" (UNVERIFIED spelling and affiliation). |
| Host disclosure | The host owns CNQ, TD and Fairfax (02:06 in the full episode). |

### Pick table

| Company | Ticker (exch) | Country | Size (ASSUMED) | Call | Scope | Thesis (paraphrase) | Timestamps |
|---|---|---|---|---|---|---|---|
| Barrick Mining (formerly Barrick Gold) | ABX (TSX); B (NYSE, ASSUMED) | Canada | large | **Top Pro Pick** (repeat; held) | IN (producing major, not a junior) | New management and the Fourmile discovery in Nevada, which she called the best gold find in decades and says is not reflected in the price. A proposed IPO of the North American assets would surface value. Central banks are buying gold because of US-dollar and US-credit worries. GUEST CLAIM: Fourmile holds about 24M oz with about a 25-year life and all-in sustaining costs of US$650–750/oz against gold at about $4,100; record cash flow last quarter; about 10× P/E; 0.8× P/NAV against a 1.2× ten-year average. HOST CLAIM: gold is down from $5,200. | vyS0fzBPNMU 01:21–08:20; QYdI010V7Bw 40:12–47:10 |
| CGI Inc. | GIB.A (TSX); GIB (NYSE) | Canada | large | **Top Pro Pick** (long-held; recently added) | IN | Her "value tech" name, bought out of the SaaSpocalypse wreckage. Its clients (hospitals, banks and governments) are risk-averse and need mission-critical systems, so they will not swap in a home-made agent. The risk of losing US-government contracts has eased after renewals and new awards. HOST CLAIM: about $100, down about 18% from a January peak near $130, with a low near $80. | vyS0fzBPNMU 08:20–11:12; QYdI010V7Bw 47:11–50:03 |
| Algonquin Power & Utilities | AQN (TSX / NYSE) | Canada | mid | **Top Pro Pick** (turnaround) | IN | Utility turnaround. New management (about 1.5 years in) has sold most non-regulated assets and is cutting costs. It has asked regulators to re-rate its allowed ROE. Downside is limited: "fall out of a basement window, you can't fall far." It does both water and power. GUEST CLAIM: 0.9× price/book, a dividend yield near 5%, and a target of at least $12 (peer valuation) from about $7; the stock was $18 in the past. HOST CLAIM: down about 14% in 2026; dividend cut in 2024. | vyS0fzBPNMU 11:12–15:15; QYdI010V7Bw 50:03–54:00 |
| Cenovus Energy | CVE (TSX / NYSE) | Canada | large | Held (past pick; 5% weight, one of her largest; not adding) | IN | "Potentially the new CNQ"; she replaced CNQ with it. She says it is still reasonably cheap with upside. Its management is well regarded and owns a lot of stock, and it is consolidating the basin (MEG; ASR also says "they bought Athabasca", UNVERIFIED). Tailwinds: Canada Strong Act / Bill C-45, possible oil tax relief and more pipelines. GUEST CLAIM: she is about 1% underweight energy. HOST CLAIM: oil at $100 and the stock near a record. | QYdI010V7Bw 17:09–22:03 |
| Bank of Nova Scotia | BNS (TSX / NYSE) | Canada | large | Held (past pick; not adding) | IN | "Value bank" that did well. She trimmed slightly and is modestly underweight banks overall. She would buy more if a US-bank scare makes Canadian banks cheaper. | QYdI010V7Bw 22:03–25:16; vyS0fzBPNMU 00:44 |
| Toronto-Dominion Bank | TD (TSX / NYSE) | Canada | large | Held | IN | Her other bank holding. It did well, and she trimmed it slightly. (The host also owns TD.) | QYdI010V7Bw 22:41–22:57 |
| Fairfax Financial | FFH (TSX) | Canada | large | Held (positive) | IN | Her preferred play is P&C insurers rather than banks or lifecos. Its investment approach (underweight long bonds, then locking in higher yields) should shine as rates rise. GUEST CLAIM: 30–40% expected return from here. (The host also owns FFH.) | QYdI010V7Bw 26:31–29:02 |
| Agnico Eagle Mines | AEM (TSX / NYSE) | Canada | large | Past pick (rotated out into Barrick) | IN | She switched from Agnico to Barrick at the last appearance. HOST CLAIM: AEM +25% versus ABX +47% since then. | vyS0fzBPNMU 00:57–01:17; QYdI010V7Bw 39:48–40:08 |
| Rogers Communications | RCI.B (TSX) | Canada | large | Held (overweight, about 2%+) | IN | Telecom: an acceptable debt exception because the business is regulated. She cautioned that the sector faces financing-cost challenges. GUEST CLAIM: a 2%+ weight against an index weight below 1%. | QYdI010V7Bw 37:56–38:12 |
| Quebecor | QBR.B (TSX) | Canada | mid/large | Held ("great run") | IN | Telecom holding. Few details. | QYdI010V7Bw 38:12–38:16 |
| Life insurers (unnamed; host cites Manulife) | n/a (MFC (TSX) as host example) | Canada | large | Held (unspecified names) | IN | "Yes, we do" own lifecos. She considers P&C the more interesting play. | QYdI010V7Bw 26:16–26:31 |
| WSP Global / Stantec | WSP (TSX); STN (TSX / NYSE) | Canada | large | Watchlist (possibly buying; would not say) | IN | The engineering sector got cheap on AI fears and tax-loss selling. She says quality compounders are now attractive and could benefit from AI. She warned it could be too early given the money flowing out. | QYdI010V7Bw 33:41–35:13 |
| Berkshire Hathaway | BRK.B (NYSE) | USA | large | Owned by the firm (outside her Canadian mandate) | IN | "We do like it." | QYdI010V7Bw 29:39–29:47 |
| Canadian Natural Resources | CNQ (TSX / NYSE) | Canada | large | **Sold** (replaced by Cenovus) | IN | She sold it to fund the stock with "a bigger future" (Cenovus). (The host owns CNQ.) | QYdI010V7Bw 19:40–19:56 |
| Pipelines (sector) | n/a | Canada | — | Caution (macro view) | macro view | They look attractive and are on tax-loss lists, but debt is heavy and financing costs are rising. She would take a starter position at most. | QYdI010V7Bw 37:09–37:56 |

**Shopify:** she has "never owned" it (context, not a call). **Intact:** the host's P&C example; she did
not say she owns it. These are not in the JSON.

### Past-pick review (2025-09-16 appearance; returns are HOST CLAIM as of about 2026-10-20)

| Prior pick | Return stated on air | Status now |
|---|---|---|
| Bank of Nova Scotia (BNS) | +52% | Held, not adding |
| Cenovus Energy (CVE) | about +100% ("doubled") | Held at a 5% weight, not adding |
| Barrick (ABX), switched in from Agnico Eagle (AEM) | ABX +47% (AEM +25% over the same period) | Held and re-picked |
| Average of the picks | +66% (HOST CLAIM, full episode 02:21; also on the inthemoneypod.com scorecard) | — |

Other on-air track-record claims: HOST CLAIM: the TSX is up 25% against the S&P 500's 17% since her
September 2025 call that the TSX was cheap. GUEST CLAIM: Sionna's Canadian funds returned 27–31% over
one year, 4–7% ahead of the benchmark, and 2–4% ahead over five years.

### Guest's macro thesis

- We are about 5 years into a new inflationary cycle. Such cycles last 20–40 years, so she expects at
  least 15 more. GUEST CLAIM: when inflation is above 2.5%, value beats growth by about 11% a year;
  when it is above 4%, Canada has beaten the US by about 8% on average (six episodes since 1970)
  because of its commodity weight.
- She sees 10-year yields above 5% as the point where P/E multiples compress. GUEST CLAIM: Canada's
  10-year is about 3.8%, against 5%+ in four major developed countries. Her model for the period is
  the 1965–82 stagflation, when the market returned about 6% and value about 13%.
- Canada is still cheaper than the US. GUEST CLAIM: TSX P/E is in the low 20s against more than 25
  for the S&P; the dividend yield is double; P/B is about half.
- Gold: central banks are buying, and she sees US "kill the dollar" policy and US credit risk. Gold
  was about 15% of the TSX benchmark; she moved to about 1% underweight (from her usual half weight).
  Oil: reserves are at record lows, Middle East supply is disrupted, and Canada's long-life reserves
  and policy shift (Canada Strong, pipelines) are positives.
- **Value-trap discipline / admissions:** balance-sheet debt is her biggest risk filter. Regulated
  businesses are the exception. She is modestly underweight banks and was willing to go to zero in
  2008–09. She admitted she historically under-owned gold and that one year of outperformance is
  unusual for a value manager. **Disclosures:** she owns all of her picks and held names in Sionna
  funds; the host owns CNQ, TD and FFH.

---

## Pair C — Andrey Omelchak (LionGuard Capital): Build Canada Pro Picks (Oct 15)

### Episode metadata

| Field | Value |
|---|---|
| Pro Picks short | "Pro Picks: 3 Canadian Stocks Poised to Benefit From Billions in Spending": https://www.youtube.com/watch?v=uTPuEoI6kKA (about 20 min) |
| Full interview | "Canada Is Finally Waking Up. These Stocks Could Soar": https://www.youtube.com/watch?v=FErNU1mQwEM. **Not re-transcribed here.** It is already researched in `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/build_canada/SUMMARY.md` (source I1). |
| Pairing | **CONFIRMED.** The short's publishDate is 2026-10-15 16:00 PT, the same day as the Oct 15 episode in build_canada. The YouTube description (web_search snippet) and the inthemoneypod.com recap both name Andrey Omelchak, President, CEO & CIO of LionGuard Capital. Its picks (MAL, EFX, BDGI) and recap (Calian, Canaccord, Bird) match the build_canada interview and past-pick tables. The ASR content also matches build_canada's interview claims: EFX's 1.75 GW, Calian's >60% defence backlog and Canaccord's UK wealth sale. |
| Guest | Andrey Omelchak, President, CEO & CIO, LionGuard Capital Management (Montreal). His previous In the Money appearance was 2026-03-03. |

### Pick table

"Covered" = already analysed in build_canada `SUMMARY.md`. The eight-company comparison there covers
EFX, CGY, BDGI, FTG, VNP, MAL, CF and ELVA. Bird appears only in its past-picks return table.
**Hooman already holds EFX, CGY and BDGI** (as well as FTG and VNP), per the November 6 addendum in that
file.

| Company | Ticker (exch) | Country | Size (ASSUMED) | Call | Scope | Covered in build_canada? | Thesis (paraphrase) | Timestamps |
|---|---|---|---|---|---|---|---|---|
| Magellan Aerospace | MAL (TSX) | Canada | small | **Top Pro Pick** (repeat of the Apr 22 and Jun 26 BNN picks per build_canada) | IN (Canadian small cap) | **YES**: full comparison row (12.9× EV/EBITDA, "cash and governance discount needed") | Under-followed because of a controlling shareholder and low liquidity. Its plants (e.g. Winnipeg: submarine components and missiles) have spare capacity. Offset obligations from the German submarine award and other NATO contracts should bring Canadian work. Record RFPs and high incremental margins. GUEST CLAIM: adjusted EBITDA margin 14%, up from about 8.5%, heading to 16–17%; "very cheap" on numbers two years out. HOST CLAIM: market cap about C$1.7B; Murray Edwards owns about 75% (guest agreed and does not expect a privatisation). | uTPuEoI6kKA 07:09–10:26 |
| Enerflex | EFX (TSX); EFXT (NYSE) | Canada | mid | **Top Pro Pick** ("one of our biggest bets", recently increased) | IN | **YES**: full comparison row; Hooman holds it | Behind-the-meter natural-gas power for data centers, with equipment secured in advance. About two-thirds of the business is recurring infrastructure and aftermarket work. The core business outside data centers is also growing. GUEST CLAIM: a 450 MW award on Oct 1 for FY27–28 delivery, with possible upsizing, followed by >1 GW more, for 1.75 GW committed against a 2 GW target that he expects to rise to about 3 GW; about 4,500 employees. HOST CLAIM: the stock rose about 15% in one day. | uTPuEoI6kKA 10:26–15:04 |
| Badger Infrastructure Solutions | BDGI (TSX) | Canada | mid | **Top Pro Pick** (repeat of the Jun 26 BNN pick per build_canada) | IN | **YES**: full comparison row; Hooman holds it | Largest hydrovac excavator in North America. He thinks the Street underestimates revenue per truck because utilization (route and fuelling optimisation) and pricing are both improving. Truck builds are maxed out. LNG Canada Phase 2 is a driver, and LNG Alaska is an un-priced upside. GUEST CLAIM: 23% organic growth year over year; revenue per truck +14%; about $4T of North American projects in 18 months (he assumes $3T); "beat estimates by a lot next year". HOST CLAIM: up 24% year to date. | uTPuEoI6kKA 15:04–19:24 |
| Calian Group | CGY (TSX) | Canada | small/mid | Past pick (Mar 3), **still held, "getting more excited"** | IN | **YES**: full comparison row; Hooman holds it | "Highly mispriced". Backlog is up since March, margins are expanding, and he expects big contract announcements soon. GUEST CLAIM: >60% of backlog is Canadian defence (build_canada: UNVERIFIED geography); UK training contract; expensive on FY26 but strong on FY27–28. The last quarter was flattered by a front-loaded contract. HOST CLAIM: about 20× forward earnings. | uTPuEoI6kKA 00:50–03:07 |
| Canaccord Genuity | CF (TSX) — not CF Industries | Canada | small/mid | Past pick (Mar 3), held but **reduced** | IN | **YES**: full comparison row | Sum-of-the-parts discount. He expects a UK wealth-business sale but admitted his timing was off. He trimmed when news of the sale lifted the stock. He thinks it is still mispriced but prefers other ideas. | uTPuEoI6kKA 03:07–04:36 |
| Bird Construction | BDT (TSX) | Canada | mid | Past pick (Mar 3), held but **reduced** (would buy on a pullback) | IN | **PARTIAL**: past-picks return table only (+128.8% from Mar 3 to Oct 20); no valuation row | Canadian infrastructure "generational opportunity"; about 100% Canadian business. Exclusive builder of a data center for Bell. The multiple is elevated even two years out, so he expects a sideways period. GUEST CLAIM: management guides to an 8% EBITDA margin; he sees 9.5–10%. | uTPuEoI6kKA 04:36–07:03 |

**Context, not picks:** Canadian Natural Resources (CNQ) comes up only because Murray Edwards is its
chairman and the main shareholder of Magellan. Bell (BCE) is Bird's customer. Neither is in the JSON.
The full Oct 15 episode's other names (5N Plus VNP, Electrovaya ELVA, Firan FTG) are covered in
build_canada and are not repeated here.

### Past-pick review (2026-03-03 appearance; returns are HOST CLAIM as of about 2026-10-15)

| Prior pick | Return stated on air | Status now | build_canada recomputed (Mar 3 → Oct 20, CAD TR) |
|---|---|---|---|
| Calian Group (CGY) | −3% ("the laggard") | Held, more excited | −0.3% |
| Canaccord Genuity (CF) | +6% | Held, reduced | +4.4% |
| Bird Construction (BDT) | +155% | Held, reduced | +128.8% |
| TSX benchmark | +8% (HOST CLAIM) | — | XIC +8.2% |

The host misspoke the date once as "March 6th" (00:54) but said March 3rd, 2026 at 00:44. build_canada
also documents his Jan 16, Apr 22 and Jun 26 pick sets. The latter two include Magellan and Badger, so
two of the three new picks are repeats.

### Guest's macro thesis (from this short; full thesis in build_canada)

- Canada "getting its act together": defence procurement (offset credits on foreign awards such as the
  German submarine deal), infrastructure spending, LNG Canada Phase 2 and possibly LNG Alaska.
- Data-center build-out is constrained by power, so behind-the-meter natural gas is a key solution.
  He acknowledges the debate over AI capex merit and the risk of a higher cost of capital.
- He looks 2–3 years out (FY27–28 earnings) instead of at historical multiples.
- **Admissions and disclosures:** he was wrong on the timing of Canaccord's UK sale. He trimmed
  Canaccord and Bird after they rallied ("I'm not a trader, I'm an investor"). He is a shareholder in
  all the names discussed (the fund holds them; EFX is among the largest).
