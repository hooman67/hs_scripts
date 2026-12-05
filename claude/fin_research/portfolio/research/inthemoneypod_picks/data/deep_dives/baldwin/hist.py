"""Own-history multiples (SECONDARY, yfinance): YE close / annual diluted EPS; P/B; plus TTM items."""
import json
D=json.load(open('yf_raw_latest.json'))
def row(sec,name):
    for r,s in sec.items():
        if r.lower()==name.lower(): return s
    return {}
for t,d in D.items():
    eps=row(d['a_is'],'Diluted EPS'); ni=row(d['a_is'],'Net Income Common Stockholders')
    eq=row(d['a_bs'],'Common Stock Equity'); sh=row(d['a_bs'],'Ordinary Shares Number')
    ebitda=row(d['a_is'],'EBITDA'); ocf=row(d['a_cf'],'Operating Cash Flow'); capex=row(d['a_cf'],'Capital Expenditure')
    rev=row(d['a_is'],'Total Revenue'); debt=row(d['a_bs'],'Total Debt'); cash=row(d['a_bs'],'Cash And Cash Equivalents')
    print(f"== {t} close {d['close']:.2f} ret5y {d.get('ret_5y')} ye {d['ye_close']}")
    for k in sorted(eps):
        y=k[:4]; p=d['ye_close'].get(y)
        e=eps.get(k); q=eq.get(k); s=sh.get(k); n=ni.get(k)
        pe = p/e if p and e else None
        bvps = q/s if q and s else None
        roe = n/q if n and q else None
        f=lambda v:(f"{v/1e6:,.0f}" if v else 'na')
        print(f"  {y} px {p} eps {e} PE {pe and round(pe,1)} BVPS {bvps and round(bvps,2)} ROE {roe and round(roe,3)} rev {f(rev.get(k))} ebitda {f(ebitda.get(k))} ocf {f(ocf.get(k))} capex {f(capex.get(k))} debt {f(debt.get(k))} cash {f(cash.get(k))}")
