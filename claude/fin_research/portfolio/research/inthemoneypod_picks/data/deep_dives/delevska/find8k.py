"""List recent 8-K / 6-K filings with Item 2.02 or exhibit 99 for each CIK (EDGAR submissions API)."""
import requests, json, sys
H = {"User-Agent": "hshariati research hshariati@adobe.com"}
C = {"ALAB": 1736297, "LITE": 1633978, "ARM": 1973239, "ANET": 1596532, "COHR": 820318, "KLAC": 319201, "LRCX": 707549, "MRVL": 1835632}
for t, c in C.items():
    d = requests.get(f"https://data.sec.gov/submissions/CIK{c:010d}.json", headers=H, timeout=30).json()["filings"]["recent"]
    out = []
    for i in range(len(d["form"])):
        if d["filingDate"][i] < "2026-07-15": break
        if d["form"][i] in ("8-K", "6-K", "10-Q", "10-K", "DEF 14A") and ("2.02" in d["items"][i] or d["form"][i] in ("6-K", "10-Q", "10-K")):
            out.append(f"{d['form'][i]} {d['filingDate'][i]} {d['accessionNumber'][i]} {d['primaryDocument'][i]} [{d['items'][i]}]")
    print(t, c); print("  " + "\n  ".join(out[:6]))
