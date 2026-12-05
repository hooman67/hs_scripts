import yfinance as yf,pandas as pd,json
P=[("2024-05-15","LVIC 2024","WFRD","XLE"),("2024-05-15","LVIC 2024","WFRD","SPY"),
   ("2026-03-13","Acquirer's Multiple S08E09","KEX","SPY"),("2026-03-13","Acquirer's Multiple S08E09","AXTA","SPY"),("2026-03-13","Acquirer's Multiple S08E09","FLS","SPY"),
   ("2026-11-19","Capitalize for Kids 2026","KEX","SPY"),("2026-11-19","Capitalize for Kids 2026","ELIS.PA","EZU"),("2026-11-19","Capitalize for Kids 2026","5334.T","EWJ")]
T=sorted({p[2] for p in P}|{p[3] for p in P})
px=yf.download(T,start="2024-05-01",end="2026-12-06",auto_adjust=True,progress=False)["Close"]
def at(t,d,after=False):
    s=px[t].dropna(); s2=s[s.index<=pd.Timestamp(d)]; return float(s2.iloc[-1]),str(s2.index[-1].date())
res=[]
for d,ev,t,b in P:
    a,da=at(t,d); z,dz=at(t,"2026-12-05"); ba,_=at(b,da); bz,_=at(b,dz)
    r=dict(date=d,event=ev,ticker=t,px0=round(a,2),d0=da,px1=round(z,2),d1=dz,ret=round((z/a-1)*100,1),bench=b,bret=round((bz/ba-1)*100,1)); r["excess"]=round(r["ret"]-r["bret"],1); res.append(r); print(r)
json.dump(res,open("raw/public_picks_returns.json","w"),indent=0)
