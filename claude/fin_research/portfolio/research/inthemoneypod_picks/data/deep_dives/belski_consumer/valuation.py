"""Rebuild valuation from primary filings (SEC XBRL via ttm.py -> ttm_latest.json, issuer releases in raw/pr_*.txt)
plus yfinance 2026-12-04 close. USD, $m. Run: uv run --quiet python valuation.py"""
import json
X = json.load(open("ttm_latest.json")); P = json.load(open("hist_px.json")); Y = json.load(open("yf_raw_latest.json"))
px = {t: P[t]["last"][1] for t in P}
T = lambda t, k: X[t]["ttm"][k][0] / 1e6
I = lambda t, k: (X[t]["inst"][k] or 0) / 1e6
# Share counts (m) from latest 10-Q/10-K cover or balance sheet (see belski_consumer.md)
SH = {"SHAK": 40.421151 + 2.380789,           # Class A + Class B (LLC-exchangeable), 10-Q cover 2026-10-28
      "COST": 443.129349, "HUM": 120.103250, "JNJ": 2407.310266, "TGT": 452.742139,  # dei cover
      "LULU": 105.594064 + 5.115961,           # common + exchangeable, 10-Q cover 2026-08-28
      "CHWY": 224.993295 + 176.478229,         # Class A + Class B, 10-Q balance sheet 2026-08-02
      "GILD": 1240.338614, "ABBV": 1767.616306}
# Issuer-specific adjustments ($m) — sources in md
ADJ = {
 "SHAK": dict(ebitda_gaap=181.203 + 140.006 - 132.735, ebitda_adj=209.896 + 160.960 - 153.786,
              debt=248.517, cash=319.004, leases=69.850 + 639.888, finl=14.8, eps_adj=(58.315 + 36.747 - 41.728) / 44.31),
 "COST": dict(debt=6175 + 1413 * 0, cash=20207 + 1094, leases=2606, finl=1413),
 "TGT": dict(debt=14187 + 1143, cash=4464, leases=3336, refund_pretax=1300, refund_eps=2.14),
 "LULU": dict(debt=0, cash=1389.7, leases=366.6 + 1774.5, refund_pretax=134.5, refund_eps=0.86),
 "CHWY": dict(debt=591.7, cash=611.0 + 1.2, leases=569.5, ebitda_adj=719.2 + 479.8 - 376.0),
 "JNJ": dict(debt=35799 + 8852, cash=16910 + 318),
 "GILD": dict(debt=26231, cash=6437),
 "ABBV": dict(debt=72230 + 8673, cash=10774),
 "HUM": dict(debt=11555 + 949, cash=0),
}
res = {}
for t in ["SHAK", "COST", "HUM", "JNJ", "TGT", "LULU", "CHWY", "GILD", "ABBV"]:
    a = ADJ.get(t, {}); p = px[t]; mc = SH[t] * p
    r = {"price": p, "shares_m": SH[t], "mcap": mc}
    rev = T(t, "rev"); ni = T(t, "ni"); eps = X[t]["ttm"]["eps"][0]
    ocf = T(t, "ocf"); capex = T(t, "capex"); fcf = ocf - capex
    da = T(t, "da") if X[t]["ttm"].get("da", [None])[0] else None
    op = T(t, "opinc") if X[t]["ttm"].get("opinc", [None])[0] is not None else None
    nd = a.get("debt", 0) - a.get("cash", 0)
    ev = mc + nd
    r.update(rev=rev, ni=ni, eps_ttm=eps, pe_ttm=p / eps if eps > 0 else None, ocf=ocf, capex=capex, fcf=fcf,
             fcf_yield=fcf / mc, net_debt_ex_leases=nd, ev=ev, op_inc=op, da=da, op_margin=(op / rev if op is not None else None),
             sbc=T(t, "sbc"), buyback=T(t, "buyback") if X[t]["ttm"].get("buyback") else None)
    if op is not None and da is not None:
        e = op + da - a.get("refund_pretax", 0)
        r["ebitda_gaap_exrefund"] = e; r["ev_ebitda"] = ev / e
        r["ev_ebit"] = ev / (op - a.get("refund_pretax", 0))
    if "ebitda_gaap" in a: r["ebitda_gaap"] = a["ebitda_gaap"]; r["ev_ebitda"] = ev / a["ebitda_gaap"]
    if "ebitda_adj" in a: r["ebitda_adj"] = a["ebitda_adj"]; r["ev_ebitda_adj"] = ev / a["ebitda_adj"]
    if "leases" in a: r["ev_incl_leases"] = ev + a["leases"]
    if "refund_eps" in a: r["eps_ex_refund"] = eps - a["refund_eps"]; r["pe_ex_refund"] = p / (eps - a["refund_eps"])
    if "eps_adj" in a: r["eps_adj_ttm"] = a["eps_adj"]; r["pe_adj"] = p / a["eps_adj"]
    fe = Y[t]["info"]["forwardEps"]; r["fwd_eps_consensus"] = fe; r["pe_fwd"] = p / fe if fe and fe > 0 else None
    eq = I(t, "eq"); r["equity"] = eq; r["pb"] = mc / eq if eq > 0 else None; r["roe_ttm"] = ni / eq if eq > 0 else None
    res[t] = r
# history: GAAP P/E at fiscal-year-end close (unadjusted) and annual op margin, ROE
H = {}
for t in res:
    a = X[t]["annual"]; fy = P[t]["fy_close_unadj"]; h = {}
    for end, e in a.get("eps", {}).items():
        y = end[:4]
        if y in fy and int(y) >= 2021:
            rv = a["rev"].get(end); opi = a.get("opinc", {}).get(end); n = a["ni"].get(end)
            eqs = a.get("i_eq", {}).get(end)
            h[end] = dict(px=fy[y], eps=e, pe=(fy[y] / e if e > 0 else None), rev=rv / 1e6 if rv else None,
                          opm=(opi / rv if (opi and rv) else None), roe=(n / eqs if (n and eqs and eqs > 0) else None))
    H[t] = h
json.dump({"current": res, "history": H}, open("valuation.json", "w"), indent=1)
f = lambda v, d=1: "—" if v is None else (f"{v:,.{d}f}")
for t, r in res.items():
    print(f"== {t} px {r['price']} sh {r['shares_m']:.1f}m mcap {f(r['mcap'],0)} ND {f(r['net_debt_ex_leases'],0)} EV {f(r['ev'],0)} "
          f"EV+lease {f(r.get('ev_incl_leases'),0)} | rev {f(r['rev'],0)} op {f(r['op_inc'],0)} opm {f((r['op_margin'] or 0)*100)}% "
          f"EBITDA(gaap ex-refund) {f(r.get('ebitda_gaap_exrefund') or r.get('ebitda_gaap'),0)} EV/EBITDA {f(r.get('ev_ebitda'))} "
          f"adjEBITDA {f(r.get('ebitda_adj'),0)} EV/adj {f(r.get('ev_ebitda_adj'))} | EPS {r['eps_ttm']:.2f} PE {f(r['pe_ttm'])} "
          f"PEexRef {f(r.get('pe_ex_refund'))} PEadj {f(r.get('pe_adj'))} fwdEPS {f(r['fwd_eps_consensus'],2)} fPE {f(r['pe_fwd'])} | "
          f"FCF {f(r['fcf'],0)} ({f(r['fcf_yield']*100)}%) SBC {f(r['sbc'],0)} BB {f(r['buyback'],0)} | eq {f(r['equity'],0)} PB {f(r['pb'],2)} ROE {f((r['roe_ttm'] or 0)*100)}%")
    print("   hist:", "; ".join(f"{e[:7]} PE {f(v['pe'])} opm {f((v['opm'] or 0)*100)}% roe {f((v['roe'] or 0)*100)}%" for e, v in H[t].items()))
