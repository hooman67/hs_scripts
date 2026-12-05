from curl_cffi import requests
import re
r=requests.get("https://hedgefundalpha.com/conferences/jeffrey-tory-sohn-montreal/",impersonate="chrome",timeout=30)
t=re.sub(r'<script.*?</script>|<style.*?</style>','',r.text,flags=re.S)
t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\s+',' ',t)
open('sohn_montreal_2026.txt','w').write(t)
i=t.find('Sohn Montreal'); print(r.status_code); print(t[i:i+5000])
for m in re.finditer(r'(?i)(published|june|may) \d{1,2},? 2026|\$\d+(\.\d+)?|datetime="[^"]+"',r.text[:]):
    pass
print(re.findall(r'"datePublished":"[^"]+"',r.text)[:2])
