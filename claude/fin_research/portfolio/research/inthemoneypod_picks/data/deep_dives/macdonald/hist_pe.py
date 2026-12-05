"""Adjusted P/E at FY-end closes (unadjusted yfinance closes, hist_px.json) using issuer FY adjusted EPS from Q4 8-K EX-99.1
releases (raw/pr_*). Run: python3 hist_pe.py"""
import json
H = json.load(open("hist_px.json")); P = json.load(open("px_1204.json"))
ADJ = {"SYK": {2021: 9.09, 2022: 9.34, 2023: 10.60, 2024: 12.19, 2025: 13.63, "cy": 14.85},
       "UNH": {2021: 19.02, 2022: 22.19, 2023: 25.12, 2024: 27.66, 2025: 16.35, "cy": 20.50},
       "ABBV": {2021: 12.70, 2022: 13.77, 2023: 11.11, 2024: 10.12, 2025: 10.00, "cy": 13.97}}
out = {}
for t, d in ADJ.items():
    r = {str(y): round(H[t]["fy_close_unadj"][str(y)] / e, 1) for y, e in d.items() if y != "cy"}
    r["now_cy"] = round(P[t]["regularMarketPrice"] / d["cy"], 1); out[t] = r; print(t, r)
json.dump(out, open("hist_pe.json", "w"), indent=1)
