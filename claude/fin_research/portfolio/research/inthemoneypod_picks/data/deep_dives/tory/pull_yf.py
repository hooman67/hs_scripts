import yfinance as yf, json, pandas as pd
syms=["RAY.TO","AGF-B.TO","WI.V","EQB.TO","CAE.TO","CAE","CGX.TO","VNP.TO","FTG.TO","CGY.TO","FFH.TO"]
keys=["longName","currency","exchange","regularMarketPrice","previousClose","marketCap","sharesOutstanding","impliedSharesOutstanding","trailingPE","forwardPE","trailingEps","forwardEps","priceToBook","bookValue","enterpriseValue","enterpriseToEbitda","ebitda","totalDebt","totalCash","freeCashflow","operatingCashflow","returnOnEquity","dividendYield","dividendRate","fiftyTwoWeekHigh","fiftyTwoWeekLow","heldPercentInsiders","numberOfAnalystOpinions","targetMeanPrice","financialCurrency","mostRecentQuarter"]
out={}
for s in syms:
    t=yf.Ticker(s)
    try: i=t.info
    except Exception as e: i={"err":str(e)[:80]}
    h=t.history(period="5d",auto_adjust=False)
    d={k:i.get(k) for k in keys}
    if len(h): d["last_close"]=round(float(h['Close'].iloc[-1]),4); d["last_date"]=str(h.index[-1].date())
    out[s]=d
    print(s, json.dumps(d)[:900])
json.dump(out,open("yf_info_2026-12-04.json","w"),indent=1,default=str)
