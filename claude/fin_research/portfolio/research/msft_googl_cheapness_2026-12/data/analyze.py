"""Valuation, own-history and quality analysis for MSFT and GOOGL (plus peer FCF yields).
Inputs: *_quarterly_xbrl.csv (xbrl_quarters.py), market_snapshot.json + *_monthly_close.csv (fetch_market.py)."""
import json, pathlib, numpy as np, pandas as pd
P=pathlib.Path(__file__).parent; snap=json.load(open(P/"market_snapshot.json"))
TAX=0.18  # ASSUMED normalized tax rate for NOPAT-style multiples
def q(tk):
    df=pd.read_csv(P/f"{tk}_quarterly_xbrl.csv",index_col=0,parse_dates=True)
    x=df[df.revenue.notna()].copy()
    sh=x.dil_shares.where(x.dil_shares>1e8)
    sh=sh.fillna((x.net_income/x.eps_diluted).where(x.net_income>0))  # GOOGL pre-2022 lacks undimensioned diluted shares in XBRL
    if tk=="GOOGL": sh=sh.where(~((sh<2e9)&(sh.index<"2022-07-15")),sh*20)  # 20:1 split July 2022
    if tk=="AMZN": sh=sh.where(~((sh<2e9)&(sh.index<"2022-06-01")),sh*20)
    if tk=="AAPL": sh=sh.where(~((sh<1e10)&(sh.index<"2020-08-31")),sh*4)
    x["sh"]=sh.rolling(3,center=True,min_periods=1).median().ffill()
    x["fl_principal"]=x.fin_lease_principal.fillna(0); x["fl_rou"]=x.fl_rou.fillna(0) if "fl_rou" in x else 0
    for c in ["revenue","op_income","net_income","ocf","capex","oie","fl_principal","fl_rou","buybacks","debt_issued","stock_issued","dep","sbc","tax","pretax","dividends"]:
        if c in x: x["ttm_"+c]=x[c].rolling(4).sum()
    x["ttm_fcf"]=x.ttm_ocf-x.ttm_capex
    # balance sheet instants at quarter end
    bs=df[["ppe_net","cash","st_inv","ltd","std","fin_lease_liab","equity"]]
    x=x.drop(columns=[c for c in bs.columns if c in x]).join(bs,how="left")
    return x
out={}
def pctile(series,val): s=series.dropna(); return float((s<val).mean()*100)
for tk in ["MSFT","GOOGL"]:
    x=q(tk); s=snap[tk]; last=x.iloc[-1]; lq=x.index[-1]
    price=s["last_close"]
    if tk=="GOOGL":
        shares={"A":5888e6,"B":827e6,"C":5579e6}  # 10-Q cover as of 2026-10-21
        mcap=(shares["A"]+shares["B"])*price+shares["C"]*snap["GOOG"]["last_close"]; nsh=sum(shares.values())
        pref=385e6*50  # mandatory convertible preferred liquidation preference (10-Q Note 11)
    else:
        nsh=7426e6 if False else s["sharesOutstanding"]; mcap=price*nsh; pref=0
    cash=last.cash+last.st_inv
    if tk=="GOOGL": cash=265.098e9  # total cash+marketable securities incl. $75.2B SpaceX shares (10-Q / yfinance totalCash)
    debt=(last.ltd if pd.notna(last.ltd) else 0)+(last["std"] if pd.notna(last["std"]) else 0)
    fl=last.fin_lease_liab if pd.notna(last.fin_lease_liab) else 0
    ev=mcap-cash+debt+fl+pref
    ttm_ni=last.ttm_net_income; ttm_oi=last.ttm_op_income; ttm_oie=last.ttm_oie
    eps_ttm_sum=x.eps_diluted.tail(4).sum()
    core_ni=ttm_oi*(1-TAX)
    ni_ex_oie=ttm_ni-ttm_oie*(1-0.21)
    fcf=last.ttm_fcf; fcf_lease=fcf-last.ttm_fl_principal; fcf_rou=fcf-last.ttm_fl_rou
    r=dict(quarter_end=str(lq.date()),price=price,shares=nsh,mcap=mcap,cash_inv=cash,debt=debt,fin_lease_liab=fl,pref=pref,ev=ev,net_cash_ex_leases=cash-debt-pref,
      ttm_rev=last.ttm_revenue,ttm_op_income=ttm_oi,ttm_ni=ttm_ni,ttm_oie=ttm_oie,ttm_eps_sum4=eps_ttm_sum,
      pe_ttm_gaap=price/eps_ttm_sum, pe_ttm_mcap_ni=mcap/ttm_ni, pe_ex_oie=mcap/ni_ex_oie, p_nopat=mcap/core_ni,
      ev_ebit=ev/ttm_oi, ev_sales=ev/last.ttm_revenue, ttm_ocf=last.ttm_ocf, ttm_capex=last.ttm_capex, ttm_fcf=fcf,
      fcf_yield=fcf/mcap, fcf_yield_less_fl_principal=fcf_lease/mcap, fcf_yield_less_fl_rou=fcf_rou/mcap, ttm_fl_principal=last.ttm_fl_principal, ttm_fl_rou=last.ttm_fl_rou,
      ocf_yield=last.ttm_ocf/mcap)
    # owner-earnings sensitivity: maintenance capex = TTM depreciation x {1.0,1.25} (ASSUMED)
    for m in (1.0,1.25): r[f"owner_yield_maint_{m}xdep"]=(last.ttm_ocf-m*last.ttm_dep)/mcap
    r["ttm_dep"]=last.ttm_dep
    # trends (last 8 quarters)
    t=x.tail(12).copy()
    t["rev_yoy"]=t.revenue/t.revenue.shift(4)-1; t["op_margin"]=t.op_income/t.revenue; t["capex_rev"]=t.capex/t.revenue; t["capex_ocf"]=t.capex/t.ocf
    t["dep_rev"]=t.dep/t.revenue; t["ppe_yoy"]=t.ppe_net/t.ppe_net.shift(4)-1; t["sh_yoy"]=t.sh/t.sh.shift(4)-1; t["dep_yoy"]=t.dep/t.dep.shift(4)-1
    cols=["revenue","rev_yoy","op_margin","ocf","capex","capex_rev","capex_ocf","dep","dep_yoy","dep_rev","ppe_net","ppe_yoy","sh","sh_yoy","buybacks","debt_issued","stock_issued","oie"]
    r["trend"]=t[[c for c in cols if c in t]].tail(8).reset_index().astype({"index":str}).rename(columns={"index":"q"}).to_dict(orient="records")
    # ROIC proxy: NOPAT TTM / avg(equity+debt+fin leases-cash&inv) over last 5 quarter-ends
    ic=(x.equity+x.ltd.fillna(0)+x["std"].fillna(0)+x.fin_lease_liab.fillna(0)-x.cash-x.st_inv).tail(5).mean()
    r["roic_proxy"]=core_ni/ic; r["roe_ttm"]=ttm_ni/x.equity.tail(5).mean()
    # history: month-end multiples, using quarter reported with 35-day lag
    mc=pd.read_csv(P/f"{tk}_monthly_close.csv",index_col=0); mc.index=pd.to_datetime(mc.index,utc=True).tz_localize(None); mc=mc.iloc[:,0]
    mc=mc[mc.index<"2026-12-01"]
    rows=[]
    for d,pr in mc.items():
        avail=x[x.index<=d-pd.Timedelta(days=35)]
        if len(avail)<5: continue
        a=avail.iloc[-1]; cap=pr*a.sh
        rows.append(dict(date=d,pe=cap/a.ttm_net_income,p_nopat=cap/(a.ttm_op_income*(1-TAX)),p_sales=cap/a.ttm_revenue,p_fcf=cap/a.ttm_fcf if a.ttm_fcf>0 else np.nan,fcf_yield=a.ttm_fcf/cap))
    h=pd.DataFrame(rows).set_index("date"); h.to_csv(P/f"{tk}_history_multiples.csv")
    # today's equivalents using same definitions (diluted weighted shares of latest quarter)
    cap_now=price*last.sh if tk!="GOOGL" else mcap
    now=dict(pe=cap_now/ttm_ni,p_nopat=cap_now/core_ni,p_sales=cap_now/last.ttm_revenue,p_fcf=cap_now/fcf,fcf_yield=fcf/cap_now)
    hist={}
    for yrs in (5,10):
        hh=h[h.index>=pd.Timestamp("2026-11-30")-pd.DateOffset(years=yrs)]
        hist[f"{yrs}y"]={m:dict(median=float(hh[m].median()),min=float(hh[m].min()),max=float(hh[m].max()),pctile_today=pctile(hh[m],now[m]),n=int(hh[m].notna().sum())) for m in now}
    r["hist_now"]=now; r["hist"]=hist; r["hist_start"]=str(h.index.min().date())
    out[tk]=r
# peers: TTM FCF yield from XBRL vs yfinance market cap
peers={}
for tk in ["MSFT","GOOGL","AMZN","META","AAPL","ORCL"]:
    x=q(tk); last=x.iloc[-1]; s=snap[tk]; mcap=out[tk]["mcap"] if tk in out else s["marketCap"]
    peers[tk]=dict(q_end=str(x.index[-1].date()),mcap=mcap,fwdPE_yf=s["forwardPE"],fwdEps_yf=s["forwardEps"],eps_0y=[e["avg"] for e in s["earnings_estimate"] if e["period"]=="0y"][0],eps_1y=[e["avg"] for e in s["earnings_estimate"] if e["period"]=="+1y"][0],
        price=s["last_close"],ttm_ocf=last.ttm_ocf,ttm_capex=last.ttm_capex,fcf_yield=(last.ttm_ocf-last.ttm_capex)/mcap,fcf_yield_less_fl_principal=(last.ttm_ocf-last.ttm_capex-last.ttm_fl_principal)/mcap,
        capex_ocf=last.ttm_capex/last.ttm_ocf,ytd=s["ytd_pct"],dd52=s["drawdown_from_52w_hi"],hi52=s["hi_52w_close"],hi52_date=s["hi_52w_date"],ttm_rev_growth=last.ttm_revenue/x.ttm_revenue.iloc[-5]-1)
    peers[tk]["pe_0y"]=s["last_close"]/peers[tk]["eps_0y"]; peers[tk]["pe_1y"]=s["last_close"]/peers[tk]["eps_1y"]
out["peers"]=peers
json.dump(out,open(P/"analysis.json","w"),indent=1,default=lambda o: float(o) if isinstance(o,(np.floating,np.integer)) else str(o))
def f(v,k=""):
    if isinstance(v,float): return f"{v:.3g}" if abs(v)<1000 else f"{v/1e9:.1f}B"
    return v
for tk in ["MSFT","GOOGL"]:
    r=out[tk]; print("=====",tk,{k:f(v) for k,v in r.items() if k not in("trend","hist","hist_now")})
    print(" now:",{k:round(v,3) for k,v in r["hist_now"].items()})
    for y,d in r["hist"].items(): print(" ",y,{m:{kk:round(vv,2) for kk,vv in dd.items()} for m,dd in d.items()})
    tr=pd.DataFrame(r["trend"]).set_index("q")
    for c in ["revenue","ocf","capex","dep","ppe_net","buybacks","debt_issued","stock_issued","oie"]:
        if c in tr: tr[c]=(tr[c]/1e9).round(1)
    tr["sh"]=(tr.sh/1e6).round(0)
    print(tr.round(3).T.to_string())
print("peers"); print(pd.DataFrame(peers).T[["price","fwdPE_yf","pe_0y","pe_1y","fcf_yield","fcf_yield_less_fl_principal","capex_ocf","ttm_rev_growth","ytd","dd52","q_end"]].astype({"price":float}).round(3).to_string())
