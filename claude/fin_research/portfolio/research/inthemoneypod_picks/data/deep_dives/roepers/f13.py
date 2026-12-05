import requests, json, re, time, sys, os
H={"User-Agent":"hshariati research hshariati@adobe.com"}
CIK="1063296"
s=requests.get(f"https://data.sec.gov/submissions/CIK{CIK.zfill(10)}.json",headers=H).json()
json.dump(s,open("raw/ATLANTIC_submissions.json","w"))
r=s["filings"]["recent"]
rows=[(r["filingDate"][i],r["accessionNumber"][i],r["reportDate"][i],r["form"][i]) for i in range(len(r["form"])) if r["form"][i].startswith("13F-HR")]
for f in s["filings"].get("files",[]):
    x=requests.get("https://data.sec.gov/submissions/"+f["name"],headers=H).json()
    rows+=[(x["filingDate"][i],x["accessionNumber"][i],x["reportDate"][i],x["form"][i]) for i in range(len(x["form"])) if x["form"][i].startswith("13F-HR")]
rows.sort()
print(len(rows),"13F filings",rows[0],rows[-1])
out={}
for fd,acc,rd,form in rows:
    if fd<"2019-01-01" or form!="13F-HR": continue
    a=acc.replace("-","")
    idx=requests.get(f"https://www.sec.gov/Archives/edgar/data/{CIK}/{a}/index.json",headers=H).json()
    names=[i["name"] for i in idx["directory"]["item"] if i["name"].endswith(".xml") and "primary" not in i["name"].lower()]
    if not names: continue
    x=requests.get(f"https://www.sec.gov/Archives/edgar/data/{CIK}/{a}/{names[0]}",headers=H).text
    x=re.sub(r"<(/?)\w+:",r"<\1",x)
    hold=[]
    for it in re.findall(r"<infoTable>(.*?)</infoTable>",x,re.S):
        g=lambda t:(re.search(f"<{t}>(.*?)</{t}>",it,re.S) or [None,""])[1].strip()
        hold.append(dict(name=g("nameOfIssuer"),cusip=g("cusip"),value=float(g("value") or 0),sh=float(g("sshPrnamt") or 0),put=g("putCall")))
    out[rd]=dict(filed=fd,acc=acc,hold=hold)
    time.sleep(0.15)
json.dump(out,open("raw/ATLANTIC_13F.json","w"))
print("saved",len(out))
