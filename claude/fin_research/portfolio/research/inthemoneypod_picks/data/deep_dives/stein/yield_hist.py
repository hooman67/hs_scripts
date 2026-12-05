"""Trailing-12m dividend yield at year-ends 2021-2025 and now; 5y price percentile (yfinance, SECONDARY)."""
import json, os, yfinance as yf
OUT = os.path.dirname(os.path.abspath(__file__)); res = {}
for t in ["ENB.TO", "SOBO.TO", "GEI.TO", "ALA.TO", "PEY.TO", "VET.TO", "TRI.TO", "CCO.TO", "TRP.TO", "KEY.TO", "PPL.TO"]:
    tk = yf.Ticker(t); h = tk.history(start="2020-12-01", auto_adjust=False)["Close"].dropna(); dv = tk.dividends
    h.index = h.index.tz_localize(None); dv.index = dv.index.tz_localize(None)
    row = {}
    for d in ["2021-12-31", "2022-12-31", "2023-12-31", "2024-12-31", "2025-12-31", str(h.index[-1].date())]:
        p = h.loc[:d].iloc[-1] if len(h.loc[:d]) else None
        if p is None: continue
        ttm = dv.loc[str((__import__('pandas').Timestamp(d) - __import__('pandas').Timedelta(days=365)).date()):d].sum()
        row[d[:4] if d.endswith("12-31") else "now"] = round(100 * ttm / p, 2)
    w = h.loc["2021-12-01":]; pct = (w < h.iloc[-1]).mean()
    res[t] = {"yield": row, "px": round(float(h.iloc[-1]), 2), "5y_lo": round(float(w.min()), 2), "5y_hi": round(float(w.max()), 2), "5y_pctile": round(float(pct), 2)}
    print(t, res[t])
json.dump(res, open(os.path.join(OUT, "raw", "yield_hist.json"), "w"), indent=1)
