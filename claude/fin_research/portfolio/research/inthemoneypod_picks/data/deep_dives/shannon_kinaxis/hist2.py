"""Bank/telecom/lifeco price path + AQN dividends (yfinance, SECONDARY)."""
import yfinance as yf
px=yf.download(["BNS.TO","TD.TO","RY.TO","ZEB.TO","XIC.TO","RCI-B.TO","QBR-B.TO","MFC.TO","AQN.TO"],start="2020-01-01",end="2026-12-05",auto_adjust=False,progress=False)["Close"]
for t in px.columns:
    s=px[t].dropna()
    print(t, {d: round(float(s.loc[:d].iloc[-1]),2) for d in ["2025-12-31","2026-10-20","2026-10-31","2026-11-28","2026-12-01","2026-12-02","2026-12-03","2026-12-04"]}, "max", s.idxmax().date(), round(float(s.max()),2))
d=yf.Ticker("AQN").dividends
print("AQN NYSE dividends since 2022:", [(str(k.date()), round(float(v),4)) for k,v in d.loc["2022-01-01":].items()])
