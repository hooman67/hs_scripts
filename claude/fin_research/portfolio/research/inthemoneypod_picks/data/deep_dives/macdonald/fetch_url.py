"""Fetch a SEC document as text. Run: uv run --quiet --with requests --with beautifulsoup4 python fetch_url.py OUTNAME URL"""
import requests, sys, re
from bs4 import BeautifulSoup
UA = {"User-Agent": "hshariati research hshariati@adobe.com"}
out, url = sys.argv[1], sys.argv[2]
r = requests.get(url, headers=UA)
txt = BeautifulSoup(r.text, "html.parser").get_text("\n") if "<" in r.text[:2000] else r.text
txt = re.sub(r"\n\s*\n+", "\n", txt)
open(f"raw/{out}", "w").write(f"SOURCE {url}\n" + txt); print(out, len(txt))
