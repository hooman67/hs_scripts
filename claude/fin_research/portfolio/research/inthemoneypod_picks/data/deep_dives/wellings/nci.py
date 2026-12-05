import yfinance as yf
for s in ["LUN.TO","AFM.V","PAAS","ERO","AEM","WPM","ARG.TO","HSTR.TO"]:
    b=yf.Ticker(s).quarterly_balance_sheet
    r=[x for x in b.index if "Minority" in x or "Non Controlling" in x]
    print(s, str(b.columns[0].date()), {x: float(b.loc[x].iloc[0])/1e6 for x in r})
