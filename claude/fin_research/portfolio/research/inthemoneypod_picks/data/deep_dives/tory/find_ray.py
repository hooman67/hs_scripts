import yfinance as yf
for s in ["RAY-A.TO","RAYA.TO","RAY.A.TO","RAY-B.TO","RAYB.TO","RAY-UN.TO","SGRYF","STGYF","RAY.TO"]:
    try:
        h=yf.Ticker(s).history(period="5d")
        print(s, len(h), None if h.empty else round(h['Close'].iloc[-1],3), h.index[-1].date() if len(h) else "")
    except Exception as e:
        print(s,"ERR",str(e)[:100])
