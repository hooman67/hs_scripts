"""SEC companyfacts XBRL: annual (FY) history + TTM + latest balance sheet. VERIFIED-source (issuer XBRL).
Usage: uv run --quiet --with requests python xbrl.py TICKER CIK [ifrs]"""
import json, sys, os, requests
from datetime import date
UA={"User-Agent":"hshariati research hshariati@adobe.com"}
t,cik=sys.argv[1],int(sys.argv[2]); ns="ifrs-full" if len(sys.argv)>3 else "us-gaap"
fn=f"raw/cf_{t}.json"
if not os.path.exists(fn):
    open(fn,"w").write(requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json",headers=UA).text)
F=json.load(open(fn))["facts"]; g={**F.get(ns,{}),**F.get("dei",{})}
def dur(x): return (date.fromisoformat(x["end"])-date.fromisoformat(x["start"])).days
FLOW=[l for l in sys.stdin.read().split()] if not sys.stdin.isatty() else []
def flows(tag):
    if tag not in g: return
    u=[k for k in g[tag]["units"]][0]; xs=[x for x in g[tag]["units"][u] if "start" in x and x.get("form") in ("10-K","10-Q","40-F","20-F","6-K")]
    sc=1e6 if u in("USD","CAD") else 1
    ann={}
    for x in xs:
        if dur(x)>350 and dur(x)<380: ann[x["end"]]=x["val"]/sc
    ks=sorted(ann)[-6:]
    s=" ".join(f"{k[:7]}:{ann[k]:.2f}" for k in ks)
    # TTM
    last_end=max(x["end"] for x in xs); ytd=max([x for x in xs if x["end"]==last_end],key=dur); d=dur(ytd)
    ttm=""
    if d<350:
        fy=[k for k in ann if k<last_end]; fy=max(fy) if fy else None
        py=[x for x in xs if abs((date.fromisoformat(x["end"])-date.fromisoformat(last_end)).days-(-364))<10 and abs(dur(x)-d)<8]
        if fy and py: ttm=f" | TTM->{last_end}: {(ytd['val']-py[-1]['val'])/sc+ann[fy]:.2f}"
    print(f"{tag[:52]:52} [{u}] {s}{ttm}")
def inst(tag):
    if tag not in g: return
    u=[k for k in g[tag]["units"]][0]; xs=[x for x in g[tag]["units"][u] if "start" not in x]
    x=max(xs,key=lambda x:(x["end"],x.get("filed",""))); sc=1e6 if u in("USD","CAD") else 1
    print(f"{tag[:52]:52} [{u}] @{x['end']} {x['val']/sc:.2f}")
for tag in FLOW:
    if tag.startswith("I:"): inst(tag[2:])
    else: flows(tag)
