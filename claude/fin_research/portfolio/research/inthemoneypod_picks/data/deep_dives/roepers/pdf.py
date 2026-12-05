"""Download a PDF and save its text: pdf.py <url> <outname>"""
import requests,sys,io,pathlib
from pypdf import PdfReader
u,o=sys.argv[1],sys.argv[2]
r=requests.get(u,headers={"User-Agent":"Mozilla/5.0 (research)"},timeout=60); r.raise_for_status()
raw=pathlib.Path(__file__).parent/"raw"; (raw/(o+".pdf")).write_bytes(r.content)
t="\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(r.content)).pages)
(raw/(o+".txt")).write_text(u+"\n"+t); print(o,len(t))
