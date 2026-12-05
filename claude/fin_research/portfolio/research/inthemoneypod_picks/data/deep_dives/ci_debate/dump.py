"""Summarise yf_raw_latest.json: TTM (sum of last 4 quarters) + latest BS (SECONDARY). Usage: python dump.py T1 T2..."""
import json, sys
d = json.load(open("yf_raw_latest.json"))
for t in sys.argv[1:]:
    x = d[t]; i = x["info"]
    print(f"== {t} {x['asof']} close {x['close']:.2f} {i['currency']}/{i['financialCurrency']} sh {i['sharesOutstanding']} fEPS {i['forwardEps']} tEPS {i['trailingEps']} divY {i['dividendYield']} ROE {i['returnOnEquity']}")
    for sec in ["q_is", "q_cf"]:
        for k, v in x[sec].items():
            vals = list(v.items())[:4]
            if len(vals) == 4 and all(b is not None for _, b in vals):
                print(f"  TTM {k}: {sum(b for _, b in vals)/1e6:,.0f}m  (q: {', '.join(f'{a}:{b/1e6:,.0f}' for a, b in vals)})")
            else:
                print(f"  {k}: {[(a, None if b is None else round(b/1e6)) for a, b in vals]}")
    for k, v in x["q_bs"].items():
        a, b = list(v.items())[0]
        print(f"  BS {a} {k}: {None if b is None else round(b/1e6):,}m" if b is not None else f"  BS {k}: None")
    for k in ["Total Revenue", "EBITDA", "Net Income", "Diluted EPS"]:
        if k in x["a_is"]: print(f"  ANN {k}: {[(a[:4], None if b is None else (round(b/1e6) if abs(b)>1000 else round(b,2))) for a, b in x['a_is'][k].items()]}")
    for k in ["Operating Cash Flow", "Capital Expenditure"]:
        if k in x["a_cf"]: print(f"  ANN {k}: {[(a[:4], None if b is None else round(b/1e6)) for a, b in x['a_cf'][k].items()]}")
    print("  YE close:", {k: round(v, 2) for k, v in x["ye_close"].items()})
