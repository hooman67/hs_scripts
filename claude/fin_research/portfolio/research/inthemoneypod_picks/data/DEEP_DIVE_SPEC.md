# Deep-dive spec (In the Money podcast picks) — shared by all deep-dive agents

Research only; NOT financial advice; never trade; do not edit any file outside
`/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/`.
Date: 2026-12-04/05. Investor: Hooman — Canadian citizen, California resident, Adobe ≈57% of net worth,
quality-first value framing ("good companies that are cheap"). Current holdings relevant for overlap:
JQUA, NVDA, LRCX, AMZN, ANET, CGY.TO, EFX.TO, BDGI.TO, VNP.TO, FTG.TO, WPM, GEV, SHOP.TO, VHT, IEMG, NLR (not exhaustive).
Benchmark/template: `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/build_canada/SUMMARY.md`
— read its "Comparison" (≈lines 86–108), one "Company evidence" subsection (≈190–200) and "Past picks"
(≈304–318) to mirror depth/style.

Inputs: pick extraction in `data/picks/batch*.md|json` (guest claims + timestamps), transcripts in
`data/transcripts/<video_id>.txt` (ASR), vendor screen `data/screen/screen_latest.csv`
(SCREEN-LEVEL only — vendor TSX/foreign EV fields sometimes mix currencies; do NOT reuse unverified).

## Per company (one subsection each, length proportional to merit — a clearly expensive mega-cap can be
a short card; a plausible cheap-quality name gets full Build-Canada depth)
1. What the business does (2–3 lines), correct ticker(s) and ticker traps.
2. Valuation REBUILT from the latest primary filing (10-Q/10-K/40-F/6-K/SEDAR+ MD&A/issuer IR annual
   report) + live price (yfinance, as-of date): market cap, net debt (state lease treatment), EV,
   trailing EBITDA or EBIT (issuer-adjusted vs GAAP noted), EV/EBITDA, trailing P/E, forward P/E
   (consensus, SECONDARY), FCF (OCF − capex) and FCF yield. ONE currency per company. Compare vs own
   5-yr history and 2–3 peers if feasible.
   Financials (banks/insurers/asset managers): use P/B or P/TBV, ROE, P/E, book-value growth instead.
3. Quality: ROIC or ROE trend, margin trend, revenue growth, balance-sheet risk, dilution, insider/
   control/governance flags, cyclicality.
4. Guest thesis check: list guest claims (from extraction) and mark VERIFIED / REVISE / UNVERIFIED /
   ASSUMED forecast against primary evidence.
5. Risks / red team (bear case with evidence) and what would change the verdict.
6. Verdict: Cheapness (Cheap/Fair/Expensive) × Quality (High/Medium/Low) → one of
   SHORTLIST (good + cheap) / WATCH (good, not cheap, or cheap with a fixable question) /
   SPECIAL SITUATION / PASS. Add an entry gate (price/multiple or evidence) for SHORTLIST/WATCH.
   Note overlap with current holdings.

## Guest track record (one section per guest you cover)
Find the guest's documented past Top Picks (BNN Bloomberg "Market Call"/top picks pages, In the Money
Pro Picks past-pick recaps, firm recaps) — aim for ≥3 dated appearances. Compute recommendation-date
close → latest close total-return proxy (yfinance auto-adjusted) vs a fitting benchmark (XIC.TO for
Canada, SPY for US, sector ETF if apt) over identical dates; equal weights illustrative. Also verify the
guest's credentials/firm (registration, AUM, fund performance if public). Judgment labeled ASSUMED.
Flag conflicts (guest is director/founder/insider of a pick).

## Rules
Every number: source URL + as-of date + VERIFIED/ASSUMED/UNVERIFIED/SECONDARY. No recalled numbers.
SEC EDGAR User-Agent "hshariati research hshariati@adobe.com". Python via
`uv run --quiet --with yfinance --with curl_cffi --with pandas --with requests python x.py`.
web_search for news/consensus/past picks (DuckDuckGo is blocked). Keep each tool output <14k tokens.
Save scripts/raw pulls under `data/deep_dives/<guest_slug>/`.

## Output
`data/deep_dives/<guest_slug>.md` with: comparison table (Company+ticker | price & date | valuation
screen (one currency) | quality | guest claim check | verdict + gate), company subsections, guest
track-record section, sources (full URLs). Return to caller ≤250 words: verdict per ticker one line
each + guest track-record one-liner + file path.
