import yfinance as yf, json
peers={"AGF":["CIX.TO","FSZ.TO","IGM.TO"],"EQB":["FN.TO","LB.TO","CWB.TO"],"CAE":["HEI","TDG","MDA.TO"],"RAY":["SIRI","CJR-B.TO","IHRT"],"CGX":["CNK","AMC","IMAX"],"WI":["FFH.TO","DFY.TO","TSU.TO"]}
out={}
for g,ss in peers.items():
    for s in ss:
        try:
            i=yf.Ticker(s).info
            out[s]={k:i.get(k) for k in ["shortName","currency","marketCap","trailingPE","forwardPE","priceToBook","enterpriseToEbitda","returnOnEquity","currentPrice"]}
        except Exception as e: out[s]={"err":str(e)}
json.dump(out,open("peers_2026-12-04.json","w"),indent=1)
for s,v in out.items(): print(s,{k:(round(x,2) if isinstance(x,float) else x) for k,x in v.items() if k!='marketCap'})
