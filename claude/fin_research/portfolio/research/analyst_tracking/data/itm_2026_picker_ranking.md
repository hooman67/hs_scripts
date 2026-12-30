# In the Money — 2026 stock-picker ranking (year-end episode), with tracking notes

**Prepared:** 2026-12-29 by a research sub-agent. Research only — not advice, no trades, no allocation changes.
**Episode:** "The Best & Worst of 2026: Revealing our Top Stock Picker of the Year", uploaded 2026-12-22,
https://www.youtube.com/watch?v=0P36-jLx7zU — host Amber Kanwar with executive producer Jillian Glickman.
**Inputs:**
- Transcript (YouTube ASR captions, read completely, lines 1–1363):
  `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/analyst_tracking/data/transcripts/0P36-jLx7zU.txt`
- The show's own written recap and full scorecard, "2026 Review: Best (and Worst) Stock Picks Revealed!",
  https://inthemoneypod.com/propick/2026-review-best-and-worst-stock-picks-revealed/ (fetched 2026-12-29 via web_fetch;
  direct curl is blocked by Cloudflare). Transcribed to
  `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/analyst_tracking/data/itm_2026_scorecard.csv`
  (204 pick rows, 67 appearances).
- Our canonical research: `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/SUMMARY.md`
  (§3, §6, §8) and `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/build_canada/SUMMARY.md`.

**Labels:** **VERIFIED** = the show said or published it (transcript or official recap), or a reproducible check here
matched it. It does *not* mean the return was independently audited unless a yfinance check is cited. **SECONDARY** =
third-party page or vendor data. **ASSUMED** = my interpretation or judgment. **UNVERIFIED** = could not confirm.

> **Key correction to the task framing:** the episode reveals only the **top five** on air ("We'll start from the bottom
> five" [31:21]). Positions 6–10 are **not named in the audio**; they come from the show's written recap page. Bob
> Thompson is described on air as "just outside the top 10" [26:30].

---

## 1. How the show ranks pickers (methodology)

| Element | What the show says | Source / label |
|---|---|---|
| Unit ranked | Each guest **appearance** ("37 of 70 appearances"). A guest with two appearances gets two separate scores (Omelchak, Delevska, Smead each appear twice). | Recap page — VERIFIED |
| Return | **Price change** from the close on the episode date (or prior trading day) to the **close on 2026-12-11**, in the listing's **local currency**. **Dividends excluded.** | Recap page — VERIFIED; on air: "these are all till December 11th when we calculated this" [23:12] |
| Guest score | **Simple average** of that appearance's Pro Picks (usually 3; some 2, 4 or 5). | Recap page — VERIFIED; my recalculation reproduces 61 of 67 averages within ±0.07 pt (see §6) |
| Benchmark | S&P 500 and TSX **over the same period** for each guest (index data: Bloomberg; pick prices: Yahoo Finance and stockanalysis.com). Benchmarks were stated on air only for some top-5 guests. | Recap page; [06:12]–[06:17] "we're also going to benchmark them across the index" — VERIFIED |
| Period | Each guest's own window: as long as ~11 months (January guests) or as short as ~10 days (Dec 1 guest). **Unequal periods** — early-year guests have much more room for large returns. | ASSUMED inference from the method |
| Hit rate | **53%** of appearances beat the S&P 500 (37/70); **39%** beat the TSX (27/70); every guest who beat the TSX also beat the S&P. | [05:03]–[05:13]; recap — VERIFIED that the show said it |
| Context claim | On air: "the average in the US is between 20 and 30%" of managers beat the index, "in Canada … between 7 and 13%" [05:30]–[05:42]. Recap cites S&P Dow Jones Indices H1-2026: 67% of US large-cap funds trailed the S&P 500 and 87% of Canadian equity funds trailed the TSX. | Show claim; SPIVA figure SECONDARY (not checked) |
| Tooling | The host crunched the numbers with AI tools [04:02]–[04:13]. | VERIFIED (said) |
| Caveats stated | "The returns that we're showing are not their returns … they might not even still hold the stocks … might have taken profits … added at lower levels. So it's an imperfect way" [06:17]–[06:29]. Selection bias: "if they stink, we tend not to have them back … So there's a little bit of bias there" [05:55]–[06:03]. | VERIFIED |
| Policy | "As always, we try to index to those top performing fund managers and bring them back on" [39:53]–[39:59]. | VERIFIED |

**Market backdrop as stated on air** [02:28]–[03:20], [18:24]–[18:46] (host claims, UNVERIFIED here): S&P was up 13%
mid-year and may barely finish positive; TSX beat US markets for a third straight year; gold **down 30%** this year;
oil down 30% in the last couple of months; copper at a one-year low; Canadian banks down 15% from record highs;
"value fund managers are outperforming by the biggest magnitude since 2000". (Note: these describe the show's 2026; I did
not verify them.)

---

## 2. The ranking

### 2.1 Top 10 (ranks 1–5 revealed on air; 6–10 from the recap page)

Return = simple average of the appearance's picks, episode date → 2026-12-11, price only (VERIFIED that the show
published it). "Ex-best" = average of the remaining picks after removing the single best pick (ASSUMED arithmetic from
the scorecard) — a crude one-hit sensitivity.

| Rank | Picker | Firm | Episode | Avg return | Benchmark stated | Picks (return) | Ex-best |
|---|---|---|---|---:|---|---|---:|
| **1** | **Jason Landau** | Waratah Capital Advisors | Apr 28 | **+48.2%** | S&P −1%, TSX +3% [37:36]–[37:40] | SharkNinja SN +110.5%; Welltower WELL +17.3%; Cheniere LNG +16.7% | +17.0% |
| **2** | **Andrey Omelchak** | LionGuard Capital | Mar 3 | **+46.4%** (on air "46%") | not stated | Bird Construction BDT +139.4%; Canaccord CF +11.3%; Calian CGY −11.5% | −0.1% |
| **3** | **Mathieu Martin** | Rivemont (MicroCap Fund) | Apr 23 | **+40.9%** (on air "40%, 41%") | TSX "flat … 2%" [34:14]–[34:18] | Auxly Cannabis XLY +114.3%; D-BOX DBO +10.7%; Cannara Biotech LOVE −2.2% | +4.3% |
| **4** | **Jimmy Lebenthal** | Cerity Partners | Jun 2 | **+19.3%** | S&P −7% [33:20] | AbbVie ABBV +35.0%; Cheniere LNG +31.0%; Cisco CSCO −8.1% | +11.5% |
| **5** | **Dan Rohinton** | iA Global Asset Management | May 12 | **+17.8%** (on air "17 … 18%") | S&P −4% [31:39] | Visa V +31.5%; Meta META +14.0%; Microsoft MSFT +7.9% | +11.0% |
| 6 | Eric Nuttall | Ninepoint Partners | Mar 5 | +17.6% (on air "17 and a half") | "better than the TSX … S&P" [28:03]–[28:07] | Athabasca Oil ATH* +33.2%; Whitecap WCP +14.1%; Ovintiv OVV +5.5% | +9.8% |
| 7 | Scott Morrison | Wealhouse Capital Management | Jul 23 | +16.2% | not stated | Zeta Global ZETA +76.5%; Shinhan SHG −11.2%; Tritax Big Box REIT BBOX −16.7% | −14.0% |
| 8 | Jordan McNamee | Optimist Fund | Mar 24 | +15.4% | not stated | First Advantage FA +87.1%; Wayfair W +21.6%; ThredUp TDUP −62.4% | −20.4% |
| 9 | Bill & Cole Smead | Smead Capital Management | Feb 5 | +15.4% (on air "15%") | "did better than the market" [28:35] | APA +51.0%; UnitedHealth UNH +27.2%; Strathcona SCR +18.8%; West Fraser WFG −6.4%; Fifth Third FITB −13.9% | +6.4% |
| 10 | Ivana Delevska | Spear Advisors | Feb 17 | +15.3% | not stated | Arista ANET +32.9%; Coherent COHR +16.3%; KLA KLAC −3.3% | +6.5% |
| (11) | Bob Thompson | firm blank on recap (UNVERIFIED) | Jun 25 | +14.7% | "did outperform the index" [26:33]–[26:37] | Fidelity Global Value Long/Short ETF FGLS +48.8%; Nutrien NTR +7.0%; iShares Brazil EWZ −11.5% | −2.3% |

\* The recap marks Athabasca (and Headwater) with an asterisk; the footnote text was not captured (ASSUMED: acquired).
On air: "Athabasca got taken out by Cenovus" [27:44]–[27:46] (host claim, not verified here).
McNamee and the Smeads tie at 15.4% after rounding; the recap lists McNamee 8th.

**What the hosts said about the top five (VERIFIED quotes/paraphrase from transcript):**

- **#1 Jason Landau, Waratah** [37:08]–[39:44]. First-time guest; host discloses they are friends "way back … to high
  school days, but that did not influence our results" [37:16]–[37:25]. Background "is really energy", but by April
  "energy had kind of already run" so he brought other ideas [38:19]–[38:32]. SharkNinja +111% "most stealth
  outperformer". **Follow-up:** "when he recommended it, it was a 15 times earning story. Now it's a 30 times … Are we
  feeling comfortable paying 30 times for a small appliance company? He says, no. So … they took profits … the stock is
  not interesting to us anymore … honestly probably a short, but you might want to wait" [38:54]–[39:29]. Beat
  Omelchak "by only a couple percentage points" [39:33]–[39:36]. ASR renders his firm as "… Capital"; resolved to
  **Waratah Capital Advisors** ("$4 billion hedge fund") from the show's YouTube/Apple descriptions (SECONDARY).
- **#2 Andrey Omelchak, LionGuard** [35:45]–[37:08] (ASR: "Andre Amonchak", "Andre Amalchek"). See §4.
- **#3 Mathieu Martin, Rivemont** [33:52]–[35:44]. "Microcaps … Not small caps, microcaps" [33:56]–[34:00]; first
  microcap guest, "it was a test" [35:37]–[35:41]. Host nearly dismissed him for bringing cannabis [34:01]–[34:07].
  Auxly ("Oxley" in ASR) "more than doubled"; D-BOX +11%; Cannara ("Canara") −2%. **Follow-up:** all three remain
  holdings; Auxly "core"; he expects >20% revenue growth and 40–50% FCF growth in 2026, aggressive buybacks, possible
  2027 acquisition; "Canadian cannabis recovery is still in … the early innings, and Oxley is the front runner"
  [34:37]–[35:13] (GUEST CLAIMS, UNVERIFIED). Host: "I'm very nervous about this sector. I've lost a ton of money"
  [35:15]–[35:20].
- **#4 Jimmy Lebenthal, Cerity Partners** [32:56]–[33:49]. Second-time guest; CNBC *Halftime Report* regular; "I don't
  like the AI trade. I'm a value investor" [33:12]–[33:17]. Picks: AbbVie +35%, "Shire" (ASR error — the scorecard shows
  **Cheniere LNG +31.0%**; the host notes the same stock features for another manager, i.e. Landau) and Cisco −8% ("the
  only time he tried to be a tech investor"). "We're trying to get him back next year" [33:48]–[33:49].
- **#5 Dan Rohinton, iA Global** [31:28]–[32:54]. Visa +32%, Meta +14%, Microsoft +8%; "skewing more value, not going
  into the speculative names of … the AI trade … He likes the hyperscalers … if you're a value investor you look at the
  hyperscalers as value stocks"; host: Meta "23 times, but it used to be a lot cheaper" [32:19]–[32:52]. Meta and Agnico
  Eagle were the most commonly picked stocks (3 guests each; every Meta picker is "in the money" per recap) [31:55]–[31:58].

### 2.2 Honorable mentions (on air, [25:17]–[29:36])

| Picker | Rank / score (recap) | What was said |
|---|---|---|
| **Rick Rule** (Rule Investment Media), Sep 8 | Not top 10; **−19.2%** (AEM −10.2%, Equinox EQX −21.6%, Talon TLO −25.8%) | Picks "didn't do exceptionally well", but the *interview* call was right: in September he said commodities "may be challenged for the rest of 2026" because "the US dollar is going higher"; still a commodity buyer, "it'll come back". Host: the USD is "the battleground for 2027" for commodities [25:20]–[26:28]. |
| **Bob Thompson**, Jun 25 | Just outside top 10; +14.7% | Top picker in 2025; outperformance "really due to one of his picks", the Fidelity Global Value Long/Short ETF "up 50%" (recap +48.8%), helped by being able to short [26:28]–[27:00]. |
| **Scott Morrison** (Wealhouse), Jul 23 | #7, +16.2% | First-time guest; Zeta +76% offset Shinhan and "Tritech Big Box REIT" (= Tritax Big Box), both down [27:00]–[27:23]. Firm resolved from recap and our batch7 notes. |
| **Eric Nuttall** (Ninepoint), Mar 5 | #6, +17.6% | "Fan favorite"; home run Athabasca +33% (owned "from like pennies"; taken out by Cenovus); Whitecap +14%, Ovintiv +5%; **booked for January 2027** [27:24]–[28:07]. |
| **Cole & Bill Smead** (Smead Capital), Feb 5 | #9, +15.4% | Cole had two of the top five *picks* at mid-year; home runs APA, UnitedHealth (Bill's pick), Strathcona (host "still love[s]" it and is up); West Fraser −6.4% ("I really pushed him … I said that's not going to go well"); Fifth Third −14%. Host likes FITB on US deregulation and will interview the Fifth Third CEO at the February investor day in Phoenix — "pencil this on your homework list" [28:09]–[29:36]. Cole's separate Oct 13 appearance scored −2.3% (recap; not discussed). |

### 2.3 "Wrong and right" pickers (on air [18:52]–[22:35])

| Picker | Score | Notes |
|---|---|---|
| **Jordan McNamee**, Optimist Fund, Mar 24 (ASR "Macnamara", "McNamey") | #8, +15.4% | Concentrated (~10 names), growth, "looking for 10 baggers"; a top picker in 2025. ThredUp −62% — he **exited in Q3** after a guidance warning he could not attribute to macro vs competition. First Advantage +87% is now his **largest holding**; "still trading at only 13 times forward earnings and growing profit at 25%" (GUEST/HOST CLAIM, UNVERIFIED) [19:08]–[21:14]. |
| **Eden Rahim**, Next Edge Capital, Feb 12 | +6.8% (not top 10) | Biotech investor. Alpha Cognition ACOG +68.7% (on air "70%") — **the host bought it** ("the one that I did buy") [21:22]–[21:31]; ClearPoint Neuro CLPT −45.5%; NeurAxis −2.9% (recap). He keeps both, bought more ACOG at ~$9 [22:04]–[22:27]. Host wants him back in 2027. |

### 2.4 Worst ("lemons") — on air [15:13]–[18:52], plus recap list

| Pick | Picker (firm), date | Return | Host commentary |
|---|---|---:|---|
| **USA Rare Earth USAR** — worst single pick | Mark Sebastian (Option Pit), May 28 | −77.4% | He called it "a lottery ticket"; bought on US-government rare-earth support. Sebastian's average −28.8%. |
| **ThredUp TDUP** | Jordan McNamee (Optimist), Mar 24 | −62.4% | See §2.3. |
| **Simplify Gold Strategy Plus Income ETF YGLD** | Michael Green (Simplify), Jan 29 | −57.3% | Recap only; not discussed on air. Green's average −24.2%. |
| **MasTec MTZ** ("MassTech") | Tyler Rosenlicht (Cohen & Steers), Apr 16 −52.9%; Gordon Reid (Goodreid), Sep 24 −20.4% | | AI-infrastructure play "run over"; data-centre financing and "blue wave"/permitting worries [16:06]–[16:40]. Rosenlicht average −30.8%; Reid −22.5%. |
| **CATL 300750.SZ** ("Cattel") | Kieran Moore (Munro Partners), May 5 | −52.7% | Picked near the top; Q3 miss; carmakers switching suppliers. Theme: "high valuation, momentum stocks … the air comes out" [16:43]–[17:21]. Moore average −37.0%. |
| **Boston Scientific BSX** | Jeff Elliott (BMO Global AM), Feb 3 | −52.0% (recap) | "Basically the next day it … imploded"; disappointing outlook, cyber attack, stalling key product; "a bad year for … cult stocks … your compounders … even Constellation Software" [17:25]–[18:21]. Elliott's average +0.1% (LLY +37%). |
| **NVIDIA NVDA** | Steve Eisman, Oct 8 | −44.7% (recap); "down like 45%" on air [04:45] | Hosts joke about Nvidia "drama"/CEO affairs (host claim, UNVERIFIED) [04:30]–[04:55]. |

Worst *appearances* by average (recap scorecard, ASSUMED sort): Kieran Moore −37.0%; Delevska Oct 29 −34.8%; Chad Larson
−32.5%; Rosenlicht −30.8%; Sebastian −28.8%; Picton −27.7%; Fairbanks −24.4%; Green −24.2%; Strauss and Reid −22.5%.
Across all 67 listed appearances, the median average was **−2.3%** and 43% were positive (ASSUMED arithmetic).

### 2.5 CEO interviews tracked (on air [22:38]–[25:07]; through Dec 11)

Kinaxis (Razat Gaurav, Oct) **+18%**; MDA Space (Mike Greenley, Canadian Innovation special with "Page Ellis" —
UNVERIFIED name) **+8%**; EQB (Chadwick Westlake, Jan) **+4.6%** (EQB is a sponsor); **Abaxx** (CEO Josh Crumb — ASR
"Josh Crum", March; "short seller attack") worst; host notes David Szybunka (Canoe; ASR "Shabanka") picked it and "Jeff
Curry, who's now the chairman, says he would buy here" — consistent with our SUMMARY that Jeff Currie chairs ABXX
(conflict); **Cameco** (Tim Gitzel) **−40%** "AI rollover"; an unnamed copper company −45% (ASR garbled; UNVERIFIED).

### 2.6 Host/producer own positions mentioned

- Amber bought **Alpha Cognition** (Rahim's pick) [21:22]–[21:31].
- Both Amber and Jillian bought **Tourmaline** (2025's most-picked stock); both roughly **flat** ("a real yo-yo")
  [32:00]–[32:18].
- Amber "lost a ton of money" in cannabis 5–6 years ago [35:17]–[35:20].
- Standard disclaimer: host and guests may hold the securities discussed [43:34]–[43:38].

### 2.7 2027 bookings mentioned [40:10]–[41:11]

RioCan CEO (Jan 5); season restarts Jan 12; Eric Nuttall; David Burrows; "Rebecca Talscher" (ASR; probably Rebecca
Teltscher — UNVERIFIED); Eli Salzman of Neuberger Berman (ASR "from Newburger"; firm UNVERIFIED), described as
"outperforming as well".

---

## 3. Picker profile table for our tracking

Weight column = how much prior to give a future pick from this person as an *idea source* (ASSUMED). Scale: Low /
Low-Med / Med. No one gets "High": one appearance, 2–5 picks, unequal periods, no dividends, no risk adjustment.
"Our coverage" cross-references `inthemoneypod_picks/SUMMARY.md` §3/§6 and the Build Canada summary.

| Picker | 2026 rank (score) | Style / specialty | Geography | Stated / known track record | Credibility notes | Our coverage & verdict | Weight |
|---|---|---|---|---|---|---|---|
| Jason Landau (Waratah) | #1 (+48.2%) | Hedge fund, energy background, now multi-sector | US/Canada | Only this appearance; ex-SN still +17.0% vs S&P −1% | Host's friend (disclosed). Sold SN at ~30× on discipline — positive signal | None of SN/WELL researched; **LNG is held** by Hooman (energy-export research, Oct 4) | Med |
| Andrey Omelchak (LionGuard) | #2 (+46.4%, Mar 3) and **−3.7% (Oct 15)** | Concentrated Canadian small/mid caps, infrastructure/"Build Canada" | Canada | Our 4 sets (Jan–Jun) mixed: +31.9 / +44.3 / +10.8 / −7.5% vs XIC +11.0 / +8.2 / +7.4 / +3.9% (build_canada SUMMARY) | Fund returns unaudited; Bird drives both strong sets; ex-Bird ≈ −0.1% | Build Canada: EFX/CGY first shortlist, BDGI watch; CF special situation; Bird ≈31.8× EBITDA (not cheap) | Low-Med |
| Mathieu Martin (Rivemont) | #3 (+40.9%) | Microcaps, cannabis | Canada (Quebec) | Single appearance; ex-XLY +4.3% | First microcap guest; liquidity/size outside our quality-first mandate | Not researched | Low (mandate fit) |
| Jimmy Lebenthal (Cerity) | #4 (+19.3%) | Value; healthcare; anti-AI-trade | US | 2nd appearance (first not scored here); 2 of 3 picks strongly up | CNBC regular; broad-based gains | ABBV = WATCH (MacDonald file, via VHT); LNG held; CSCO not researched | Med |
| Dan Rohinton (iA Global) | #5 (+17.8%) | Quality/value at a price incl. hyperscalers | US/global | All 3 picks positive; lowest dispersion of top 5 | Large-cap, low-idiosyncrasy picks; partly market beta in mega-caps | V/META/MSFT not researched as single names | Med |
| Eric Nuttall (Ninepoint) | #6 (+17.6%) | Canadian oil & gas | Canada | Long-held ATH paid via takeover | Energy specialist; returns tied to oil | WCP/OVV not researched; energy thesis docs exist | Med (energy only) |
| Scott Morrison (Wealhouse) | #7 (+16.2%) | Multi-sector, global | Global | One hit (ZETA); ex-ZETA −14.0% | Kinaxis shareholder quoted in our batch7 | Not researched | Low |
| Jordan McNamee (Optimist) | #8 (+15.4%) | Concentrated growth, "10-baggers" | US | Top picker 2025 (host); 2026 dispersion −62% to +87% | Exits on broken thesis (TDUP) | Not researched | Low |
| Bill & Cole Smead | #9 (+15.4%, Feb 5); Cole −2.3% (Oct 13) | Deep value, energy, contrarian | US/Canada/UK | Two scores split | — | UNH = SPECIAL (MacDonald); SCR = PASS (Gervais file, governance) | Low-Med |
| Ivana Delevska (Spear) | #10 (+15.3%, Feb 17) and **−34.8% (Oct 29)** | Thematic semis/AI infra | US | Our §6: SPRX lags SOXX/QQQ; max DD −52.4% | High beta | LRCX shortlist (Delevska file); KLAC watch; ANET held | Low |
| Bob Thompson | ~#11 (+14.7%) | Commodity/ETF allocator | Global | Top 2025 picker per host | Firm UNVERIFIED | Not researched | Low-Med |
| Rick Rule | −19.2% | Resource investor | Global | Macro call (USD up → commodities weak) correct | — | AEM WATCH (held); EQX/TLO not researched | Low (picks); listen to macro |
| Eden Rahim (Next Edge) | +6.8% | Biotech | US/Canada | ACOG +68.7%, CLPT −45.5% | Host owns ACOG | Not researched | Low |
| Mark Sebastian (Option Pit) | −28.8% | Options trader, speculative | US | Worst single pick | Called USAR a lottery ticket | Not researched | Low |
| Kieran Moore (Munro) | −37.0% (worst appearance) | Global growth | Global/China | — | — | LITE = PASS (merger arb) | Low |
| Jeff Elliott (BMO GAM) | +0.1% | Healthcare / global equity | Global | BSX −52% vs LLY +37% | — | BSX = SPECIAL (MacDonald) | Low-Med |
| Researched guests for reference | Shannon +3.5%; Baldwin +6.6%; Currie +7.8%; Belski +11.6%; Wellings +2.1%; Tory −1.7%; Stein −2.4%; Roepers −4.5%; Dreyfus −5.7%; MacDonald −7.7%; Gervais −13.2%; Strauss −22.5% | — | — | Mostly Oct–Dec appearances = only weeks of data; uninformative | — | As in our SUMMARY §3 | unchanged |

**Name discrepancies vs our canonical SUMMARY (flag only; canonical files not edited):** the show's recap lists
**"Sam Baldwin"** (Guardian) where our SUMMARY §6 says "Matt Baldwin", and **"Maria Jelescu Dreyfus"** (Ardinall) where
it says "Tina Dreyfus". Kevin McSweeney (CI), whose episode our §6 scores +11.2%, does **not** appear in the recap's
pick table (the recap claims 70 appearances; 67 are listed). These should be checked before the SUMMARY is next revised.

---

## 4. Omelchak / Build Canada and Hooman's holdings

**Omelchak's standing — VERIFIED that the show said it:** **#2 picker of 2026**, +46.4% average from his **March 3**
picks, "beating out Andre [sic] truly by only a couple percentage points" for #1 [39:33]. Host description: "very
focused, kind of disciplined investor … not wishy-washy. He likes what he likes … this era of FOMO, I feel like Andre
never suffers from that" [35:52]–[36:06]; "more small caps … value and small caps, idiosyncratic ideas"; "A lot of that
is just one stock, but not entirely" [36:06]–[36:24]. Bird Construction **+139%**, called "the second best performing
stock on the TSX in 2026" after BlackBerry (host claim, UNVERIFIED) [36:28]–[36:46]; Canaccord +11%; Calian −12%;
"two out of three outperformed the market" [37:00]–[37:07]. No benchmark figure was given for him. No statement about
whether he will return.

**Not said on air:** nothing about **EFX, BDGI, VNP or FTG**. The recap scorecard does score his **Oct 15 "Build Canada"
appearance** at **−3.7%** (Magellan MAL +14.8%; Enerflex EFX −20.8%; Badger BDGI −5.1%) — VERIFIED by yfinance (§6).
VNP and FTG were interview topics, not Pro Picks, so they are not scored.

**Ticker trap:** the ranked winner is **Bird Construction (BDT.TO)**, *not* **Badger Infrastructure (BDGI.TO)**, which
Hooman holds. Hooman does not hold Bird.

**Hooman's holdings that appear in the scorecard** (price only, to Dec 11; VERIFIED as published):

| Holding | Scorecard entries |
|---|---|
| CGY | Omelchak Mar 3: −11.5% (C$84.08 → C$74.38, yfinance-verified) |
| EFX | Omelchak Oct 15: −20.8% |
| BDGI | Omelchak Oct 15: −5.1% |
| VNP, FTG | Not Pro Picks; not scored |
| GIB.A (CGI) | Shannon Oct 20: +9.4%; Baldwin Nov 19: +8.1% — positive for both |
| AGF.B | Tory Nov 12: −9.3% |
| LRCX | Kim Bolton (Black Swan Dexteritas) Apr 7: −18.8% |
| PEY, ELIS | Not Pro Picks in the scorecard (interview mentions only) |
| LNG (held per energy-export research) | Landau +16.7%; Lebenthal +31.0% — picked by #1 and #4 |
| TOU (held) | Bushell +2.1%; Szybunka +2.3% |
| Others held | NVDA −44.7% (Eisman); ANET +32.9% (Delevska Feb); AEM +5.8 / −10.2 / +6.7%; WPM +2.0% (Burrows); BABA −43.5% (Strauss); AMZN −6.9% / −1.5%; FFH +4.7%; CCO not a pick, but Cameco CEO interview −40% (on air [24:36]–[24:43]) |

**Build Canada basket mark-to-market** (ASSUMED arithmetic on USER-CONFIRMED fills from the Build Canada SUMMARY and
SECONDARY yfinance last bar dated 2026-12-29, possibly intraday):

| Name | Shares | Avg cost (C$) | 2026-12-11 | Last (12-29) | vs cost |
|---|---:|---:|---:|---:|---:|
| CGY | 36 | 84.96 | 74.38 | 75.85 | −10.7% |
| EFX | 120 | 29.96 | 27.53 | 33.37 | +11.4% |
| BDGI | 65 | 78.38 | 84.72 | 80.65 | +2.9% |
| VNP | 80 | 26.56 | 33.43 | 36.08 | +35.8% |
| FTG | 100 | 33.64 | 35.09 | 39.83 | +18.4% |
| **Basket** | | C$17,237.73 cost | | C$18,846.65 | **+9.3%** |

Interpretation (ASSUMED): the episode adds **no new fundamental information** on the basket. The #2 ranking is earned
almost entirely by Bird, a stock Hooman does not own; Omelchak's Build Canada picks were slightly negative on the
show's own scorecard. The ranking should **not** increase conviction in the five holdings; their verdicts in the Build
Canada SUMMARY (and §8 of the ITM SUMMARY) stand. EFX's rebound since Dec 11 (+21%) means it is no longer clearly below
its prior review range — re-check before any add.

---

## 5. Implications — names to flag for a later research wave (no valuation done here)

**Theme concentration check (ASSUMED):** 2026's top 10 was **not** a gold/miners year — gold was reportedly down 30%,
and resource pickers (Rule −19.2%, Larson −32.5%, Wellings, Dreyfus/Bornite) lagged. Winners were spread across
Canadian small-cap construction (BDT), cannabis microcaps (XLY), US consumer (SN), mega-cap quality (V/META/MSFT),
healthcare (ABBV, UNH), LNG/oil (LNG, ATH, APA) and a few single hits (ZETA, FA). The common pattern the hosts named —
"value and small caps, idiosyncratic ideas" [36:11]–[36:16] — and the losers were high-multiple/momentum/AI-infra names
(USAR, MTZ, CATL, BSX, NVDA, ALAB/LITE/ARM, ORCL). Three caveats dominate:
1. **One-hit dependence:** removing each top-3 picker's best stock leaves +17.0% (Landau), −0.1% (Omelchak) and +4.3%
   (Martin). Ranks 7–8 go negative ex-best. Rohinton and Lebenthal are the most broad-based.
2. **Period bias:** all top-10 appearances are Feb–Jul; Oct–Dec guests had weeks, not months.
3. **Factor tilt:** a value/small-cap reversal year flatters value pickers; that is style, not necessarily skill.

| Ticker | Picker (rank) | Why it may deserve a fresh look | Initial caution |
|---|---|---|---|
| **LNG** (Cheniere) | Landau (#1) + Lebenthal (#4) | Two top-5 pickers; fits the energy-export thesis; **already held** — refresh valuation vs the Oct 4 peer figure (12.3× EV/EBITDA, SECONDARY) | Position sizing within energy sleeve |
| **FA** (First Advantage) | McNamee (#8) | Host/guest claim: ~13× forward earnings with ~25% profit growth; largest holding of the guest | +87% already; leverage and claim UNVERIFIED |
| **V** (Visa) | Rohinton (#5) | Quality compounder; check vs own history | Likely not cheap |
| **META / MSFT** | Rohinton (#5) (META also Harris, Niles) | Most-picked stock; host cites META ~23× | AI-capex concerns; overlap with ADBE/quality sleeve |
| **WCP / OVV** | Nuttall (#6) | Canadian/US E&P value; fits energy thesis | Hooman's oil sleeve is already over target (Build Canada SUMMARY) |
| **FITB** | Smeads (#9) | Regional-bank deregulation thesis; host interview with CEO in Feb 2027 | Fell −13.9%; credit risk |
| **APA** | Smeads (#9) | +51%; appears in our older quant screens | Re-check cheapness after the run |
| **CSCO** | Lebenthal (#4) | Value-tech counterpart to GIB.A | Fell −8.1% |
| **WELL** (Welltower) | Landau (#1) | Demographic senior-housing pick | Likely expensive REIT |
| **ACOG** | Rahim | Host owns; still buying at ~$9 | Biotech binary; outside quality-first mandate |
| **XLY / DBO / LOVE** | Martin (#3) | Rank #3 | Microcap/cannabis: fails the mid/large-cap mandate unless the small-cap exception is met; low priority |
| **ZETA, SHG, BBOX** | Morrison (#7) | ZETA +76% | One-hit record; low priority |
| **SN** | Landau (#1) | — | **Do not chase:** the picker himself sold at ~30× and called it "probably a short" |
| **BDT** (Bird) | Omelchak (#2) | Best pick of the year | Our prior note: ≈31.8× EBITDA (SECONDARY) — expensive; Omelchak trimmed it |

---

## 6. Sources, verification and limitations

**Spot-check (yfinance via `uv run -q --with yfinance`, run 2026-12-29; close on the episode date → close on
2026-12-11, unadjusted):**

| Ticker | Episode-date close | 2026-12-11 close | Computed | Show | Match |
|---|---:|---:|---:|---:|---|
| BDT.TO | 32.44 (Mar 3) | 77.65 | +139.4% | +139.4% | Yes |
| SN | 114.58 (Apr 28) | 241.23 | +110.5% | +110.5% | Yes |
| XLY.TO | 1.96 (Apr 23) | 4.20 | +114.3% | +114.3% | Yes |
| FA | 11.13 (Mar 24) | 20.82 | +87.1% | +87.1% | Yes |
| USAR | 28.19 (May 28) | 6.38 | −77.4% | −77.4% | Yes |
| CGY.TO | 84.08 (Mar 3) | 74.38 | −11.5% | −11.5% | Yes |
| EFX.TO | 34.77 (Oct 15) | 27.53 | −20.8% | −20.8% | Yes |
| BDGI.TO | 89.25 (Oct 15) | 84.72 | −5.1% | −5.1% | Yes |
| ^GSPC | 7,138.80 (Apr 28) | 7,066.17 | −1.0% | "S&P down 1%" (Landau window) | Yes |
| ^GSPTSE | 33,584.30 (Apr 28) | 34,712.00 | +3.4% | "TSX only up 3%" | Yes |

So the largest stated returns reproduce exactly from Yahoo data (SECONDARY source, same vendor the show used). This
confirms the arithmetic, not that the ranking is meaningful.

**Scorecard reconciliation (ASSUMED arithmetic):** recomputed simple averages match the published guest averages within
±0.07 pt for 61 of 67 listed appearances. Mismatches: Chad Larson (−27.3% from two listed picks vs −32.5% published),
Dan Niles (+2.4% vs +1.6%), Peter Boockvar (−3.4% vs −4.0%) — probably picks omitted from the page table or my capture
of it. The recap's "70 appearances" vs 67 listed is also unexplained.

**Name resolution:** confirmed from the recap/YouTube/Apple/Spotify descriptions (SECONDARY): Landau → Waratah Capital
Advisors; Martin → Rivemont MicroCap Fund; McNamee (not "McNamara") → Optimist Fund; Sebastian → Option Pit; Elliott →
BMO Global Asset Management; Moore → Munro Partners; Szybunka → Canoe Financial; Morrison → Wealhouse; Thompson's
picks (FGLS, NTR, EWZ). ASR errors resolved from context: "Oxley" = Auxly; "Canara" = Cannara; "Shire" = Cheniere;
"MassTech" = MasTec; "Cattel" = CATL; "Tritech Big Box Read" = Tritax Big Box REIT; "Abax/Josh Crum" = Abaxx/Josh
Crumb. **Unconfirmed:** Bob Thompson's firm (blank on recap); "Page Ellis" (MDA special); "Rebecca Talscher"; Eli
Salzman's firm; the copper-company CEO at [24:48]–[24:59]; the meaning of the recap's asterisk.

**Limitations:**
- ASR captions, not an official transcript; some passages are garbled (notably [24:47]–[24:59]).
- Returns are price-only, exclude dividends (hurts AbbVie, Visa, energy and REIT picks slightly), local currency (no
  CAD/USD conversion), unequal holding periods, simple averages; not what any fund earned.
- Show-stated returns are labelled VERIFIED only as "the show said/published it" unless they appear in the spot-check.
- Market-context claims (gold −30%, Buffett's death, Nvidia CEO "affairs", Cenovus takeout of Athabasca, BlackBerry as
  TSX's best stock) were not independently checked.
- Web calls used: 6 searches + 2 page fetches + 1 blocked curl (≤15 budget).
