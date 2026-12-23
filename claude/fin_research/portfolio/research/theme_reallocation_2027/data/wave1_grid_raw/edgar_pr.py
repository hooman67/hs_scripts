import json, re, sys, time, urllib.request, html
UA={"User-Agent":"hshariati research hshariati@adobe.com"}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read().decode("utf-8","ignore")
CIKS={"PWR":"0001050915","HUBB":"0000048898","POWL":"0000080420","NVT":"0001720635","VRT":"0001674101","MYRG":"0000700923","MTZ":"0000015615"}
kw=re.compile(r"(backlog|data cent|record|remaining performance|orders|guidance|free cash flow)",re.I)
for t,c in CIKS.items():
    q=f"https://efts.sec.gov/LATEST/search-index?q=%22backlog%22&dateRange=custom&startdt=2026-07-15&enddt=2026-12-11&forms=8-K&ciks={c}"
    try:
        hits=json.loads(get(q))["hits"]["hits"]
        hits=[h for h in hits if h["_source"]["file_type"].startswith("EX-99")]
        hits.sort(key=lambda h:h["_source"]["file_date"],reverse=True)
        if not hits: print("==",t,"no hits"); continue
        h=hits[0]; adsh=h["_id"].split(":")[0]; fn=h["_id"].split(":")[1]
        url=f"https://www.sec.gov/Archives/edgar/data/{int(c)}/{adsh.replace('-','')}/{fn}"
        txt=html.unescape(re.sub(r"<[^>]+>"," ",get(url))); txt=re.sub(r"\s+"," ",txt)
        sents=[s.strip() for s in re.split(r"(?<=[.!?])\s",txt) if kw.search(s) and 40<len(s)<400]
        print("==",t,h["_source"]["file_date"],url)
        for s in sents[:9]: print("  -",s)
        time.sleep(0.5)
    except Exception as e: print("==",t,"err",e)
