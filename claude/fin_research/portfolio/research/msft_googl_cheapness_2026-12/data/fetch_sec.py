import json, time, requests, pathlib
H={"User-Agent":"hshariati research hshariati@adobe.com"}
OUT=pathlib.Path(__file__).parent/"raw"
CIKS={"MSFT":789019,"GOOGL":1652044,"AMZN":1018724,"META":1326801,"AAPL":320193,"ORCL":1341439}
for t,c in CIKS.items():
    for kind,url in [("submissions",f"https://data.sec.gov/submissions/CIK{c:010d}.json"),("companyfacts",f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c:010d}.json")]:
        p=OUT/f"{t}_{kind}.json"
        r=requests.get(url,headers=H,timeout=60); r.raise_for_status(); p.write_bytes(r.content); time.sleep(0.3)
    if t in("MSFT","GOOGL"):
        s=json.load(open(OUT/f"{t}_submissions.json"))["filings"]["recent"]
        for i in range(len(s["form"])):
            if s["filingDate"][i]>="2026-10-15" and s["form"][i] in("8-K","10-Q","10-K","DEF 14A","8-K/A","424B2","FWP","S-3ASR"):
                print(t,s["filingDate"][i],s["form"][i],s["accessionNumber"][i],s["primaryDocument"][i],s.get("items",[""]*999)[i])
