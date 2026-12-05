"""Belski track record (yfinance auto-adjusted closes = total-return proxy; SECONDARY).
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas --with requests python track_record.py
"""
import json, os
import yfinance as yf
OUT = os.path.dirname(os.path.abspath(__file__))
END = "2026-12-05"
SETS = {
 "2025-06-19 In the Money Pro Picks (BMO era; themes with named examples)": ("2025-06-19", ["PANW", "CHKP", "JPM", "GS", "BAC", "IWN"]),
 "2026-04-09 In the Money Pro Picks (COST/GOOGL/AAPL + bonus SPOT)": ("2026-04-09", ["COST", "GOOGL", "AAPL", "SPOT"]),
 "2026-04-17 Ticker Take 'High 5' (YouTube)": ("2026-04-17", ["COST", "GOOG", "NFLX", "ATZ.TO", "ATD.TO"]),
 "2026-12-03 In the Money Pro Picks (baseline only)": ("2026-12-03", ["SHOP", "PANW", "SHAK"]),
}
allt = sorted({t for _, (_, ts) in SETS.items() for t in ts} | {"SPY", "XIC.TO", "HIS", "CADUSD=X", "HACK", "XLF"})
px = yf.download(allt, start="2025-06-01", end=END, auto_adjust=True, progress=False)["Close"]
px.to_csv(os.path.join(OUT, "track_prices.csv"))
fx = px["CADUSD=X"].ffill()
res = {}
for name, (d0, ts) in SETS.items():
    rows = {}
    for t in ts + ["SPY"]:
        s = px[t].loc[d0:].dropna()
        r = float(s.iloc[-1] / s.iloc[0] - 1)
        if t.endswith(".TO"):
            f0 = float(fx.loc[:s.index[0]].iloc[-1]); f1 = float(fx.loc[:s.index[-1]].iloc[-1])
            rows[t] = {"start": str(s.index[0].date()), "p0": float(s.iloc[0]), "end": str(s.index[-1].date()), "p1": float(s.iloc[-1]), "ret_local": r, "ret": (1 + r) * f1 / f0 - 1}
        else:
            rows[t] = {"start": str(s.index[0].date()), "p0": float(s.iloc[0]), "end": str(s.index[-1].date()), "p1": float(s.iloc[-1]), "ret": r}
    ew = sum(rows[t]["ret"] for t in ts) / len(ts)
    res[name] = {"rows": rows, "ew": ew, "spy": rows["SPY"]["ret"]}
    print(f"\n{name}")
    for t, r in rows.items():
        loc = f" (local {r['ret_local']:+.1%})" if "ret_local" in r else ""
        print(f"  {t:8} {r['start']} {r['p0']:9.2f} -> {r['end']} {r['p1']:9.2f}  USD {r['ret']:+.1%}{loc}")
    print(f"  EW {ew:+.1%} vs SPY {rows['SPY']['ret']:+.1%}  excess {ew - rows['SPY']['ret']:+.1%}")
# host-claim check: Apr 9 -> Dec 3 close
print("\nApr-9 -> Dec-3 (episode date) check:")
for t in ["AAPL", "SPOT", "COST", "GOOGL", "SPY"]:
    s = px[t].loc["2026-04-09":"2026-12-03"].dropna(); print(f"  {t} {s.index[0].date()}->{s.index[-1].date()} {s.iloc[-1]/s.iloc[0]-1:+.1%}")
# HIS ETF since inception
h = px[["HIS", "SPY"]].dropna()
if len(h):
    print(f"\nHIS first {h.index[0].date()} -> {h.index[-1].date()}: HIS {h['HIS'].iloc[-1]/h['HIS'].iloc[0]-1:+.1%} vs SPY {h['SPY'].iloc[-1]/h['SPY'].iloc[0]-1:+.1%}")
    for d in ["2026-04-09", "2026-07-01"]:
        s = h.loc[d:]; print(f"  from {s.index[0].date()}: HIS {s['HIS'].iloc[-1]/s['HIS'].iloc[0]-1:+.1%} vs SPY {s['SPY'].iloc[-1]/s['SPY'].iloc[0]-1:+.1%}")
    res["HIS"] = {"first": str(h.index[0].date()), "ret": float(h['HIS'].iloc[-1]/h['HIS'].iloc[0]-1), "spy": float(h['SPY'].iloc[-1]/h['SPY'].iloc[0]-1)}
# SPY drawdown context: Nov 20 low claim
s = px["SPY"].loc["2026-09-01":]; print("\nSPY peak", s.idxmax().date(), round(s.max(), 2), "min after peak", s.loc[s.idxmax():].idxmin().date(), round(s.loc[s.idxmax():].min(), 2), "last", round(s.iloc[-1], 2))
json.dump(res, open(os.path.join(OUT, "track_record.json"), "w"), indent=1)
