"""Rebuild valuation from SEC XBRL (ttm_latest.json via ttm.py + extra tags here), issuer releases (raw/pr_*.txt; inputs
typed below with source) and yfinance 2026-12-04 regularMarketPrice (px_1204.json). USD $m. Run: uv run --quiet python valuation.py"""
import json
from datetime import date, timedelta
X = json.load(open("ttm_latest.json")); P = json.load(open("px_1204.json")); H = json.load(open("hist_px.json"))
D = lambda s: date.fromisoformat(s)
def ttm_tag(t, tag):
    cf = json.load(open(f"raw/cf_{t}.json"))["facts"]["us-gaap"]
    fs = [f for f in cf.get(tag, {}).get("units", {}).get("USD", []) if "start" in f]
    end = X[t]["latest_end"]; byk = {(f["start"], f["end"]): f["val"] for f in fs}
    for (s, e), v in byk.items():
        if e == end and 350 <= (D(e) - D(s)).days <= 380: return v / 1e6
    ytd = [(s, v) for (s, e), v in byk.items() if e == end]
    if not ytd: return None
    s, v = max(ytd, key=lambda x: (D(end) - D(x[0])).days)
    fy = [v2 for (s2, e2), v2 in byk.items() if 350 <= (D(e2) - D(s2)).days <= 380 and abs((D(e2) - D(s)).days + 1) <= 8]
    py = [v2 for (s2, e2), v2 in byk.items() if abs((D(e2) - (D(end) - timedelta(days=364))).days) <= 8 and abs((D(e2) - D(s2)).days - (D(end) - D(s)).days) <= 8]
    return (fy[0] + v - py[0]) / 1e6 if fy and py else None
T = lambda t, k: (X[t]["ttm"].get(k, [None])[0] or 0) / 1e6
I = lambda t, k: (X[t]["inst"].get(k) or 0) / 1e6
# shares (m): 10-Q/10-K cover (dei). LLY: cover 940.7m includes 50m employee-benefit-trust shares not outstanding for EPS -> 890.7m.
SH = {t: X[t]["shares_dei"][1] / 1e6 for t in X}; SH["LLY"] -= 50.0
# Issuer guidance / adjusted EPS (sources: raw/pr_<T>.txt latest earnings release; see macdonald.md)
G = {"SYK": dict(eps_cy=(14.80 + 14.90) / 2, basis="FY26 adj. guide 14.80-14.90"),
     "UNH": dict(eps_cy=20.50, basis="FY26 adj. guide >=20.50"),
     "ABBV": dict(eps_cy=(13.95 + 13.99) / 2, basis="FY26 adj. guide 13.95-13.99 (incl. -0.69 IPR&D)"),
     "BSX": dict(eps_cy=(3.16 + 3.18) / 2, basis="FY26 adj. guide 3.16-3.18"),
     "MDT": dict(eps_cy=(5.94 + 6.00) / 2, basis="FY27 (Apr-27) non-GAAP guide 5.94-6.00"),
     "LLY": dict(eps_cy=(35.0 + 36.0) / 2, basis="FY26 non-GAAP guide 35-36 (incl. -4.57 Q3 IPR&D)", eps_cy_x=35.5 + 4.57),
     "BMY": dict(eps_cy=(6.35 + 6.55) / 2, basis="FY26 non-GAAP guide 6.35-6.55 (incl. -0.60 IPRD)", eps_cy_x=6.45 + 0.60),
     "MRK": dict(eps_cy=(2.77 + 2.82) / 2, basis="FY26 non-GAAP guide 2.77-2.82 (incl. -6.05 Cidara/Terns/SciBrunch)", eps_cy_x=2.795 + 6.05),
     "ZBH": dict(), "ELV": dict()}
res = {}
for t in X:
    p = P[t]["regularMarketPrice"]; mc = SH[t] * p
    debt = I(t, "ltd_nc") + I(t, "ltd_c") + I(t, "stb"); cash = I(t, "cash") + I(t, "sti")
    if t == "SYK": debt = I(t, "ltd_tot") + I(t, "stb")
    nd = debt - cash; ev = mc + nd
    da = T(t, "da") if X[t]["ttm"].get("da", [None])[0] else None
    if t in ("ABBV", "BMY"): da = ttm_tag(t, "Depreciation") + ttm_tag(t, "AmortizationOfIntangibleAssets")
    if t == "MRK": da = T(t, "da") + (ttm_tag(t, "AmortizationOfIntangibleAssets") or 0)
    op = T(t, "opinc") if X[t]["ttm"].get("opinc", [None])[0] is not None else None
    ebit_basis = "op. income"
    if op is None: op = T(t, "pretax") + T(t, "intexp"); ebit_basis = "pretax + interest exp."
    ebitda = op + (da or 0)
    rev = T(t, "rev"); ni = T(t, "ni"); eps = X[t]["ttm"]["eps"][0]; fcf = T(t, "ocf") - T(t, "capex")
    eq = I(t, "eq") - I(t, "nci")
    fe = P[t]["forwardEps"]
    g = G.get(t, {})
    r = dict(price=p, shares_m=SH[t], mcap=mc, debt=debt, cash=cash, net_debt=nd, ev=ev, rev=rev, ebit=op, ebit_basis=ebit_basis, da=da,
             ebitda_gaap=ebitda, ev_ebitda=ev / ebitda, op_margin=op / rev, ni=ni, eps_ttm=eps, pe_ttm=p / eps,
             eps_cy=g.get("eps_cy"), pe_cy=(p / g["eps_cy"]) if g.get("eps_cy") else None, guide_basis=g.get("basis"),
             pe_cy_x=(p / g["eps_cy_x"]) if g.get("eps_cy_x") else None, fwd_eps=fe, pe_fwd=p / fe if fe else None,
             fcf=fcf, fcf_yield=fcf / mc, ocf=T(t, "ocf"), capex=T(t, "capex"), sbc=T(t, "sbc"), div=T(t, "div"), buyback=T(t, "buyback"),
             equity=eq, roe=ni / eq if eq > 0 else None, pb=mc / eq if eq > 0 else None, nd_ebitda=nd / ebitda,
             leases=I(t, "opl_c") + I(t, "opl_nc"))
    a = X[t]["annual"]
    hist = {}
    fy = H[t]["fy_close_unadj"] if t in H else {}
    for end, e in a.get("eps", {}).items():
        y = end[:4] if t != "MDT" else end[:4]
        rv = a["rev"].get(end); n = a["ni"].get(end); eqs = a.get("i_eq", {}).get(end); dl = a.get("dilsh", {}).get(end)
        hist[end] = dict(eps=e, pe=(fy[y] / e if (y in fy and e > 0) else None), rev=rv / 1e6 if rv else None,
                         roe=(n / eqs if (n and eqs and eqs > 0) else None), dil_sh=dl / 1e6 if dl else None)
    r["hist"] = hist
    res[t] = r
json.dump(res, open("valuation.json", "w"), indent=1)
f = lambda v, d=1: "—" if v is None else f"{v:,.{d}f}"
for t, r in res.items():
    print(f"== {t} px {r['price']} sh {r['shares_m']:.1f} mcap {f(r['mcap'],0)} debt {f(r['debt'],0)} cash {f(r['cash'],0)} ND {f(r['net_debt'],0)} EV {f(r['ev'],0)} leases {f(r['leases'],0)}")
    print(f"   rev {f(r['rev'],0)} EBIT({r['ebit_basis']}) {f(r['ebit'],0)} D&A {f(r['da'],0)} EBITDA {f(r['ebitda_gaap'],0)} EV/EBITDA {f(r['ev_ebitda'])} ND/EBITDA {f(r['nd_ebitda'],2)} opm {f(r['op_margin']*100)}%")
    print(f"   EPS ttm {r['eps_ttm']:.2f} PE {f(r['pe_ttm'])} | CY {f(r['eps_cy'],2)} PE {f(r['pe_cy'])} ex-IPR&D PE {f(r['pe_cy_x'])} | fwd {f(r['fwd_eps'],2)} PE {f(r['pe_fwd'])} | FCF {f(r['fcf'],0)} ({f(r['fcf_yield']*100)}%) div {f(r['div'],0)} bb {f(r['buyback'],0)} sbc {f(r['sbc'],0)} | eq {f(r['equity'],0)} ROE {f((r['roe'] or 0)*100)}% PB {f(r['pb'],2)}")
    print("   hist:", "; ".join(f"{e[:7]} eps {v['eps']} pe {f(v['pe'])} rev {f(v['rev'],0)} roe {f((v['roe'] or 0)*100)}% sh {f(v['dil_sh'],0)}" for e, v in r["hist"].items()))
