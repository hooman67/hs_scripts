"""Gervais / Currie track record (yfinance auto-adjusted closes = total-return proxy; SECONDARY).
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas --with requests python track_record.py
"""
import json, os
import yfinance as yf

OUT = os.path.dirname(os.path.abspath(__file__))
END = "2026-12-05"
SETS = {
    # name: (start, tickers, benchmark)
    "Gervais 2026-11-10 Pro Picks (since episode, ~4 wks)": ("2026-11-10", ["PRIO3.SA", "VG", "VOE.VI"], "XEG.TO"),
    "Gervais 2026-11-10 discussed holds (since episode)": ("2026-11-10", ["B", "CVE.TO", "TTE", "WMB"], "XEG.TO"),
    "Gervais fund proxy: MORE.TO since inception 2024-09-10 vs XEG/XMA/XIC": ("2024-09-10", ["MORE.TO"], "XIC.TO"),
    "Currie: BORR since board appointment 2023-10-16 (insider)": ("2023-10-16", ["BORR"], "OIH"),
    "Currie Goldman 'commodity supercycle' call (Oct 2020) - GSG": ("2020-10-01", ["GSG"], "SPY"),
    "Currie 2026-11-17 Pro Picks (since episode)": ("2026-11-17", ["ABXXF", "BORR"], "XLE"),
}
extra = ["XEG.TO", "XMA.TO", "XIC.TO", "OIH", "XLE", "SPY"]
allt = sorted({t for _, (_, ts, _) in SETS.items() for t in ts} | set(extra))
px = yf.download(allt, start="2020-09-01", end=END, auto_adjust=True, progress=False)["Close"]
px.to_csv(os.path.join(OUT, "track_prices.csv"))
res = {}
for name, (d0, ts, bench) in SETS.items():
    sub = px.loc[d0:]
    rows = {}
    for t in ts + [bench] + (["XEG.TO", "XMA.TO"] if "MORE" in name else []):
        s = sub[t].dropna()
        rows[t] = {"start": str(s.index[0].date()), "p0": float(s.iloc[0]), "end": str(s.index[-1].date()),
                   "p1": float(s.iloc[-1]), "ret": float(s.iloc[-1] / s.iloc[0] - 1)}
    ew = sum(rows[t]["ret"] for t in ts) / len(ts)
    res[name] = {"rows": rows, "ew": ew, "bench": bench, "bench_ret": rows[bench]["ret"]}
    print(f"\n{name}")
    for t, r in rows.items():
        print(f"  {t:9} {r['start']} {r['p0']:9.2f} -> {r['end']} {r['p1']:9.2f}  {r['ret']:+.1%}")
    print(f"  EW {ew:+.1%} vs {bench} {rows[bench]['ret']:+.1%}  excess {ew - rows[bench]['ret']:+.1%}")
g = px["GSG"].dropna()
pk = g.loc["2020-10-01":"2023-01-01"]
print(f"\nGSG peak {pk.idxmax().date()} {pk.max()/pk.iloc[0]-1:+.1%} from 2020-10-01; SPY same window {px['SPY'].loc[pk.idxmax()]/px['SPY'].loc['2020-10-01':].iloc[0]-1:+.1%}")
json.dump(res, open(os.path.join(OUT, "track_record.json"), "w"), indent=1)
