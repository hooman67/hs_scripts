"""Rebuilt valuation (USD m unless noted) from primary filings (see raw/*.txt) + 2026-12-04 closes (yf_raw_latest/track_prices)."""
import json
V = {}
def put(t, **k): V[t] = {a: (round(b, 2) if isinstance(b, float) else b) for a, b in k.items()}
# SHOP: 10-Q Q3-26 cover shares A+B; cash+mkt sec+LT inv; no debt; XBRL TTM
px, sh = 141.67, 1286.53; mc = px*sh; nc = 1868+2859+524; ev = mc-nc
put("SHOP", px=px, mcap=mc, net_cash=nc, ev=ev, rev=14167, ebit=2069, ebitda=2069+28, ni=2126, eps=1.63, fcf=2682-21, sbc=515,
    ev_ebit=ev/2069, ev_ebitda=ev/2097, pe=px/1.63, ps=mc/14167, fcf_y=(2682-21)/mc*100, fcf_sbc_y=(2682-21-515)/mc*100)
# PANW: corrected TTM = FY26 - Q1FY26 + Q1FY27 (rev 11480-2474+3445; EBIT 695-309+96; NI 307-334+482; EPS .40-.47+.57)
px, sh = 466.61, 821; mc = px*sh; nc = 2594+461+6080-1930; ev = mc-nc; rev = 11480-2474+3445; ebit = 695-309+96; da = 1113
put("PANW", px=px, mcap=mc, net_cash=nc, ev=ev, rev=rev, ebit=ebit, ebitda=ebit+da, ni=307-334+482, eps=0.40-0.47+0.57, fcf=4711-443, sbc=2000,
    ev_ebitda=ev/(ebit+da), ev_sales=ev/rev, ps=mc/rev, pe=px/(0.40-0.47+0.57), pe_fy27_ng=px/4.28, fcf_y=(4711-443)/mc*100, fcf_sbc_y=(4711-443-2000)/mc*100)
# NFLX: Q3-26 letter; shares 10-Q cover 4106.3m; debt ST 2474.8 + LT 12657.6; cash 8194.3 + STI 28.7; EBITDA = EBIT + PP&E D&A (content amort. kept as opex)
px, sh = 57.98, 4106.3; mc = px*sh; nd = 2474.8+12657.6-8194.3-28.7; ev = mc+nd; ebit = 15565; etr = 1-14767/17700
ni_x = 14767-2800*(1-etr); dil = 4242.3
put("NFLX", px=px, mcap=mc, net_debt=nd, ev=ev, rev=49735, ebit=ebit, ebitda=ebit+392, ni=14767, eps=3.46, fcf=12308-933,
    ev_ebit=ev/ebit, ev_ebitda=ev/(ebit+392), pe=px/3.46, eps_ex_fee=ni_x/dil, pe_ex_fee=px/(ni_x/dil), fcf_y=(12308-933)/mc*100, fcf_y_ex_fee=(12308-933-2800)/mc*100, etr=etr)
# AAPL FY26 10-K / Q4 PR
px, sh = 345.87, 14532; mc = px*sh; nc = 36.3e3+20.4e3+80.2e3-78.1e3; ev = mc-nc
put("AAPL", px=px, mcap=mc, net_cash=nc, ev=ev, rev=478834, ebit=158063, ebitda=158063+13423, eps=8.98, fcf=145097-9041,
    ev_ebitda=ev/(158063+13423), pe=px/8.98, fcf_y=(145097-9041)/mc*100)
# SPOT (EUR m): Q3-26 6-K; LTM sums of quarters in PR; mcap from yfinance USD / EURUSD 2026-12-04
fx = 1.0813; mc_eur = 129588/fx; nc = 6032+3856; ev = mc_eur-nc; ebit = 701+715+655+672; ni = 2212-1038+1784; dil = 208.58
put("SPOT", px_usd=630.52, eurusd=fx, mcap_eur=mc_eur, net_cash_eur=nc, ev_eur=ev, rev_eur=4531+4533+4777+4969, ebit_eur=ebit, ni_eur=ni,
    eps_eur=ni/dil, pe=630.52/(ni/dil*fx), ev_ebit=ev/ebit, fcf_eur=834+824+797+735, fcf_y=(834+824+797+735)/mc_eur*100)
# NBIS: Q3-26 6-K ex99.1; shares 292.9m; debt current 187.5 + non-current 14003.3; leases excluded
px, sh = 101.65, 292.902; mc = px*sh; nd = 187.5+14003.3-7425.6; ev = mc+nd
put("NBIS", px=px, mcap=mc, net_debt=nd, ev=ev, ev_2027rev_mid=ev/12500, q3_rev=980.8, q3_adj_ebitda=465.8, ocf_9m=4231.1, capex_9m=15430.7, fcf_9m=4231.1-15430.7, deferred_rev=1445.5+7963.7)
# NVDA (from Q3 FY27 PR + Q4 FY26 PR; see summary)
px = 138.81; mc = 3351845; ev = mc-21100
put("NVDA", px=px, mcap=mc, net_cash=21100, ev=ev, ebitda=243300, ev_ebitda=ev/243300, pe=px/9.31, pe_ng=px/8.39, fcf=148700, fcf_y=148700/mc*100)
json.dump(V, open("valuation.json", "w"), indent=1)
for t, v in V.items(): print(t, v)
