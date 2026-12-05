import yfinance as yf, pandas as pd, json
T=["APTV","WFRD","KEX","XRAY","ELIS.PA","SPY","VGNT","XLE","XLV","XLI","CTAS","UNF"]
px=yf.download(T,start="2021-11-20",end="2026-12-06",auto_adjust=True,progress=False)["Close"]
def at(t,d):
    s=px[t].dropna(); s2=s[s.index<=pd.Timestamp(d)]
    if len(s2)==0: s2=s.iloc[:1]
    return float(s2.iloc[-1]), str(s2.index[-1].date())
out={}
for t in T:
    s=px[t].dropna()
    if len(s)==0: continue
    a,da=at(t,"2021-12-03"); b,db=at(t,"2026-12-05"); p,dp=at(t,"2026-11-24")
    out[t]=dict(px5y=round(a,2),d5y=da,last=round(b,2),dlast=db,cagr5=round(((b/a)**(1/5)-1)*100,1) if da<"2022-01-01" else None,since_pub=round((b/p-1)*100,1))
for d in ["2026-04-01","2026-06-30","2026-09-30"]: out["VGNT_"+d]=at("VGNT",d)
for k,v in out.items(): print(k,v)
json.dump(out,open("raw/final_px.json","w"),indent=0)
