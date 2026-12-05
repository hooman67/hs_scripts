"""Live prices + consensus (SECONDARY) + year-end closes via yfinance. Saves raw/prices.json"""
import yfinance as yf, json, pathlib
here=pathlib.Path(__file__).parent; out={}
for s in ["APTV","WFRD","KEX","XRAY","ELIS.PA","VGNT","SLB","HAL","BKR","CTAS","UNF","ENVA.PA" ,"ALSN","TEL","APH","ALGN","ENOV","HSIC","MATX","SPY","XLI","XLE","XLV","EURUSD=X"]:
    try:
        tk=yf.Ticker(s); h=tk.history(period="6y",auto_adjust=False)
        i=tk.info
        ye={str(y):round(float(h[h.index.year==y]["Close"].iloc[-1]),2) for y in range(2020,2026) if (h.index.year==y).any()}
        out[s]={"last_date":str(h.index[-1].date()),"close":round(float(h["Close"].iloc[-1]),3),
          "hi52":round(float(h["Close"].iloc[-252:].max()),2),"lo52":round(float(h["Close"].iloc[-252:].min()),2),
          "year_end_close":ye,"cur":i.get("currency"),"mcap":i.get("marketCap"),"shares":i.get("sharesOutstanding"),
          "fwdEPS":i.get("forwardEps"),"fwdPE":i.get("forwardPE"),"trailPE":i.get("trailingPE"),"evEbitda":i.get("enterpriseToEbitda"),
          "divYield":i.get("dividendYield"),"name":i.get("shortName")}
        print(s,{k:out[s][k] for k in ["last_date","close","hi52","lo52","cur","mcap","fwdEPS","fwdPE","trailPE","evEbitda"]})
    except Exception as e: print(s,"ERR",e)
json.dump(out,open(here/"raw"/"prices.json","w"),indent=1)
