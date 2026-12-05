import yfinance as yf, json, pandas as pd
END="2026-12-05"
def px(sym, start, end=END):
    h=yf.download(sym,start=start,end=end,auto_adjust=True,progress=False)
    c=h["Close"]; c=c[sym] if isinstance(c,pd.DataFrame) else c
    return c.dropna()
def ret(sym,d0):
    c=px(sym,d0)
    return dict(sym=sym,d0=str(c.index[0].date()),p0=round(float(c.iloc[0]),3),d1=str(c.index[-1].date()),p1=round(float(c.iloc[-1]),3),ret=round(float(c.iloc[-1]/c.iloc[0]-1)*100,2))
out={}
cohorts={
 "itm_2026-11-12":("2026-11-12",["RAY.TO","AGF-B.TO","WI.V"]),
 "sohn_montreal_2026-06-08":("2026-06-08",["BDI.TO"]),
 "pcgf_top10_2026-03-31":("2026-03-31",["BDI.TO","VNP.TO","MDA.TO","HPS-A.TO","IMAX","JWEL.TO","EQB.TO","GRGD.TO","CGY.TO","PBL.TO"]),
}
for k,(d0,syms) in cohorts.items():
    rows=[]
    for s in syms:
        try: rows.append(ret(s,d0))
        except Exception as e: rows.append(dict(sym=s,err=str(e)))
    b=ret("XIC.TO",d0)
    ok=[r["ret"] for r in rows if "ret" in r]
    out[k]=dict(rows=rows,eqw=round(sum(ok)/len(ok),2),bench=b)
# 5y ranges
rng={}
for s in ["RAY.TO","AGF-B.TO","WI.V","EQB.TO","CAE.TO","CGX.TO","VNP.TO","FTG.TO","CGY.TO"]:
    c=px(s,"2021-12-01")
    rng[s]=dict(lo=round(float(c.min()),2),lo_d=str(c.idxmin().date()),hi=round(float(c.max()),2),hi_d=str(c.idxmax().date()),last=round(float(c.iloc[-1]),2),ret5y=round(float(c.iloc[-1]/c.iloc[0]-1)*100,1))
out["ranges_5y_adj"]=rng
fx=px("CADUSD=X","2026-12-01"); out["CADUSD"]=round(float(fx.iloc[-1]),4)
ffh=px("FFH.TO","2026-12-01"); out["FFH_last"]=round(float(ffh.iloc[-1]),2)
json.dump(out,open("track_record_2026-12-04.json","w"),indent=1)
print(json.dumps(out,indent=1))
