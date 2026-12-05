"""TTM + balance-sheet facts from SEC XBRL companyfacts (VERIFIED primary data).
TTM = latest YTD (10-Q/10-K) + last FY - prior-year same-length YTD. Saves raw/cf_<T>.json and xbrl_ttm.json.
Run: uv run --quiet --with requests python xbrl_ttm.py
"""
import json, os, requests, datetime as dt
H = {"User-Agent": "hshariati research hshariati@adobe.com"}
D = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f"{D}/raw", exist_ok=True)
CIKS = {"ALAB": 1736297, "LITE": 1633978, "ARM": 1973239, "ANET": 1596532, "COHR": 820318, "KLAC": 319201, "LRCX": 707549, "MRVL": 1835632, "CRDO": 1807794}
FLOW = {
 "rev": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax"],
 "opinc": ["OperatingIncomeLoss"], "ni": ["NetIncomeLoss"], "eps_d": ["EarningsPerShareDiluted"],
 "ocf": ["NetCashProvidedByUsedInOperatingActivities"],
 "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"],
 "da": ["DepreciationDepletionAndAmortization", "DepreciationAmortizationAndAccretionNet", "DepreciationAndAmortization", "Depreciation"],
 "sbc": ["ShareBasedCompensation", "AllocatedShareBasedCompensationExpense"],
 "buyback": ["PaymentsForRepurchaseOfCommonStock"],
 "content_cash": ["PaymentsToAcquireAndDevelopPropertyIntendedForSaleOrLease"],
 "gp": ["GrossProfit"], "intexp": ["InterestExpense", "InterestExpenseNonoperating"],
 "pretax": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"],
 "othinc": ["NonoperatingIncomeExpense", "OtherNonoperatingIncomeExpense"],
 "dil_sh": ["WeightedAverageNumberOfDilutedSharesOutstanding"],
}
STOCK = {
 "cash": ["CashAndCashEquivalentsAtCarryingValue"],
 "mktsec": ["MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent", "ShortTermInvestments"],
 "mktsec_nc": ["MarketableSecuritiesNoncurrent", "AvailableForSaleSecuritiesDebtSecuritiesNoncurrent", "LongTermInvestments"],
 "debt_lt": ["LongTermDebtNoncurrent", "LongTermDebt", "ConvertibleNotesPayable", "ConvertibleDebtNoncurrent"],
 "debt_cur": ["LongTermDebtCurrent", "CommercialPaper", "ConvertibleDebtCurrent", "ConvertibleNotesPayableCurrent"],
 "oplease": ["OperatingLeaseLiability"], "equity": ["StockholdersEquity"],
 "shares": ["CommonStockSharesOutstanding"], "assets": ["Total Assets", "Assets"],
 "goodwill": ["Goodwill"],
}
def facts(cf, tags, unit=None):
    g = cf["facts"].get("us-gaap", {})
    best = (None, [])
    for t in tags:
        if t in g:
            u = g[t]["units"]; k = unit or ("USD" if "USD" in u else ("USD/shares" if "USD/shares" in u else list(u)[0]))
            rows = [x for x in u[k] if x.get("form") in ("10-K", "10-Q", "10-K/A", "10-Q/A")]
            if rows and (not best[1] or max(r["end"] for r in rows) > max(r["end"] for r in best[1])): best = (t, rows)
    return best
def days(x): return (dt.date.fromisoformat(x["end"]) - dt.date.fromisoformat(x["start"])).days
def ttm(rows):
    rows = [r for r in rows if "start" in r]
    if not rows: return None
    end = max(r["end"] for r in rows)
    cur = [r for r in rows if r["end"] == end]; cur.sort(key=lambda r: -days(r)); c = cur[0]
    L = days(c)
    if L > 350: return {"ttm": c["val"], "end": end, "how": "FY"}
    fy = [r for r in rows if 350 < days(r) < 380 and r["end"] < end]; fy.sort(key=lambda r: r["end"])
    if not fy: return None
    f = fy[-1]
    py = [r for r in rows if abs(days(r) - L) < 8 and r["end"] < f["end"] and r["end"] > f["start"]]
    py.sort(key=lambda r: r["end"])
    if not py: return None
    p = py[-1]
    return {"ttm": c["val"] + f["val"] - p["val"], "end": end, "how": f"YTD{L}d+FY{f['end']}-PY{p['end']}"}
def annual(rows):
    out = {}
    for r in rows:
        if "start" in r and 350 < days(r) < 380: out[r["end"]] = r["val"]
    return dict(sorted(out.items())[-6:])
def latest(rows):
    rows = [r for r in rows if "start" not in r]
    if not rows: return None
    r = max(rows, key=lambda r: (r["end"], r["filed"])); return {"val": r["val"], "end": r["end"]}
res = {}
for T, c in CIKS.items():
    cf = requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c:010d}.json", headers=H, timeout=60).json()
    json.dump(cf, open(f"{D}/raw/cf_{T}.json", "w"))
    o = {}
    for k, tags in FLOW.items():
        tag, rows = facts(cf, tags)
        if rows: o[k] = {"tag": tag, **(ttm(rows) or {}), "annual": annual(rows)}
    for k, tags in STOCK.items():
        tag, rows = facts(cf, tags, "shares" if k == "shares" else None)
        if rows: o[k] = {"tag": tag, **(latest(rows) or {})}
    res[T] = o
    print(f"\n== {T}")
    for k, v in o.items():
        if "ttm" in v: print(f"  {k:12} TTM {v['ttm']/1e6 if abs(v['ttm'])>1e4 else v['ttm']:>12,.2f} end {v['end']} {v['how']} | FY {[(e[:4], round(x/1e6) if abs(x)>1e4 else x) for e,x in v['annual'].items()]}")
        elif "val" in v: print(f"  {k:12} {v['val']/1e6:>12,.1f} @ {v['end']} ({v['tag']})")
json.dump(res, open(f"{D}/xbrl_ttm.json", "w"), indent=1)
