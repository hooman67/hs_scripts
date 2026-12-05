import json, datetime as dt, pathlib, yfinance as yf, pandas as pd
OUT=pathlib.Path(__file__).parent
TK=["MSFT","GOOGL","GOOG","AMZN","META","AAPL","ORCL","ADBE","^GSPC","^NDX","SPY"]
KEYS=["currentPrice","regularMarketPrice","previousClose","marketCap","sharesOutstanding","impliedSharesOutstanding","floatShares","enterpriseValue","totalCash","totalDebt","forwardPE","forwardEps","trailingPE","trailingEps","epsCurrentYear","epsForward","fiftyTwoWeekHigh","fiftyTwoWeekLow","fiftyDayAverage","twoHundredDayAverage","freeCashflow","operatingCashflow","ebitda","totalRevenue","numberOfAnalystOpinions","targetMeanPrice","targetMedianPrice","recommendationMean","priceToSalesTrailing12Months","enterpriseToEbitda","regularMarketTime","dividendYield","beta"]
snap={"pulled_at":dt.datetime.now().isoformat()}
for t in TK:
    y=yf.Ticker(t); d={}
    try: info=y.info; d={k:info.get(k) for k in KEYS}
    except Exception as e: d={"err":str(e)}
    try:
        h=y.history(period="2y",auto_adjust=False)
        c=h["Close"]; d["last_close"]=float(c.iloc[-1]); d["last_date"]=str(c.index[-1].date())
        last1y=c[c.index>=c.index[-1]-pd.Timedelta(days=365)]
        d["hi_52w_close"]=float(last1y.max()); d["hi_52w_date"]=str(last1y.idxmax().date())
        d["lo_52w_close"]=float(last1y.min()); d["lo_52w_date"]=str(last1y.idxmin().date())
        ye=c[c.index<pd.Timestamp("2026-01-01",tz=c.index.tz)]; d["close_2025_12_31"]=float(ye.iloc[-1])
        d["ytd_pct"]=d["last_close"]/d["close_2025_12_31"]-1
        d["drawdown_from_52w_hi"]=d["last_close"]/d["hi_52w_close"]-1
        d["last5"]={str(i.date()):round(float(v),2) for i,v in c.tail(5).items()}
    except Exception as e: d["hist_err"]=str(e)
    if t in("MSFT","GOOGL","AMZN","META","AAPL","ORCL"):
        try: d["earnings_estimate"]=y.earnings_estimate.reset_index().to_dict(orient="records")
        except Exception as e: d["ee_err"]=str(e)
    snap[t]=d
json.dump(snap,open(OUT/"market_snapshot.json","w"),indent=1,default=str)
for t in ("MSFT","GOOGL"):
    h=yf.Ticker(t).history(start="2014-01-01",auto_adjust=False,interval="1mo")
    h["Close"].to_csv(OUT/f"{t}_monthly_close.csv")
    d=yf.Ticker(t).history(start="2014-01-01",auto_adjust=False)["Close"]; d.to_csv(OUT/f"{t}_daily_close.csv")
for t in TK:
    s=snap[t]; print(t,{k:s.get(k) for k in ["last_date","last_close","marketCap","forwardPE","forwardEps","trailingPE","hi_52w_close","hi_52w_date","ytd_pct","drawdown_from_52w_hi","totalCash","totalDebt","enterpriseValue"]})
