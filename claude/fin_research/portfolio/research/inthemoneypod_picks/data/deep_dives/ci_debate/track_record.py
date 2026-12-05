"""CI debate (McSweeney / Strauss) track record + since-episode returns.
yfinance auto-adjusted closes = total-return proxy, local currency (SECONDARY).
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas --with requests python track_record.py
"""
import json, os
import yfinance as yf

OUT = os.path.dirname(os.path.abspath(__file__))
END = "2026-12-06"
SETS = {
    "Strauss 2026-02-19 ITM Pro Picks (prior appearance)": ("2026-02-19", ["005930.KS", "BABA", "VIST"], "IEMG"),
    "Strauss 2026-10-27 picks (since episode)": ("2026-10-27", ["GLE.PA", "UCG.MI", "BABA", "WEGE3.SA", "VIST"], "ACWX"),
    "McSweeney 2026-10-27 picks (since episode)": ("2026-10-27", ["CLS.TO", "KEY.TO", "TRP.TO", "CPX.TO", "TA.TO", "STN.TO", "WSP.TO"], "XIC.TO"),
    "McSweeney 2026-05-28 infra names (ainvest, ASSUMED picks)": ("2026-05-28", ["DG.PA", "CSX", "AIA.NZ", "FER.MC"], "ACWI"),
    "McSweeney 2025-10-09 gold adds (Assante interview)": ("2025-10-09", ["IMG.TO", "EQX.TO"], "XGD.TO"),
}
extra = ["XIC.TO", "IEMG", "ACWX", "ACWI", "XGD.TO", "EUFN", "ENB.TO"]
allt = sorted({t for _, (_, ts, _) in SETS.items() for t in ts} | set(extra))
px = yf.download(allt, start="2025-09-01", end=END, auto_adjust=True, progress=False)["Close"]
px.to_csv(os.path.join(OUT, "track_prices.csv"))
res = {}
for name, (d0, ts, bench) in SETS.items():
    sub = px.loc[d0:]
    rows = {}
    for t in ts + [bench]:
        s = sub[t].dropna()
        if s.empty:
            print("  no data", t); continue
        rows[t] = {"start": str(s.index[0].date()), "p0": float(s.iloc[0]), "end": str(s.index[-1].date()),
                   "p1": float(s.iloc[-1]), "ret": float(s.iloc[-1] / s.iloc[0] - 1)}
    got = [t for t in ts if t in rows]
    ew = sum(rows[t]["ret"] for t in got) / len(got)
    res[name] = {"rows": rows, "ew": ew, "bench": bench, "bench_ret": rows[bench]["ret"]}
    print(f"\n{name}")
    for t, r in rows.items():
        print(f"  {t:9} {r['start']} {r['p0']:9.2f} -> {r['end']} {r['p1']:9.2f}  {r['ret']:+.1%}")
    print(f"  EW {ew:+.1%} vs {bench} {rows[bench]['ret']:+.1%}  excess {ew - rows[bench]['ret']:+.1%}")
# claim checks at episode date
for t in ["CLS.TO", "TRP.TO", "ENB.TO"]:
    s = px[t].dropna()
    w = s.loc["2026-04-01":"2026-10-27"]
    print(f"{t} 10/27 close {s.loc[:'2026-10-27'].iloc[-1]:.2f}; Apr-Oct high {w.max():.2f} on {w.idxmax().date()}; low {w.min():.2f} on {w.idxmin().date()}")
json.dump(res, open(os.path.join(OUT, "track_record.json"), "w"), indent=1)
