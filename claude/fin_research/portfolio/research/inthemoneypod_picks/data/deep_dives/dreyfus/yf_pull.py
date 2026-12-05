import yfinance as yf, json, pandas as pd, sys
T = ["PRM","GFL","GFL.TO","TTEK","CNM","RBC","MWH","WCN","WM","RSG","FERG","WSO","TKR","KMT","J","ACM","WSP.TO","STN","ECL"]
out={}
for t in T:
    tk=yf.Ticker(t); i=tk.info
    keys=["longName","currency","financialCurrency","currentPrice","regularMarketPrice","marketCap","enterpriseValue","sharesOutstanding","trailingPE","forwardPE","trailingEps","forwardEps","ebitda","totalDebt","totalCash","freeCashflow","operatingCashflow","returnOnEquity","operatingMargins","revenueGrowth","fiftyTwoWeekHigh","fiftyTwoWeekLow","numberOfAnalystOpinions","targetMeanPrice","heldPercentInsiders","enterpriseToEbitda","exchange","fiscalYearEnd" ,"lastFiscalYearEnd","mostRecentQuarter"]
    d={k:i.get(k) for k in keys}
    h=tk.history(period="5d",auto_adjust=True)
    d["last_close"]=float(h["Close"].iloc[-1]); d["last_date"]=str(h.index[-1].date())
    out[t]=d
json.dump(out,open("yf_info.json","w"),indent=1,default=str)
for t,d in out.items():
    print(t,d["longName"],d["currency"],d["financialCurrency"],d["last_date"],round(d["last_close"],2),"mc",d["marketCap"] and round(d["marketCap"]/1e9,2),"EV",d["enterpriseValue"] and round(d["enterpriseValue"]/1e9,2),"EV/EBITDA",d["enterpriseToEbitda"],"PE",d["trailingPE"],"fPE",d["forwardPE"],"fEPS",d["forwardEps"],"n",d["numberOfAnalystOpinions"],"ins",d["heldPercentInsiders"],"mrq",d["mostRecentQuarter"])
