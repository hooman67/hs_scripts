import json,yfinance as yf
d=json.load(open("raw/ATLANTIC_13F.json"))
for q in ["2024-06-30","2025-09-30"]:
    for h in d[q]["hold"]:
        if h["cusip"]=="16115Q308": print(q,"13F implied px",round(h["value"]/h["sh"],2),h["sh"])
s=yf.download("SPY",start="2024-06-20",end="2025-10-05",auto_adjust=True,progress=False)["Close"]["SPY"]
a=float(s[:"2024-06-28"].iloc[-1]); b=float(s[:"2025-09-30"].iloc[-1]); print("SPY",round(a,2),round(b,2),round((b/a-1)*100,1))
