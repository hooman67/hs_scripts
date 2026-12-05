import yfinance as yf, pandas as pd
def px(t,start="2023-09-01"):
    return yf.Ticker(t).history(start=start,auto_adjust=True)["Close"].tz_localize(None)
def ret(s,d0,d1="2026-12-04"):
    a=s[s.index<=pd.Timestamp(d0)].iloc[-1]; b=s[s.index<=pd.Timestamp(d1)].iloc[-1]; return a,b,b/a-1
S={t:px(t) for t in ["RBC","SPY","XLI","ITA","PRM","GFL","TTEK","CNM","MWH","XLB","XIC.TO","GFL.TO"]}
print("RBC C4K 2023 (Oct 19 2023 close):")
for t in ["RBC","SPY","XLI","ITA"]:
    a,b,r=ret(S[t],"2023-10-19"); print(f"  {t} {a:.2f} -> {b:.2f} {r*100:+.1f}%")
raw=yf.Ticker("RBC").history(start="2023-10-16",end="2023-10-21",auto_adjust=False)["Close"]; print("  RBC unadjusted closes",raw.round(2).to_dict())
for d0 in ["2026-11-19","2026-11-25"]:
    print("2026 C4K basket from",d0)
    rs=[]
    for t in ["PRM","GFL","TTEK","CNM"]:
        a,b,r=ret(S[t],d0); rs.append(r); print(f"  {t} {a:.2f}->{b:.2f} {r*100:+.1f}%")
    print(f"  EW {sum(rs)/4*100:+.1f}%", end=" ")
    for t in ["SPY","XLI"]:
        a,b,r=ret(S[t],d0); print(f"{t} {r*100:+.1f}%",end=" ")
    print()
    for t in ["RBC","MWH"]:
        a,b,r=ret(S[t],d0); print(f"  (held/mention) {t} {r*100:+.1f}%")
# TTEK USAID drawdown
t=yf.Ticker("TTEK").history(start="2024-11-01",end="2025-07-01",auto_adjust=True)["Close"].tz_localize(None)
pk=t[:"2025-02-28"].idxmax(); print("TTEK peak",pk.date(),round(t[pk],2))
w=t[pk:"2025-06-30"]; tr=w.idxmin(); print("TTEK trough",tr.date(),round(w[tr],2),f"{(w[tr]/t[pk]-1)*100:.1f}%")
for d in ["2025-01-17","2025-01-24","2025-01-31","2025-02-07","2025-02-14","2025-02-21","2025-02-28","2025-03-07","2025-04-08"]:
    print(" ",d,round(t[:d].iloc[-1],2))
