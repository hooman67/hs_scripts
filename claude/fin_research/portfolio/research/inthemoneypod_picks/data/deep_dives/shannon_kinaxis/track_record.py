"""Shannon past-pick verification (yfinance, unadjusted Close and total-return Adj Close). SECONDARY."""
import yfinance as yf, json
T=["BNS.TO","CVE.TO","ABX.TO","AEM.TO","XIC.TO","^GSPTSE","^GSPC","AQN.TO","GIB-A.TO","KXS.TO","RCI-B.TO","QBR-B.TO","MFC.TO","TD.TO","FFH.TO","WSP.TO","STN.TO","CNQ.TO","BRK-B"]
df=yf.download(T,start="2025-09-01",end="2026-12-05",auto_adjust=False,progress=False)
c,a=df["Close"],df["Adj Close"]
def at(s,d): s=s.dropna(); return float(s.loc[:d].iloc[-1])
out={}
for t in T:
    r={}
    for lab,(d0,d1) in {"ep1_to_ep2":("2025-09-16","2026-10-20"),"ep1_to_now":("2025-09-16","2026-12-04"),"ep2_to_now":("2026-10-20","2026-12-04")}.items():
        try:
            r[lab]={"p0":round(at(c[t],d0),2),"p1":round(at(c[t],d1),2),"px%":round(100*(at(c[t],d1)/at(c[t],d0)-1),1),"tr%":round(100*(at(a[t],d1)/at(a[t],d0)-1),1)}
        except Exception as e: r[lab]=str(e)
    out[t]=r; print(t,r)
json.dump(out,open("track_record.json","w"),indent=1)
