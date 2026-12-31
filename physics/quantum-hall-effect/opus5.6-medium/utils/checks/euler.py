# holes in the solid at each stage of doughnut -> mug: genus from the surface mesh (V-E+F = 2-2g)
import numpy as np;from skimage.measure import marching_cubes
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1));mix=lambda a,b,k:a+(b-a)*k
def smin(a,b,k): h=np.maximum(k-abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def cyl(x,y,z,r,h,e): d0=np.hypot(x,z)-r+e;d1=abs(y)-h+e;return np.minimum(np.maximum(d0,d1),0)+np.hypot(np.maximum(d0,0),np.maximum(d1,0))-e
g=np.linspace(-1.6,1.6,150);X,Y,Z=np.meshgrid(g,g,g,indexing='ij')
def f(A0,A1,A2,A3):
    y=Y/(1-.30*A0)/(1-.22*A1);x=X/(1+.18*A0+.35*A1);u=x+.62*A2;e=np.hypot(np.hypot(u*mix(1,1.1,A2),y)-mix(.62,.46,A2),Z)-mix(.36,.125,A2)
    if A2>.001:
        bh=mix(.05,.8,A2);br=mix(.05,.66,A2);cx=x-mix(.62,.42,A2);cy=y+.04*A2;e=smin(e,cyl(cx,cy,Z,br,bh,mix(.05,.07,A2)),.10)
        if A3>.001: dp=1.52*A3;e=-smin(-e,cyl(cx,cy-(bh-dp*.5+.22),Z,br-.085,dp*.5+.2,.10*min(1,A3*2)),.05)
    return e
out=[]
for A in [(0,0,0,0),(.5,0,0,0),(1,0,0,0),(0,1,0,0)]+[(0,0,a,0) for a in(.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,1)]+[(0,0,1,a) for a in(.05,.2,.5,1)]:
    v,F,_,_=marching_cubes(f(*A),0);E=len(np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0));out.append((A,(2-(len(v)-E+len(F)))/2))
print(out)
