import yfinance as yf
for t in ["VOE.VI","TTE.PA","ABXX.NE","ABXXF","EURUSD=X","CADUSD=X","BRLUSD=X","USDBRL=X","EURCAD=X"]:
    h=yf.Ticker(t).history(period="1y",auto_adjust=True)["Close"].dropna()
    if h.empty: print(t,"EMPTY"); continue
    print(t, h.index[-1].date(), round(float(h.iloc[-1]),4), "n",len(h), "52w", round(float(h.min()),3), round(float(h.max()),3), "1y", f"{h.iloc[-1]/h.iloc[0]-1:+.1%}")
