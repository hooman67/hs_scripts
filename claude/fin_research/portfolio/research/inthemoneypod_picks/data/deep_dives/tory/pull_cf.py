import yfinance as yf, pandas as pd
for s in ["CAE.TO","CGX.TO","VNP.TO","FTG.TO","CGY.TO","AGF-B.TO","RAY.TO"]:
    t=yf.Ticker(s); c=t.quarterly_cashflow
    cols=list(c.columns[:4])
    def g(r):
        if r not in c.index: return None
        v=c.loc[r,cols]; return round(v.sum()/1e6,1) if v.notna().all() else f"partial {[round(x/1e6,1) if pd.notna(x) else None for x in v]}"
    print(s,[str(x.date()) for x in cols],"OCF",g("Operating Cash Flow"),"Capex",g("Capital Expenditure"),"FCF",g("Free Cash Flow"),"Buyback",g("Repurchase Of Capital Stock"),"Issuance",g("Issuance Of Capital Stock"))
