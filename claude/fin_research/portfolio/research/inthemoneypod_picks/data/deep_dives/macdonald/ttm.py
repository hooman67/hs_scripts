"""TTM + annual history from SEC companyfacts (XBRL as filed = primary-filing data). Run: uv run --quiet python ttm.py"""
import json, sys
from datetime import date, timedelta
D = lambda s: date.fromisoformat(s)
DUR = {
 "rev": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet", "RevenueFromContractWithCustomerIncludingAssessedTax"],
 "opinc": ["OperatingIncomeLoss"],
 "ni": ["NetIncomeLoss", "ProfitLoss"],
 "eps": ["EarningsPerShareDiluted"],
 "da": ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization", "DepreciationAmortizationAndAccretionNet", "DepreciationAmortizationAndOther", "Depreciation"],
 "amort": ["AmortizationOfIntangibleAssets"],
 "ocf": ["NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"],
 "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets", "PaymentsToAcquireOtherPropertyPlantAndEquipment"],
 "intexp": ["InterestExpense", "InterestExpenseNonoperating", "InterestExpenseDebt"],
 "tax": ["IncomeTaxExpenseBenefit"],
 "pretax": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"],
 "sbc": ["ShareBasedCompensation", "AllocatedShareBasedCompensationExpense"],
 "buyback": ["PaymentsForRepurchaseOfCommonStock"],
 "div": ["PaymentsOfDividendsCommonStock", "PaymentsOfDividends"],
 "dilsh": ["WeightedAverageNumberOfDilutedSharesOutstanding"],
}
INST = {
 "cash": ["CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"],
 "sti": ["ShortTermInvestments", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent", "CashEquivalentsAndShortTermInvestments"],
 "ltinv": ["LongTermInvestments", "MarketableSecuritiesNoncurrent", "AvailableForSaleSecuritiesDebtSecuritiesNoncurrent"],
 "ltd_nc": ["LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations"],
 "ltd_c": ["LongTermDebtCurrent", "DebtCurrent", "LongTermDebtAndCapitalLeaseObligationsCurrent"],
 "ltd_tot": ["LongTermDebt", "DebtInstrumentCarryingAmount", "DebtLongtermAndShorttermCombinedAmount"],
 "stb": ["CommercialPaper", "ShortTermBorrowings", "OtherShortTermBorrowings"],
 "opl": ["OperatingLeaseLiability"],
 "opl_c": ["OperatingLeaseLiabilityCurrent"], "opl_nc": ["OperatingLeaseLiabilityNoncurrent"],
 "finl": ["FinanceLeaseLiability"], "finl_nc": ["FinanceLeaseLiabilityNoncurrent"], "finl_c": ["FinanceLeaseLiabilityCurrent"],
 "eq": ["StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"], "nci": ["MinorityInterest"],
 "gw": ["Goodwill"], "intang": ["IntangibleAssetsNetExcludingGoodwill", "FiniteLivedIntangibleAssetsNet"],
 "assets": ["Assets"],
}
def facts(cf, tag):
    for ns in ("us-gaap", "dei"):
        u = cf["facts"].get(ns, {}).get(tag, {}).get("units", {})
        for k in ("USD", "USD/shares", "shares"):
            if k in u: return [f for f in u[k] if f.get("form") in ("10-K", "10-Q", "10-K/A", "10-Q/A")]
    return []
def best(cf, tags, latest_end):
    """pick first tag that has a fact at latest_end"""
    for t in tags:
        fs = facts(cf, t)
        if any(f["end"] == latest_end for f in fs): return t, fs
    for t in tags:
        fs = facts(cf, t)
        if fs: return t, fs
    return None, []
def dur(f): return (D(f["end"]) - D(f["start"])).days
def ttm(fs, end):
    byk = {}
    for f in fs:
        if "start" in f: byk[(f["start"], f["end"])] = f["val"]
    # direct 12m
    for (s, e), v in byk.items():
        if e == end and 350 <= (D(e) - D(s)).days <= 380: return v, "FY"
    ytd = [(s, v) for (s, e), v in byk.items() if e == end]
    if not ytd: return None, "na"
    s, v = max(ytd, key=lambda x: (D(end) - D(x[0])).days)  # longest YTD
    fy = [(e2, v2) for (s2, e2), v2 in byk.items() if 350 <= (D(e2) - D(s2)).days <= 380 and abs((D(e2) - D(s) ).days + 1) <= 8]
    py = [v2 for (s2, e2), v2 in byk.items() if abs((D(e2) - (D(end) - timedelta(days=364))).days) <= 8 and abs((D(e2) - D(s2)).days - (D(end) - D(s)).days) <= 8]
    if fy and py: return fy[0][1] + v - py[0], f"FY{fy[0][0]}+YTD-PYTD"
    return None, "incomplete"
def annual(fs, n=6):
    out = {}
    for f in fs:
        if "start" in f and 350 <= dur(f) <= 380 and f["form"].startswith("10-K"): out[f["end"]] = f["val"]
    return dict(sorted(out.items())[-n:])
res = {}
for t in sys.argv[1:]:
    cf = json.load(open(f"raw/cf_{t}.json"))
    ends = [f["end"] for f in facts(cf, "Assets")]
    latest = max(ends)
    r = {"latest_end": latest, "ttm": {}, "inst": {}, "annual": {}, "tags": {}}
    for k, tags in DUR.items():
        tag, fs = best(cf, tags, latest)
        r["tags"][k] = tag
        if not fs: continue
        r["ttm"][k] = ttm(fs, latest)
        r["annual"][k] = annual(fs)
    for k, tags in INST.items():
        tag, fs = best(cf, tags, latest)
        r["tags"][k] = tag
        v = [f["val"] for f in fs if f["end"] == latest]
        r["inst"][k] = v[-1] if v else None
        if k in ("eq", "ltd_tot", "ltd_nc", "cash"):
            r["annual"]["i_" + k] = {f["end"]: f["val"] for f in fs if f["form"].startswith("10-K")}
    so = [f for f in cf["facts"].get("dei", {}).get("EntityCommonStockSharesOutstanding", {}).get("units", {}).get("shares", [])]
    if so:
        m = max(f["end"] for f in so); r["shares_dei"] = (m, sum(f["val"] for f in so if f["end"] == m))
    res[t] = r
json.dump(res, open("ttm_latest.json", "w"), indent=1)
M = 1e6
for t, r in res.items():
    print(f"== {t} latest {r['latest_end']} shares_dei {r.get('shares_dei')}")
    print("  TTM:", {k: (round(v[0] / M, 1) if v[0] is not None and k not in ('eps',) else v[0], v[1][:4]) for k, v in r["ttm"].items()})
    print("  INST:", {k: (round(v / M, 1) if v is not None else None) for k, v in r["inst"].items()})
