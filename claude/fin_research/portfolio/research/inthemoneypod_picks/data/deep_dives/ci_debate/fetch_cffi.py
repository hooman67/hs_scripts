import sys
from curl_cffi import requests
url,out=sys.argv[1],sys.argv[2]
r=requests.get(url,impersonate="chrome",timeout=60)
print(r.status_code,r.headers.get("content-type"),len(r.content))
open(out,"wb").write(r.content)
