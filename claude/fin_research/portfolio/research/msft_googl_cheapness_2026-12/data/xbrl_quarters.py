"""Build quarterly series from SEC XBRL companyfacts (raw/*_companyfacts.json).
Flows: direct ~3-month facts, else derived as (YTD or FY) minus prior YTD with same start."""
import json, pathlib, datetime as dt, sys
import pandas as pd
RAW=pathlib.Path(__file__).parent/"raw"
TAGS={
 "revenue":["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues","SalesRevenueNet"],
 "op_income":["OperatingIncomeLoss"],
 "net_income":["NetIncomeLoss"],
 "eps_diluted":["EarningsPerShareDiluted"],
 "dil_shares":["WeightedAverageNumberOfDilutedSharesOutstanding"],
 "ocf":["NetCashProvidedByUsedInOperatingActivities","NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"],
 "capex":["PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets"],
 "fin_lease_principal":["FinanceLeasePrincipalPayments","RepaymentsOfLongTermCapitalLeaseObligations"],
 "buybacks":["PaymentsForRepurchaseOfCommonStock"],
 "dividends":["PaymentsOfDividendsCommonStock","PaymentsOfDividends"],
 "debt_issued":["ProceedsFromIssuanceOfLongTermDebt","ProceedsFromIssuanceOfDebt","ProceedsFromIssuanceOfSeniorLongTermDebt","ProceedsFromDebtNetOfIssuanceCosts"],
 "da":["DepreciationDepletionAndAmortization","DepreciationAmortizationAndOther","DepreciationAndAmortization","DepreciationAmortizationAndAccretionNet"],
 "sbc":["ShareBasedCompensation","AllocatedShareBasedCompensationExpense"],
 "pretax":["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest","IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"],
 "tax":["IncomeTaxExpenseBenefit"],
 "oie":["NonoperatingIncomeExpense"],
 "dep":["Depreciation"],
 "fl_rou":["RightOfUseAssetObtainedInExchangeForFinanceLeaseLiability"],
 "stock_issued":["ProceedsFromIssuanceOfCommonStock"],
 "debt_repaid":["RepaymentsOfLongTermDebt","RepaymentsOfDebt"],
}
INST={"ppe_net":["PropertyPlantAndEquipmentNet","PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization"],
 "cash":["CashAndCashEquivalentsAtCarryingValue"],"st_inv":["ShortTermInvestments","AvailableForSaleSecuritiesDebtSecuritiesCurrent","MarketableSecuritiesCurrent"],
 "ltd":["LongTermDebtNoncurrent","LongTermDebt"],"std":["LongTermDebtCurrent","DebtCurrent","CommercialPaper"],
 "equity":["StockholdersEquity"],"assets":["Assets"],"fin_lease_liab":["FinanceLeaseLiability"],"fin_lease_liab_nc":["FinanceLeaseLiabilityNoncurrent"],
 "shares_out":["dei:EntityCommonStockSharesOutstanding"]}
D=lambda s:dt.date.fromisoformat(s)
def facts(cf,tag):
    ns="us-gaap"
    if ":" in tag: ns,tag=tag.split(":")
    f=cf["facts"].get(ns,{}).get(tag)
    if not f: return []
    out=[]
    for unit,arr in f["units"].items():
        out+= [dict(a,unit=unit) for a in arr]
    return out
def quarter_flows(cf,tags):
    vals={}  # (start,end)->(val,filed)
    for t in tags:
        for a in facts(cf,t):
            if "start" not in a: continue
            k=(a["start"],a["end"])
            if k not in vals or a["filed"]>vals[k][1]: vals.setdefault(k,None); vals[k]=(a["val"],a["filed"]) if (vals[k] is None or a["filed"]>vals[k][1]) else vals[k]
        # keep first tag priority but fill gaps from later tags: handled by loop order (later tags overwrite only if newer filing) -> fine
    q={}
    ends=sorted({e for s,e in vals})
    for e in ends:
        ed=D(e); direct=[v for (s,ee),v in vals.items() if ee==e and 80<=(ed-D(s)).days<=100]
        if direct: q[e]=direct[0][0]; continue
        best=None
        for (s,ee),v in vals.items():
            if ee!=e or (ed-D(s)).days<=100: continue
            for (s2,e2),v2 in vals.items():
                if s2==s and 80<=(ed-D(e2)).days<=100:
                    best=v[0]-v2[0]; break
            if best is not None: break
        if best is not None: q[e]=best
    return pd.Series(q,dtype=float)
def inst(cf,tags):
    q={}
    for t in tags:
        for a in facts(cf,t):
            if "start" in a and t!="dei:EntityCommonStockSharesOutstanding": continue
            e=a["end"]
            if e not in q or a["filed"]>q[e][1]: q[e]=(a["val"],a["filed"]) if t.startswith("dei") or e not in q else q[e]
    return pd.Series({k:v[0] for k,v in q.items()},dtype=float)
def build(tk):
    cf=json.load(open(RAW/f"{tk}_companyfacts.json"))
    cols={}
    for k,tags in TAGS.items():
        s=None
        for t in tags:  # priority merge
            st=quarter_flows(cf,[t])
            s=st if s is None else s.combine_first(st)
        cols[k]=s
    for k,tags in INST.items():
        s=None
        for t in tags:
            st=inst(cf,[t]); s=st if s is None else s.combine_first(st)
        cols[k]=s
    df=pd.DataFrame(cols); df.index=pd.to_datetime(df.index); df=df.sort_index()
    return df
if __name__=="__main__":
    for tk in sys.argv[1:] or ["MSFT","GOOGL","AMZN","META","AAPL","ORCL"]:
        df=build(tk); df.to_csv(RAW.parent/f"{tk}_quarterly_xbrl.csv")
        print(tk, df.index.min().date(), df.index.max().date(), len(df))
