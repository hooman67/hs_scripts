"""IFRS annual facts (20-F) for SPOT and NBIS from SEC companyfacts. Saves raw/cf_<T>.json."""
import json, requests
H = {"User-Agent": "hshariati research hshariati@adobe.com"}
for T, c in {"SPOT": 1639920, "NBIS": 1513845}.items():
    cf = requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c:010d}.json", headers=H, timeout=60).json()
    json.dump(cf, open(f"raw/cf_{T}.json", "w"))
    g = cf["facts"].get("ifrs-full", {})
    for tag in ["Revenue", "ProfitLossFromOperatingActivities", "ProfitLoss", "ProfitLossAttributableToOwnersOfParent", "DilutedEarningsLossPerShare",
                "CashFlowsFromUsedInOperatingActivities", "PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities", "Equity", "EquityAttributableToOwnersOfParent", "DepreciationAndAmortisationExpense", "DepreciationExpense"]:
        if tag not in g: continue
        for unit, rows in g[tag]["units"].items():
            ann = {}
            for r in rows:
                if r.get("form", "").startswith("20-F"):
                    if "start" in r:
                        import datetime as dt
                        if (dt.date.fromisoformat(r["end"]) - dt.date.fromisoformat(r["start"])).days > 350: ann[r["end"]] = r["val"]
                    else: ann[r["end"]] = r["val"]
            print(T, tag, unit, sorted(ann.items())[-6:])
