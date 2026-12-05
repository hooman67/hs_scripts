"""Fetch a primary-source URL (HTML or PDF) and save plain text under raw/.
Usage: uv run --quiet --with requests --with pypdf --with beautifulsoup4 python fetch_text.py NAME URL
"""
import io, os, re, sys
import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader

name, url = sys.argv[1], sys.argv[2]
ua = "hshariati research hshariati@adobe.com" if "sec.gov" in url else \
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
r = requests.get(url, headers={"User-Agent": ua}, timeout=60)
r.raise_for_status()
if url.lower().endswith(".pdf") or r.content[:4] == b"%PDF":
    txt = "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(r.content)).pages)
else:
    txt = BeautifulSoup(r.text, "html.parser").get_text("\n")
txt = re.sub(r"\n\s*\n+", "\n", txt)
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw"), exist_ok=True)
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw", f"{name}.txt")
open(p, "w").write(f"# SOURCE {url}\n" + txt)
print(p, len(txt))
