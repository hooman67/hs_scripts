# shannon_kinaxis deep dive checkpoint (started 2026-12-04 PT)
Output: ../shannon_kinaxis.md. Parts: (1) Kinaxis KXS.TO CEO interview 6J8iP8-x4fY; (2) Kim Shannon vyS0fzBPNMU+QYdI010V7Bw
(AQN full; BNS, TD, RCI.B, QBR.B, MFC proportional; BRK.B short; ABX/GIB.A/FFH/AEM/CVE/WSP/STN/CNQ reference only);
(3) Omelchak update table MAL EFX BDGI CGY CF BDT (Oct 20 multiple from build_canada/SUMMARY.md vs today).
## Done
- read spec, batch7.md, template, baldwin.md/energy/wellings refs, ci_debate CHECKPOINT (WSP/STN data; ci_debate.md not yet written)
## Next
- pull_yf.py
- yf pulled (yf_raw_latest.json; TSX closes 12-04, US 12-03). CADUSD 0.7006 (12-04).
- KXS (reports USD, IFRS; user said CAD -> REVISE): raw/kxs_q3_2026.txt, raw/kxs_q4_2025.txt. TTM rev 628.8; adj EBITDA TTM 174.6 (Q4'25 37.575 + 9M26 136.98; Q1 53.6 incl 32% margin); IFRS op inc TTM 112.6, D&A 18.3; profit TTM 90.2; SBC TTM 43.5 (Q4'25 9.26+9M 34.26);
  OCF TTM 154.1, capex 3.8, leases pay ~6.2; cash+STI 317.9, leases 45.2, no borrowings; shares 27.07M (diluted wtd 27.75M); RPO 1,026.9; ARR 483.9 (+19%); R&D 9M +25.2%, Q3 +24.5%; buyback 9M 137.8, Q3 avg US$120.79.
  FY26 guide rev 640-650, adj EBITDA margin 26.5-27.5% (raised Nov 4; raised Aug 5 too). Q2 beat (investing.com SECONDARY). Canada 1.1% FY25 rev (stockanalysis SECONDARY); US 56.6%.
  Price: 2026-01-12 high 180.66 -> 2026-02-24 low 118.75 (-34%); Oct22 198.40; Dec4 243.99 (+23% since episode; YTD +41%). 2021 peak 229.10. Revenue FY23 427 -> TTM 629 (+47%, "doubled since 2023" REVISE).
  Gov: Sicard retired end-2024; Daventry (1.4%) urged sale (Sept 2024, BetaKit); Gaurav start Jan 12 2026 (BetaKit; on-air Jan 8 = announce date).
## Next
- KXS valuation history script + peers DSG/MANH; then AQN Q3-26 (SEC 6-K)
- AQN (USD, US GAAP; SEC 0001174169-26-000055): raw/aqn_q3_pr.txt, aqn_q3_mda.txt, aqn_q3_fs.txt, aqn_q4_2025_pr.txt.
  Sept30: LTD 5,913.3 + current 587.0 = 6,500.3; cash 44.2; pref 184.3; NCI 338.3; equity to AQN sh 4,652.6 -> common 4,468.3; goodwill 1,251.9, intang 44.3; shares 769.95M -> BVPS 5.80, TBVPS 4.12.
  9M26 adj EPS 0.28 (=9M25); Q3 0.11 vs 0.09; GAAP 9M 0.19. FY25 adj EPS 0.34 (beat top of guide by 0.02), GAAP 0.27; earned ROE 2025 ~6.8% (5.5% 2024). FY26 guide 0.35-0.37 (Mar-6; NOT restated in Q3 release); FY27 0.38-0.42; capex 3.2B 2026-28; rate base CAGR 5-6%; no equity thru 2027.
  9M26 op inc 426.0 D&A 321.5; Q4'25 op inc 114.1 D&A 103.3 (yf) -> TTM EBITDA ~964.9. TTM OCF 685.7, capex 719.1. Q4-26 div US$0.065 (C$0.0907). Ratings BBB (S&P/DBRS/Fitch). Rod West CEO eff 2025-03-07.
  Risks: Mountain View Fire (2020, 22 lawsuits; 9M26 non-recoverable 33.8M), Lexington gas explosion 2025 (fatality), Suralis sale (Chile water 64%) loss 8.3M; recent rate cases ROE 9.4% (AZ water), filed 10.0% OK, 10.25% NH.
  AQN.TO 2025-12-31 8.154 (adj), 2026-10-20 7.35, 12-04 8.36; AQN NYSE 5.83 (12-03).
## Next
- banks BNS/TD Q4 FY26 releases; RCI, QBR, MFC, BRK; then Shannon track record; then Omelchak update; then write.
- BNS FY26 (Dec 2; raw/bns_q4_2026.txt): BVPS 63.53; adj EPS 8.51 (rep 8.14); ROE rep 12.9 / adj 13.5; ROTCE 15.8 / adj 16.3; CET1 12.7% (-50bp); Q4 PCL ratio 51bp (58); div 1.14/q; Oct31 close 131.05; LatAm divestitures (Costa Rica/Panama/Colombia) done.
- TD FY26 (Dec 3; raw/td_q4_2026.txt): BVPS 69.21; adj EPS 10.03 (rep 9.94); ROE rep 14.5 / adj 14.6; ROTCE 17.5/17.6; CET1 14.0% (target 13%); PCL 0.41% FY; div 1.12/q; Q4 adj 2.44 missed 2.53 consensus (investing.com SEC.); FY27 target 15%+ adj ROE, 8-10% EPS growth. Oct31 close 174.04.
- Banks fell ~8% from Nov-4 highs on BoC rate-hike / oil inflation fears (kalkine/tradingeconomics SEC.), not a US-bank scare.
- RCI Q3 (raw/rci_q3_2026.txt): adj dil EPS Q3 1.29 (1.37), 9M 3.46; FCF 9M 3,128 (2,340); capex 9M 2,027; leverage 3.7x; 100% MLSE Oct 1; selling minority of Rogers Sports; reaffirmed 2026 outlook. Price 45.35 (Oct20) -> 51.88.
- QBR Q3 (raw/qbr_q3_2026.txt): adj EPS 9M 3.36 (2.84); net debt 6,781.4; TTM adj EBITDA 2,521.1; lev 2.69x; FCF 9M 1,076.5; div 0.45/q. TELUS bid: proposal June 26, amended Nov 9: C$6.35 cash + 0.17 QBR.B per T share (~C$19.45, 60% prem); pro forma ~4.1x 2027 EBITDA (TELUS release); TELUS board not satisfied. QBR.B 77.06 (Nov13) -> 65.25 (Nov16) -> 59.66.
- MFC Q3 (Nov 4): core EPS 1.24; core ROE 17.8%; ROE 11.8; LICAT 136%; BVPS 28.06; adj BVPS 41.78; core earnings 4Q25 1,993, 1Q 1,836, 2Q 1,923, 3Q 2,125 = 7,877 TTM.
## Next: BRK; Shannon track record (BNN Market Call picks, ITM 2025-09-16 picks, Sionna fund perf); Omelchak update; write.
- BRK Q3 10-Q (raw/brk_q3_2026.txt): Berkshire SH equity 761,368M; A-equiv shares 1,418,900 -> BVPS-B $357.73 -> P/B 1.61x @574.46; cash 36,034 + T-bills 336,735; op earnings Q3 12,705 (13,485), 9M 37,034 (34,286); buybacks Q3 ~$9.6B, 9M ~$14.4B (BusinessWire).
- track_record.py/json: 2025-09-16->2026-10-20 TR: BNS 53.4, CVE 97.8, ABX 46.3 (avg 65.8 => +66% VERIFIED TR), AEM 26.0, XIC 26.1, CNQ 77.8; ->2026-12-04: BNS 40.9 CVE 70.9 ABX 39.5 avg 50.4 vs XIC 24.2. Since Oct20: ABX -4.7 GIB.A +9.9 AQN +13.7 XIC -1.5.
- Methanex Globe 2026 pick (LinkedIn SEC.): MX.TO 2026-01-02 55.97 -> 94.66 TR +70.8 vs XIC +13.4.
- Sionna Canadian Equity Fund F (bridgehouse, as of 2026-11-30): 1y 24.60 vs 13.86; 3y 23.99/23.21; 5y 17.32/14.32; 10y 11.37/12.00; SI 7.83/8.25; lagged 7/10 calendar yrs 2016-25; MER 1.04; C$409M; top10 TD 6.9 RY 6.8 BNS 6.2 cash 5.3 AEM 5.2 SU 5.0 CVE 4.5 FFH 4.0 ABX 3.2 MFC 3.2.
- EFX Q3 (Oct 29): adj EBITDA 129 (145), FCF 102, net debt 312, lev 0.6x, bookings 1.0B record.
- AQN: dividend cuts 2023 (0.181->0.109) and Sep 2024 (->0.065); unadjusted peak C$22.54 (2021-02-11); YE25 8.44 -> Oct20 7.35 = -12.9%; intends to redomicile to US (Q3 PR).
## Next: WRITE shannon_kinaxis.md
- 2026-12-04 WROTE shannon_kinaxis.md (done)
