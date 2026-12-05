import requests,sys
H={"User-Agent":"hshariati research hshariati@adobe.com"}
for a in sys.argv[2:]:
    j=requests.get(f"https://www.sec.gov/Archives/edgar/data/{int(sys.argv[1])}/{a.replace('-','')}/index.json",headers=H).json()
    print(a,[ (i['name'],i['size']) for i in j['directory']['item'] if i['name'].endswith(('.htm','.pdf'))])
