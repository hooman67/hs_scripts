"""Valuation screen (USD, $M) at Dec-4-2026 close. Inputs: xbrl_q.json (SEC XBRL, VERIFIED), earnings releases in raw/ (VERIFIED),
px_dec4.json (yfinance regularMarketPrice, SECONDARY), yf_raw_latest.json (consensus, SECONDARY).
EV = mcap + debt (incl. finance leases; converts at carrying) - cash - marketable securities. Operating leases EXCLUDED (stated).
Run: python3 valuation.py
"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
X = json.load(open(f"{D}/xbrl_q.json")); P = json.load(open(f"{D}/px_dec4.json")); Y = json.load(open(f"{D}/yf_raw_latest.json"))
ttm = lambda t, k: (X[t]["flows"][k].get("ttm") or 0) / 1e6
# overrides where XBRL tags are missing/broken (source noted)
IN = {
 "ALAB": dict(sh=187.0, cash=1378.2, debt=0, opinc=ttm("ALAB","opinc"), da=ttm("ALAB","da"), ni=ttm("ALAB","ni"),
              g_gaap=1.15, g_ng=1.64, note="Q4 guide midpoints (release 2026-11-03); 187M diluted shares guided"),
 "LITE": dict(sh=101.7, cash=1979.6, debt=1399.6, opinc=ttm("LITE","opinc"), da=145+134, ni=None,
              g_gaap=None, g_ng=6.05, note="TTM GAAP NI distorted by $7.76B FQ4 debt-extinguishment loss; converts at carrying; diluted 101.7M (FQ1 weighted)"),
 "ARM":  dict(sh=1079, cash=3621+20.3, debt=0, opinc=ttm("ARM","opinc"), da=ttm("ARM","da"), ni=ttm("ARM","ni"),
              g_gaap=None, g_ng=0.56, note="FQ3 guide non-GAAP EPS 0.56 +/-0.04; no GAAP EPS guide"),
 "ANET": dict(sh=1278.2, cash=14359, debt=0, opinc=ttm("ANET","opinc"), da=ttm("ANET","da"), ni=ttm("ANET","ni"),
              g_gaap=None, g_ng=1.28, note="Q4 non-GAAP EPS guide 1.26-1.30"),
 "COHR": dict(sh=202.0, cash=1552.9+200, debt=4000.6, opinc=1115, da=ttm("COHR","da"), ni=ttm("COHR","ni"),
              g_gaap=None, g_ng=2.38, note="opinc XBRL tag missing: yfinance quarterly GAAP opinc sum (SECONDARY); FQ2 non-GAAP EPS guide 2.28-2.48"),
 "KLAC": dict(sh=1311.1, cash=1532+3209, debt=5723.3, opinc=1362+1408+1554+1862, da=ttm("KLAC","da"), ni=ttm("KLAC","ni"),
              g_gaap=1.41, g_ng=1.44, note="opinc tag broken: yfinance quarterly sum (SECONDARY); post-split shares"),
 "LRCX": dict(sh=1253, cash=7437.4, debt=3735, opinc=ttm("LRCX","opinc"), da=ttm("LRCX","da"), ni=ttm("LRCX","ni"),
              g_gaap=2.33, g_ng=None, note="FQ2 guide GAAP EPS 2.33 +/-0.15; debt incl. finance leases"),
 "MRVL": dict(sh=922, cash=3922, debt=4964.7, opinc=ttm("MRVL","opinc"), da=1259, ni=ttm("MRVL","ni"),
              g_gaap=0.89, g_ng=1.47, note="D&A ~1,259 = 9M dep 308 + amort 633.6 + Jan-26 qtr ~317 (yfinance) ASSUMED"),
 "CRDO": dict(sh=None, cash=548.9+323.7, debt=0, opinc=ttm("CRDO","opinc"), da=ttm("CRDO","da"), ni=ttm("CRDO","ni"),
              g_gaap=None, g_ng=None, note="peer; shares from yfinance mcap"),
}
out = {}
for t, i in IN.items():
    px = P[t]["rmp"]; info = Y[t]["info"]
    sh = i["sh"] or info["marketCap"] / 1e6 / Y[t]["close"]
    mcap = px * sh; ev = mcap + i["debt"] - i["cash"]
    rev = ttm(t, "rev"); revp = (X[t]["flows"]["rev"].get("ttm_prev") or 0) / 1e6
    ocf, capex, sbc = ttm(t, "ocf"), ttm(t, "capex"), ttm(t, "sbc")
    ebitda = i["opinc"] + i["da"]; fcf = ocf - capex
    r = dict(px=px, sh=sh, mcap=mcap, netcash=i["cash"] - i["debt"], ev=ev, rev=rev, rev_g=rev / revp - 1 if revp else None,
             opinc=i["opinc"], op_m=i["opinc"] / rev, ebitda=ebitda, ev_ebitda=ev / ebitda, ev_sales=ev / rev,
             ni=i["ni"], pe_ttm=(mcap / i["ni"]) if i["ni"] and i["ni"] > 0 else None,
             pe_run_gaap=px / (4 * i["g_gaap"]) if i["g_gaap"] else None, pe_run_ng=px / (4 * i["g_ng"]) if i["g_ng"] else None,
             pe_fwd_cons=info.get("forwardPE"), fwd_eps_cons=info.get("forwardEps"), tgt=info.get("targetMeanPrice"),
             ocf=ocf, capex=capex, fcf=fcf, fcf_y=fcf / mcap, sbc=sbc, fcf_sbc=fcf - sbc, fcf_sbc_y=(fcf - sbc) / mcap, sbc_rev=sbc / rev,
             hi52=Y[t]["hi52"], lo52=Y[t]["lo52"], note=i["note"])
    r["off_hi"] = px / r["hi52"] - 1 if r["hi52"] else None
    out[t] = r
    f = lambda v, p=1: "  n/a" if v is None else f"{v:6.{p}f}"
    print(f"{t:5} px {px:8.2f} mcap {mcap:9.0f} netcash {r['netcash']:7.0f} EV {ev:9.0f} rev {rev:7.0f} g {f(r['rev_g'] and r['rev_g']*100,0)}% opm {r['op_m']*100:4.1f}% "
          f"EV/EBITDA {f(r['ev_ebitda'])} EV/S {f(r['ev_sales'])} PEttm {f(r['pe_ttm'])} PErunG {f(r['pe_run_gaap'])} PErunNG {f(r['pe_run_ng'])} fwdPE {f(r['pe_fwd_cons'])} "
          f"FCF {fcf:6.0f} y {r['fcf_y']*100:5.1f}% FCF-SBC y {r['fcf_sbc_y']*100:5.1f}% SBC/rev {r['sbc_rev']*100:4.1f}% offHi {r['off_hi']*100:5.0f}%")
m, l = P["MRVL"]["rmp"], P["LITE"]["rmp"]
out["merger"] = dict(ratio=4.5, mrvl=m, lite=l, implied=4.5 * m, gross=4.5 * m / l - 1, lite_in_mrvl=l / 4.5,
                     unaffected_lite=913.95, unaffected_mrvl=251.65, break_fee_lite_pays=2900, fee_mrvl_pays=5800, reg_fee=3200)
print("merger", {k: round(v, 3) if isinstance(v, float) else v for k, v in out["merger"].items()})
# 5-yr history: calendar-year-end close (yfinance, split-adjusted) / FY figures (XBRL) -> P/S, P/E. Approximate (fiscal/calendar mismatch) ASSUMED.
hist = {}
for t in ["ALAB", "LITE", "ARM", "ANET", "COHR", "KLAC", "LRCX", "MRVL", "CRDO"]:
    f = X[t]["flows"]; ye = Y[t]["ye_close"]; sh_now = IN[t]["sh"] or out[t]["sh"]; hist[t] = {}
    for k, rv in f["rev"]["annual"].items():
        y = k[:4] if int(k[5:7]) >= 6 else str(int(k[:4]) - 1)
        if y not in ye or y == "2026": continue
        sh = f["dil_sh"]["annual"].get(k, 0) / 1e6
        if not sh: continue
        if sh_now / sh > 3: sh *= min((4, 10), key=lambda k: abs(__import__('math').log(sh_now / sh / k)))  # split adj (ANET 4:1, KLAC/LRCX 10:1)
        ni = f["ni"]["annual"].get(k, 0) / 1e6; mc = ye[y] * sh
        hist[t][y] = dict(ps=mc / (rv / 1e6), pe=mc / ni if ni > 0 else None)
    print(t, {y: (round(v['ps'], 1), v['pe'] and round(v['pe'], 0)) for y, v in hist[t].items()})
out["hist"] = hist
json.dump(out, open(f"{D}/valuation.json", "w"), indent=1)
