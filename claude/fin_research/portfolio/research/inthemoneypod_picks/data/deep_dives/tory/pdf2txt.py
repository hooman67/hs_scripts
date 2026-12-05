import sys
from pypdf import PdfReader
for f in sys.argv[1:]:
    r=PdfReader(f); t="\n".join(p.extract_text() or "" for p in r.pages)
    open(f.rsplit('.',1)[0]+".txt","w").write(t); print(f,len(r.pages),len(t))
