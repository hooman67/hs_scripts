"""Price path checks (yfinance auto-adjusted, SECONDARY). uv run ... python hist.py"""
import yfinance as yf, json
px=yf.download(["KXS.TO","CADUSD=X","AQN.TO","XIC.TO","XIT.TO","DSG.TO","MANH"],start="2020-12-01",end="2026-12-05",auto_adjust=True,progress=False)["Close"]
k=px["KXS.TO"].dropna()
y=k.loc["2026-01-01":]
print("KXS 2025-12-31", round(k.loc[:"2025-12-31"].iloc[-1],2), "2026-01-08", round(k.loc[:"2026-01-08"].iloc[-1],2))
print("KXS 2026 high pre-low", y.loc[:y.idxmin()].idxmax().date(), round(y.loc[:y.idxmin()].max(),2), "low", y.idxmin().date(), round(y.min(),2))
for d in ["2026-08-05","2026-08-06","2026-10-21","2026-10-22","2026-11-04","2026-11-05","2026-12-04"]:
    print(d, round(k.loc[:d].iloc[-1],2))
print("KXS peak 2021", k.loc[:"2022-12-31"].idxmax().date(), round(k.loc[:"2022-12-31"].max(),2))
fx=px["CADUSD=X"].dropna(); print("CADUSD last", fx.index[-1].date(), round(fx.iloc[-1],4), "Q3-26 avg", round(fx.loc["2026-07-01":"2026-09-30"].mean(),4))
for t in ["XIT.TO","DSG.TO","MANH"]:
    s=px[t].dropna(); print(t, "2026-01-08->low", round(s.loc["2026-01-01":].min()/s.loc[:"2026-01-08"].iloc[-1]-1,3), "YTD", round(s.iloc[-1]/s.loc[:"2025-12-31"].iloc[-1]-1,3), "since Oct22", round(s.iloc[-1]/s.loc[:"2026-10-22"].iloc[-1]-1,3))
print("KXS YTD", round(k.iloc[-1]/k.loc[:"2025-12-31"].iloc[-1]-1,3), "since Oct22", round(k.iloc[-1]/k.loc[:"2026-10-22"].iloc[-1]-1,3))
a=px["AQN.TO"].dropna()
for d in ["2025-12-31","2026-10-17","2026-10-20","2026-12-04"]: print("AQN",d,round(a.loc[:d].iloc[-1],3))
