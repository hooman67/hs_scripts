import yfinance as yf
for s in ["SI=F","GC=F","HG=F"]:
    h=yf.Ticker(s).history(period="2y")["Close"]; print(s, round(h.max(),2), h.idxmax().date(), round(h.iloc[-1],2), h.index[-1].date())
