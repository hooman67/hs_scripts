import yfinance as yf, json, pandas as pd
END="2026-12-05"
def close(sym,start,adj=True):
    h=yf.download(sym,start=start,end=END,auto_adjust=adj,progress=False)
    c=h["Close"]; c=c[sym] if isinstance(c,pd.DataFrame) else c
    return c.dropna()
out={}
# 1) historical year-end EV/EBITDA (approx, SECONDARY)
for s in ["LUN.TO","ARG.TO","AFM.V","PAAS","ERO","AEM","WPM","HSTR.TO"]:
    t=yf.Ticker(s); a=t.income_stmt; b=t.balance_sheet
    c=close(s,"2021-01-01",adj=False)
    sh=t.info.get("sharesOutstanding")
    fxneed = s.endswith(".TO") or s.endswith(".V")
    fx=close("CADUSD=X","2021-01-01",adj=False) if fxneed else None
    rows={}
    for col in a.columns:
        y=col
        try:
            e=float(a.loc["EBITDA",col])/1e6
            debt=float(b.loc["Total Debt",col])/1e6 if "Total Debt" in b.index and col in b.columns and not pd.isna(b.loc["Total Debt",col]) else 0.0
            cash=float(b.loc["Cash And Cash Equivalents",col])/1e6 if col in b.columns else 0.0
            shy=float(b.loc["Ordinary Shares Number",col])/1e6 if "Ordinary Shares Number" in b.index and col in b.columns and not pd.isna(b.loc["Ordinary Shares Number",col]) else sh/1e6
            px=float(c[:str(col.date())].iloc[-1])
            if fxneed: px*=float(fx[:str(col.date())].iloc[-1])
            ev=px*shy+debt-cash
            rows[str(col.date())]=dict(px_usd=round(px,3),sh=round(shy,1),ev=round(ev),ebitda=round(e),ev_ebitda=round(ev/e,1) if e>0 else None)
        except Exception as ex: rows[str(col.date())]=str(ex)[:60]
    a5=close(s,"2021-12-01")
    out[s]=dict(yearend=rows,ret5y=round(float(a5.iloc[-1]/a5.iloc[0]-1)*100,1),hi52=round(float(a5[-252:].max()),2),hi52_d=str(a5[-252:].idxmax().date()),last=round(float(a5.iloc[-1]),2),last_d=str(a5.index[-1].date()),ret1y=round(float(a5.iloc[-1]/a5.iloc[-253]-1)*100,1))
    print(s,json.dumps(out[s])[:900])
# 2) track record proxies
tr={}
def ret(sym,d0):
    c=close(sym,d0); return dict(sym=sym,d0=str(c.index[0].date()),p0=round(float(c.iloc[0]),3),d1=str(c.index[-1].date()),p1=round(float(c.iloc[-1]),3),ret=round(float(c.iloc[-1]/c.iloc[0]-1)*100,1))
for name,(d0,syms,bench) in {
 "itm_propicks_2026-12-01":("2026-12-01",["SICO.V","HSTR.TO","CADY.TO"],"XIC.TO"),
 "itm_mentions_2026-12-01":("2026-12-01",["LUN.TO","ARG.TO","AFM.V","PAAS.TO","ERO.TO","AEM.TO","WPM.TO"],"XIC.TO"),
 "cady_ipo_2026-08-05":("2026-08-05",["CADY.TO"],"XIC.TO"),
 "lirc_ipo_2023-03-08":("2023-03-08",["LIRC.TO"],"XIC.TO"),
}.items():
    rows=[]
    for s in syms:
        try: rows.append(ret(s,d0))
        except Exception as e: rows.append(dict(sym=s,err=str(e)[:80]))
    ok=[r["ret"] for r in rows if "ret" in r]
    tr[name]=dict(rows=rows,eqw=round(sum(ok)/len(ok),1) if ok else None,bench=ret(bench,d0),xgd=ret("XGD.TO",d0))
    print(name,json.dumps(tr[name]))
out["track"]=tr
json.dump(out,open("raw/hist_track_2026-12-04.json","w"),indent=1)
