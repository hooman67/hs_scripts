"""Unadjusted closes around events (yfinance, SECONDARY). Run: uv run --quiet --with yfinance --with curl_cffi --with pandas python px_events.py"""
import json, yfinance as yf
Q = {"SYK": ["2026-10-28", "2026-10-30", "2020-03-23", "2020-12-31"], "MDT": ["2026-11-21", "2026-11-24", "2026-11-25"], "BSX": ["2026-07-22", "2026-07-24"], "UNH": ["2026-11-13", "2026-11-19"]}
out = {}
for t, ds in Q.items():
    h = yf.Ticker(t).history(start="2020-03-01", end="2026-12-06", auto_adjust=False)["Close"].dropna(); h.index = h.index.tz_localize(None)
    out[t] = {d: [str(h[h.index <= d].index[-1].date()), round(float(h[h.index <= d].iloc[-1]), 2)] for d in ds}
print(json.dumps(out)); json.dump(out, open("px_events.json", "w"), indent=1)
