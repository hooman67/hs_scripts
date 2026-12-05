import yfinance as yf, json
fx=yf.download('CADUSD=X',start='2021-12-01',end='2026-12-05',progress=False,auto_adjust=True)['Close'].squeeze()
ffh=yf.download('FFH.TO',start='2022-10-01',end='2022-12-01',progress=False,auto_adjust=False)['Close'].squeeze()
out={'fx_ye':{str(y):float(fx[:f'{y}-12-31'].iloc[-1]) for y in range(2021,2026)},'fx_last':float(fx.iloc[-1]),'fx_last_date':str(fx.index[-1].date()),
     'ffh_2022_11_04_unadj':float(ffh[:'2022-11-04'].iloc[-1])}
print(out); json.dump(out,open('fx_hist.json','w'),indent=1)
