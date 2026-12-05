import requests, re, sys, html
UA={"User-Agent":"hshariati research hshariati@adobe.com"}
def text(u):
    r=requests.get(u,headers=UA).text
    r=re.sub(r"(?is)<(script|style).*?</\1>","",r); r=re.sub(r"(?i)<br\s*/?>|</p>|</div>|</tr>","\n",r); r=re.sub(r"(?i)</td>"," | ",r)
    r=html.unescape(re.sub(r"<[^>]+>","",r)); r=re.sub(r"[ \t\xa0]+"," ",r); r=re.sub(r"\n\s*\n+","\n",r); r=re.sub(r"(\| )+\|","|",r); return r
for a in sys.argv[1:]:
    n,u=a.split("=",1); t=text(u); open(f"raw/{n}.txt","w").write(f"SOURCE {u}\n"+t); print(n,len(t))
