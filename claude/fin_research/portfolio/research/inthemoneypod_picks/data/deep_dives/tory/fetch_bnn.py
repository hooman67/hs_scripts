from curl_cffi import requests
import re,sys
for u in ["https://www.bnnbloomberg.ca/search/?q=jeff%20tory","https://www.bnnbloomberg.ca/search?query=jeffrey+tory","https://pml.ca/team/tory-jeffrey/","https://pml.ca/news/","https://pml.ca/en/media/"]:
    try:
        r=requests.get(u,impersonate="chrome",timeout=30)
        t=re.sub(r'<script.*?</script>|<style.*?</style>','',r.text,flags=re.S)
        t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\s+',' ',t)
        print(u,r.status_code,len(t))
        for m in re.finditer(r'(?i)tory',t):
            print('  ..',t[max(0,m.start()-150):m.start()+250]); 
        print('====')
    except Exception as e: print(u,e)
