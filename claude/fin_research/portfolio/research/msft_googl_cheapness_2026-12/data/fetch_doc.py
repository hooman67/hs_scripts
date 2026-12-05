import sys, re, requests, pathlib, html
H={"User-Agent":"hshariati research hshariati@adobe.com"}
cik,acc,doc,name=sys.argv[1:5]
url=f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-','')}/{doc}"
t=requests.get(url,headers=H,timeout=60).text
t=re.sub(r'(?is)<(script|style).*?</\1>','',t); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
p=pathlib.Path(__file__).parent/"raw"/f"{name}.txt"; p.write_text(url+"\n"+t)
print(url, len(t))
