# Spot / lower-deck sensitivity (ASSUMED method). Inputs from Q3-2026 primary filings (see wellings.md) + yfinance 2026-12-04.
import json
FX=0.7025; AU,AG,CU,SN=3820.1,46.50,5.6765,43000
LO=dict(AU=AU*0.8,AG=AG*0.8,CU=CU*0.85,SN=SN*0.85); T=0.30
def mc(px_cad,sh): return px_cad*FX*sh
out={"deck":{"spot":dict(AU=AU,AG=AG,CU=CU,SN=SN),"low":LO}}
def run(name,mcap,netdebt,nci,base_ebitda,base_fcf,deltas,tax=T,attrib=1.0,ttm_ebitda=None):
    # deltas: list of (annual_volume, realized, spot, low) ; volume in lb/oz/t
    ds=sum(v*(s-r) for v,r,s,l in deltas)/1e6; dl=sum(v*(l-r) for v,r,s,l in deltas)/1e6
    ev=mcap+netdebt+nci
    e_s,e_l=(base_ebitda+ds),(base_ebitda+dl)
    f_s,f_l=base_fcf+ds*(1-tax)*attrib,base_fcf+dl*(1-tax)*attrib
    r=dict(mcap=round(mcap),ev=round(ev),ttm_ev_ebitda=round(ev/ttm_ebitda,1) if ttm_ebitda else None,
      base_ebitda=round(base_ebitda),spot_ebitda=round(e_s),low_ebitda=round(e_l),
      ev_ebitda_base=round(ev/base_ebitda,1),ev_ebitda_spot=round(ev/e_s,1),ev_ebitda_low=round(ev/e_l,1),
      base_fcf=round(base_fcf),spot_fcf=round(f_s),low_fcf=round(f_l),
      fcf_y_base=round(100*base_fcf/mcap,1),fcf_y_spot=round(100*f_s/mcap,1),fcf_y_low=round(100*f_l/mcap,1))
    out[name]=r; print(name,r)
# LUN: consolidated; NCI book 1253.5 added to EV; annual Cu ~297.5kt guidance mid = 655.9 Mlb; Au Q3x4
run("LUN",mc(25.96,846.86),-237.0,1253.5,647.7*4,(531.6-122.8-97.0)*4,
    [(297.5e3*2204.62,6.85,CU,LO["CU"]),(36763*4,4321,AU,LO["AU"])],ttm_ebitda=2618.8)
# ARG: 63.4 Mlb implied guidance; FCF = company def Q3x4; no royalty cushion assumed (conservative)
run("ARG",mc(7.13,161.7),-50.1,0,48.0*4,28.1*4,[(63.4e6,6.55,CU,LO["CU"])],ttm_ebitda=146.5)
# AFM: 100% basis EBITDA; NCI book 81.5; net cash pro-forma after ~US$120M dividend = ~80; tax 35% (Q3 current tax/EBITDA ~40%)
run("AFM",mc(1.24,1288.46),-(199.8-120),81.5,170.9*4,(119.8-7.7)*4*0.8414,[(20000,54377,SN,LO["SN"])],tax=0.35,attrib=0.8414,ttm_ebitda=None)
# PAAS: EBITDA base = yfinance TTM 2703 adjusted from 9M realized; FCF base = Q3 attributable FCF x4
run("PAAS",35.76*412.32,-722,3,2703,377*4,[(26e6,74.12,AG,LO["AG"]),(670e3,4509,AU,LO["AU"])],ttm_ebitda=2703)
# AEM: base Q3 adj EBITDA x4; FCF before WC x4; 3.4 Moz
run("AEM",mc(260.05,505.55),-3416,0,2466*4,1057*4,[(3.4e6,4264,AU,LO["AU"])],ttm_ebitda=10900)
# ERO: normalized base = Q3 adj EBITDA x4 minus historic-stockpile margin (17,414 oz x (4264-710)) x4; Cu realized ASSUMED 6.55
stock=17414*(4264-710)/1e6*4
run("ERO",mc(31.97,104.42),353.5,6.4,200.6*4-stock,(191.2-75)*4-stock*0.7,
    [(160e6,6.55,CU,LO["CU"]),(31e3,4264,AU,LO["AU"])],ttm_ebitda=656.6)
tuc=76e6*(CU-2.12-0.50)/1e6; out["ERO_tucuma_annual_ebitda_at_spot_ASSUMED"]=round(tuc); out["ERO_stockpile_ann_margin"]=round(stock)
# WPM: GEO price change weighted by Q3 revenue mix 51% Au / 46% Ag; base EBITDA ~ (772 - 192.3k*548/1e6 - 20 G&A) x4
geo=772/4014*1e6; base=(772-geo*548/1e6-20)*4
mix_s=0.51*(AU/4264-1)+0.46*(AG/63.74-1); mix_l=0.51*(LO["AU"]/4264-1)+0.46*(LO["AG"]/63.74-1)
rev=772*4; wpm=dict(mcap=round(mc(198.02,454.19)),ev=round(mc(198.02,454.19)+1500),base_ebitda=round(base),
   spot_ebitda=round(base+rev*mix_s),low_ebitda=round(base+rev*mix_l))
for k in ["base","spot","low"]: wpm["ev_ebitda_"+k]=round(wpm["ev"]/wpm[k+"_ebitda"],1)
wpm["ttm_ev_ebitda"]=round(wpm["ev"]/2944,1); out["WPM"]=wpm; print("WPM",wpm)
# HSTR / SICO simple
h=dict(mcap=round(mc(2.54,285.06),1)); h["ev"]=round(h["mcap"]-53.6,1); h["ttm_ev_ebitda"]=round(h["ev"]/74.1,1)
h["aisc_margin_spot"]=round(100*(1-1948/AU)); h["aisc_margin_low"]=round(100*(1-1948/LO["AU"])); out["HSTR"]=h; print("HSTR",h)
s=dict(mcap_cad=440.7,mcap_usd=round(440.7*FX,1),ev_cad=round(440.7-36.2+15.4,1),ev_sales_q3ann=round((440.7-36.2+15.4)/(24.6*4),1),
   cusi_npv5_usd=329,p_cusi_npv=round(440.7*FX/329,2)); out["SICO"]=s; print("SICO",s)
for k,(c,a) in {"AEM":(1648,"AU"),"HSTR":(1948,"AU"),"PAAS_gold":(2281,"AU"),"AFM":(20642,"SN"),"LUN":(2.72,"CU"),"ARG_C1":(1.55,"CU")}.items():
    sp={"AU":AU,"SN":SN,"CU":CU}[a]; out.setdefault("aisc_margin",{})[k]=(round(100*(1-c/sp)),round(100*(1-c/LO[a])))
print(out["aisc_margin"], "ERO tucuma",out["ERO_tucuma_annual_ebitda_at_spot_ASSUMED"],"stockpile",out["ERO_stockpile_ann_margin"])
json.dump(out,open("raw/sens_2026-12-04.json","w"),indent=1)
# PAAS FCF re-based on Q3 realized (63.74 Ag / 4267 Au) to match Q3-annualized FCF base; EBITDA rows above use 9M realized vs TTM base.
p=out["PAAS"]; d_s=(26e6*(AG-63.74)+670e3*(AU-4267))/1e6; d_l=(26e6*(LO["AG"]-63.74)+670e3*(LO["AU"]-4267))/1e6
p.update(spot_fcf=round(1508+d_s*0.7),low_fcf=round(1508+d_l*0.7)); p.update(fcf_y_spot=round(100*p["spot_fcf"]/p["mcap"],1),fcf_y_low=round(100*p["low_fcf"]/p["mcap"],1))
print("PAAS fixed",p); json.dump(out,open("raw/sens_2026-12-04.json","w"),indent=1)
