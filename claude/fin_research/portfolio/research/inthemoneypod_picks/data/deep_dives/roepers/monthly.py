import yfinance as yf,sys
for s in sys.argv[1:]:
    h=yf.Ticker(s).history(start="2021-01-01",auto_adjust=False)["Close"].dropna()
    m=h.resample("QE").agg(["min","max","last"])
    print(s," ".join(f"{d.strftime('%y%m')}:{r['min']:.0f}-{r['max']:.0f}/{r['last']:.0f}" for d,r in m.iterrows()))
    print("  max",h.idxmax().date(),round(h.max(),2),"| 2026 max",h["2026"].idxmax().date(),round(h["2026"].max(),2),"| 2025 min",h["2025"].idxmin().date(),round(h["2025"].min(),2))
