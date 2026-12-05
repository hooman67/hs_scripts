import yfinance as yf, json, pandas as pd
syms=["SICO.V","HSTR.TO","HSTR.V","LUN.TO","ARG.TO","AFM.V","PAAS","PAAS.TO","ERO","ERO.TO","AEM","AEM.TO","WPM","WPM.TO","CADY.TO","NOU.V","SVM","SVM.TO","FCX","SCCO","HBM","CS.TO","TECK","KGC","FNV","AGI","HL","FSM","CDE","GC=F","SI=F","HG=F","CADUSD=X","XME","GDX","SIL","COPX","XIC.TO","XGD.TO","XMA.TO"]
keys=["longName","currency","financialCurrency","exchange","marketCap","sharesOutstanding","impliedSharesOutstanding","trailingPE","forwardPE","trailingEps","forwardEps","priceToBook","enterpriseValue","enterpriseToEbitda","ebitda","totalDebt","totalCash","freeCashflow","operatingCashflow","returnOnEquity","dividendYield","dividendRate","fiftyTwoWeekHigh","fiftyTwoWeekLow","heldPercentInsiders","numberOfAnalystOpinions","targetMeanPrice","mostRecentQuarter","averageVolume","averageDailyVolume10Day"]
out={}
for s in syms:
    t=yf.Ticker(s)
    try: i=t.info
    except Exception as e: i={"err":str(e)[:80]}
    h=t.history(period="10d",auto_adjust=False)
    d={k:i.get(k) for k in keys}
    if len(h): d["last_close"]=round(float(h['Close'].iloc[-1]),4); d["last_date"]=str(h.index[-1].date())
    out[s]=d
json.dump(out,open("raw/yf_info_2026-12-04.json","w"),indent=1,default=str)
for s,d in out.items():
    print(s, d.get("last_date"), d.get("last_close"), d.get("currency"), d.get("financialCurrency"), "mc",d.get("marketCap"),"sh",d.get("sharesOutstanding"),"pe",d.get("trailingPE"),d.get("forwardPE"),"evE",d.get("enterpriseToEbitda"),"vol",d.get("averageVolume"),"tgt",d.get("targetMeanPrice"),"n",d.get("numberOfAnalystOpinions"),"ins",d.get("heldPercentInsiders"),"dy",d.get("dividendYield"),"mrq",d.get("mostRecentQuarter"))
