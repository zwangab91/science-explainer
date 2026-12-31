import time;from eng import *;import chip as C
def S(n,f):
    fb.use();ctx.clear(0,0,0,0);t=time.time();f();finish(bk=.07);flush();Image.fromarray(read()).resize((960,540)).save(n);print(n,time.time()-t)
wB=np.load('cache/wave_B.npz');w0=np.load('cache/wave_0.npz');cb=C.Chip(np.repeat(np.repeat(wB['V'].astype(float),2,0),2,1),.022);c0=C.Chip(np.repeat(np.repeat(w0['V'].astype(float),2,0),2,1),.022)
cam=Cam((-2.0,2.3,3.4),(-1.0,0,.05),36)
def a(): C.cleardepth();C.draw(cb,cam,D=wB['d'][40].astype(float),dg=1.6,flaw=1,rel=.03);
def b(): C.cleardepth();C.draw(c0,cam,D=w0['d'][30].astype(float),dg=1.6,flaw=1,rel=.03)
cam2=Cam((-1.2,2.6,3.2),(-.2,0,.0),36)
def c(): C.cleardepth();C.draw(C.dirt,cam2,E0=.9,E1=-.1,f0=1,f1=1,l0=1,l1=1,con=1)
def d(): C.cleardepth();C.draw(C.dirt,cam2,E0=1.2,E1=.2,f0=1,f1=1,l0=1,l1=1,con=1)
def e(): C.cleardepth();C.draw(C.flat,cam2);add();C.field(cam2,1.,1.);r=np.random.default_rng(1);C.electrons(cam2,C.flat.pos(r.uniform(0,80,300),r.uniform(0,18,300)))
fs=[a,b,c,d,e]
W_=Image.new('RGB',(1920,1620))
for i,f in enumerate(fs): S(f's{i}.png',f);W_.paste(Image.open(f's{i}.png'),(i%2*960,i//2*540))
W_.save('sheet.png')
