"""Download an SEC filing document and save as plain text: get_doc.py <cik> <accession> <doc> <outname>"""
import requests,sys,re,html,pathlib
H={"User-Agent":"hshariati research hshariati@adobe.com"}
cik,acc,doc,out=sys.argv[1:5]
url=f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-','')}/{doc}"
r=requests.get(url,headers=H); r.raise_for_status()
t=r.text
t=re.sub(r"(?is)<(script|style).*?</\1>","",t)
t=re.sub(r"(?i)<br\s*/?>|</p>|</div>|</tr>","\n",t)
t=re.sub(r"(?i)</td>"," | ",t)
t=re.sub(r"<[^>]+>","",t); t=html.unescape(t)
t=re.sub(r"[ \t\xa0]+"," ",t); t=re.sub(r"\n\s*\n+","\n",t)
pathlib.Path(__file__).parent.joinpath("raw",out).write_text(url+"\n"+t)
print(url,len(t))
