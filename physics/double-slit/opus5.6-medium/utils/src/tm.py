import time,sys;from film import frame
frame(56,320,180);frame(137,320,180);frame(3,320,180)
for t in map(float,sys.argv[1:]): a=time.time();frame(t,1920,1080);print(t,round(time.time()-a,2),flush=True)
