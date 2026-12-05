"""Final multiples for the Roepers deep dive. Inputs are issuer-filing figures recorded in roepers.md (USD m, Elis EUR m)."""
r=lambda x,n=1:round(x,n)
out={}
# APTV (post-spin, continuing ops)
p,sh=37.98,202.430074; mc=p*sh; nd=5356-670; eb_g=2340; eb_ttm=2292; aff=1269
out["APTV"]=dict(mcap=r(mc,0),net_debt=nd,EV=r(mc+nd,0),EV_EBITDA_guideFY26=r((mc+nd)/eb_g),EV_EBITDA_TTM_assumed=r((mc+nd)/eb_ttm),EV_ex_affil_EBITDA=r((mc+nd-aff)/eb_g),PE_adj_guide=r(p/5.70),PE_GAAP_guide=r(p/4.05),PE_consensus=r(p/6.03),FCF_yield_guide=r(650/mc*100),ND_EBITDA=r(nd/eb_g,2),spin_adj_holder_value=r(p+45.21/3,2))
# WFRD
p,sh=78.26,72.470284; mc=p*sh; nd=1480-1198
out["WFRD"]=dict(mcap=r(mc,0),EV=r(mc+nd+36,0),EV_EBITDA_TTM=r((mc+nd+36)/1001),PE_TTM=r(p/5.61),PE_fwd=r(p/6.70),FCF_yield_adj=r((222+379)/mc*100),FCF_yield_gaap=r(579/mc*100),ROIC_pretax_tax25=r(582*0.75/(1956+36+nd)*100),rev_TTM=1289+3400,EBITDA_margin_TTM=r(1001/(1289+3400)*100))
# KEX
p,sh=136.96,52.0; mc=p*sh; nd=1071.8-38.3
out["KEX"]=dict(mcap=r(mc,0),EV=r(mc+nd,0),EV_EBITDA_TTM=r((mc+nd)/815.5),PE_TTM=r(p/6.95),PE_fwd=r(p/8.57),FCF_yield=r(389.3/mc*100),ROIC_aftertax_tax24=r(510.6*0.76/(3440.7+nd)*100),ND_EBITDA=r(nd/815.5,2))
# XRAY
p,sh=8.10,198.153678; mc=p*sh; nd=2200-195
out["XRAY"]=dict(mcap=r(mc,0),EV=r(mc+nd,0),EV_adjEBITDA_TTM=r((mc+nd)/600),EV_underlying=r((mc+nd)/561),PE_adj_TTM=r(p/1.35),PE_adj_guide=r(p/1.25),FCF_yield=r(103/mc*100),ND_adjEBITDA=r(nd/600,2),ND_underlying=r(nd/561,2))
# ELIS (EUR)
p=24.72; basic=238.313588-18.3; dil=250.1; nfd=3670.3; conv=367.1; lease=556.1+143.8; eb=1700.1+853.8-813.8; eb_pre=eb-185
eps_ttm=1.85+0.89-0.89/1.051
mcb,mcd=p*basic,p*dil
out["ELIS"]=dict(TTM_adjEBITDA_IFRS16=r(eb),mcap_basic=r(mcb,0),mcap_diluted=r(mcd,0),EV_basic_incl_lease=r(mcb+nfd+lease,0),EV_dil_incl_lease=r(mcd+nfd-conv+lease,0),EVinclLease_EBITDA_basic=r((mcb+nfd+lease)/eb),EVinclLease_EBITDA_dil=r((mcd+nfd-conv+lease)/eb),EVexLease_preIFRS16_dil=r((mcd+nfd-conv)/eb_pre),headline_dilEPS_TTM=r(eps_ttm,2),PE_headline_TTM=r(p/eps_ttm),PE_fwd=r(p/2.17),FCF_yield_basic=r(358.6/mcb*100),FCF_yield_dil=r(358.6/mcd*100),lev_NFD_EBITDA_issuer=2.09)
import json; print(json.dumps(out,indent=1)); json.dump(out,open("raw/valuation.json","w"),indent=1)
