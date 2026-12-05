import yfinance as yf
s=yf.download('XIC.TO',start='2021-11-01',end='2026-12-05',progress=False,auto_adjust=True)['Close'].squeeze()
end=s[:'2026-11-20'].iloc[-1]
for y in (1,3,5):
    st=s[:f'{2026-y}-11-20'].iloc[-1]; print(f'XIC {y}y to 2026-11-20 CAGR {((end/st)**(1/y)-1)*100:.2f}%')
print('XIC YTD to 2026-11-20',(end/s[:'2025-12-31'].iloc[-1]-1)*100)
