"""TTM (FY2025 + 9M2026 - 9M2025) from SEC companyfacts, plus annual history 2021-2025. Latest-filed value per period."""
import json,sys,pathlib
here=pathlib.Path(__file__).parent
C=["Revenues","RevenueFromContractWithCustomerExcludingAssessedTax","OperatingIncomeLoss","NetIncomeLoss","DepreciationDepletionAndAmortization","DepreciationAmortizationAndAccretionNet","DepreciationAndAmortization","NetCashProvidedByUsedInOperatingActivities","NetCashProvidedByUsedInOperatingActivitiesContinuingOperations","PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets","PaymentsForRepurchaseOfCommonStock","EarningsPerShareDiluted","ShareBasedCompensation","StockholdersEquity","LongTermDebt","LongTermDebtNoncurrent","CashAndCashEquivalentsAtCarryingValue","InterestExpense","InterestExpenseNonoperating","IncomeTaxExpenseBenefit"]
def get(d,c,start,end):
    for tax in ("us-gaap",):
        if c in d.get(tax,{}):
            for u,vals in d[tax][c]["units"].items():
                m=[v for v in vals if v.get("start")==start and v["end"]==end] if start else [v for v in vals if "start" not in v and v["end"]==end]
                if m: return max(m,key=lambda x:x["filed"])["val"]
    return None
for t in sys.argv[1:]:
    d=json.load(open(here/"raw"/f"{t}_companyfacts.json"))["facts"]
    print("####",t)
    for c in C:
        fy=get(d,c,"2025-01-01","2025-12-31"); a=get(d,c,"2026-01-01","2026-09-30"); b=get(d,c,"2025-01-01","2025-09-30")
        hist=[get(d,c,f"{y}-01-01",f"{y}-12-31") for y in range(2020,2026)]
        bal=[get(d,c,None,e) for e in ("2025-12-31","2026-09-30")]
        if all(x is None for x in [fy,a,b]+hist+bal): continue
        ttm=(fy+a-b) if None not in (fy,a,b) else None
        f=lambda x: "-" if x is None else (f"{x/1e6:,.1f}" if abs(x)>1000 else f"{x}")
        print(f"{c[:45]:45s} TTM {f(ttm):>10s} | 9M26 {f(a):>9s} 9M25 {f(b):>9s} | FY20-25 {' '.join(f(x) for x in hist)} | bal {' '.join(f(x) for x in bal)}")
