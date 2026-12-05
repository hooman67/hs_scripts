import sys
exec(open("getex.py").read().split("for arg in")[0])
u,fn=sys.argv[1],sys.argv[2]
t=text(u); open(fn,"w").write(f"SOURCE {u}\n"+t); print(fn,len(t))
