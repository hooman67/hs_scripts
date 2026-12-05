"""Delevska track record + SPRX vs benchmarks (yfinance auto-adjusted closes = total-return proxy; SECONDARY).
Dec-4 close is missing from yfinance history at pull time, so it is spliced from info.regularMarketPrice (px_dec4.json):
adj_dec4 = adj_dec3 * rmp_dec4 / raw_dec3.
Run: uv run --quiet --with yfinance --with curl_cffi --with pandas --with requests python track_record.py
"""
import json, os
import pandas as pd, yfinance as yf
D = os.path.dirname(os.path.abspath(__file__))
SETS = {
 "2024-02-11 Business Insider (3 stocks for 2024)": ("2024-02-12", ["NVDA", "SNOW", "ZS"]),
 "2025-01-28 In the Money ep.5 DeepSeek (NVDA thesis only; other names UNVERIFIED)": ("2025-01-28", ["NVDA"]),
 "2025-11-11 Business Insider (ALAB = top pick)": ("2025-11-11", ["ALAB"]),
 "2026-02-17 In the Money Pro Picks": ("2026-02-17", ["COHR", "KLAC", "ANET"]),
 "2026-10-29 In the Money Pro Picks (baseline)": ("2026-10-29", ["ALAB", "LITE", "ARM"]),
}
EXTRA = ["SPRX", "SOXX", "QQQ", "SPY", "SMH", "MRVL", "LRCX", "JQUA"]
allt = sorted({t for _, (_, ts) in SETS.items() for t in ts} | set(EXTRA))
adj = yf.download(allt, start="2021-07-30", end="2026-12-05", auto_adjust=True, progress=False)["Close"]
raw = yf.download(allt, start="2026-11-25", end="2026-12-05", auto_adjust=False, progress=False)["Close"]
p4 = json.load(open(f"{D}/px_dec4.json"))
d4 = pd.Timestamp("2026-12-04")
if d4 not in adj.index or adj.loc[d4].isna().all():
    adj.loc[d4] = float("nan")
for t in allt:
    if pd.isna(adj.loc[d4, t]):
        rmp = (p4.get(t) or {}).get("rmp")
        if rmp is None:
            rmp = float(yf.Ticker(t).info.get("regularMarketPrice"))
        last_adj = adj[t].loc[:"2026-12-03"].dropna().iloc[-1]; last_raw = raw[t].loc[:"2026-12-03"].dropna().iloc[-1]
        adj.loc[d4, t] = last_adj * rmp / last_raw
adj = adj.sort_index()
adj.to_csv(f"{D}/track_prices.csv")
def ret(t, a, b="2026-12-04"):
    s = adj[t].loc[a:b].dropna(); return float(s.iloc[-1] / s.iloc[0] - 1), str(s.index[0].date()), float(s.iloc[0]), float(s.iloc[-1])
res = {"sets": {}}
for name, (d0, ts) in SETS.items():
    rows = {t: ret(t, d0) for t in ts + ["SPY", "QQQ", "SOXX"]}
    ew = sum(rows[t][0] for t in ts) / len(ts)
    res["sets"][name] = {"rows": rows, "ew": ew}
    print(f"\n{name}")
    for t, (r, s, p0, p1) in rows.items(): print(f"  {t:5} {s} {p0:9.2f} -> {p1:9.2f} {r:+.1%}")
    print(f"  EW {ew:+.1%} | vs QQQ {ew - rows['QQQ'][0]:+.1%} | vs SOXX {ew - rows['SOXX'][0]:+.1%} | vs SPY {ew - rows['SPY'][0]:+.1%}")
print("\nHost claim check Feb-17 -> Oct-29 (episode):")
for t in ["ANET", "COHR", "KLAC", "QQQ"]:
    r = ret(t, "2026-02-17", "2026-10-29"); print(f"  {t} {r[0]:+.1%}")
print("\nSPRX vs benchmarks (adj close):")
sp = {}
for lab, a in [("since 2021-08-02 inception", "2021-08-02"), ("since 2023-11-30 (3y)", "2023-11-30"), ("since 2025-11-28 (1y)", "2025-11-28"),
               ("2026 YTD", "2025-12-31"), ("since 2026-02-17", "2026-02-17"), ("since 2026-10-29", "2026-10-29"), ("2025-04-08 -> 2025-11-11", "2025-04-08")]:
    b = "2025-11-11" if lab.startswith("2025-04-08") else "2026-12-04"
    sp[lab] = {t: ret(t, a, b)[0] for t in ["SPRX", "SOXX", "QQQ", "SPY"]}
    print(f"  {lab:28} " + "  ".join(f"{t} {v:+.1%}" for t, v in sp[lab].items()))
for t in ["SPRX", "SOXX", "QQQ"]:
    s = adj[t].dropna(); dd = (s / s.cummax() - 1); print(f"  maxDD {t} {dd.min():+.1%} at {dd.idxmin().date()}; from peak {s.idxmax().date()} now {s.iloc[-1]/s.max()-1:+.1%}")
for y in [2022, 2023, 2024, 2025]:
    print(f"  CY{y} " + "  ".join(f"{t} {adj[t].loc[f'{y-1}-12-31':f'{y}-12-31'].dropna().iloc[-1]/adj[t].loc[f'{y-1}-12-20':f'{y-1}-12-31'].dropna().iloc[-1]-1:+.1%}" for t in ["SPRX", "SOXX", "QQQ"] if y > 2021))
res["sprx"] = sp
print("\nMoves since episode / deal:")
for t in ["ALAB", "LITE", "ARM", "ANET", "COHR", "KLAC", "LRCX", "MRVL", "SOXX", "QQQ", "JQUA"]:
    print(f"  {t:5} Oct28->Dec4 {ret(t,'2026-10-28')[0]:+.1%}  Oct29->Dec4 {ret(t,'2026-10-29')[0]:+.1%}  Dec3->Dec4 {ret(t,'2026-12-03')[0]:+.1%}  ytd {ret(t,'2025-12-31')[0]:+.1%}")
for d in ["2026-10-28", "2026-10-29", "2026-11-02", "2026-12-04"]:
    l, m = adj["LITE"].loc[:d].iloc[-1], adj["MRVL"].loc[:d].iloc[-1]
    print(f"  {d} LITE {l:.2f} MRVL {m:.2f} 4.5xMRVL {4.5*m:.2f} gross spread {4.5*m/l-1:+.1%}")
json.dump(res, open(f"{D}/track_record.json", "w"), indent=1)
