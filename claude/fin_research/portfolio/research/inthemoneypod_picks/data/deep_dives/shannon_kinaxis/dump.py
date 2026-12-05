import json,sys
d=json.load(open('yf_raw_latest.json'))
for t in sys.argv[1:]:
    x=d[t]; print('==',t,x['asof'],round(x['close'],2),x['info'])
    for sec in ['q_is','q_cf','q_bs','a_is','a_cf','a_bs']:
        for k,v in x[sec].items():
            print(f" {sec} {k}: "+"; ".join(f"{a}={'' if b is None else round(b/1e6,1)}" for a,b in v.items()))
    print(' ye_close', {k:round(v,2) for k,v in x['ye_close'].items()})
