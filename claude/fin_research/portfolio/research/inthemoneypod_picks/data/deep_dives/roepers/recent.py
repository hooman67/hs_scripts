import yfinance as yf
for s in ["APTV","WFRD","KEX","XRAY","ELIS.PA","VGNT"]:
    h=yf.Ticker(s).history(start="2026-09-01",auto_adjust=False)["Close"].dropna()
    w=h.resample("W-FRI").last()
    print(s," ".join(f"{d.strftime('%m-%d')}:{v:.2f}" for d,v in w.items()))
    print("  11-21..12-04:"," ".join(f"{d.strftime('%m-%d')}:{v:.2f}" for d,v in h["2026-11-20":].items()))
