"""Download SEC companyfacts + recent filing list. Run: uv run --quiet --with requests python edgar.py TICK..."""
import requests, json, os, sys, time
UA = {"User-Agent": "hshariati research hshariati@adobe.com"}
os.makedirs("raw", exist_ok=True)
tick = requests.get("https://www.sec.gov/files/company_tickers.json", headers=UA).json()
cik = {v["ticker"]: v["cik_str"] for v in tick.values()}
for t in sys.argv[1:]:
    c = cik.get(t)
    fn = f"raw/cf_{t}.json"
    if not os.path.exists(fn):
        r = requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c:010d}.json", headers=UA); open(fn, "w").write(r.text); time.sleep(0.2)
    sub = requests.get(f"https://data.sec.gov/submissions/CIK{c:010d}.json", headers=UA).json()
    json.dump(sub, open(f"raw/sub_{t}.json", "w"))
    rf = sub["filings"]["recent"]
    print(t, c, sub["name"], "FYE", sub.get("fiscalYearEnd"))
    n = 0
    for f, d, a, p, rd in zip(rf["form"], rf["filingDate"], rf["accessionNumber"], rf["primaryDocument"], rf["reportDate"]):
        if f in ("10-K", "10-Q") and n < 3:
            print("  ", f, d, "period", rd, f"https://www.sec.gov/Archives/edgar/data/{c}/{a.replace('-','')}/{p}"); n += 1
