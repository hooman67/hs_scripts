"""Own 5-yr history: P/E and P/S at each fiscal-year end = FY-end close (split-adjusted, yfinance Close)
over that FY's diluted EPS / revenue-per-diluted-share from SEC companyfacts (latest filing reporting the FY),
split-adjusted using yfinance split dates after the filing date. SPOT: EUR financials converted at FY-end EURUSD."""
import json, datetime as dt, yfinance as yf, pandas as pd
T = {"SHOP": ("us-gaap", "Revenues"), "PANW": ("us-gaap", "Revenues"), "NFLX": ("us-gaap", "Revenues"),
     "AAPL": ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"), "NVDA": ("us-gaap", "Revenues"),
     "SPOT": ("ifrs-full", "Revenue")}
def annual(cf, ns, tag):
    out = {}
    g = cf["facts"].get(ns, {})
    if tag not in g: return out
    for unit, rows in g[tag]["units"].items():
        for r in rows:
            if not r.get("form", "").startswith(("10-K", "20-F", "40-F")) or "start" not in r: continue
            d = (dt.date.fromisoformat(r["end"]) - dt.date.fromisoformat(r["start"])).days
            if d < 350 or d > 380: continue
            if r["end"] not in out or r["filed"] > out[r["end"]][1]: out[r["end"]] = (r["val"], r["filed"])
    return out
fx = yf.Ticker("EURUSD=X").history(start="2019-12-01", auto_adjust=False)["Close"]
res = {}
for t, (ns, rtag) in T.items():
    cf = json.load(open(f"raw/cf_{t}.json"))
    rev = annual(cf, ns, rtag)
    if t in ("SHOP", "PANW", "NFLX", "NVDA"):
        for alt in ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues"]:
            for k, v in annual(cf, ns, alt).items():
                if k not in rev or v[1] > rev[k][1]: rev[k] = v
    eps = annual(cf, ns, "EarningsPerShareDiluted" if ns == "us-gaap" else "DilutedEarningsLossPerShare")
    sh = annual(cf, ns, "WeightedAverageNumberOfDilutedSharesOutstanding" if ns == "us-gaap" else "WeightedAverageNumberOfSharesOutstandingDilutedForCalculatingEarningsPerShare")
    if not sh and ns == "ifrs-full":
        for k in cf["facts"][ns]:
            if "Diluted" in k and "Weighted" in k: sh = annual(cf, ns, k); break
    tk = yf.Ticker(t); h = tk.history(start="2019-06-01", auto_adjust=False)["Close"]; h.index = h.index.tz_localize(None)
    sp = tk.splits; sp.index = sp.index.tz_localize(None)
    def fac(filed): return float(sp[sp.index > pd.Timestamp(filed)].prod()) if len(sp[sp.index > pd.Timestamp(filed)]) else 1.0
    rows = []
    for end in sorted(rev)[-6:]:
        if pd.Timestamp(end) < pd.Timestamp("2020-06-01"): continue
        px = float(h[h.index <= pd.Timestamp(end)].iloc[-1])
        r = rev[end][0]; e = eps.get(end); s = sh.get(end)
        e_adj = e[0] / fac(e[1]) if e else None
        s_adj = s[0] * fac(s[1]) if s else None
        rate = float(fx[fx.index.tz_localize(None) <= pd.Timestamp(end)].iloc[-1]) if t == "SPOT" else 1.0
        pe = px / (e_adj * rate) if e_adj and e_adj > 0 else None
        ps = px * s_adj / (r * rate) if s_adj else None
        rows.append({"fy_end": end, "px": round(px, 2), "eps_adj": e_adj and round(e_adj, 3), "pe": pe and round(pe, 1), "ps": ps and round(ps, 1), "rev_m": round(r / 1e6), "eurusd": round(rate, 4)})
    res[t] = rows
    print(t, rows)
res["eurusd_latest"] = float(fx.iloc[-1]); res["eurusd_date"] = str(fx.index[-1].date())
print("EURUSD", res["eurusd_latest"], res["eurusd_date"])
json.dump(res, open("hist_mult.json", "w"), indent=1)
