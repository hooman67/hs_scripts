"""Fetch latest earnings-release exhibit (8-K Item 2.02, EX-99.1) as plain text into raw/pr_<T>.txt.
Run: uv run --quiet --with requests --with beautifulsoup4 python fetch_pr.py [NTH-previous] TICK..."""
import requests, json, sys, re, time
from bs4 import BeautifulSoup
UA = {"User-Agent": "hshariati research hshariati@adobe.com"}
NTH = int(sys.argv[1]) if sys.argv[1].isdigit() else 0
for t in [a for a in sys.argv[1:] if not a.isdigit()]:
    k = 0
    sub = json.load(open(f"raw/sub_{t}.json")); c = int(sub["cik"])
    rf = sub["filings"]["recent"]
    for f, d, a, items in zip(rf["form"], rf["filingDate"], rf["accessionNumber"], rf["items"]):
        if f == "8-K" and "2.02" in items:
            k += 1
            if k <= NTH: continue
            base = f"https://www.sec.gov/Archives/edgar/data/{c}/{a.replace('-','')}/"
            idx = requests.get(base + "index.json", headers=UA).json(); time.sleep(0.2)
            docs = [x["name"] for x in idx["directory"]["item"] if x["name"].lower().endswith((".htm", ".html"))]
            ex = [x for x in docs if re.search(r"(ex|exhibit)[-_]?99", x, re.I) and not re.search(r"99[-_.]?[2-9]", x)] or [x for x in docs if "99" in x] or docs[1:] or docs
            url = base + ex[0]
            txt = BeautifulSoup(requests.get(url, headers=UA).text, "html.parser").get_text("\n")
            txt = re.sub(r"\n\s*\n+", "\n", txt)
            open(f"raw/pr_{t}" + (f"_{NTH}" if NTH else "") + ".txt", "w").write(f"SOURCE {url} filed {d}\n" + txt)
            print(t, d, url, len(txt)); break
