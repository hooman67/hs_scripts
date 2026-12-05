"""Baldwin track record + market context pulls (yfinance auto-adjusted closes = total-return proxy; SECONDARY).
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas --with requests python track_record.py
"""
import json, os
import pandas as pd
import yfinance as yf

OUT = os.path.dirname(os.path.abspath(__file__))
END = "2026-12-05"

# date = first trading close on/after publication date
SETS = {
    "2024-07-02 Guardian PDF 'Conviction over convention' (fund-holding examples)": ("2024-07-02", ["MDA.TO", "MFI.TO"]),
    "2024-07-02 Guardian PDF 'defensive alternatives' (illustrative)": ("2024-07-02", ["X.TO", "FFH.TO", "L.TO", "EFN.TO", "CCL-B.TO"]),
    "2025-04-22 Globe/ROB interview (recent buys)": ("2025-04-22", ["ATD.TO", "BYD.TO", "TSU.TO"]),
    "2026-11-19 In the Money Pro Picks": ("2026-11-19", ["GIB-A.TO", "BN.TO", "FFH.TO"]),
}
BENCH = "XIC.TO"
allt = sorted({t for _, (_, ts) in SETS.items() for t in ts} | {BENCH, "GCFE.TO"})
px = yf.download(allt, start="2024-06-01", end=END, auto_adjust=True, progress=False)["Close"]
px.to_csv(os.path.join(OUT, "track_prices.csv"))

res = {}
for name, (d0, ts) in SETS.items():
    sub = px.loc[d0:]
    rows = {}
    for t in ts + [BENCH]:
        s = sub[t].dropna()
        rows[t] = {"start": str(s.index[0].date()), "p0": float(s.iloc[0]), "end": str(s.index[-1].date()),
                   "p1": float(s.iloc[-1]), "ret": float(s.iloc[-1] / s.iloc[0] - 1)}
    ew = sum(rows[t]["ret"] for t in ts) / len(ts)
    res[name] = {"rows": rows, "ew": ew, "bench": rows[BENCH]["ret"]}
    print(f"\n{name}")
    for t, r in rows.items():
        print(f"  {t:10} {r['start']} {r['p0']:9.2f} -> {r['end']} {r['p1']:9.2f}  {r['ret']:+.1%}")
    print(f"  EW basket {ew:+.1%} vs XIC {rows[BENCH]['ret']:+.1%}  excess {ew - rows[BENCH]['ret']:+.1%}")

# fund ETF series vs XIC
g = px[["GCFE.TO", BENCH]].dropna()
if len(g):
    for d0 in ["2024-07-02", "2025-01-02", "2026-01-02"]:
        s = g.loc[d0:]
        print(f"GCFE.TO from {s.index[0].date()} {s['GCFE.TO'].iloc[-1]/s['GCFE.TO'].iloc[0]-1:+.1%} vs XIC {s[BENCH].iloc[-1]/s[BENCH].iloc[0]-1:+.1%} (n={len(s)})")
json.dump(res, open(os.path.join(OUT, "track_record.json"), "w"), indent=1)

# market context
ctx = yf.download(["CADUSD=X", "CL=F", "BZ=F", "BN", "XIC.TO", "ACN", "CTSH", "CAP.PA", "BAM", "KKR", "BX", "MKL", "WRB", "CNQ", "SU", "CVE.TO", "IMO.TO", "ICE", "CME", "NDAQ", "GIB"],
                  period="5d", auto_adjust=False, progress=False)["Close"].ffill().iloc[-1]
print("\nCONTEXT last close:", {k: round(float(v), 4) for k, v in ctx.items()})
info = {}
for t in ["ACN", "CTSH", "CAP.PA", "BAM", "KKR", "BX", "MKL", "WRB", "ICE", "CME", "NDAQ", "CVE.TO", "IMO.TO", "ATD.TO", "BYD.TO", "TSU.TO", "MFI.TO", "CCL-B.TO"]:
    i = yf.Ticker(t).info
    info[t] = {k: i.get(k) for k in ["trailingPE", "forwardPE", "priceToBook", "enterpriseToEbitda", "returnOnEquity", "currency"]}
    print(t, info[t])
json.dump({"ctx": {k: float(v) for k, v in ctx.items()}, "peers": info}, open(os.path.join(OUT, "context.json"), "w"), indent=1)
