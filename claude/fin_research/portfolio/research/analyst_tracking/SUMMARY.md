# Analyst tracking: profiles, current views and how we use them

**As of:** 2026-12-29 (PST) · **Owner:** Hooman Shariati · **Status:** wave 1 complete. Every allocation change below is
a **PROPOSAL, not confirmed**.

Hooman follows a few analysts he trusts, in the sense that they will not knowingly mislead him; they can still be
wrong. Each is **one data point**. This file holds their profiles and current views, a ledger of their calls for later
grading, and rules for how their views feed into `/fin-check`, allocation and buy decisions. It is the canonical file
for this topic. The detailed evidence is in `data/`, indexed in §9.

## Contents

1. [Bottom line](#1-bottom-line)
2. [How to use in /fin-check](#2-how-to-use-in-fin-check)
3. [Gareth Soloway: technical trader](#3-gareth-soloway-technical-trader)
4. [Simon Dixon: geopolitics and money "follow the incentives"](#4-simon-dixon-geopolitics-and-money-follow-the-incentives)
5. [In the Money (Amber Kanwar): 2026 stock-picker ranking](#5-in-the-money-amber-kanwar-2026-stock-picker-ranking)
6. [Where the analysts agree or conflict with our plan](#6-where-the-analysts-agree-or-conflict-with-our-plan)
7. [Proposals awaiting Hooman's decision](#7-proposals-awaiting-hoomans-decision)
   - [7.1 P1 approved: revised names, and Indonesia nickel](#71-p1-approved-revised-names-and-indonesia-nickel-2026-12-30)
   - [7.2 Critical-minerals sleeve: final targets and gates](#72-critical-minerals-sleeve-final-targets-and-gates-2026-12-30)
8. [Calls ledger (grade later)](#8-calls-ledger-grade-later)
9. [Method, limitations, sources and files](#9-method-limitations-sources-and-files)

**Confidence legend:**
- **VERIFIED (said):** we read the analyst saying it in the transcript. It does not mean the claim is true.
- **VERIFIED:** independently checked.
- **SECONDARY:** reputable third-party report.
- **ASSUMED:** our interpretation.
- **UNVERIFIED:** not checked or not checkable.

---

## 1. Bottom line

- **Soloway** (High weight on index, commodity and FX levels; low weight on crash magnitudes).
  - Near term: "upside first, then collapse". S&P 7,550–7,600 and Nasdaq just under 26,000 in early January.
  - Then a choppy Q1, a breakdown starting around mid-2027 and an H2-2027 recession as AI capex peaks. VERIFIED (said).
  - For us this **supports patience** on the MSFT, GOOGL and AMZN price limits ("gates" below) and on the grid names.
  - It also supports **staging** the power, grid and copper buys, holding later tranches for H2-2027 rather than front-loading.
  - **Biggest conflict:** he says oil reaches **"$50 before $100"** in a demand recession, which runs against our oil-shock stagflation base case.
- **Dixon** (High as an incentives lens; low on timing and sizing).
  - The Cuba strike is a resource war over nickel and cobalt; the world is settling into spheres of influence (US–China "G2", bounded escalation).
  - He expects a **stronger dollar** in the near term, plus more debt, inflation and defense spending. He made **no buy or sell calls** in the video.
  - His factual claims checked out well: the Gillon/Sherritt deal, the strikes and the $1.5T defense request.
  - Most of what his worldview implies **we already own**: gold, energy, defense, AI power, a BTC sleeve and cash.
  - The one genuine gap is **Western, non-China critical minerals**: a proposed ~1% staged position funded from the silver trim (§7).
  - **Do not buy Sherritt.**
- **In the Money 2026 ranking.**
  - Top 10: #1 Landau (Waratah) +48.2%; #2 Omelchak (LionGuard) +46.4%; #3 Martin (Rivemont) +40.9%; #4 Lebenthal (Cerity) +19.3%; #5 Rohinton (iA) +17.8%; #6 Nuttall; #7 Morrison; #8 McNamee; #9 Smead; #10 Delevska.
  - The winners were **value and small-cap, idiosyncratic** picks. The losers were momentum and AI-infrastructure names.
  - **Omelchak's #2 rests almost entirely on Bird Construction** (BDT.TO, +139%; we do not own it). Without Bird his picks average −0.1%. His Build Canada appearance scored −3.7% on the show's sheet.
  - The ranking adds **no new conviction** to our Build Canada basket, which is still about +9% overall on our fills.
  - The most broad-based top pickers are **Rohinton and Lebenthal**.
  - **LNG**, which we hold, was picked by both #1 and #4.
- **Three independent sources now lean toward near-term US-dollar strength** (Soloway's dollar-index bull flag, Dixon, and Rick Rule's September call cited on the show). **ASSUMED** implication: don't add trades betting on a weaker dollar now. The long-run hard-asset thesis is untouched.

## 2. How to use in /fin-check

These rules are mirrored in `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/dotclaude/commands/fin_check.md`, section "Analyst inputs" (added 2026-12-29).

1. **Every run:** fetch the newest available "My Trading Game Plan":
   `uv run -q --with yt-dlp --with youtube-transcript-api python3 ~/.claude/scripts/soloway_gameplan.py --n 1`
2. **Extract market-level calls only:**
   - S&P 500, Nasdaq, 10-year yield, US dollar index (DXY), gold, silver, WTI, natural gas (UNG), bitcoin, copper;
   - bias, support and resistance, trigger or invalidation, timeframe;
   - single-stock setups only if we hold or watch the name.
3. **Daily checklist**, from `data/soloway_notes.md` §6:
   - S&P and Nasdaq target or rejection (a 2% pullback is a flag; a 5% drop in two days is a breakdown);
   - whether the 10-year breakout is confirmed, and the dollar's breakout status;
   - gold: $3,425 / $3,530 / $3,650 / $3,850; silver: $38 / $41 / $47 / $50;
   - WTI channel, $72–73.50, and any change in his "$50 before $100" view;
   - UNG reclaiming 3.15–3.16, and his own position;
   - the bitcoin wedge, $44.5k–50.5k;
   - changes in macro narrative: the timing of the H2-2027 recession and the AI-capex peak, the Fed path, China and Taiwan, hyperscalers, power and copper.
4. **Weighting:** his levels can **time a tranche** within our existing gates. They cannot by themselves create a buy or sell signal, or change a gate or a target.
5. **When a new long-form interview appears** (Soloway on David Lin, Dixon, or an In the Money episode with a top-10 picker): extract it, update §3–§5 and the ledger (§8), and flag any change in view.
6. Label his levels "per Soloway (ASR)". Captions can mis-hear numbers and tickers.

## 3. Gareth Soloway: technical trader

**Profile.** Founder of InTheMoneyStocks / Verified Investing.
- A chart-based short-term trader using trendlines, gaps, Fibonacci levels and flags/wedges. He gives precise levels with invalidation points.
- Long physical gold, silver and BTC; he bought UNG on Dec 28, 2026.
- Weak on geopolitics: he called the Cuba strikes "a non-event".
- Long-running narrative of a "Great Depression around 2030".

Details: `data/soloway_notes.md` §1.

**Track record** (SECONDARY; critical and third-party sources):
- **Hits:**
  - 2021 BTC top;
  - the 2026 metals collapse to his ~$3,500 gold support (gold fell from about $5,600);
  - the May 2026 BTC bear flag to $50k, which played out.
- **Misses:**
  - S&P 5,600 by year-end 2026: actual close 7,393 on Dec 29. Direction (an AI-led correction) right, size far off.
  - Repeated BTC support levels in 2026 that broke.
  - 2023–24 crash calls.
- **Third-party scores:** TruthTracking logs a ~46% hit rate on decided calls (partly UNVERIFIED). A hostile source scores him ~35–40%.

**How to weight him (ASSUMED):**

| Use | Weight |
|---|---|
| Index, commodity and FX levels, days to weeks out | **High** |
| Direction over 1–3 months | Medium |
| Macro timing 6–12 months out | Medium-low (his crash timing has run early) |
| Size of predicted drops | **Low** |
| Geopolitics | Low |

**Current big picture** (David Lin interview, 2026-12-29, [`cMDS8Oj6mq4`](https://www.youtube.com/watch?v=cMDS8Oj6mq4); VERIFIED (said)):
- **Path:** upside into January → choppy Q1 → breakdown around mid-year → recession in H2-2027 as AI spending peaks and hyperscaler debt must be serviced.
- **Fed:** 1–2 hikes early in 2027, then cuts in H2 and eventually QE.
- **10-year yield:** about 5% in H1, about 4% in H2, with a floor near 4%.
- **Dollar:** strong short-term, bearish long-term.
- **Gold:** the low is in at $3,425. Bullish on gold for 1–3 years.
- **Oil:** $50 before $100.
- **BTC:** he started buying near $47k; he adds below $40k and at $33–35k.
- **Worst case, longer term:** a 2030–31 collapse.

**Latest game plan** (Dec 29, 2026, [`_3_Mxdi1ClQ`](https://www.youtube.com/watch?v=_3_Mxdi1ClQ); VERIFIED (said)). The Dec 30 episode was not yet available.

| Market | Bias | Levels |
|---|---|---|
| S&P 500 | Bullish, short term (bull flag) | Target 7,550–7,600 (close 7,393) |
| Nasdaq | Bullish, short term | Just under 26,000 (which Nasdaq index is UNVERIFIED) |
| 10-year yield | Rising (breakout mode) | 5.1% spike; confirmation pending |
| Dollar index | Bull flag, breakout unconfirmed | Long term still bearish |
| Gold | Range within a long-term bull | Support $3,530, resistance $3,650; below support, retest $3,425 |
| Silver | Bullish | Support ~$41, resistance $47; "above $50 by late January" (said Dec 24) |
| WTI oil | Neutral to bearish channel | Buy zone $72–73.50 |
| Natural gas | Long UNG | Needs to reclaim 3.15–3.16 |
| BTC | Neutral wedge | $44.5k–50.5k; above that, $58–60k |

**How his view has moved (Dec 24 → Dec 29):** more confident in higher yields and a stronger short-term dollar; his
short-term BTC view has cooled; on natural gas he moved from waiting to long.

## 4. Simon Dixon: geopolitics and money "follow the incentives"

**Profile.** British former investment banker and co-founder of BnkToTheFuture (crowdfunding for crypto and fintech companies).
- A bitcoin maximalist since 2011; argues for full-reserve banking.
- Frames events through his "financial, military and technical industrial complexes" lens.
- He says he does not monetize his channel. His structural bias favours self-custodied BTC and anti-establishment readings.
- **Clear miss:** he raised money for Celsius in 2020 and was later its 7th-largest creditor (SECONDARY).

**How to weight him (ASSUMED):**
- **High** as an investigative "who profits" lens; his Cuba/Sherritt specifics were real and early.
- **Moderate** on the direction of geopolitics.
- **Low** on timing and sizing: he gave no calls, and his framework cannot be proven wrong ("they profit either way").
- **Rule:** Dixon-inspired ideas must pass our normal quality and price gates. Together they should drive no more than **about 2%** of portfolio risk.

**Thesis from the video** (Mario Nawfal show, 2026-12-28, [`uRUEY6pBZaY`](https://www.youtube.com/watch?v=uRUEY6pBZaY)):
- Cuba is a resource war over nickel and cobalt.
  - Trump donor Ray Washburne's Gillon Capital is seeking a 55% stake in Sherritt, which co-owns Cuba's Moa nickel-cobalt mine; it spent $190k lobbying (VERIFIED).
  - The US is now Cuba's largest trading partner, with about $1.3B of energy exports in January–October (VERIFIED).
- Spheres of influence: the US takes Latin America (dollarization, stablecoins) and Europe is weakened into a NATO spender.
- The US and China are a codependent "G2"; chips act as mutual-destruction insurance, so no World War III.
- In the near term: a **stronger dollar**, more debt and inflation, and a $1.5T defense budget (VERIFIED). Data centers are the only US growth engine.
- Host error: the 500kt cobalt estimate is for Cuba, not Venezuela.
- Materiality: Cuba produced about 2,000 t of cobalt in 2025, under 1% of world output (SECONDARY).

**If we believe Dixon: what he implies vs what we already own** (detail in `data/dixon_notes.md` §4.1):

| Dixon element | Already covered? | Proposal |
|---|---|---|
| Resource wars over critical minerals | **No.** No nickel, cobalt or rare-earth holdings | **New ~1% staged position** (§7 P1) |
| Military complex wins either way | Yes: defense 2.0% vs its 1.5% target | Raise the target to 2.0% to match holdings, no new cash (P4) |
| North American energy bloc | Yes: oil about 5.7% vs a 6% target; gas 2.9% | Optionally CVX for half of the XOM re-entry (P5) |
| Debt and war finance → hard assets | Yes: gold about 15% | No change |
| Stronger dollar, dollarization, stablecoins | Partly. Cash is split 50/50 USD/CAD; we hold CRCL (Circle, the stablecoin issuer) | No new trades betting on a weaker dollar |
| Higher yields | VGIT 3.6% vs a 5% target | Fill only on yield spikes (P6) |
| G2, bounded Taiwan risk | China/EM sleeve already in place | No change |
| Bitcoin as the exit (his general view) | Crypto ~1.7% re-priced vs a 2% target | Top up to target on weakness; optional raise to 3% (P3) |

**Red team.** Cuba barely matters to commodity markets, and nickel is in a 109kt surplus at a 2026 low. Our real-asset
bet is already about 36% of the portfolio. BTC fell 45% during 2026's war and oil-shock year. And Dixon gave no calls.
Cost if wrong: about 1% of the portfolio. Cost of ignoring him: small, because most of his worldview is already held.

## 5. In the Money (Amber Kanwar): 2026 stock-picker ranking

**Why we follow her.** She benchmarks every guest's picks, puts her own money in, and is open about selection bias and
the method's limits. Episode: "The Best & Worst of 2026", 2026-12-22,
[`0P36-jLx7zU`](https://www.youtube.com/watch?v=0P36-jLx7zU). Detail: `data/itm_2026_picker_ranking.md`. Full
scorecard: `data/itm_2026_scorecard.csv`.

**Method** (VERIFIED (said)):
- Each appearance is scored by the simple average of its picks' price change from the episode date to 2026-12-11, in local currency, excluding dividends.
- Benchmarks are the S&P 500 and TSX over the same window.
- 53% of 70 appearances beat the S&P; 39% beat the TSX.
- Periods are unequal (Jan–Jul guests had months, Oct–Dec guests weeks), it's one year, and dividends are excluded. **Small sample; luck and style tilt dominate (ASSUMED).**

**Top 10 and honourable mentions.** "Ex-best" is the average after removing the single best pick, a rough test of one-hit dependence.

| Rank | Picker (firm) | Average | Picks | Ex-best | Weight for future picks (ASSUMED) |
|---|---|---:|---|---:|---|
| 1 | Jason Landau (Waratah) | +48.2% | SN +110%, WELL +17%, LNG +17% | +17.0% | Medium. He sold SN at ~30× and called it "probably a short" |
| 2 | Andrey Omelchak (LionGuard) | +46.4% | BDT +139%, CF +11%, CGY −12% | −0.1% | Low-medium. Build Canada appearance −3.7% |
| 3 | Mathieu Martin (Rivemont) | +40.9% | XLY +114%, DBO +11%, LOVE −2% | +4.3% | Low. Microcap cannabis, outside our mandate |
| 4 | Jimmy Lebenthal (Cerity) | +19.3% | ABBV +35%, LNG +31%, CSCO −8% | +11.5% | **Medium.** Value investor, anti-AI-trade, broad-based |
| 5 | Dan Rohinton (iA Global) | +17.8% | V +32%, META +14%, MSFT +8% | +11.0% | **Medium.** All three picks positive; views hyperscalers as value |
| 6 | Eric Nuttall (Ninepoint) | +17.6% | ATH +33%, WCP +14%, OVV +6% | +9.8% | Medium, for energy only. Back in January 2027 |
| 7 | Scott Morrison (Wealhouse) | +16.2% | ZETA +77%, SHG −11%, BBOX −17% | −14.0% | Low (one hit) |
| 8 | Jordan McNamee (Optimist) | +15.4% | FA +87%, W +22%, TDUP −62% | −20.4% | Low |
| 9 | Bill & Cole Smead | +15.4% | APA +51%, UNH +27%, SCR +19%, WFG −6%, FITB −14% | +6.4% | Low-medium |
| 10 | Ivana Delevska (Spear) | +15.3% | ANET +33%, COHR +16%, KLAC −3% | +6.5% | Low. Her October appearance was −34.8% |
| HM | Bob Thompson | +14.7% | FGLS +49%, NTR +7%, EWZ −12% | −2.3% | Low-medium |
| HM | Rick Rule | −19.2% | AEM, EQX, TLO | — | Picks low. **His September macro call was right** (stronger dollar → commodities weak) |

**Worst picks:** USA Rare Earth USAR −77% (Sebastian); ThredUp −62%; YGLD −57%; MasTec −53%; CATL −53%; Boston
Scientific −52%; NVDA −45% (Eisman). The losers were high-multiple, momentum and AI-infrastructure names.

**For our holdings** (show's figures; detail in `data/itm_2026_picker_ranking.md` §4):
- **Omelchak and Build Canada.**
  - The ranking winner is **Bird (BDT.TO), not Badger (BDGI.TO)**.
  - Show figures on our holdings: CGY −11.5% (March pick), EFX −20.8%, BDGI −5.1%. Nothing was said on air about EFX, BDGI, VNP or FTG.
  - The basket is about **+9.3%** on our fills (Dec 29). The Build Canada verdicts stand.
- **LNG:** picked by #1 and #4; we hold it.
- **CGI (GIB.A):** positive for both pickers who chose it.

**Flagged for a later research wave** (not valued yet):
- FA (McNamee): ~13× forward earnings per the guest; UNVERIFIED.
- V and META (Rohinton).
- WCP and OVV (Nuttall): but the oil sleeve is near target.
- FITB (Smead): the host interviews the Fifth Third CEO in February.
- APA and CSCO.
- **Do not chase** SN or BDT.

**Name discrepancies to fix in the In the Money picks SUMMARY** (not edited here):
- The show lists "Sam Baldwin", not "Matt Baldwin".
- It lists "Maria Jelescu Dreyfus", not "Tina Dreyfus".
- McSweeney is missing from the show's scorecard.

## 6. Where the analysts agree or conflict with our plan

| Our plan element | Soloway | Dixon | In the Money signal | Net read (ASSUMED) |
|---|---|---|---|---|
| Cash as dry powder; wait for the crash | **Agrees.** Buy window from mid-2027 | Partly conflicts: volatile, but no collapse | Value and small-cap pickers won 2026 | Keep the plan. The melt-up watch matters through January (Soloway expects S&P 7,550–7,600) |
| MSFT, GOOGL, AMZN only at gate prices | **Agrees.** A January rally takes them further from the gates; H2 breakdown | Data centers are the only growth engine (cuts both ways) | Rohinton sees hyperscalers as value | Keep the gates (MSFT $420/$395, GOOGL $235–255, AMZN $225); expect fills more likely in H2 |
| Power producers and grid (2027 theme) | **Caution.** AI capex peaks in H2-2027 | Supportive (data centers) | AI-infrastructure losers (MasTec −53%) | Buy only at gates and in stages (VST and CEG are inside their gates now); keep later tranches for H2 |
| Oil-shock stagflation; energy front-loaded | **Conflict:** "$50 before $100" in a demand recession | Agrees on higher energy prices | LNG and E&P picks did well | Stress-test the energy sleeve at $50 WTI. Keep the playbook's sell-into-Phase-2 rule. **Make any new oil buy (XOM or CNQ) small** |
| Gold anchor (15%) | **Agrees.** Low in at $3,425 | Compatible | Gold reportedly down 30% in 2026 | No change. Add on weakness using his $3,425–3,530 levels |
| Weaker dollar (long-run) | Short-term dollar bull flag; long-term bearish | **Stronger dollar** near term | Rule: dollar up, commodities down | **Three sources lean to a stronger dollar near term.** No new weak-dollar trades; long-run hard-asset hedge unchanged |
| VGIT / duration | 10-year ~5% in H1, ~4% in H2 | Higher yields | — | Fill VGIT only on yield spikes (10-year ≥ 5.25% proposed) |
| Copper and critical minerals | Recession is negative for copper (November comment) | Resource wars, Western minerals | USAR −77% warns against speculative rare-earth names | Stage copper later. Critical minerals only via diversified ETF or quality names (§7) |
| Healthcare (AZN, RHHBY, LLY, VHT) | Rotation to defensives when the AI trade rolls over | — | ABBV and UNH winners; BSX −52% | Supports the defensive healthcare buy list at gates |
| China/EM small | Agrees: Taiwan path risk | G2, bounded risk | BABA −43.5% (Strauss) | No change |
| ADBE at ~57% of net worth | Tech breaks down in H2-2027 | — | — | Reinforces diversifying away from ADBE before mid-2027 |

## 7. Proposals awaiting Hooman's decision

None of these are confirmed. No sheet edits have been made.

| # | Proposal | Size | Source |
|---|---|---:|---|
| P1 | Western critical minerals: widen the industrial-metals target from 1% to 2%. REMX 0.5% (buy in thirds at ≤ $47.5 / $44 / $41.5), NEO.TO 0.25% (≤ C$26), and GLNCY (≤ $11.5) or VALE (≤ $9.3) 0.25%. Funded from the planned WPM/silver trim so the real-asset share stays ~36% | +1.0% (~$6.1k) | Dixon |
| P2 | Do not buy Sherritt (S.TO): heavy dilution, sanctions and US-person risk | 0% | Dixon red team |
| P3 | Crypto: top up to the 2% target on weakness. Optional raise to 3% with buys at BTC ≤ $45k and ≤ $40k (Soloway's ladder is similar) | +0.3% (+1% optional) | Dixon / Soloway |
| P4 | Defense target from 1.5% to 2.0% to match holdings; no new cash | 0 | Dixon |
| P5 | Oil re-entry: keep any new XOM or CNQ buy small given Soloway's $50 case; optionally CVX (≤ ~$200) for half the XOM slot | 0 net | Soloway / Dixon |
| P6 | VGIT: add only when the 10-year is ≥ 5.25% | ≤ 1.4 points | Soloway / Dixon |
| P7 | Re-price the static physical-gold and BTC rows in the sheet (overstated by ~$11.3k) | — | Data fix |
| P8 | Research wave 2 on the In the Money flags: LNG refresh, FA, V/META, FITB | — | In the Money |

### 7.1 P1 approved: revised names, and Indonesia nickel (2026-12-30)

**[CONFIRMED BY USER]** Hooman approved P1 on 2026-12-30 and asked us to make sure the names are right.
The name check changed two of the original slots. The sizes and gates below are **proposals**, not orders.
Details and sources are in [data/critical_minerals_name_check.md](data/critical_minerals_name_check.md)
and [data/indonesia_nickel.md](data/indonesia_nickel.md).

**What changed and why**

- **REMX is dropped.** It fails the "Western, non-China" test: 31% is China- or Hong Kong-listed
  (China Northern Rare Earth is the top holding at 7.7%) and 32.5% is lithium.
  - VERIFIED: VanEck holdings file dated 2026-12-29.
- **SETM is also rejected.** It is mostly uranium, copper and silver, so it would add silver while we are
  trimming silver.
- **VALE is dropped in favour of GLNCY.**
  - Nickel is only about 3–4% of Vale's EBITDA, and Brazil has a new 10% dividend tax (SECONDARY).
  - Vale is not an Indonesia proxy either: its PT Vale Indonesia stake is about 1.5% of Vale's market
    value (SECONDARY).
  - Glencore is mostly copper, coal and trading; nickel and cobalt are probably under 10% of its EBITDA
    (ASSUMED). That suits our underweight copper sleeve.

**Revised P1 slots** (~1.0% total; prices are the 2026-12-30 close from yfinance, VERIFIED)

| Name | What it is | Weight | Last | Buy in thirds at | Account | Gap to first gate |
|---|---|---:|---:|---|---|---:|
| LYSDY | Lynas, the largest rare-earth producer outside China (Australia/Malaysia); OTC ADR | 0.25% | $11.00 | ≤ $10.25 / $9.25 / $8.25 | Schwab taxable | −6.8% |
| REXC | Sprott Rare Earths Ex-China ETF; US-listed, 0% China; $74M AUM, about half pre-revenue juniors | 0.25% | $13.65 | ≤ $12.75 / $11.75 / $10.75 | Schwab or Questrade RRSP | −6.6% |
| NEO.TO | Neo Performance Materials; cheapest (~5.5× 2026 EBITDA), but ~74% of EBITDA is hafnium/gallium and some plants are in China | 0.25% | C$29.56 | ≤ C$27 / C$24.5 / C$22 | Questrade RRSP | −8.7% |
| GLNCY | Glencore ADR; copper, coal and trading, plus nickel and cobalt; OTC | 0.25% | $12.39 | ≤ $11.75 / $11.00 / $10.25 | Schwab taxable | −5.2% |

Placement notes:
- LYSDY and GLNCY trade OTC, so they can't go in the Questrade RRSP or TFSA. Use Schwab.
- The tax notes are ASSUMED (foreign operating companies are generally not PFICs; Australian franking
  credits don't help a US taxpayer). Confirm with a cross-border tax adviser.

**Indonesia nickel (Hooman's request)**

- **Verdict: 4/10, up from 3.5.**
  - Indonesia's hold is real: about 63–65% of world mine output and 47–49% of refined nickel. In 2026 it
    cut ore quotas about 30% and raised its benchmark ore prices.
  - But the value goes mostly to the Indonesian government and to Chinese smelter owners (about 75% of
    smelting capacity), not to shareholders.
  - Nickel is about $14.6k/t, roughly flat on the year, and INSG forecasts surpluses of 19kt in 2026 and
    70kt in 2027 (SECONDARY).
- **Account access:**
  - Questrade trades only Canadian and US markets. US over-the-counter (OTC) stocks are allowed only in
    the cash account.
  - The US lines of PT Vale Indonesia (PTNDY, ~130 shares/day) and Antam (PAEKY) barely trade.
  - Schwab charges $50 per trade for foreign ordinary shares, and Jakarta-listed shares can be bought only
    by phone through a Schwab Global Account.
- **Most practical vehicle:** NIKL (Sprott Nickel Miners ETF, US-listed, about 49% Indonesian operators).
  - Proposed size 0.25% (~$1.5k), bought in thirds at ≤ $9.25 / $8.50 / $7.75.
  - Last close $9.30 (yfinance, VERIFIED), 55% below its 52-week high and 0.5% above its first gate.
  - Account: Schwab taxable or Questrade RRSP.
  - Main risk: it is tiny ($32.7M AUM, ~36k shares/day), so it could close.
- **Open sizing question:** P1 plus NIKL is 1.25% (~$7.6k). That is still within the ~2% cap on
  Dixon/critical-minerals risk, but it needs Hooman's decision. The alternative is to fit NIKL inside 1.0%
  by cutting another slot.

**Invalidate if:**
- China's rare-earth export controls are lifted durably and prices outside China converge with China's.
- Lynas loses its US DoD and Texas plans.
- NEO's hafnium and gallium margins collapse.
- Indonesia reverses its quota cuts, or the nickel surplus widens past 100kt.

<details>
<summary><b>Q (2026-12-30): Why avoid Chinese rare-earth companies when China does most of the processing? If we buy NIKL, why is Vale out? Which names would we pick purely on company health and risk/reward?</b></summary>

**1. Why not own the Chinese processors?**
- China's processing dominance is real. But the value mostly goes to Beijing, not to minority shareholders.
  - Producers such as China Northern Rare Earth are state-controlled.
  - Their volumes, export quotas and domestic prices are set by the state.
  - This is the same pattern as Indonesian nickel. (ASSUMED, from the REMX check and the Indonesia report.)
- The slot is a hedge against China using supply as a weapon. In that scenario:
  - Prices outside China rise, which helps Lynas and MP.
  - Chinese producers have their exports capped.
  - Foreign holders of Chinese shares face sanctions, delisting and capital-control risk.
  - So Chinese producers do the opposite job of the hedge. (ASSUMED reasoning.)
- REMX's bigger problem is the 32.5% in lithium, a separate and oversupplied market.
  (VERIFIED: VanEck holdings file, 2026-12-29.)
- Owning China's producers would be a different thesis ("China wins"). It is a legitimate bet but not the
  one approved.

**2. NIKL vs Vale.**
- The two did different jobs.
  - Vale was in the plan as a nickel/cobalt major, but owning it means owning an iron-ore company that sells
    to China. Nickel is about 3–4% of its EBITDA, and its Indonesia stake is about 1.7% of its market value.
    (ASSUMED arithmetic from §4 of the name check.)
  - NIKL answers the separate Indonesia request: about 49% Indonesian nickel operators.
- Honest caveat: NIKL is not "Western-aligned" either. Its Indonesian holdings have Chinese smelter partners
  (Tsingshan and others; SECONDARY, Indonesia report). On a health-first test NIKL fails: a $33M fund
  holding a market the Indonesia report scores 4/10.

**3. Health-first list.** Yahoo data pulled 2026-12-30 (SECONDARY); vendor figures mix currencies for VALE
and SMMYY, so treat those with care.

| Name | Fwd P/E | EV/EBITDA | ROE | Net debt / EBITDA | Yield | Off 52w high | Health verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| Rio Tinto (RIO) | 9.6 | 6.4 | 19% | 0.58 | 6.0% | −32% | **Pick: best value among quality majors.** Iron ore, copper, lithium. |
| BHP | 15.5 | 6.9 | 24% | 0.33 | 5.2% | −25% | **Pick: highest quality.** Pay a bit more. |
| Teck (TECK) | 12.6 | 3.7 | 14% | 0.40 | 0.7% | −33% | **Candidate.** Canadian copper/zinc plus germanium; Anglo merger status UNVERIFIED. |
| Lynas (LYSDY) | 28.5 | 36.6 | 8% | net cash | 0% | −31% | **Only healthy rare-earth pure play**, but expensive. Lower gate. |
| Glencore (GLNCY) | 10.7 | 8.7* | 16% | 0.56 (company) | 2.8% | −28% | Healthy and cheap. Governance history: 2022 bribery guilty pleas (UNVERIFIED this session). Coal heavy. |
| Vale (VALE) | 5.8 | ~4.1 | n/m | 1.2 | 8.8% | −47% | Cheapest, but weaker governance: dam disasters 2015/2019 (ASSUMED, prior knowledge); new Brazil 10% dividend tax. |
| NEO.TO | 13.1 | 12.1 | 2% | 0.6 | 1.4% | −37% | Fails health: negative operating cash flow, dilution; 74% hafnium/gallium. |
| MP | 151 | 123 | −2% | net cash | 0% | −45% | Fails: loss-making, priced for policy. |
| REXC, NIKL | — | — | — | — | — | — | Fail: tiny funds, juniors. |

\*Vendor EV/EBITDA uses gross debt, including the trading-book financing.

**Bottom line:** on pure health and risk/reward, the picks would be **Rio Tinto and/or BHP**, plus
**Lynas only at a lower price**, with Teck as a Canadian alternative.
- Trade-off: this is mostly a copper and iron-ore bet (that is, China steel), not a "critical minerals war"
  hedge.
- It would also fill the underweight copper sleeve (1.4% held vs 4% target).
- Proposal only; awaiting Hooman's choice.

</details>

<details>
<summary><b>Q (2026-12-30): Didn't I own BHP and you had me sell it?</b></summary>

**Yes.**
- The July 2026 execution plan (`portfolio/execution_plan.md` row 6; `ideal_allocation.md` line 178) said to
  replace "BHP-as-copper-proxy" with COPX.
  - Reason: about 55% of BHP's EBITDA is iron ore, so it is a China-steel bet, not a copper proxy.
- Hooman sold the last 50 shares on 2026-10-02 at $85.625, about +$142 versus cost.
  (VERIFIED: `DECISIONS.md` 2026-10-02 entry.)
- The 2026-10-02 decision kept most of the proceeds in cash rather than putting them all into COPX.

**Outcome since 2026-10-02** (yfinance closes, 2026-10-02 → 2026-12-30; SECONDARY):

| Name | Change |
|---|---:|
| BHP | −13.7% |
| RIO | −18.9% |
| COPX | −31.8% |

- Selling BHP avoided a 14% drop.
- But the COPX we preferred fell more than twice as far, because pure copper miners are more volatile than
  diversified majors.
- Holding the proceeds in cash was the best outcome.

**Lesson:**
- The July reasoning still holds: BHP is a China-steel and copper company, not a copper proxy.
- But for a quality-first investor, a diversified major falls less in a metals drawdown than a miners ETF.
- Suggesting BHP now as a "health-first" name reverses the July call. That should be an explicit decision,
  not something that happens by default.

</details>

<details>
<summary><b>Q (2026-12-30): No iron ore; I want rare earths. Lynas and 5N Plus fit Build Canada, right? Where do Lundin and Teck fit, and is Lundin the same as Lynas? Is there really no good way to own Indonesian nickel?</b></summary>

**[CONFIRMED BY USER] Direction:**
- Drop BHP and Rio: too much iron ore, and BHP is already held inside ICOP.
- This theme should be **rare-earth / critical-minerals exposure**.

**Correction:** Lynas is **Australian**, not Canadian.
- Its mine is Mt Weld in Western Australia; separation is in Malaysia; processing is in Kalgoorlie, with
  US plans. (VERIFIED in the name check.)
- It fits the rare-earth theme but **not** Build Canada.

**5N Plus is Canadian (Montreal) but is not a rare-earth company.**
- It makes specialty semiconductor materials: germanium substrates for space solar cells, tellurium and
  bismuth compounds. (ASSUMED from prior knowledge.)
- It is a critical-minerals name: China restricted germanium and gallium exports from 2023 (SECONDARY,
  prior knowledge).

**The Canadian rare-earth company is Neo Performance Materials (NEO.TO).**
- Toronto-listed, with magnet and separation plants in Estonia.

**Health check.** Yahoo data, 2026-12-30 (SECONDARY):

| Name | Country | Rare earth? | ROE | Op. margin | Net debt / EBITDA | Free cash flow | Fwd P/E | EV/EBITDA | Off high | Health | Price |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| Lynas (LYSDY) | Australia | **Yes** | 8% | 25% | net cash | −$96M (building plants) | 28.6 | 37 | −31% | **Pass** (net cash, profitable, revenue +87%) | Expensive: buy on gates |
| 5N Plus (VNP.TO) | **Canada** | No (germanium, tellurium) | 26% | 18% | 0.59 | +C$59M | 28.1 | 32 | −28% | **Pass** (strongest of the group) | Expensive. Hooman already owns 80 shares (+36%) |
| Neo (NEO.TO) | **Canada** | **Yes** | 2% | 16% | 0.6 | −C$34M | 13.0 | 12 (~5.5× forward per the name check) | −37% | **Mixed** (inventory build, dilution, 74% hafnium/gallium) | Cheapest |
| Lundin Mining (LUN.TO) | **Canada** | No: copper | 25% | 42% | ~0 (net cash) | +C$1.0B | 13.3 | 9.8 | −44% | **Pass** | Fair; down a lot |
| Teck (TECK) | **Canada** | No: copper and zinc | 14% | 37% | 0.40 | +$2.3B | 12.6 | 3.7 | −33% | Pass | Cheap. **Pending Anglo merger adds iron ore** (prior research) |

**Lundin is not Lynas.**
- Lundin Mining is a Canadian **copper** miner (Chile, Brazil, Argentina; Vicuña JV with BHP).
- Lundin and Teck belong in the **copper sleeve** (4% target, 1.4% held), not the rare-earth theme.
- Lundin is the cleaner of the two, because Teck's Anglo merger would bring iron ore.

**Indonesia: is there really no good way?** Mostly true. Here is the ladder from easiest to hardest:
1. **NIKL.** Any account. About 49% Indonesian miners. Tiny ($33M), so it could close.
2. **Schwab phone desk → Antam (ANTM.JK) or PT Vale Indonesia (INCO.JK) on the Jakarta exchange.**
   - About a $100 minimum fee per trade. IDR currency risk. Indonesian dividend withholding (UNVERIFIED).
   - These are the healthiest pure Indonesian names. Antam has ROE 29% and net cash, but gold is 77% of its
     sales. PT Vale Indonesia has net cash and doubling HPAL volumes.
   - This is the only "good" route, and it is clunky.
3. **Schwab Global Account → Nickel Industries (NIC.AX)**, about A$32 per trade. Levered (net debt about
   3.3× EBITDA) and ROE near 0, so it **fails the health test**.
4. **PTNDY (US OTC) limit orders.** About 100 shares/day; may never fill.

**Thesis caution (ASSUMED interpretation of SECONDARY/VERIFIED facts in `data/indonesia_nickel.md` §2):**
- Indonesia already cut ore quotas about 30% in 2026, yet nickel is flat at about $14.6k/t and INSG
  forecasts a 2027 surplus.
- The quotas leaked: Philippine ore imports rose 64%, and Chinese smelter overcapacity absorbed the cut.
- Officials' stated target is **$18–19k/t (+25–30%)**, not a spike. A very high price would speed the
  switch to LFP batteries, which is against Indonesia's interest.
- Even if the price does jump, quota-cut Indonesian miners capture less than producers outside Indonesia.
  None of those producers is a clean listed play either (Vale, Sumitomo and Glencore are all mostly other
  metals).

</details>

<details>
<summary><b>Q (2026-12-30): 5N Plus isn't rare earth. Lynas isn't Canadian, so compare it with Glencore, Neo and REXC. Skip Indonesia.</b></summary>

**[CONFIRMED BY USER]**
- Indonesia nickel (NIKL) is **skipped**.
- 5N Plus stays an existing holding to add to at the right price; it is **not** part of the rare-earth theme.
- Lynas is liked, subject to a head-to-head with Glencore, Neo and REXC.

**Head-to-head for rare-earth exposure.** Data from `data/critical_minerals_name_check.md` §2–§4 and Yahoo,
2026-12-30 (SECONDARY unless marked):

| | Lynas (LYSDY) | Neo (NEO.TO) | REXC (ETF) | Glencore (GLNCY) |
|---|---|---|---|---|
| Rare-earth share of the business | **~100%**. Largest producer outside China; separates heavy rare earths (Dy/Tb) outside China (VERIFIED) | **~25%** of EBITDA (magnets and separation); ~74% is hafnium/gallium (VERIFIED) | ~100% rare-earth companies, but **~49% are juniors/developers** | **~0%**: copper, coal, zinc, cobalt and nickel |
| Outside China | Yes (Australia/Malaysia; US plans) | Mostly (Estonia), but some plants remain in China (VERIFIED) | 0% China (VERIFIED) | Not relevant |
| Canada (Build Canada) | No | **Yes** | 8.8% | No |
| Health | **Pass**: net cash ≈ A$0.87B, FY26 profit A$222M | Mixed: −C$34M FCF, share dilution | Pass/fail by holding; fund only $74M, −42% since April | Pass (net debt 0.56× company basis) |
| Valuation | Expensive: forward P/E 22–29, EV/EBITDA 37+ | **Cheapest**: ~5.5× 2026E EBITDA (ASSUMED arithmetic) | n/a (half loss-makers) | Cheap, but irrelevant to the theme |
| Overlap | — | — | **Already ~20% Lynas, ~20% MP, ~5% Neo** | — |

**Verdict (ASSUMED synthesis):**
- **Lynas wins** as the core: it is the purest, highest-quality non-China rare-earth company.
- **Neo is the only Canadian rare-earth option.** It is cheap, but only about a quarter of it is rare earth,
  and its health is mixed. It deserves a smaller satellite position.
- **REXC mostly duplicates Lynas and MP**, plus juniors that Hooman's rules avoid.
  - Its only added value is MP exposure.
- **Glencore drops out of this theme**: it has no rare-earth exposure. It was in the plan only for
  nickel/cobalt, which is now moot since Indonesia is skipped and nickel is low conviction.

**Proposed (not confirmed):**

| Name | Weight | Buy in thirds at | Account |
|---|---:|---|---|
| Lynas | **0.50%** (~$3k) | ≤ $10.25 / $9.25 / $8.25 | Schwab (OTC ADR; not the Questrade RRSP/TFSA) |
| Neo | **0.25%** | ≤ C$27 / 24.5 / 22 | Questrade RRSP |
| 5N Plus (add) | up to **+0.25%** | ≤ C$32 / 29 / 26 | Questrade RRSP or Cash |

- The 5N Plus gates are about 25× / 22.5× / 20× the implied forward EPS of C$1.29, which is
  C$36.14 ÷ forward P/E 28.1 (ASSUMED arithmetic).
- REXC and GLNCY would be removed from the buy list.

</details>

### 7.2 Critical-minerals sleeve: final targets and gates (2026-12-30)

**[SET AT HOOMAN'S REQUEST]** "Target and fill our sleeve for critical metals outside of China." This settles the
"Proposed (not confirmed)" table above. Sheet row `industrial_metals` keeps its 2.25% target (no sheet edit).

**Sleeve maths** (sheet, 2026-12-30, VERIFIED): target 2.25% = **$13,705** of $609,127; held **$6,093**
(MXI 41 sh ≈ $4,092; 5N Plus 80 sh ≈ $2,001); **gap $7,613**. CAD/USD 0.693.

| Name | Role | Final weight | Add | Buy in thirds at (shares) | Condition before buying | Account |
|---|---|---:|---:|---|---|---|
| MXI | Broad materials base (existing) | 0.67% | 0 | Hold; do not add | — | as held |
| **Lynas (LYSDY)** | Rare-earth core; the only healthy non-China pure play | **0.75%** | ≈ $4.57k | ≤ $10.25 (148) / ≤ $9.25 (164) / ≤ $8.25 (184) | 2nd and 3rd thirds only after the Dec-quarter report (late Jan 2027): no equity raise, Malaysia heavy-rare-earth output on track | Schwab/Ameritrade (OTC ADR; not Questrade) |
| **Neo (NEO.TO)** | Canadian rare-earth satellite (Build Canada) | **0.25%** | ≈ C$2.2k | ≤ C$27 (27) / ≤ C$24.5 (30) / ≤ C$22 (33) | 2nd and 3rd thirds only after FY2026 results (~Mar 2027) show FCF improving and no new dilution | Questrade RRSP |
| **5N Plus (VNP.TO)** | Canadian specialty/critical materials (germanium, tellurium); not rare earth | **0.58%** (+0.25%) | ≈ C$2.2k | ≤ C$32 (23) / ≤ C$29 (25) / ≤ C$26 (28) | 2027 guidance (late Feb) not cut | Questrade, same account as the existing 80 sh |
| **Total** | | **2.25%** | **≈ $7.6k** | | | |

Prices 2026-12-30 (yfinance, SECONDARY): LYSDY $10.93 (50-day $9.13, 200-day $11.27; 52-week $7.58–15.58),
NEO.TO C$29.61 (52-week C$15.33–44.02), VNP.TO C$35.96 (52-week C$17.72–47.65), MXI $99.67, MP $42.05.
First gates are −6%, −9% and −11% away. **Nothing triggers today.**

Choices (ASSUMED reasoning):
- **The $1.5k left after the earlier proposal goes to Lynas (0.50% → 0.75%)** rather than a fourth name. Lynas is
  the only name that passes the health check *and* is a rare-earth pure play; Hooman prefers healthy, well-run companies.
- **Dropped from the buy list:** REXC (duplicates Lynas/MP and is ~49% juniors), GLNCY (no rare earths),
  NIKL (Indonesia skipped), REMX and VALE (see §7.1).
- **MP Materials stays watchlist only.** Best US policy backing (DoD NdPr floor), but loss-making and about 43×
  run-rate EBITDA (§3 of `data/critical_minerals_name_check.md`). Revisit below ~$30 or once quarterly EBITDA
  supports < 25×.
- **No time stop** (unlike COPX): these names are expensive, and Hooman expects another market leg down. Unfilled
  money stays in cash.

**Pause rule (all names):** China permanently lifts its rare-earth export controls *and* the non-China NdPr price
premium closes; or Lynas loses its Malaysian operating licence; or any name raises equity at a discount.

<details>
<summary><b>Q (2026-12-30): Why are REXC and Glencore out? Why is Neo in when it fails the quality check? Re-evaluate every name in one table.</b></summary>

**Answer.** You were right: §7.2 applied the health test inconsistently. REXC was dropped for its juniors, but Neo
was kept even though it fails the same test. I kept Neo for Build Canada and its low price, which breaks your rule of
healthy, well-managed businesses first. The table below re-scores every candidate on the same tests.

**Health test (the same for every name):** profitable operations, positive operating cash flow, and net cash or
modest debt. Data: yfinance trailing figures, 2026-12-30 (SECONDARY), plus primary items from
`data/critical_minerals_name_check.md`.

| Name | What it is | Rare-earth / critical share | China-free | Canada | Op. margin | Op. cash flow | Net cash (debt) | ROE | Valuation | Off high | Health | Verdict |
|---|---|---|---|---|---:|---:|---:|---:|---|---:|---|---|
| **Lynas** (LYSDY / LYC.AX) | Largest non-China rare-earth producer; only non-China heavy rare earths (Dy/Tb) | ~100% REE | Yes (Australia, Malaysia) | No | 24.5% | +A$319M | +A$871M | 8% | Forward P/E 22–29; expensive | −23% | **Pass** | **Core. Raise to 1.0%** |
| **5N Plus** (VNP.TO) | Germanium, tellurium, specialty semiconductors (space solar, imaging) | Critical metals, not REE | Yes | **Yes** | 18.3% | FCF +C$59M | (C$61M) small | **26%** | Forward P/E 28 | −25% | **Pass (strongest)** | **Keep; add +0.25%** |
| Glencore (GLNCY) | Copper, coal, zinc, trading; cobalt/nickel < 10% of EBITDA | ~0% REE | Yes | No | Thin (trading model) | +$5.4B | ~0.56× EBITDA (company basis, VERIFIED) | 16% | ~4× EV/EBITDA; **cheapest** | −27% | Pass | **Out of this sleeve**: no rare earths; really a copper/coal bet, already covered by the copper sleeve. Management ding: 2022 guilty pleas for bribery/market manipulation (SECONDARY). |
| Shin-Etsu (SHECY / 4063.T) | Japanese chemicals; one of the few non-China magnet makers | Rare earths a small slice (ASSUMED) | Yes | No | 25% | Strong | Large net cash | 12% | Forward P/E 17 | — | Pass | **Out**: healthy, but not a rare-earth exposure |
| REXC (ETF) | Sprott ex-China rare-earth basket, 40 holdings | ~100% REE | **0% China** (VERIFIED) | 8.8% | — | — | — | — | ER 0.65%; AUM only **$67M** | −43% | **Fund-level fail**: Lynas (20%) passes; MP, Neo and Iluka (~29%) fail today; ~49% are juniors | **Out**: only ~20% of it passes the health test, and that 20% is Lynas, which you own directly. Small AUM means closure risk. |
| **Neo** (NEO.TO) | Magnets/separation (~25% of EBITDA); hafnium/gallium ~74% | ~25% REE | **Partly**: some plants in China | **Yes** | 15.5% | **−C$82M** | (C$71M) | 2% | ~12× EV/EBITDA; cheap | −33% | **Fail** (negative cash flow, dilution) | **Remove. Watchlist** until operating cash flow is positive for two quarters |
| MP Materials (MP) | US mine, separation and magnets; DoD NdPr price floor | ~100% REE | Yes | No | **−12.7%** | −$55M; FCF −$410M (capex) | +$354M | −2% | ~123× EV/EBITDA | −42% | **Fail** (losses) | **Watchlist**: revisit below ~$30, or once EBITDA supports < 25× |
| Iluka (ILU.AX) | Mineral sands; building Eneabba REE refinery (2027) | Rising | Yes | No | **−22%** | +A$190M | **(A$1.23B)** government loan | −18% | — | −20% | **Fail now** | **Watchlist**: revisit after refinery commissioning |
| Energy Fuels (UUUU) | Uranium plus REE separation | Mostly uranium | Yes | No | −62% | −$55M | +$173M | −14% | n/a | −76% | Fail | Avoid |
| USA Rare Earth (USAR) | Pre-revenue magnet/mine developer | REE | Yes | No | Deep loss | −$256M | +$431M | — | n/a | −78% | Fail | Avoid |
| Arafura (ARU.AX) | Pre-production (Nolans) | REE | Yes | No | none | −A$20M | +A$722M | −8% | n/a | −57% | Fail | Avoid |
| Almonty (AII.TO) | Tungsten (Korea mine ramping) | Critical metal | Yes | Yes (listing) | 8.8% | −C$5M | +C$95M | −71% | At 52-week high | 0% | Fail | Avoid |
| Ucore (UCU.V) | Pre-revenue Canadian REE separation | REE | Yes | Yes | none | −C$17M | +C$73M | −33% | n/a | −76% | Fail | Avoid |

**Result:** only four names pass. Two of them (Glencore, Shin-Etsu) are not rare-earth businesses. That leaves
**Lynas** as the only healthy rare-earth company and **5N Plus** as the only healthy Canadian critical-metals company.

**Revised sleeve (supersedes §7.2's Lynas 0.75% / Neo 0.25%; target still 2.25% = $13,705; gap $7,613):**

| Name | Final weight | Add | Buy in thirds at (shares) | Condition | Account |
|---|---:|---:|---|---|---|
| MXI | 0.67% | 0 | Hold | — | As held |
| **Lynas (LYSDY)** | **1.00%** | ≈ $6.1k | ≤ $10.25 (198) / ≤ $9.25 (219) / ≤ $8.25 (246) | 2nd and 3rd thirds after the Dec-quarter report (late Jan 2027): no equity raise | Schwab/Ameritrade (OTC) |
| **5N Plus (VNP.TO)** | **0.58%** | ≈ C$2.2k | ≤ C$32 (23) / ≤ C$29 (25) / ≤ C$26 (28) | February outlook not cut | Questrade |
| Neo, REXC, Glencore, MP, Iluka | 0% | — | Watchlist / out | — | — |

**The trade-off you are accepting:** one rare-earth company carries the whole rare-earth bet. Lynas's specific risks are
its Malaysian operating licence, NdPr price swings, and a high valuation. If you would rather diversify than stay pure on
health, the alternative is Lynas 0.75% + REXC 0.25%. That buys MP/Iluka/policy exposure, but ~80% of REXC fails your
health test.

</details>

<details>
<summary><b>Q (2026-12-30): Should I add REXC at 0.25%? Will the juniors give us high growth potential?</b></summary>

**[CONFIRMED BY USER]** Lynas 1.0% and 5N Plus 0.58% are settled. 5N Plus counts as industrial/critical metals, not
rare earth.

**What 0.25% of REXC actually buys** (≈ $1.5k; weights from §2 of `data/critical_minerals_name_check.md`, VERIFIED 12-29):
≈ $300 more Lynas (already 1.0% direct), ≈ $300 MP, ≈ $140 Neo + Iluka, and **≈ $750 of juniors**.

**Do juniors give high growth?** Sometimes, but mostly they give volatility.
- **Upside:** juniors move the most on China export-control news and new Western government funding. If China cuts
  supply, a few could multiply in value (ASSUMED).
- **Base rate is poor:** most rare-earth projects never reach production. Separation chemistry is hard, permits and
  financing take many years, and juniors fund themselves by issuing shares (ASSUMED, industry pattern).
- **History:** REMX fell **−90%** from its April 2011 peak to March 2020 (yfinance, adjusted, VERIFIED pull). Molycorp,
  the US champion of the 2010–11 boom, went bankrupt in 2015 (SECONDARY, well documented).
- **This cycle so far:** since REXC launched on 2026-04-15 it is **−35%** vs Lynas **−27%** (yfinance, VERIFIED pull).
  The juniors have added volatility, not return.
- **Size reality:** even if the juniors tripled, $750 → $2.25k adds about **0.25% to the portfolio**. If they went to
  zero, you'd lose about 0.12%. Either way it can't change your results.

**Recommendation (ASSUMED judgement): don't add REXC now.**
1. It breaks the health rule you just confirmed (~80% of its holdings fail).
2. Your best rare-earth exposure is already Lynas, held directly and cheaper (no 0.65% fee).
3. You expect another market leg down; juniors fall hardest, so there is no rush.

**If you want the lottery ticket anyway:** one buy of 0.25% only at **≤ $10.50** (near the November low of $10.48),
in the Questrade RRSP or Schwab, held as a China-escalation option. If REXC closes (only $67M in assets), Sprott would
liquidate it at NAV, which is a taxable event in a taxable account.

</details>

## 8. Calls ledger (grade later)

| Said | Who | Call | Check by | Result |
|---|---|---|---|---|
| 2026-12-30 | Soloway | Silver back above $50 by late Jan / early Feb 2027 (from ≈ $41; tax-loss selling ends) (ASR) | 2027-02-15 | open |
| 2026-12-30 | Soloway | Gold: a daily close below $3,530 means a retest of the lows (GC $3,532 on 12-30) (ASR) | 2027-01-31 | open |
| 2026-12-24/29 | Soloway | S&P to 7,550–7,600 in early January | 2027-01-15 | open |
| 2026-12-29 | Soloway | Nasdaq to just under 26,000 | 2027-01-15 | open |
| 2026-12-24 | Soloway | Silver above $50 by late January | 2027-01-31 | open |
| 2026-12-29 | Soloway | Gold low is in at $3,425 (fails on a close below) | rolling | open |
| 2026-12-29 | Soloway | BTC: a break of the $44.5k–50.5k wedge decides the move; risk to $33–35k | rolling | open |
| 2026-12-29 | Soloway | 1–2 Fed hikes early in 2027; cuts in H2 | 2027-12-31 | open |
| 2026-12-29 | Soloway | 10-year about 5% in H1, about 4% in H2 | 2027-12-31 | open |
| 2026-12-29 | Soloway | S&P down significantly in H2-2027; recession in H2 | 2027-12-31 | open |
| 2026-12-29 | Soloway | Oil reaches $50 before $100 | first hit | open |
| 2026-12-28 | Dixon | Cuban assets privatized, or the Gillon–Sherritt deal closes, within ~12 months | 2027-12-31 | open |
| 2026-12-28 | Dixon | Dollar strengthens near term | 2027-06-30 | open |
| 2026-12-28 | Dixon | No World War III; Taiwan escalation stays bounded | rolling | open |
| 2026-09 | Rick Rule (on the show) | Dollar higher → commodities challenged for the rest of 2026 | done | **right**, per the show |

## 9. Method, limitations, sources and files

**Method.**
- Transcripts are YouTube auto-captions fetched on 2026-12-29. ASR can mis-hear tickers, names and numbers.
- Three background agents read the full transcripts and made bounded web checks.
- Soloway: 4 transcripts. Dixon: 1 transcript, 8 claims checked. In the Money: 1 transcript plus the show's recap scorecard; 10 returns spot-checked against yfinance, all matched.

**Limitations.**
- Soloway's member-only premium videos cannot be accessed.
- The Dec 30 game plan was not yet available.
- Track records come from third parties, some of them hostile.
- In the Money returns are as the show published them; most were not independently recomputed.

**Sources** (retrieved 2026-12-29):
- https://www.youtube.com/watch?v=cMDS8Oj6mq4 (Soloway on David Lin, 2026-12-29)
- https://www.youtube.com/watch?v=_3_Mxdi1ClQ (Game Plan, Dec 29)
- https://www.youtube.com/watch?v=00hhQzXufIY (Game Plan, Dec 28)
- https://www.youtube.com/watch?v=7YJz9wvr5lY (Game Plan, Dec 24)
- https://www.youtube.com/playlist?list=PLOfMzX_5qjB53vqip38BdRJ0Or9soHyoH (game-plan playlist)
- https://www.youtube.com/watch?v=uRUEY6pBZaY (Dixon on Mario Nawfal, 2026-12-28)
- https://www.youtube.com/watch?v=0P36-jLx7zU (In the Money, best and worst of 2026, 2026-12-22)
- The web sources for track records and fact-checks are listed in each data file.

**Files** (all under `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/analyst_tracking/`):

| File | Open it when you want… |
|---|---|
| `SUMMARY.md` | This synthesis |
| `data/soloway_notes.md` | Soloway's full profile, interview claims with timestamps, game-plan tables, `/fin-check` checklist |
| `data/dixon_notes.md` | Dixon's claims, fact-check, profile, full allocation translation, prices and valuation |
| `data/itm_2026_picker_ranking.md` | The full ranking, quotes, worst picks, picker profiles, Build Canada cross-check |
| `data/itm_2026_scorecard.csv` | Every scored appearance and pick (show's recap) |
| `data/transcripts/*.txt` | Raw caption transcripts |
| `data/fetch_transcripts.py` | Re-fetch transcripts by video ID |
| `data/gameplan_list.txt`, `data/key_videos.txt` | Video metadata |
| `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/dotclaude/scripts/soloway_gameplan.py` | Fetch the newest game plan (used by `/fin-check`) |

**Next validation step:** grade the Soloway January calls on 2027-01-15. Ingest each new David Lin / Soloway interview and each In the Money episode with a top-10 picker as it appears.
