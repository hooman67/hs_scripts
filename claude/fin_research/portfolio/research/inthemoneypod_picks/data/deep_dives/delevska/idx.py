import sys, requests
H = {"User-Agent": "hshariati research hshariati@adobe.com"}
for arg in sys.argv[1:]:
    cik, acc = arg.split(":")
    j = requests.get(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-','')}/index.json", headers=H, timeout=30).json()
    print(arg, [i["name"] for i in j["directory"]["item"] if i["name"].endswith((".htm", ".pdf"))])
