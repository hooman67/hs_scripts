"""2026-12-04 close: yfinance regularMarketPrice (daily bar for 12-04 was NaN at pull time). SECONDARY.
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas python px_1204.py"""
import json, yfinance as yf
T = ["SYK","UNH","ABBV","BSX","MDT","LLY","BMY","MRK","JNJ","ABT","ELV","CVS","PFE","ISRG","ZBH","HUM","VHT","XLV","SPY"]
out = {}
for t in T:
    i = yf.Ticker(t).info
    out[t] = {k: i.get(k) for k in ["regularMarketPrice", "regularMarketTime", "regularMarketPreviousClose", "trailingPE", "forwardPE", "forwardEps", "trailingEps", "dividendYield", "fiftyTwoWeekHigh", "fiftyTwoWeekLow", "targetMeanPrice", "numberOfAnalystOpinions"]}
    print(t, out[t])
json.dump(out, open("px_1204.json", "w"), indent=1)
