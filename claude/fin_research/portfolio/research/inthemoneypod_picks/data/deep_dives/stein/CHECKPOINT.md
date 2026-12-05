# stein deep dive checkpoint
Started 2026-12-04 17:10 PT. Output ../stein.md
Steps: [ ] yf pull [ ] filings [ ] transcripts [ ] track record [ ] write md
- [x] yf pull (yf_raw_latest.json; US closes Dec 3, TSX Dec 4 in raw/lastpx.json)
- [x] MU: 10-K FY26 raw/mu_10k.txt, PR raw/mu_q4pr.txt. Px761.10 sh1131.4M mcap861.1B; cash+inv 73,453; debt 5,179; cust deposits 12,895; EBITDA 108,843; NI 84,969; EPS 74.33; FCF 58,963; P/B 6.2 vs 1.3-2.5 FY16-25; FQ1 guide EPS 37.84
- [x] XOM: TTM Q3-26 EPS 9.72, NI 40,622, pretax 55,658, int 868, DDA 29,978, OCF 70,589, capex 27,625; debt 34,250 cash 12,153 NCI 6,731; sh 4,079.2M px 161.37
- [x] ENB: debt 114,283 cash 4,898 pref 6,818 NCI 2,701 sh 2,228.9M px 69.22; 2026 adj EBITDA guide 20.2-20.8B, DCF/sh 5.70-6.10; div 0.97/q; D/EBITDA 5.1x; OCF 12,267 capex 11,885 TTM; EPS TTM 2.88
- [x] SOBO (USD): px US$35.15 Dec3, sh~208.3M; LTD 5,416 (incl hybrid 1,086) lease 27 cash 564; TTM norm EBITDA 1,037; 2026G 1,040; 2027G 1,070, DCF 2027G 630 vs 2026G 690; TTM EPS 2.23; div 0.50/q; issuer ND/EBITDA 4.3x
- [x] AEM (USD short): px 178.79; sh 505.5M; net cash 3,416; TTM NI 6,172; 9M adj EBITDA 8,214; TTM OCF 7,357 capex ~3,127 FCF ~4,230; NCIB $2B; div 0.45/q; Hope Bay PEA 400-435koz, timing UNVERIFIED; Malartic rock movement Jul 1 2026
- [x] TRI (USD): px 107.47 sh 433.3M; net debt 2,747 incl leases 228 (Sep30, pre ~$500M Print proceeds Oct1); TTM adj EBITDA 2,827; organic +10% Q3; 2026 adj EBITDA margin ~39%; 9M FCF 1,467 vs 1,369; 9M dil EPS 2.83 vs 2.59, adj 2.78 vs 2.43; FY25 NI 1,502, OCF 2,651; Woodbridge ~70%
- [x] CCO (CAD): px 93.94 sh 435.5M; cash 860 debt ~997; TTM adj EBITDA 1,757 (9M26 1,166/9M25 1,338/FY25 1,929); TTM ANE/sh 1.14, dil EPS 0.91; Q3 OCF 3 vs 156; 9M OCF -619 yoy; WEC share adj EBITDA 9M26 427 vs 569; US$1B ATM Nov 5 2026; production guide 19.5-20.5Mlb; spot 89.50 LT 96 (Sep30)
- [x] VET (CAD): px 15.32 sh 151.8M; net debt 1,165 (Q3); 9M FFO 700.4 (Q3 236.9), 9M FCF 309.8, ND/FFO 1.2x; GAAP 9M net loss -45.9; div 0.135/q -> 0.14 Q1'27; 2027 capex 675-725, prod 122-126k boe/d; mix Q3: 59% AECO, 12% TTF/NBP, 22% WTI, 7% Brent; AECO Q3 C$1.54/mcf vs TTF C$25.27/MMBtu
- [x] PEY (CAD): px 24.73 sh 206.6M; net debt 992 (Q3); TTM earnings 559.0 (Q4'25 125.9+Q1 171.1+Q2 106.3+Q3 155.7); 9M adj EPS dil 1.83 vs 1.44; adj EBIT TTM 727.4; ROCE/ROE 18%; FFO 9M 741.5; FFF 9M 373.1; div 0.13/mo; 2027 capex 475-525; 2027 hedges 417MMcf/d @3.32; AECO Q3 1.68/mcf
- [x] GEI (CAD): px 33.62, sh 172.6M (yf SECONDARY); net debt 2,495.7 (excl 450 hybrid; incl leases 106); TTM adj EBITDA 645.5; ND/EBITDA 3.9x; TTM DCF 369.1; payout 82%; div 0.45/q; 9M NI 158.6, FY25 NI 198 (Q4 41) -> TTM ~199.6; FY25 adj EBITDA 580.7; Chauvin exp ISD 1H28
- [x] ALA (CAD): px 56.00, sh 312M; net debt 10,478 (full hybrid), adj ND 9,313 (4.3x); 9M norm EBITDA 1,598 vs 1,299, FY25 1,863 -> TTM 2,162; 2026 guide EBITDA 2.0-2.1B, norm EPS 2.35-2.60 (tracking upper); 9M norm FFO 1,183 vs 927; div 0.334/q; REEF Ph I Q1 2027; 9M GAAP NI 423 EPS 1.33
- NEXT: track_record.py + web search past picks, then write stein.md
- [x] track_record.py run (5 dated sets); yield_hist.py run
- [x] stein.md WRITTEN 2026-12-05. DONE.
