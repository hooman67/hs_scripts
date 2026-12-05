"""Pull SEC EDGAR submissions + companyfacts for APTV, WFRD, KEX, XRAY and Atlantic 13F list."""
import requests, json, pathlib, time
H={"User-Agent":"hshariati research hshariati@adobe.com"}
here=pathlib.Path(__file__).parent; raw=here/"raw"; raw.mkdir(exist_ok=True)
tick=requests.get("https://www.sec.gov/files/company_tickers.json",headers=H).json()
cik={v["ticker"]:v["cik_str"] for v in tick.values()}
for t in ["APTV","WFRD","KEX","XRAY","VGNT"]:
    c=cik.get(t); print(t,c)
    if not c: continue
    s=requests.get(f"https://data.sec.gov/submissions/CIK{c:010d}.json",headers=H).json()
    json.dump(s,open(raw/f"{t}_submissions.json","w"))
    f=s["filings"]["recent"]
    for i,form in enumerate(f["form"][:60]):
        if form in("10-Q","10-K","8-K") and f["filingDate"][i]>="2026-01-01":
            print("  ",form,f["filingDate"][i],f["reportDate"][i],f["accessionNumber"][i],f["primaryDocument"][i])
    time.sleep(0.2)
    cf=requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c:010d}.json",headers=H)
    open(raw/f"{t}_companyfacts.json","w").write(cf.text); time.sleep(0.2)
