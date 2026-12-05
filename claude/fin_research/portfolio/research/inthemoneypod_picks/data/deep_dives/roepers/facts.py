"""Print XBRL companyfacts values (from SEC) for a ticker & concepts: start,end,val,form,filed."""
import json,sys,pathlib
here=pathlib.Path(__file__).parent
t=sys.argv[1]; concepts=sys.argv[2].split(","); since=sys.argv[3] if len(sys.argv)>3 else "2024-01-01"
d=json.load(open(here/"raw"/f"{t}_companyfacts.json"))["facts"]
for c in concepts:
    tax="dei" if c.startswith("Entity") else "us-gaap"
    if c not in d.get(tax,{}): print("MISSING",c); continue
    for unit,vals in d[tax][c]["units"].items():
        seen=set()
        for v in sorted(vals,key=lambda x:(x.get("end"),x.get("start",""),x["filed"])):
            if v["end"]<since: continue
            k=(v.get("start"),v["end"])
            if k in seen: continue
            # keep latest filed for each period
            latest=max([x for x in vals if (x.get("start"),x["end"])==k],key=lambda x:x["filed"])
            seen.add(k)
            print(c,unit,latest.get("start"),latest["end"],latest["val"],latest["form"],latest["filed"])
