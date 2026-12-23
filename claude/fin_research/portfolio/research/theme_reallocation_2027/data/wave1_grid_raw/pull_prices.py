import yfinance as yf, pandas as pd, json, sys
T = ["GEV","ETN","BDGI.TO","267260.KS","298040.KS","010120.KS","6501.T","ENR.DE","HPS-A.TO","WEGE3.SA","SU.PA","ABBN.SW","HUBB","VRT","NVT","POWL","PRY.MI","NEX.PA","NKT.CO","PWR","MYRG","MTZ","7011.T","GRID","PAVE","XLI","ELFY","POWR","SIEGY","HTHIY","ABBNY","SBGSY","SMNEY","PRYMY"]
rows=[]
for t in T:
    try:
        h = yf.Ticker(t).history(period="2y", auto_adjust=True)
        h = h[h.index.tz_localize(None) <= pd.Timestamp("2026-12-11 23:59")]
        if h.empty: rows.append({"t":t,"err":"no data"}); continue
        c=h["Close"]; last=c.iloc[-1]; d=c.index[-1].date()
        def back(n):
            tgt=c.index[-1]-pd.Timedelta(days=n); s=c[c.index<=tgt]; return s.iloc[-1] if len(s) else float('nan')
        y1=c[c.index>c.index[-1]-pd.Timedelta(days=365)]
        rows.append({"t":t,"date":str(d),"last":round(last,2),"r1y%":round((last/back(365)-1)*100,1),"r60d%":round((last/back(60)-1)*100,1),"r5d%":round((last/c.iloc[-6]-1)*100,1),"%52wH":round(last/y1.max()*100,1),"52wH":round(y1.max(),2),"52wL":round(y1.min(),2)})
    except Exception as e: rows.append({"t":t,"err":str(e)[:80]})
df=pd.DataFrame(rows); print(df.to_string()); df.to_csv("prices_2026-12-11.csv",index=False)
