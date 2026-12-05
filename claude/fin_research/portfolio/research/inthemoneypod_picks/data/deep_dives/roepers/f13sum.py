import json
d=json.load(open("raw/ATLANTIC_13F.json"))
qs=sorted(d)
def tot(q):
    t=sum(h["value"] for h in d[q]["hold"])
    return t if q>="2022-12-31" or t>5e7 else t*1000  # pre-2023 reported in $000
for q in qs:
    t=tot(q); f=t/sum(h["value"] for h in d[q]["hold"])
    hs=sorted(d[q]["hold"],key=lambda h:-h["value"])
    print(q,d[q]["filed"],f"AUM13F ${t/1e6:,.0f}M n={len(hs)}"," | ".join(f'{h["name"][:14]} {h["value"]*f/t*100:.0f}%' for h in hs[:8]))
