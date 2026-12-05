import json, sys
from datetime import date
def D(s): return date.fromisoformat(s)
def facts(t):
    cf=json.load(open(f"cf_{t}.json"))["facts"]; g=cf.get("us-gaap",{}); g.update(cf.get("dei",{})); return g
def series(g,names,unit="USD"):
    for n in names:
        if n in g and unit in g[n]["units"]: return n,g[n]["units"][unit]
    return None,[]
def ttm(g,names,unit="USD"):
    n,s=series(g,names,unit)
    dur=[x for x in s if "start" in x]
    if not dur: return n,None,None
    # dedupe by (start,end)
    m={}
    for x in dur: m[(x["start"],x["end"])]=x["val"]
    end=max(e for _,e in m)
    cands=[(D(e)-D(s)).days for s,e in m if e==end]
    L=max(cands); st=[s for s,e in m if e==end and (D(e)-D(s)).days==L][0]
    cur=m[(st,end)]
    if L>350: return n,cur,end
    # prior-year same YTD
    pr=[(s,e) for s,e in m if abs((D(end)-D(e)).days-364)<=10 and abs((D(e)-D(s)).days-L)<=10]
    fy=[(s,e) for s,e in m if (D(e)-D(s)).days>350 and 0<(D(end)-D(e)).days<L+10]
    if not pr or not fy: return n,None,end
    return n,m[fy[-1]]+cur-m[pr[0]],end
def inst(g,names,unit="USD"):
    n,s=series(g,names,unit)
    s=[x for x in s if "start" not in x]
    if not s: return n,None,None
    e=max(x["end"] for x in s); v=[x["val"] for x in s if x["end"]==e][-1]; return n,v,e
FLOW={"rev":["Revenues","RevenueFromContractWithCustomerExcludingAssessedTax","SalesRevenueNet"],
"opinc":["OperatingIncomeLoss"],
"ni":["NetIncomeLoss","NetIncomeLossAvailableToCommonStockholdersBasic","ProfitLoss"],
"da":["DepreciationDepletionAndAmortization","DepreciationAndAmortization","DepreciationAmortizationAndAccretionNet"],
"amort":["AmortizationOfIntangibleAssets"],
"intexp":["InterestExpense","InterestExpenseNonoperating","InterestExpenseDebt"],
"tax":["IncomeTaxExpenseBenefit"],
"ocf":["NetCashProvidedByUsedInOperatingActivities"],
"capex":["PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets"],
"sbc":["ShareBasedCompensation","AllocatedShareBasedCompensationExpense"],
"buyback":["PaymentsForRepurchaseOfCommonStock"],
"eps_d":["EarningsPerShareDiluted"]}
INST={"cash":["CashAndCashEquivalentsAtCarryingValue","CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"],
"ltd":["LongTermDebtNoncurrent","LongTermDebt","LongTermDebtAndCapitalLeaseObligations"],
"ltdcur":["LongTermDebtCurrent","DebtCurrent"],
"oplease":["OperatingLeaseLiability"],"opleasenc":["OperatingLeaseLiabilityNoncurrent"],"finlease":["FinanceLeaseLiability"],
"equity":["StockholdersEquity","StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"],
"assets":["Assets"],"goodwill":["Goodwill"],"intang":["IntangibleAssetsNetExcludingGoodwill"],
"shares":["EntityCommonStockSharesOutstanding"]}
for t in sys.argv[1:]:
    g=facts(t); print("==",t)
    for k,v in FLOW.items():
        u="USD/shares" if k=="eps_d" else "USD"
        n,val,e=ttm(g,v,u); print(f"  {k:8s} TTM {val/1e6 if val and u=='USD' else val!s:>14} to {e} [{n}]" if val is not None else f"  {k} - {n} {e}")
    for k,v in INST.items():
        n,val,e=inst(g,v,"shares" if k=="shares" else "USD")
        print(f"  {k:8s} {val/1e6 if val else val} @ {e} [{n}]")
