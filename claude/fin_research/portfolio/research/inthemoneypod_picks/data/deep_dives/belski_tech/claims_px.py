"""Price checks for guest/host claims: PANW +~400% since 2022; SHOP drawdowns 2021-22 and 2026; NFLX since 2026 peak."""
import yfinance as yf, json
out = {}
p = yf.Ticker("PANW").history(start="2022-01-01", end="2026-12-05", auto_adjust=True)["Close"]
y22 = p[p.index.year == 2022]
last = float(p.iloc[-1])
out["PANW"] = {"2022_first": [str(y22.index[0].date()), float(y22.iloc[0])], "2022_min": [str(y22.idxmin().date()), float(y22.min())], "2022_max": [str(y22.idxmax().date()), float(y22.max())], "last": last,
               "ret_from_first": last / float(y22.iloc[0]) - 1, "ret_from_min": last / float(y22.min()) - 1, "ret_from_max": last / float(y22.max()) - 1}
s = yf.Ticker("SHOP").history(start="2021-01-01", end="2026-12-05", auto_adjust=True)["Close"]
a = s[:"2022-12-31"]; pk = a.idxmax(); tr = a[pk:].idxmin()
b = s["2025-10-01":]; pk2 = b.idxmax(); tr2 = b[pk2:].idxmin()
out["SHOP"] = {"dd_21_22": [str(pk.date()), float(a[pk]), str(tr.date()), float(a[tr]), float(a[tr] / a[pk] - 1)],
               "dd_2026": [str(pk2.date()), float(b[pk2]), str(tr2.date()), float(b[tr2]), float(b[tr2] / b[pk2] - 1)], "last": float(s.iloc[-1])}
for t in ["SHOP", "PANW", "NFLX", "AAPL", "SPOT", "NBIS", "NVDA", "SPY"]:
    h = yf.Ticker(t).history(start="2025-12-31", end="2026-12-05", auto_adjust=True)["Close"]
    out.setdefault("ytd", {})[t] = float(h.iloc[-1] / h.iloc[0] - 1)
print(json.dumps(out, indent=0)); json.dump(out, open("claims_px.json", "w"), indent=1)
