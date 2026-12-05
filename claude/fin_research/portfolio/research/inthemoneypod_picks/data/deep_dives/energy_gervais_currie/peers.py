import yfinance as yf, json, datetime
T="XOM SHEL CVX MPC PSX DINO KMI ET NEM AEM SSAB-A.ST OUT1V.HE TKA.DE PETR4.SA PRIO3.SA VAL VG CHENIERE LNG RIG NE SDRL CME ICE CBOE.TO WPM ABX.TO B CVE.TO CNQ.TO SU.TO SCR.TO TTE BORR".split()
out={}
for t in T:
    try:
        i=yf.Ticker(t).info
        out[t]={k:i.get(k) for k in "currentPrice marketCap enterpriseValue trailingPE forwardPE enterpriseToEbitda priceToBook dividendYield returnOnEquity debtToEquity freeCashflow ebitda".split()}
    except Exception as e: out[t]=str(e)
json.dump(out,open(f"peers_{datetime.date.today()}.json","w"),indent=1)
for t,v in out.items():
    if isinstance(v,dict): print(t,{k:(round(x,2) if isinstance(x,float) else x) for k,x in v.items() if k not in('marketCap','enterpriseValue','freeCashflow','ebitda')}, 'mcap',v['marketCap'],'EV',v['enterpriseValue'])
