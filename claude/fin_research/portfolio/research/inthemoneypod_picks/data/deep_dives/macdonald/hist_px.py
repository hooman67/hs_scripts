"""Unadjusted fiscal-year-end closes, pick-date closes, 52w/YTD ranges (yfinance, SECONDARY). NaN rows dropped.
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas python hist_px.py"""
import json, yfinance as yf, pandas as pd
T = ["SYK","UNH","ABBV","BSX","MDT","LLY","BMY","MRK","JNJ","ABT","ELV","CVS","PFE","ISRG","ZBH","HUM","VHT","XLV","SPY"]
FYE = {t: "12-31" for t in T}; FYE["MDT"] = "04-30"
out = {}
for t in T:
    h = yf.Ticker(t).history(start="2019-06-01", end="2026-12-06", auto_adjust=False).dropna(subset=["Close"])
    h.index = h.index.tz_localize(None)
    c = h["Close"]; a = h["Close"] * 0 + yf.Ticker(t).history(start="2019-06-01", end="2026-12-06", auto_adjust=True).dropna(subset=["Close"])["Close"].tz_localize(None).reindex(h.index).values
    fy = {}
    for y in range(2020, 2027):
        s = c[c.index <= pd.Timestamp(f"{y}-{FYE[t]}")]
        if len(s): fy[str(y)] = round(float(s.iloc[-1]), 2)
    c26 = c[c.index >= "2026-01-01"]; c52 = c[c.index > c.index[-1] - pd.Timedelta(days=365)]
    g = lambda d, s=c: round(float(s[s.index <= d].iloc[-1]), 2)
    out[t] = {"fy_close_unadj": fy, "last": [str(c.index[-1].date()), round(float(c.iloc[-1]), 2)],
              "c_2026_11_04": g("2026-11-04"), "c_2026_11_05": g("2026-11-05"), "c_2025_12_31": g("2025-12-31"),
              "adj_2026_11_04": g("2026-11-04", a), "adj_last": round(float(a.iloc[-1]), 2),
              "adj_1y_ago": g(str((c.index[-1] - pd.Timedelta(days=365)).date()), a), "adj_5y_ago": g(str((c.index[-1] - pd.Timedelta(days=1826)).date()), a),
              "hi52": [str(c52.idxmax().date()), round(float(c52.max()), 2)], "lo52": [str(c52.idxmin().date()), round(float(c52.min()), 2)],
              "ath_since2019": [str(c.idxmax().date()), round(float(c.max()), 2)]}
    print(t, out[t])
json.dump(out, open("hist_px.json", "w"), indent=1)
