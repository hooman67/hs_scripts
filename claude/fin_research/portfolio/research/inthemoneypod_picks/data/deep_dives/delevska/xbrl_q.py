"""Discrete-quarter + TTM facts from SEC XBRL companyfacts (VERIFIED primary data; uses raw/cf_<T>.json from xbrl_ttm.py).
Merges alternative tags; derives missing discrete quarters as YTD/FY minus prior YTD. TTM = sum of last 4 discrete quarters.
Run: python3 xbrl_q.py
"""
import json, os, datetime as dt
D = os.path.dirname(os.path.abspath(__file__))
T = ["ALAB", "LITE", "ARM", "ANET", "COHR", "KLAC", "LRCX", "MRVL", "CRDO"]
FORMS = ("10-K", "10-Q", "10-K/A", "10-Q/A", "20-F", "6-K")
FLOW = {
 "rev": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "RevenueFromContractWithCustomerIncludingAssessedTax"],
 "gp": ["GrossProfit"], "opinc": ["OperatingIncomeLoss"], "pretax": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"],
 "intexp": ["InterestExpense", "InterestExpenseNonoperating", "InterestExpenseDebt"],
 "ni": ["NetIncomeLoss"], "ocf": ["NetCashProvidedByUsedInOperatingActivities"],
 "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"],
 "da": ["DepreciationDepletionAndAmortization", "DepreciationAmortizationAndAccretionNet", "DepreciationAndAmortization", "Depreciation"],
 "amort": ["AmortizationOfIntangibleAssets"],
 "sbc": ["ShareBasedCompensation", "AllocatedShareBasedCompensationExpense"],
 "buyback": ["PaymentsForRepurchaseOfCommonStock"],
 "dil_sh": ["WeightedAverageNumberOfDilutedSharesOutstanding"],
}
STOCK = {
 "cash": ["CashAndCashEquivalentsAtCarryingValue"],
 "mktsec": ["MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent", "ShortTermInvestments", "HeldToMaturitySecuritiesCurrent"],
 "mktsec_nc": ["MarketableSecuritiesNoncurrent", "AvailableForSaleSecuritiesDebtSecuritiesNoncurrent", "HeldToMaturitySecuritiesNoncurrent"],
 "debt_lt": ["LongTermDebtNoncurrent", "LongTermDebt", "ConvertibleNotesPayable", "ConvertibleDebtNoncurrent", "ConvertibleLongTermNotesPayable"],
 "debt_cur": ["LongTermDebtCurrent", "ConvertibleDebtCurrent", "ConvertibleNotesPayableCurrent", "DebtCurrent"],
 "debt_total": ["LongTermDebt", "DebtInstrumentCarryingAmount"],
 "oplease": ["OperatingLeaseLiability"], "equity": ["StockholdersEquity"],
 "shares": ["CommonStockSharesOutstanding"], "goodwill": ["Goodwill"], "intang": ["IntangibleAssetsNetExcludingGoodwill", "FiniteLivedIntangibleAssetsNet"],
 "assets": ["Assets"],
}
def days(r): return (dt.date.fromisoformat(r["end"]) - dt.date.fromisoformat(r["start"])).days
def rows_for(cf, tags, unit=None):
    g = cf["facts"].get("us-gaap", {}); out = {}
    for t in tags:
        if t not in g: continue
        u = g[t]["units"]; k = unit or ("USD" if "USD" in u else ("USD/shares" if "USD/shares" in u else list(u)[0]))
        if k not in u: continue
        for r in u[k]:
            if r.get("form") not in FORMS: continue
            key = (r.get("start"), r["end"])
            if key not in out or r["filed"] > out[key]["filed"]: out[key] = {**r, "tag": t}
    return list(out.values())
def quarters(rows):
    dur = [r for r in rows if r.get("start")]
    q = {r["end"]: r["val"] for r in dur if 80 <= days(r) <= 100}
    # derive from YTD/FY minus shorter YTD with same start
    for r in dur:
        L = days(r)
        if L <= 100 or r["end"] in q: continue
        prev = [p for p in dur if p["start"] == r["start"] and p["end"] < r["end"] and 80 <= L - days(p) <= 100]
        if prev:
            p = max(prev, key=lambda p: p["end"]); q[r["end"]] = r["val"] - p["val"]
    return dict(sorted(q.items()))
def annual(rows):
    return dict(sorted({r["end"]: r["val"] for r in rows if r.get("start") and 350 < days(r) < 380}.items())[-6:])
res = {}
for t in T:
    cf = json.load(open(f"{D}/raw/cf_{t}.json"))
    o = {"flows": {}, "stock": {}}
    for k, tags in FLOW.items():
        rows = rows_for(cf, tags, "shares" if k == "dil_sh" else None)
        if not rows: continue
        q = quarters(rows); last = list(q.items())[-8:]
        o["flows"][k] = {"q": dict(last), "annual": annual(rows),
                         "ttm": (sum(v for _, v in last[-4:]) if len(last) >= 4 else None),
                         "ttm_prev": (sum(v for _, v in last[-8:-4]) if len(last) >= 8 else None)}
    for k, tags in STOCK.items():
        rows = [r for r in rows_for(cf, tags, "shares" if k == "shares" else None) if not r.get("start")]
        if rows:
            m = max(r["end"] for r in rows); rr = [r for r in rows if r["end"] == m]
            o["stock"][k] = {"end": m, "val": max(r["val"] for r in rr), "tags": sorted({r["tag"] for r in rr})}
    res[t] = o
    print(f"\n== {t}")
    for k, v in o["flows"].items():
        qs = list(v["q"].items())
        f = (lambda x: f"{x/1e6:,.0f}") if k != "dil_sh" else (lambda x: f"{x/1e6:,.1f}")
        print(f"  {k:7} TTM {f(v['ttm']) if v['ttm'] is not None else '-':>8} prevTTM {f(v['ttm_prev']) if v['ttm_prev'] is not None else '-':>8} | Q " + " ".join(f"{e[2:]}:{f(x)}" for e, x in qs[-5:]))
    print("  BS " + "; ".join(f"{k} {v['val']/1e6:,.0f}@{v['end']}" for k, v in o["stock"].items()))
json.dump(res, open(f"{D}/xbrl_q.json", "w"), indent=1)
