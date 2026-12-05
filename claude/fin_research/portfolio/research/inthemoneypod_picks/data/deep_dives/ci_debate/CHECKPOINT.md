# ci_debate deep dive checkpoint (H8yMnDGlO5s, 2026-10-27)
Output: ../ci_debate.md. Tickers: McSweeney CLS KEY TRP CPX TA STN WSP; Strauss GLE UCG BABA WEGE3 VIST(?).
## Done
- Transcript read 06:19-34:13. Argentine co: "moved from shale gas purely to shale oil", "very well run", not named -> VIST best guess (ASSUMED). WEG: ASR "a vehicle ... turbine side" in Brazil (28:42) -> WEGE3 ASSUMED.
- CLS claim at 14:20: "15 times PE one year out, below Royal Bank"; margin "only eight... triple" (24:36).
## Next
- pull_yf.py -> yf_raw_latest.json; then filings per company; then track record.
- yf pulled (yf_raw_latest.json; TSX closes 12-04, US/EU 12-03). dump.py summarises.
- CLS Q3-26 release (raw/cls_q3_2026.txt, SEC): rev 5,829.7; adj EPS 3.30; adj op margin 8.5%; 9M adj EPS 8.03 (9M25 4.17); FY26 guide rev 21.0B adj EPS 11.55 (=+91% -> FY25 ~6.05); FY27 guide rev 40B, adj op margin 9.0%, adj EPS 21.50; FY26 FCF guide cut 600->460; 9M FCF 412.5 (capex 744.4); cash 3,961.3; borrowings 27.3+791.5; shares 126.1m (11.1m issued Aug 7 2026, gross $3.45B); adj ROIC Q3 64.7%. News: stock -60% from high; top-3 customers ~66% of Q3 rev (investing.com 2026-11-25); 2026-11-20 -16% AI selloff (Nvidia SEC probe reports).
- raw/ fetched: trp,key,cpx,ta,stn,wsp Q3-26 releases. Numbers:
  TRP: Q3 comp EBITDA 3.0B; 9M comp EPS 2.88 (9M25 2.53); 2026 comp EBITDA guide 11.8-12.0B; 2027 12.3-12.5B; 5-7% CAGR 2026-31; debt/EBITDA <4.75x target; div 0.8775/q; 98% regulated/take-or-pay. yf: debt 63.0B cash 1.25B NCI 9.77B.
  KEY: Q3 adj EBITDA 466 (ex-Plains costs); 9M 1,006.3; DCF/sh Q3 0.84, 9M 1.84; net debt 8,120.2; ND/adj EBITDA 3.6x (target 2.5-3.0, back by 2028); shares 293.5m (229.3m yr ago); div 0.56/q; Plains closed 2026-05-12 C$4.7B + KAPS 50% C$1.215B; AEF heat-exchanger issue; 2027 growth capex 630-670.
  CPX: Q3 adj EBITDA 553, 9M 1,308; AFFO 9M 788 (5.03/sh vs 5.53); 2026 guide adj EBITDA 1,565-1,765, AFFO 890-1,010; Meta 250MW ESA (July 2026, Alberta); ~75% of 2026 adj EBITDA contracted.
  TA: Q3 adj EBITDA 264, 9M 759 (9M25 857); FCF 9M 1.11/sh; 2026 guide adj EBITDA 950-1,050, FCF 350-450; adj net debt 4,121, 4.1x; no signed data-centre contract found yet (Keephills = "Boreal Technology Hub").
  STN: Q3 adj EBITDA 377.1, 9M 997.0; Q4'25 283.5; 9M adj EPS 4.83, Q4'25 1.25 -> TTM 6.08; GAAP 9M 3.89 + Q4'25 0.82; ND/EBITDA 1.2x; backlog 9.2B (+11.6%, organic 9.9%); FY26 adj EPS growth 17-19%.
  WSP: 9M adj EBITDA 2,301.8, Q4'25 694.1 -> TTM 2,995.9; pro forma 3.11B; net debt 6.70B ex leases; lev 2.2x; 9M adj EPS 8.29 + Q4'25 2.65 = 10.94; GAAP 5.37+1.96; TTM FCF 1.41B; backlog 20.3B.

## Batch (track record + final data) — done
- Strauss prior ITM appearance 2026-02-19 (YouTube OT8ZtgoHRXk): Samsung 005930.KS +1.4%, BABA -42.9%, VIST -13.7% vs IEMG -0.7% -> VIST NAMED by Strauss before => Argentine shale resolution strengthened.
- Since-episode (10/27 -> 12/03-04): McSweeney EW +11.2% vs XIC -1.7% (CPX +32.9% takeover, STN +32.1% Q3 beat, CLS -24.8%); Strauss EW (ex-BABA) -0.2% vs ACWX -2.4%; BABA -12.9%.
- CPX: Apollo+CPP C$85 cash deal (2026-12-03), close 2H27, reverse fee C$576m, vote Feb 2027 66 2/3%.
- VIST: -28.8% since episode; Brent ~-20% in Nov (ainvest SECONDARY); 2027 guide 185 kboe/d, adj EBITDA $3.3B @ $80 Brent.
- TA: Feb-2026 MOU w/ CPP+Brookfield, 230MW initial, up to 1,000-1,600MW; no definitive PPA found.
- CLS 10/27 US$276.54 / FY27 guide 21.50 = 12.9x; RY fwd PE 15.1 (yf). 
- BABA: cash & liquid inv RMB487.9B; bank+notes+CB RMB258.4B; 6M FCF -79.1B; Q non-GAAP EPS/ADS 8.10, 6M 16.62; FX 6.705.
- WEG: yf net cash ~R$1.8B; EV ~R$206B; TTM EBITDA 10.1B -> 20x; FCF TTM 3.0B (1.4%).
- NEXT: write ci_debate.md
- DONE: ci_debate.md written 2026-12-05
