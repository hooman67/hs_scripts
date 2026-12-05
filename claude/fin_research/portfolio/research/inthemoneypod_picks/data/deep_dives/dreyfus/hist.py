import yfinance as yf, pandas as pd, json
out={}
# 5-yr price context + annual EV/EBITDA history (vendor annual statements, SECONDARY)
for t in ["PRM","GFL.TO","TTEK","CNM","RBC","MWH"]:
    tk=yf.Ticker(t)
    h=tk.history(period="6y",auto_adjust=True)["Close"]
    last=h.iloc[-1]
    def at(d):
        s=h[h.index.tz_localize(None)<=pd.Timestamp(d)]; return float(s.iloc[-1]) if len(s) else None
    r={"last":float(last),"5y_high":float(h[-1260:].max()),"5y_low":float(h[-1260:].min()),"52w_high":float(h[-252:].max()),"52w_low":float(h[-252:].min()),
       "ret_1y":float(last/h.iloc[-252]-1) if len(h)>252 else None,"ret_3y":float(last/h.iloc[-756]-1) if len(h)>756 else None,"first_date":str(h.index[0].date())}
    try:
        inc=tk.income_stmt; bs=tk.balance_sheet
        rows=[]
        for c in inc.columns:
            eb=inc.loc["EBITDA",c] if "EBITDA" in inc.index else None
            neb=inc.loc["Normalized EBITDA",c] if "Normalized EBITDA" in inc.index else None
            debt=bs.loc["Total Debt",c] if c in bs.columns and "Total Debt" in bs.index else None
            cash=bs.loc["Cash And Cash Equivalents",c] if c in bs.columns and "Cash And Cash Equivalents" in bs.index else None
            sh=bs.loc["Ordinary Shares Number",c] if c in bs.columns and "Ordinary Shares Number" in bs.index else None
            p=at(c)
            if p and sh and debt is not None and cash is not None and neb and neb==neb:
                ev=p*sh+debt-cash; rows.append((str(c.date()),round(p,2),round(ev/1e9,2),round(ev/neb,1)))
        r["annual_ev_normEBITDA_incl_leases"]=rows
    except Exception as e: r["err"]=str(e)
    out[t]=r; print(t,json.dumps(r))
json.dump(out,open("hist.json","w"),indent=1)
