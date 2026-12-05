"""MU P/B and P/E history at fiscal year-ends: XBRL equity (10-K) + yfinance close (unadjusted) near FYE. Mixed VERIFIED/SECONDARY."""
import json, yfinance as yf
F=json.load(open("raw/cf_MU.json"))["facts"]["us-gaap"]
eq={x["end"]:x["val"] for x in F["StockholdersEquity"]["units"]["USD"] if x.get("form")=="10-K"}
eps={x["end"]:x["val"] for x in F["EarningsPerShareDiluted"]["units"]["USD/shares"] if x.get("form")=="10-K" and "start" in x}
sh={x["end"]:x["val"] for x in F["WeightedAverageNumberOfDilutedSharesOutstanding"]["units"]["shares"] if x.get("form")=="10-K"}
h=yf.Ticker("MU").history(start="2015-01-01",auto_adjust=False)["Close"]
for e in sorted(eq):
    if e<"2016" or e not in eps: continue
    px=float(h[:e].iloc[-1]); bvps=eq[e]/sh.get(e,1)
    print(e, f"px {px:.2f} EPS {eps[e]:.2f} P/E {px/eps[e]:.1f} BVPS {bvps:.2f} P/B {px/bvps:.2f}")
