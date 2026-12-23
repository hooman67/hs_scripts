import json, urllib.request, yfinance as yf, pandas as pd
UA={"User-Agent":"hshariati research hshariati@adobe.com"}
CIKS={"ETN":"0001551182","HUBB":"0000048898","PWR":"0001050915","POWL":"0000080420","NVT":"0001720635","MYRG":"0000700923","MTZ":"0000015615","GEV":"0001996810"}
out=[]
for t,c in CIKS.items():
    f=json.loads(urllib.request.urlopen(urllib.request.Request(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c}.json",headers=UA)).read())
    eps=f["facts"]["us-gaap"].get("EarningsPerShareDiluted",{}).get("units",{}).get("USD/shares",[])
    ann={}
    for e in eps:
        if e.get("form")=="10-K" and e.get("fp")=="FY" and e.get("frame") and len(e["frame"])==6: ann[e["end"]]=e["val"]
    px=yf.Ticker(t).history(start="2018-01-01",end="2026-12-12",auto_adjust=False)["Close"]; px.index=px.index.tz_localize(None)
    row={"t":t}
    for end,v in sorted(ann.items())[-7:]:
        p=px[px.index<=pd.Timestamp(end)]
        if len(p) and v>0: row[end[:7]]=round(p.iloc[-1]/v,1)
    out.append(row)
df=pd.DataFrame(out); print(df.to_string())
