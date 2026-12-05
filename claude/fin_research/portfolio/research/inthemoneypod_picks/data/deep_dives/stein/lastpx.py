"""Last valid close (auto-adjusted & raw) per ticker; yfinance SECONDARY."""
import yfinance as yf, sys, json
out={}
for t in sys.argv[1:]:
    h=yf.Ticker(t).history(period="1mo",auto_adjust=False).dropna(subset=["Close"])
    if h.empty: print(t,"EMPTY"); continue
    out[t]={"date":str(h.index[-1].date()),"close":float(h["Close"].iloc[-1])}
    print(t,out[t]["date"],round(out[t]["close"],2), "prev",str(h.index[-2].date()),round(float(h['Close'].iloc[-2]),2))
json.dump(out,open("raw/lastpx.json","w"),indent=1)
