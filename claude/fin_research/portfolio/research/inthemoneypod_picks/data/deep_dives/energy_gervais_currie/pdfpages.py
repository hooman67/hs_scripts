import fitz,sys
doc=fitz.open(sys.argv[1]); 
for p in sys.argv[2].split(","):
    pg=doc[int(p)-1]; t=pg.get_text("text"); print(f"--- page {p} chars={len(t)} images={len(pg.get_images())}"); print(t[:int(sys.argv[3]) if len(sys.argv)>3 else 3000])
