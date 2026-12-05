"""First-pass valuation/quality screen of In the Money picks (vendor data via yfinance).
Vendor fields are SCREEN-LEVEL only (label ASSUMED); deep dives must verify from filings.
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas python screen.py
"""
import json, glob, pathlib, datetime as dt
import pandas as pd, yfinance as yf
here = pathlib.Path(__file__).parent
YF = {  # pick ticker -> Yahoo symbol (None = skip/unresolved)
 "SHOP":"SHOP","GIB.A":"GIB-A.TO","BN":"BN","FFH":"FFH.TO","MDA":"MDA.TO","EFN":"EFN.TO","SU":"SU",
 "CNQ":"CNQ","X":"X.TO","L?":None,"ABXX":"ABXX.NE","BORR":"BORR","RAY.A":"RAY-A.TO","AGF.B":"AGF-B.TO",
 "WI":"WI.V","VNP":"VNP.TO","EQB":"EQB.TO","CAE":"CAE","CGX":"CGX.TO","FTG":"FTG.TO","CGY":"CGY.TO",
 "PRIO3":"PRIO3.SA","VG":"VG","VOE":"VOE.VI","WMB":"WMB","ABX / B":"B","SCR":"SCR.TO","CVE":"CVE",
 "VLO":"VLO","TTE":"TTE","XOM":"XOM","SICO":"SICO.V","HSTR":"HSTR.TO","LUN":"LUN.TO","WPM":"WPM",
 "ARG":"ARG.TO","AFM":"AFM.V","ERO":"ERO","AEM":"AEM","PAAS":"PAAS","ELIS":"ELIS.PA","GFL":"GFL",
 "KMB":"KMB","MWH":"MWH",
}
SKIP_CALL = ("avoid", "sold", "relative negative", "macro")
rows, seen = [], {}
for f in sorted((here.parent / "picks").glob("batch*.json")):
    for r in json.load(open(f)):
        t = (r.get("ticker") or "").strip()
        if not t or "OUT-OF-SCOPE" in (r.get("scope") or "") or "MACRO" in (r.get("scope") or ""):
            continue
        seen.setdefault(t, []).append(f"{r['guest']}: {r['call_type']}")
fx_cache = {}
def fx(cur):
    if not cur or cur == "USD": return 1.0
    if cur not in fx_cache:
        fx_cache[cur] = float(yf.Ticker(f"{cur}USD=X").history(period="5d")["Close"].iloc[-1])
    return fx_cache[cur]
for t, calls in seen.items():
    calls_s = " | ".join(calls)
    if all(any(k in c.lower() for k in SKIP_CALL) for c in calls):
        continue
    sym = YF.get(t, t)
    if sym is None:
        rows.append({"pick": t, "calls": calls_s, "note": "unresolved"}); continue
    try:
        i = yf.Ticker(sym).info
        cur, fcur = i.get("currency"), i.get("financialCurrency") or i.get("currency")
        mcap_usd = (i.get("marketCap") or 0) * fx(cur)
        fcf_usd = (i.get("freeCashflow") or 0) * fx(fcur) if i.get("freeCashflow") is not None else None
        px, hi = i.get("currentPrice") or i.get("regularMarketPrice"), i.get("fiftyTwoWeekHigh")
        rows.append({
            "pick": t, "yf": sym, "name": i.get("shortName"), "sector": i.get("sector"), "cur": cur,
            "mcap_usd_bn": round(mcap_usd / 1e9, 2) if mcap_usd else None,
            "pe_ttm": i.get("trailingPE"), "pe_fwd": i.get("forwardPE"), "ev_ebitda": i.get("enterpriseToEbitda"),
            "fcf_yield_pct": round(100 * fcf_usd / mcap_usd, 1) if fcf_usd is not None and mcap_usd else None,
            "roe_pct": round(100 * i["returnOnEquity"], 1) if i.get("returnOnEquity") is not None else None,
            "op_margin_pct": round(100 * i["operatingMargins"], 1) if i.get("operatingMargins") is not None else None,
            "rev_growth_pct": round(100 * i["revenueGrowth"], 1) if i.get("revenueGrowth") is not None else None,
            "debt_to_equity": i.get("debtToEquity"),
            "off_52w_high_pct": round(100 * (px / hi - 1), 1) if px and hi else None,
            "calls": calls_s,
        })
    except Exception as e:
        rows.append({"pick": t, "yf": sym, "calls": calls_s, "note": f"error {type(e).__name__}"})
df = pd.DataFrame(rows)
stamp = dt.datetime.utcnow().strftime("%Y%m%dT%H%MZ")
df.to_csv(here / f"screen_{stamp}.csv", index=False); df.to_csv(here / "screen_latest.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
print(stamp); print(df.drop(columns=["calls"]).to_string(index=False))
