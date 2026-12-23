import yfinance as yf, pandas as pd
T = ["GEV","ETN","BDGI.TO","267260.KS","298040.KS","010120.KS","6501.T","ENR.DE","HPS-A.TO","WEGE3.SA","SU.PA","ABBN.SW","HUBB","VRT","NVT","POWL","PRY.MI","NEX.PA","NKT.CO","PWR","MYRG","MTZ","7011.T"]
K=["currency","marketCap","forwardPE","trailingPE","enterpriseToEbitda","ebitdaMargins","operatingMargins","returnOnEquity","returnOnAssets","freeCashflow","revenueGrowth","debtToEquity","averageDailyVolume3Month","dividendYield"]
rows=[]
for t in T:
    try:
        i=yf.Ticker(t).info
        r={"t":t}; r.update({k:i.get(k) for k in K}); rows.append(r)
    except Exception as e: rows.append({"t":t,"err":str(e)[:60]})
df=pd.DataFrame(rows)
df["mcap_bn"]=(df.marketCap/1e9).round(1); df["fcf_bn"]=(df.freeCashflow/1e9).round(2)
for c in ["ebitdaMargins","operatingMargins","returnOnEquity","returnOnAssets","revenueGrowth"]: df[c]=(df[c]*100).round(1)
for c in ["forwardPE","trailingPE","enterpriseToEbitda","debtToEquity"]: df[c]=df[c].astype(float).round(1)
df=df.drop(columns=["marketCap","freeCashflow"])
pd.set_option("display.width",250); print(df.to_string()); df.to_csv("fundamentals_yf_2026-12-12.csv",index=False)
