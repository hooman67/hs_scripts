import requests, re, sys, html, time
UA={"User-Agent":"hshariati research hshariati@adobe.com"}
def text(u):
    r=requests.get(u,headers=UA).text
    r=re.sub(r"(?is)<(script|style).*?</\1>","",r); r=re.sub(r"(?i)<br\s*/?>|</p>|</div>|</tr>","\n",r); r=re.sub(r"(?i)</td>"," | ",r)
    r=html.unescape(re.sub(r"<[^>]+>","",r)); r=re.sub(r"[ \t\xa0]+"," ",r); r=re.sub(r"\n\s*\n+","\n",r); return r
for arg in sys.argv[1:]:
    name,cik,acc=arg.split(",")
    idx=f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/"
    j=requests.get(idx+"index.json",headers=UA).json()
    docs=[i["name"] for i in j["directory"]["item"] if i["name"].lower().endswith((".htm",".html"))]
    print(name,docs)
    for d in docs:
        if "ex99" in d.lower() or "ex-99" in d.lower() or "exhibit99" in d.lower() or "dex99" in d.lower() or (len(docs)<=3):
            t=text(idx+d); fn=f"pr_{name}_{d.split('.')[0]}.txt"; open(fn,"w").write(f"SOURCE {idx+d}\n"+t); print("  saved",fn,len(t))
        time.sleep(0.2)
