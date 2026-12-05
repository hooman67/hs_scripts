"""TTM from SEC companyfacts (US-GAAP): TTM = latest YTD + prior FY - prior-year same YTD. VERIFIED-source XBRL."""
import json, sys, os, requests
UA={"User-Agent":"hshariati research hshariati@adobe.com"}
CIK={"VG":2007855,"WMB":107263,"VLO":1035002,"BORR":1715497}
TAGS=["Revenues","RevenueFromContractWithCustomerExcludingAssessedTax","OperatingIncomeLoss","DepreciationDepletionAndAmortization","DepreciationAndAmortization",
"NetIncomeLossAvailableToCommonStockholdersBasic","NetIncomeLoss","EarningsPerShareDiluted","NetCashProvidedByUsedInOperatingActivities",
"PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets","InterestExpense","InterestExpenseNonoperating","PaymentsOfDividends","PaymentsForRepurchaseOfCommonStock"]
INST=["LongTermDebt","LongTermDebtNoncurrent","LongTermDebtCurrent","DebtCurrent","CashAndCashEquivalentsAtCarryingValue","StockholdersEquity","MinorityInterest","OperatingLeaseLiability","CommonStockSharesOutstanding"]
for t in sys.argv[1:]:
    fn=f"cf_{t}.json"
    if not os.path.exists(fn):
        open(fn,"w").write(requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{CIK[t]:010d}.json",headers=UA).text)
    f=json.load(open(fn))["facts"]
    g={**f.get("us-gaap",{}),**f.get("dei",{})}
    print("==",t)
    for tag in TAGS:
        if tag not in g: continue
        u=list(g[tag]["units"].keys())[0]; xs=[x for x in g[tag]["units"][u] if x.get("form") in("10-Q","10-K","20-F","6-K")]
        def dur(x):
            from datetime import date
            a=date.fromisoformat(x["start"]);b=date.fromisoformat(x["end"]);return (b-a).days
        xs=[x for x in xs if "start" in x]
        if not xs: continue
        last_end=max(x["end"] for x in xs)
        ytd=[x for x in xs if x["end"]==last_end]; ytd=max(ytd,key=dur)
        d=dur(ytd)
        if d>350: print(f" {tag:55} FY {ytd['end']} {ytd['val']/1e6 if u=='USD' else ytd['val']:.1f}"); continue
        py=str(int(ytd['end'][:4])-1)
        fy=[x for x in xs if x["end"][:4]==py and x["end"][5:]=="12-31" and dur(x)>350]
        pytd=[x for x in xs if x["end"]==py+ytd["end"][4:] and abs(dur(x)-d)<5]
        if fy and pytd:
            v=ytd["val"]+fy[-1]["val"]-pytd[-1]["val"]; sc=1e6 if u=='USD' else 1
            print(f" {tag:55} TTM to {ytd['end']} {v/sc:.2f}  (YTD {ytd['val']/sc:.2f}; FY{py} {fy[-1]['val']/sc:.2f})")
    for tag in INST:
        if tag not in g: continue
        u=list(g[tag]["units"].keys())[0]; xs=[x for x in g[tag]["units"][u] if "start" not in x]
        if not xs: continue
        x=max(xs,key=lambda x:(x["end"],x.get("filed","")))
        print(f" {tag:55} @ {x['end']} {x['val']/1e6:.1f}")
