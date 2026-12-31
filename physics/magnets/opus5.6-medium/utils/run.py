import sys,importlib,time,os
name,out,a,b,st=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
m=importlib.import_module(name);os.makedirs(out,exist_ok=True)
for f in range(a,b,st):
    p=f"{out}/{f:05d}.jpg"
    if os.path.exists(p):continue
    t0=time.time();m.frame(f/24);m.render(p);print("F",f,round(time.time()-t0,2),flush=True)
