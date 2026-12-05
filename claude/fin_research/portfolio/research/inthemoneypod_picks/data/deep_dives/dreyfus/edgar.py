import requests, json, os, sys
from datetime import date
UA={"User-Agent":"hshariati research hshariati@adobe.com"}
tick=requests.get("https://www.sec.gov/files/company_tickers.json",headers=UA).json()
cik={v["ticker"]:v["cik_str"] for v in tick.values()}
T=sys.argv[1:]
for t in T:
    c=cik.get(t); print(t,c)
    if not c: continue
    fn=f"cf_{t}.json"
    if not os.path.exists(fn):
        r=requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c:010d}.json",headers=UA); open(fn,"w").write(r.text)
    sub=requests.get(f"https://data.sec.gov/submissions/CIK{c:010d}.json",headers=UA).json()
    json.dump(sub,open(f"sub_{t}.json","w"))
    rf=sub["filings"]["recent"]
    print(" name:",sub["name"],"FYE",sub.get("fiscalYearEnd"))
    n=0
    for f,d,a,p in zip(rf["form"],rf["filingDate"],rf["accessionNumber"],rf["primaryDocument"]):
        if f in("10-K","10-Q","40-F","6-K","8-K","DEF 14A","20-F") and n<8:
            print("  ",f,d,f"https://www.sec.gov/Archives/edgar/data/{c}/{a.replace('-','')}/{p}"); n+=1
