"""List recent SEC filings per issuer (EDGAR submissions API). Saves raw JSON under raw/."""
import json, os, requests
H = {"User-Agent": "hshariati research hshariati@adobe.com"}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw"); os.makedirs(OUT, exist_ok=True)
CIKS = {"SHOP": 1594805, "PANW": 1327567, "SPOT": 1639920, "NFLX": 1065280, "AAPL": 320193, "NBIS": 1513845, "NVDA": 1045810}
for t, c in CIKS.items():
    j = requests.get(f"https://data.sec.gov/submissions/CIK{c:010d}.json", headers=H, timeout=30).json()
    json.dump(j, open(os.path.join(OUT, f"subs_{t}.json"), "w"))
    r = j["filings"]["recent"]
    rows = [(r["filingDate"][i], r["form"][i], r["accessionNumber"][i], r["primaryDocument"][i], r["reportDate"][i])
            for i in range(len(r["form"])) if r["form"][i] in ("10-K", "10-Q", "20-F", "6-K", "40-F", "NT 10-Q", "NT 10-K", "8-K", "10-K/A", "10-Q/A")]
    print(t, j["name"], "FYE", j.get("fiscalYearEnd"))
    for row in rows[:9]:
        print("  ", *row)
