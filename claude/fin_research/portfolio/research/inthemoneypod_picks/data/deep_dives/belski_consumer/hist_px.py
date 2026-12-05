"""Unadjusted fiscal-year-end closes + specific-date closes (yfinance, SECONDARY).
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas python hist_px.py"""
import json, yfinance as yf, pandas as pd
T = ["SHAK", "COST", "HUM", "JNJ", "TGT", "LULU", "CHWY", "GILD", "ABBV", "SPY"]
FYE = {"SHAK": "12-31", "COST": "08-31", "HUM": "12-31", "JNJ": "12-31", "TGT": "01-31", "LULU": "01-31", "CHWY": "01-31", "GILD": "12-31", "ABBV": "12-31", "SPY": "12-31"}
out = {}
for t in T:
    h = yf.Ticker(t).history(start="2019-06-01", end="2026-12-05", auto_adjust=False)
    h.index = h.index.tz_localize(None)
    c = h["Close"]
    fy = {}
    for y in range(2020, 2027):
        d = pd.Timestamp(f"{y}-{FYE[t]}")
        s = c[c.index <= d]
        if len(s): fy[str(y)] = round(float(s.iloc[-1]), 2)
    c26 = c[c.index >= "2026-01-01"]
    out[t] = {"fy_close_unadj": fy, "last": [str(c.index[-1].date()), round(float(c.iloc[-1]), 2)],
              "c_2026_04_09": round(float(c[c.index <= "2026-04-09"].iloc[-1]), 2),
              "c_2026_12_03": round(float(c[c.index <= "2026-12-03"].iloc[-1]), 2),
              "ytd26_hi": [str(c26.idxmax().date()), round(float(c26.max()), 2)], "ytd26_lo": [str(c26.idxmin().date()), round(float(c26.min()), 2)],
              "c_2025_12_31": round(float(c[c.index <= "2025-12-31"].iloc[-1]), 2)}
    print(t, out[t])
json.dump(out, open("hist_px.json", "w"), indent=1)
