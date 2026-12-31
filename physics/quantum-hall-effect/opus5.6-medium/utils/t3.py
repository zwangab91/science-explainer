import time;from eng import *;import chip as C,ribbon as RB,marb as M
def S(n,f,**k):
    fb.use();ctx.clear(0,0,0,0);t=time.time();f();finish(**{**dict(bk=.06),**k});flush();Image.fromarray(read()).resize((960,540)).save(n);print(n,time.time()-t)
cam=Cam((0,2.3,5.4),(0,-.1,0),38)
def rb(P,W,**k): return lambda:RB.draw(cam,P,W,**k)
P=RB.curve(.55,.0);W,_=RB.frame(P,.0,False);fs=[rb(P,W)]
P=RB.curve(1,.9);W,_=RB.frame(P,np.pi,False);fs.append(rb(P,W))
for m,cr in((1,0),(1,.45),(2,0),(2,.3)):
    P=RB.curve(1,0,cr,1.);W,_=RB.frame(P,0,True,m);print('link',m,cr,RB.link(P,W));fs.append(rb(P,W))
cam2=Cam((-1.0,3.0,3.3),(-.2,0,.0),36)
fs.append(lambda:(C.cleardepth(),C.draw(C.dirt,cam2,E0=.9,E1=-.1,f0=1,f1=1,l0=1,l1=1,con=1,amb=.6)))
fs.append(lambda:(C.cleardepth(),C.draw(C.dirt,cam2,E0=1.2,E1=.2,f0=1,f1=1,l0=1,l1=1,con=1,amb=.6)))
for a in((0,0,0,0,0),(1,0,0,0,0),(0,0,.45,0,.4),(0,0,1,1,1)): fs.append(lambda a=a:M.don(Cam((-2.4,2.6,4.8),(0,.8,0),32),A=a,w=.5))
W_=Image.new('RGB',(2880,2160))
for i,f in enumerate(fs): S(f's{i}.png',f);W_.paste(Image.open(f's{i}.png'),(i%3*960,i//3*540))
W_.resize((1920,1440)).save('sheet.png')
