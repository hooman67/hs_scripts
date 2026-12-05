"""Fetch an EDGAR document and save plain text under raw/. Usage: python fetch_doc.py <cik> <accession> <doc> <outname>"""
import sys, os, re, html, requests
H = {"User-Agent": "hshariati research hshariati@adobe.com"}
cik, acc, doc, name = sys.argv[1:5]
url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}/{doc}"
t = requests.get(url, headers=H, timeout=60).text
t = re.sub(r"(?is)<(script|style).*?</\1>", " ", t)
t = re.sub(r"(?i)<br\s*/?>|</(p|div|tr|li|h\d)>", "\n", t)
t = re.sub(r"(?i)</t[dh]>", " | ", t)
t = html.unescape(re.sub(r"<[^>]+>", " ", t))
t = re.sub(r"[ \t\xa0]+", " ", t); t = re.sub(r"\n\s*\n+", "\n", t)
os.makedirs("raw", exist_ok=True)
open(f"raw/{name}.txt", "w").write(url + "\n" + t)
print(url, len(t))
