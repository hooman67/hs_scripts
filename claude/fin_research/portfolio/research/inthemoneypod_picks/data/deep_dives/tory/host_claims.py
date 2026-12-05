import yfinance as yf
def c(s,a,b):
    h=yf.download(s,start=a,end=b,auto_adjust=False,progress=False)["Close"]
    return h[s] if hasattr(h,'columns') else h
w=c("WI.V","2025-12-20","2026-11-13"); y0=w[w.index<"2026-01-01"].iloc[-1]; print("WI YTD to 11-12",round(y0,3),round(w.iloc[-1],3),round((w.iloc[-1]/y0-1)*100,1))
e=c("EQB.TO","2025-12-20","2026-12-05"); j0=e[e.index<"2026-01-01"].iloc[-1]; pk=e[:"2026-07-31"].max(); print("EQB YE25",round(j0,2),"peak",round(pk,2),e[:"2026-07-31"].idxmax().date(),"rise",round((pk/j0-1)*100,1),"now",round(e.iloc[-1],2),"from peak",round((e.iloc[-1]/pk-1)*100,1))
a=c("AGF-B.TO","2026-07-01","2026-12-05"); print("AGF max",round(a.max(),2),a.idxmax().date(),"min",round(a.min(),2),a.idxmin().date())
