import sys, pathlib
from pypdf import PdfReader
from bs4 import BeautifulSoup
for f in sys.argv[1:]:
    p=pathlib.Path(f)
    try:
        if p.suffix==".pdf":
            t="\n".join((pg.extract_text() or "") for pg in PdfReader(str(p)).pages)
        else:
            t=BeautifulSoup(p.read_text(errors="ignore"),"html.parser").get_text("\n")
            import re; t=re.sub(r"\n\s*\n+","\n",t)
        p.with_suffix(".txt").write_text(t); print(f,len(t))
    except Exception as e: print(f,"ERR",e)
