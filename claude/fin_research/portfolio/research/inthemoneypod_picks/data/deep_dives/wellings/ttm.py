import yfinance as yf, json, pandas as pd, math
syms=["SICO.V","HSTR.TO","LUN.TO","ARG.TO","AFM.V","PAAS","ERO","AEM","WPM","SVM","HBM","CS.TO","KGC","AGI","HL","FNV","FCX"]
def g(df,names,cols):
    for n in names:
        if n in df.index:
            v=df.loc[n,cols]; return [None if pd.isna(x) else float(x)/1e6 for x in v]
    return None
out={}
for s in syms:
    t=yf.Ticker(s)
    h=t.history(period="10d",auto_adjust=False)['Close'].dropna()
    qi=t.quarterly_income_stmt; qc=t.quarterly_cashflow; qb=t.quarterly_balance_sheet
    cols=list(qi.columns[:4]); ccols=list(qc.columns[:4])
    d=dict(last=round(float(h.iloc[-1]),3),last_date=str(h.index[-1].date()),q_dates=[str(c.date()) for c in cols],
      rev=g(qi,["Total Revenue"],cols),ebitda=g(qi,["EBITDA"],cols),ebit=g(qi,["EBIT","Operating Income"],cols),
      ni=g(qi,["Net Income Common Stockholders","Net Income"],cols),
      ocf=g(qc,["Operating Cash Flow"],ccols),capex=g(qc,["Capital Expenditure"],ccols),
      cash=g(qb,["Cash And Cash Equivalents","Cash Cash Equivalents And Short Term Investments"],list(qb.columns[:1])),
      debt=g(qb,["Total Debt"],list(qb.columns[:1])),lease=g(qb,["Capital Lease Obligations"],list(qb.columns[:1])),
      eq=g(qb,["Stockholders Equity"],list(qb.columns[:1])),bs_date=str(qb.columns[0].date()) if len(qb.columns) else None)
    for k in ["rev","ebitda","ebit","ni","ocf","capex"]:
        v=d[k]; d[k+"_ttm"]=round(sum(v),1) if v and all(x is not None for x in v) and len(v)==4 else None
    # annual for history
    ai=t.income_stmt
    d["annual_rev"]={str(c.date()):round(float(ai.loc["Total Revenue",c])/1e6,1) for c in ai.columns if "Total Revenue" in ai.index and not pd.isna(ai.loc["Total Revenue",c])}
    d["annual_ebitda"]={str(c.date()):round(float(ai.loc["EBITDA",c])/1e6,1) for c in ai.columns if "EBITDA" in ai.index and not pd.isna(ai.loc["EBITDA",c])}
    out[s]=d
    print(s,d["last_date"],d["last"],d["q_dates"],"revT",d["rev_ttm"],"ebitdaT",d["ebitda_ttm"],"niT",d["ni_ttm"],"ocfT",d["ocf_ttm"],"capexT",d["capex_ttm"],"cash",d["cash"],"debt",d["debt"],"lease",d["lease"],"eq",d["eq"],d["bs_date"])
    print("   ann_rev",d["annual_rev"]," ann_ebitda",d["annual_ebitda"])
json.dump(out,open("raw/yf_ttm_2026-12-04.json","w"),indent=1)
