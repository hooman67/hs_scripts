"""Compact dump of yfinance statements (SECONDARY) for TTM building. Reads yf_raw_latest.json."""
import json, os, sys
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "yf_raw_latest.json")))
tick = sys.argv[1:] or list(D)
for t in tick:
    d = D[t]
    print(f"===== {t} close {d['close']:.2f} asof {d['asof']} ye_close {{{', '.join(f'{k}:{v:.1f}' for k, v in d['ye_close'].items())}}}")
    for sec in ["q_is", "q_cf", "q_bs", "a_is", "a_cf", "a_bs"]:
        for r, s in d[sec].items():
            vals = "  ".join(f"{k[2:]}:{(v/1e6 if v and abs(v) > 1e4 else v) if v is not None else 'na'!s:.8}" for k, v in s.items())
            print(f"{sec} {r[:28]:<28} {vals}")
