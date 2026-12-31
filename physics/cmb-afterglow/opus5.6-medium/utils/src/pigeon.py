import numpy as np,json
from skimage.measure import marching_cubes
h=.0022
def grid(b):return np.meshgrid(*[np.arange(lo,hi,h) for lo,hi in b],indexing='ij')
def ell(X,Y,Z,c,r,ry=0,rz=0): # rotate in xy by rz, xz by ry
    x,y,z=X-c[0],Y-c[1],Z-c[2];a,b=np.cos(rz),np.sin(rz);x,y=a*x+b*y,-b*x+a*y;a,b=np.cos(ry),np.sin(ry);x,z=a*x+b*z,-b*x+a*z
    k=np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2);k2=np.sqrt((x/r[0]**2)**2+(y/r[1]**2)**2+(z/r[2]**2)**2)+1e-9;return k*(k-1)/k2
def sm(a,b,k):q=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-q)+a*q-k*q*(1-q)
def body(fly):
    X,Y,Z=grid([(-.22,.17),(-.02 if not fly else -.09,.27),(-.085,.085)]);T=.45 if not fly else .06
    if not fly:
        d=ell(X,Y,Z,(0,.105,0),(.098,.056,.052),0,T);d=sm(d,ell(X,Y,Z,(.055,.125,0),(.052,.056,.049)),.03)
        d=sm(d,ell(X,Y,Z,(.082,.172,0),(.029,.05,.028),0,-.22),.03);hd=(.098,.217,0);d=sm(d,ell(X,Y,Z,hd,(.0255,.0225,.0195)),.012)
        bk=ell(X,Y,Z,(.131,.209,0),(.0175,.0048,.0045),0,-.25);d=sm(d,bk,.004);d=sm(d,ell(X,Y,Z,(.119,.2165,0),(.0065,.0042,.0055)),.003)
        for s in(1,-1):d=sm(d,ell(X,Y,Z,(-.035,.105,s*.043),(.104,.041,.0145),s*.16,T+.02),.004)
        d=sm(d,ell(X,Y,Z,(-.135,.038,0),(.075,.0085,.026),0,T+.02),.018)
        for s in(1,-1):d=sm(d,ell(X,Y,Z,(.012,.052,s*.02),(.017,.026,.014)),.014)
    else:
        d=ell(X,Y,Z,(0,0,0),(.105,.047,.05),0,T);d=sm(d,ell(X,Y,Z,(.09,.016,0),(.045,.03,.029),0,.25),.03);d=sm(d,ell(X,Y,Z,(.125,.03,0),(.0255,.0215,.0195)),.012);d=sm(d,ell(X,Y,Z,(.156,.024,0),(.0165,.0048,.0045),0,-.2),.004)
        d=sm(d,ell(X,Y,Z,(-.15,-.004,0),(.075,.006,.045)),.018)
    v,f,n,_=marching_cubes(d,0,spacing=(h,)*3);v+=[X.min(),Y.min(),Z.min()]
    x,y,z=v.T;c=np.tile([.17,.19,.235],(len(v),1)).astype(float);rg=np.random.default_rng(1)
    ca,sa=np.cos(T),np.sin(T);u=x*ca+(y-(.105 if not fly else 0))*sa;w=-x*sa+(y-(.105 if not fly else 0))*ca
    S=lambda a,b,q:np.clip((q-a)/(b-a),0,1)
    if not fly:
        neck=S(.115,.15,y)*S(.03,.055,x);green=np.stack([.03+.02*np.sin(y*300),.11+.03*np.sin(y*260),.09+0*y],1);purp=np.stack([.15+0*y,.07+0*y,.16+0*y],1);m=S(.150,.176,y)[:,None];irr=(purp*(1-m)+green*m)*.8+np.array([.09,.10,.12])*.2
        c=c*(1-neck[:,None])+irr*neck[:,None];hm=S(.192,.204,y)[:,None];c=c*(1-hm)+np.array([.07,.08,.115])*hm
        wing=(np.abs(z)>.032)&(x<.06)&(y>.03)&(u<.07)&(w>-.05);c[wing]=[.27,.295,.34]
        for a in(-.062,-.098):c[wing&(np.abs(u-a-.25*w)<.0085)]=[.035,.035,.045]
        c[wing&(u<-.115)]=[.10,.10,.12];c[(u<-.185)]=[.05,.05,.06]
        scal=(1+.10*np.sign(np.sin(u*520+np.cos(w*330)*1.7)))[:,None];c[wing]*=scal[wing]
        b=(x>.119);c[b]=[.09,.08,.08];ce=(x>.1165)&(x<.1265)&(y>.2150)&(y<.2195)&(x>.1185)&(np.abs(z)<.0055);c[ce]=[.6,.58,.55]
    else:
        hm=S(.05,.09,x)[:,None];c=c*(1-hm)+np.array([.10,.16,.18])*hm;c[x>.146]=[.08,.08,.08];c[x<-.2]=[.05,.05,.06];c[(x<-.06)&(x>-.12)&(y>.0)]=[.62,.64,.68]
    c*=(1+.05*rg.normal(size=len(v)))[:,None];print('outward normals', np.mean(((-n)*(v-v.mean(0))).sum(1)>0));return dict(p=v.round(5).ravel().tolist(),c=c.clip(0,1).round(3).ravel().tolist(),i=f[:,::-1].ravel().tolist()) if 0 else (v,c,f,-n)
o={}
for k in(False,True):
    v,c,f,n=body(k);np.concatenate([v,n,c],1).astype('<f4').tofile(f'web0/tex/pig{int(k)}.v');f.astype('<u4').tofile(f'web0/tex/pig{int(k)}.i');print(len(v),len(f))
