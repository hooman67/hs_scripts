import json,collections
d=json.load(open("raw/ATLANTIC_13F.json")); qs=sorted(d)
pos=collections.defaultdict(dict)
for q in qs:
    T=sum(h["value"] for h in d[q]["hold"])
    agg=collections.defaultdict(lambda:[0,0,""])
    for h in d[q]["hold"]:
        if h["put"]: continue
        a=agg[h["cusip"]]; a[0]+=h["value"]; a[1]+=h["sh"]; a[2]=h["name"]
    for c,(v,s,n) in agg.items(): pos[c][q]=(v/T*100,s,n)
for c,p in sorted(pos.items(),key=lambda x:min(x[1])):
    pk=max(v[0] for v in p.values())
    if pk<9 and not any(k in list(p.values())[0][2] for k in ["APTIV","KIRBY","DENTSPLY","WEATHERFORD","VERSIGENT","CHART"]): continue
    ks=sorted(p); n=p[ks[0]][2]
    print(f"{n[:22]:22} {c} first {ks[0]} last {ks[-1]} nq={len(ks)} peak {pk:.0f}% | "+" ".join(f"{k[2:7]}:{p[k][1]/1e3:.0f}k" for k in ks[-6:]))
