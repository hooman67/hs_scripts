"""Fetch 10-Q/10-K cover page share counts. Run: uv run --quiet --with requests --with beautifulsoup4 python cover.py"""
import requests, re
from bs4 import BeautifulSoup
UA = {"User-Agent": "hshariati research hshariati@adobe.com"}
U = {"CHWY": "https://www.sec.gov/Archives/edgar/data/1766502/000162828026061018/chwy-20260802.htm",
     "LULU": "https://www.sec.gov/Archives/edgar/data/1397187/000139718726000127/lulu-20260802.htm",
     "SHAK": "https://www.sec.gov/Archives/edgar/data/1620533/000162053326000041/shak-20260930.htm"}
for t, u in U.items():
    txt = BeautifulSoup(requests.get(u, headers=UA).text, "html.parser").get_text(" ")
    txt = re.sub(r"\s+", " ", txt)
    open(f"raw/10q_{t}.txt", "w").write(f"SOURCE {u}\n" + txt)
    for m in re.finditer(r"[^.]{0,250}shares[^.]{0,40}outstanding[^.]{0,250}", txt[:30000]):
        print(t, "|", m.group(0)[:500]); 
