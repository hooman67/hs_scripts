import yfinance as yf
for t in ["APTV","VGNT"]:
    a=yf.Ticker(t).history(start="2024-06-25",end="2026-12-06",auto_adjust=False)
    print(t,a.loc["2024-06-27":"2024-07-01",["Close","Adj Close"]].round(2).to_string())
    print(a.loc["2026-03-27":"2026-04-03",["Close","Adj Close"]].round(2).to_string())
    print(yf.Ticker(t).splits.tail(3), yf.Ticker(t).actions.tail(3))
