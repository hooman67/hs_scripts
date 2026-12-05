"""Stein track record + host-claim checks (yfinance auto-adjusted closes = total-return proxy; SECONDARY).
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas --with requests python track_record.py
"""
import json, os
import yfinance as yf

OUT = os.path.dirname(os.path.abspath(__file__))
END = "2026-12-05"
SETS = {
    "ITM 2025-10-02 Pro Picks (host: PEY +46, SII +27, FR +23)": ("2025-10-02", ["PEY.TO", "SII.TO", "AG"], "XIC.TO"),
    "BNN 2025-12-22 Top Picks (AEM, SIA, GOOGL)": ("2025-12-22", ["AEM.TO", "SIA.TO", "GOOGL"], "XIC.TO"),
    "BNN 2026-04-09 Top Picks (ALA, MU, PHYS)": ("2026-04-09", ["ALA.TO", "MU", "PHYS"], "XIC.TO"),
    "BNN 2026-07-27 Top Picks (XOM, EWY, SYK)": ("2026-07-27", ["XOM", "EWY", "SYK"], "SPY"),
    "ITM 2026-11-03 Pro Picks (MU, AEM) since episode": ("2026-11-03", ["MU", "AEM"], "SPY"),
}
extra = ["XIC.TO", "SPY", "ENB.TO", "CCO.TO", "XEG.TO"]
allt = sorted({t for _, (_, ts, _) in SETS.items() for t in ts} | set(extra))
px = yf.download(allt, start="2025-01-01", end=END, auto_adjust=True, progress=False)["Close"]
raw = yf.download(["MU", "ENB.TO", "CCO.TO", "XOM"], start="2025-06-01", end=END, auto_adjust=False, progress=False)["Close"]
px.to_csv(os.path.join(OUT, "track_prices.csv"))
res = {}
for name, (d0, ts, bench) in SETS.items():
    sub = px.loc[d0:]
    rows = {}
    for t in ts + [bench]:
        s = sub[t].dropna()
        rows[t] = {"start": str(s.index[0].date()), "p0": float(s.iloc[0]), "end": str(s.index[-1].date()),
                   "p1": float(s.iloc[-1]), "ret": float(s.iloc[-1] / s.iloc[0] - 1)}
    ew = sum(rows[t]["ret"] for t in ts) / len(ts)
    res[name] = {"rows": rows, "ew": ew, "bench": bench, "bench_ret": rows[bench]["ret"]}
    print(f"\n{name}")
    for t, r in rows.items():
        print(f"  {t:8} {r['start']} {r['p0']:9.2f} -> {r['end']} {r['p1']:9.2f}  {r['ret']:+.1%}")
    print(f"  EW {ew:+.1%} vs {bench} {rows[bench]['ret']:+.1%}  excess {ew - rows[bench]['ret']:+.1%}")
# host-stated returns as of episode date (~2026-10-31 close)
print("\nReturns 2025-10-02 -> 2026-10-30 (host's as-of):")
for t in ["PEY.TO", "SII.TO", "AG"]:
    s = px[t].dropna(); a = s.loc["2025-10-02":].iloc[0]; b = s.loc[:"2026-10-30"].iloc[-1]
    print(f"  {t} {b/a-1:+.1%}")
print("\nHost price claims (unadjusted closes):")
for t in ["MU", "ENB.TO", "CCO.TO", "XOM"]:
    s = raw[t].dropna(); w = s.loc["2026-01-01":"2026-11-03"]
    mx = w.idxmax(); pre = s.loc[:"2026-11-02"].iloc[-1]
    ytd0 = s.loc[:"2025-12-31"].iloc[-1]
    lo = s.loc["2025-09-01":"2026-11-02"]
    print(f"  {t}: 2026 high {w.max():.2f} on {mx.date()}; close 2026-11-02 {pre:.2f} ({pre/w.max()-1:+.1%} from high); YTD-to-11-02 {pre/ytd0-1:+.1%}; min since 2025-09-01 {lo.min():.2f} on {lo.idxmin().date()}; last {s.iloc[-1]:.2f} {s.index[-1].date()}")
    if t == "ENB.TO":
        j = s.loc["2026-07-01":"2026-07-31"]; print(f"    ENB July 2026 range {j.min():.2f}-{j.max():.2f}")
json.dump(res, open(os.path.join(OUT, "track_record.json"), "w"), indent=1)
