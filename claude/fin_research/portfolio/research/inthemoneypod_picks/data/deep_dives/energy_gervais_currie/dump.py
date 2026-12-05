import json,sys
d=json.load(open("yf_raw_latest.json"))
for t in sys.argv[1:]:
    x=d[t]; print("==",t,x["asof"],round(x["close"],2),x["info"]["currency"],x["info"]["financialCurrency"],"hi52",round(x["hi52"],2),"lo52",round(x["lo52"],2))
    print(" info", {k:v for k,v in x["info"].items() if k in("sharesOutstanding","marketCap","trailingEps","forwardEps","numberOfAnalystOpinions","targetMeanPrice","heldPercentInsiders","dividendYield","returnOnEquity")})
    for sec in ["a_is","a_cf","a_bs","q_is","q_cf","q_bs"]:
        for r,v in x[sec].items():
            if r in("Total Revenue","EBITDA","Normalized EBITDA","EBIT","Net Income Common Stockholders","Diluted EPS","Operating Cash Flow","Capital Expenditure","Free Cash Flow","Total Debt","Cash And Cash Equivalents","Stockholders Equity","Ordinary Shares Number","Minority Interest","Repurchase Of Capital Stock","Reconciled Depreciation"):
                print(f"  {sec} {r[:22]:22}", {k[:7]:(round(val/1e6,0) if val and abs(val)>1e4 else val) for k,val in v.items()})
    print(" ye", {k:round(v,2) for k,v in x["ye_close"].items()})
