"""Dec-4 close check: history row vs info regularMarketPrice (SECONDARY, yfinance)."""
import yfinance as yf, json
T = ["ALAB","LITE","ARM","ANET","COHR","KLAC","LRCX","MRVL","CRDO","AVGO","AMD","AMAT","ASML","NVDA","CIEN","JQUA","SOXX","QQQ","SPRX","SPY","SMH"]
out = {}
for t in T:
    tk = yf.Ticker(t); i = tk.info
    h = tk.history(start="2026-11-28", auto_adjust=False)
    out[t] = {"rmp": i.get("regularMarketPrice"), "prev": i.get("regularMarketPreviousClose"), "rmt": i.get("regularMarketTime"),
              "hist": {str(k.date()): (None if v != v else round(float(v), 4)) for k, v in h["Close"].items()}}
    print(t, out[t]["rmp"], out[t]["prev"], out[t]["hist"])
json.dump(out, open("px_dec4.json", "w"), indent=1)
