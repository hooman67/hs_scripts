import json,collections,datetime as dt,yfinance as yf,pandas as pd
d=json.load(open("raw/ATLANTIC_13F.json")); qs=sorted(d)
TK={"690768403":"OI","67098H104":"OI","447011107":"HUN","053807103":"AVT","23355L106":"DXC","688239201":"OSK","277432100":"EMN","382550101":"GT","887389104":"TKR","024061103":"AXL","521865204":"LEA","96145D105":"WRK","G1890L107":"CPRI","751212101":"RL","38388F108":"GRA","G0750C108":"AXTA","G6095L109":"APTV","G3265R107":"APTV","91336L107":"UNVR","28035Q102":"EPC","08579W103":"BERY","34354P105":"FLS","95082P105":"WCC","406216101":"HAL","880779103":"TEX","G48833118":"WFRD","044186104":"ASH","703481101":"PTEN","16115Q308":"GTLS","237266101":"DAR","693656100":"PVH","497266106":"KEX","000957100":"ABM","24906P109":"XRAY","20337X109":"COMM"}
w=collections.defaultdict(dict)
for q in qs:
    T=sum(h["value"] for h in d[q]["hold"])
    for h in d[q]["hold"]:
        if h["put"] or h["cusip"] not in TK: continue
        t=TK[h["cusip"]]; w[t][q]=w[t].get(q,0)+h["value"]/T*100
eps=[]
for t,p in w.items():
    run=[]
    for i,q in enumerate(qs):
        if q in p: run.append(q)
        if run and (q not in p or i==len(qs)-1):
            exitq=None if q in p else q
            if max(p[x] for x in run)>=9: eps.append((t,run[0],run[-1],exitq,max(p[x] for x in run)))
            run=[]
tick=sorted({e[0] for e in eps})+["SPY"]
px=yf.download(tick,start="2018-12-20",end="2026-12-06",auto_adjust=True,progress=False)["Close"]
def at(t,date):
    s=px[t].dropna(); s=s[s.index<=pd.Timestamp(date)]
    return (s.iloc[-1],s.index[-1].date()) if len(s) else (None,None)
res=[]
for t,a,b,ex,pk in sorted(eps,key=lambda e:e[1]):
    e0,d0=at(t,a); end=ex or "2026-12-05"; e1,d1=at(t,end)
    s0,_=at("SPY",a); s1,_=at("SPY",str(d1) if d1 else end)
    if e0 is None or e1 is None or (ex is None and d1 and str(d1)<"2026-11-01"): 
        res.append(dict(t=t,first=a,last=b,exit=ex,peak=round(pk),note="price gap/delisted")); continue
    r=e1/e0-1; sr=s1/s0-1
    res.append(dict(t=t,first=a,last=b,exit=ex or "held",peak=round(pk),entry_px=round(e0,2),exit_px=round(e1,2),exit_date=str(d1),ret=round(r*100,1),spy=round(sr*100,1),excess=round((r-sr)*100,1)))
for x in res: print(x)
json.dump(res,open("raw/ATLANTIC_13F_episodes.json","w"),indent=0)
ok=[x for x in res if "ret" in x]
print("n",len(ok),"beat",sum(x["excess"]>0 for x in ok),"median excess",sorted(x["excess"] for x in ok)[len(ok)//2],"mean excess",round(sum(x["excess"] for x in ok)/len(ok),1))
