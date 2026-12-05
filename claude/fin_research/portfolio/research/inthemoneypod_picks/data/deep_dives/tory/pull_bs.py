import yfinance as yf, pandas as pd
rows=["Total Debt","Long Term Debt","Current Debt","Capital Lease Obligations","Long Term Capital Lease Obligation","Cash And Cash Equivalents","Cash Cash Equivalents And Short Term Investments","Long Term Equity Investment","Investments And Advances","Other Investments","Stockholders Equity","Tangible Book Value","Goodwill And Other Intangible Assets","Ordinary Shares Number","Total Assets"]
for s in ["AGF-B.TO","WI.V","CGX.TO","RAY.TO"]:
    t=yf.Ticker(s); b=t.quarterly_balance_sheet
    print("=====",s, list(b.columns[:2]))
    for r in rows:
        if r in b.index: print(f"  {r}: "+", ".join(f"{v/1e6:.1f}" if pd.notna(v) else "na" for v in b.loc[r].iloc[:2]))
