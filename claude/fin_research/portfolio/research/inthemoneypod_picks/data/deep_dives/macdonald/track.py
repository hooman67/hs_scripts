"""Guest track record: total return (yfinance auto-adjusted closes, SECONDARY) from recommendation date close to 2026-12-03 close
(last valid daily bar; 12-04 bar was NaN). Also VHT/XLV annualized TR to 2026-11-30 + calendar years for comparison with HHL.U.
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas python track.py"""
import json, yfinance as yf, pandas as pd
SETS = {"BNN 2025-01-27": ("2025-01-27", ["MRK", "ABBV", "UNH"]), "BNN 2025-07-29": ("2025-07-29", ["SYK", "ABT", "ELV"]),
        "ITM 2026-11-04": ("2026-11-04", ["SYK", "ABBV", "UNH"])}
BM = ["SPY", "XLV", "VHT"]
tick = sorted({t for _, (_, ts) in SETS.items() for t in ts} | set(BM))
A = {t: yf.Ticker(t).history(start="2019-11-01", end="2026-12-06", auto_adjust=True)["Close"].dropna() for t in tick}
for t in A: A[t].index = A[t].index.tz_localize(None)
at = lambda t, d: float(A[t][A[t].index <= pd.Timestamp(d)].iloc[-1])
END = "2026-12-03"
out = {"end": END, "sets": {}, "bench": {}}
for name, (d, ts) in SETS.items():
    r = {t: at(t, END) / at(t, d) - 1 for t in ts + BM}
    eq = sum(r[t] for t in ts) / len(ts)
    out["sets"][name] = dict(date=d, returns=r, equal_wt=eq, vs_spy=eq - r["SPY"], vs_xlv=eq - r["XLV"])
    print(name, {k: f"{v*100:+.1f}%" for k, v in r.items()}, f"EW {eq*100:+.1f}% vs SPY {(eq-r['SPY'])*100:+.1f}pp vs XLV {(eq-r['XLV'])*100:+.1f}pp")
for t in ["VHT", "XLV", "SPY"]:
    e = at(t, "2026-11-30"); b = {}
    for y in (1, 3, 5, 7):
        b[f"{y}y_ann"] = (e / at(t, f"{2026-y}-11-30")) ** (1 / y) - 1
    for y in range(2021, 2026):
        b[str(y)] = at(t, f"{y}-12-31") / at(t, f"{y-1}-12-31") - 1
    out["bench"][t] = b
    print(t, {k: f"{v*100:.2f}" for k, v in b.items()})
json.dump(out, open("track.json", "w"), indent=1)
