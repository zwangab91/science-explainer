# schedules for the two microscopic zooms (which steps, which windows) + readers
import numpy as np,json,subprocess,os,sys
C={(c['id'],c['i']):(c['t0'],c['t1']) for c in json.load(open('cues.json'))['cues']}
q=lambda a,i=0,e=0:C[(a,i)][e]
D1=202;W1,H1=2828//8*8,int(7*D1/.8660254)//8*8;s3=3**.5/2
CX,FULL=3.25,11.5
def lerpk(t,K):
    ts,vs=zip(*K);return float(np.exp(np.interp(t,ts,np.log(vs))))
def sm(u):u=np.clip(u,0,1);return u*u*(3-2*u)
def zk(t,K): # eased log zoom
    if t<=K[0][0]:return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<b:return float(np.exp(np.log(x)+(np.log(y)-np.log(x))*sm((t-a)/(b-a))))
    return K[-1][1]
# --- world A (FHP). view width in units of D
A0=q('b1',0)-.4;A1=q('b5',0)+1.0
KA=[(q('b3',0)-.2,20/D1),(q('b3',1)+.2,58/D1),(q('b3',2)+.9,64/D1),(q('b3',3)+.9,300/D1),(q('b3',4)-.05,320/D1),(q('b3',4)+1.2,1300/D1),(q('b4',0)+.6,1450/D1),(q('b4',1)+1.8,FULL)]
wA=lambda t:zk(t,KA)
def rateA(t): # steps per second
    return float(np.interp(t,[A0,q('b1',3),q('b3',0),q('b3',1)+1,q('b3',3),q('b3',4),q('b4',0),q('b4',1)+1],[1.1,1.1,1.6,6,60,500,1800,2700]))
fA=np.arange(int(A0*30),int(A1*30)+1);nA=np.cumsum([rateA(f/30)/30 for f in fA])
LA=[(4,q('b3',1)+.8,q('b3',3)+1.1,150,100),(16,q('b3',3)+.1,q('b3',4)+1.2,100,66),(64,q('b3',4)+.05,A1+.1,44,28)]
siteX=lambda x:x/D1-3.5
c0x=int((CX+3.5)*D1);c0y=H1//2
# --- world B (SRD)
D2=70;W2,H2=980,490
B0=q('c1',1)-.2;B1=q('c2',0)+.6
KB=[(q('c1',4)-.1,9/D2),(q('c1',4)+3.0,FULL)]
wB=lambda t:zk(t,KB)
def rateB(t):return float(np.interp(t,[B0,q('c1',4),q('c1',4)+1.,q('c1',4)+2.2,q('c1',4)+3.],[1.3,1.6,12,200,318]))
fB=np.arange(int(B0*30),int(B1*30)+1);nB=np.cumsum([rateB(f/30)/30 for f in fB])
LB=[(2,q('c1',4)+.55,q('c1',4)+1.75,90,52),(8,q('c1',4)+1.3,q('c1',4)+2.6,80,46),(24,q('c1',4)+2.1,B1+.1,36,21)]
def write():
    ix={};off=0;L=[]
    for f,n in zip(fA,nA):
        t=f/30
        if wA(t)<130/D1: L.append(f'{int(n)} 0 1 {c0x-90} {c0y-70} 180 140');ix[f'{f}_0']=off;off+=180*140
        for b,a,z,nx,ny in LA:
            if a<=t<=z:
                x0=c0x-nx*b//2;y0=c0y-ny*b//2
                if b==64:x0=0;y0=c0y-ny*b//2
                L.append(f'{int(n)} 1 {b} {x0} {y0} {nx} {ny}');ix[f'{f}_{b}']=off;off+=nx*ny*12
    open('cache/schA','w').write('\n'.join(L));json.dump(ix,open('cache/ixA.json','w'))
    ix={};L=[]
    for f,n in zip(fB,nB):
        t=f/30;k=0;cx=(CX+3.5)*D2;cy=245
        if wB(t)<40/D2: L.append(f'{int(n)} 0 1 {cx-22} {cy-14} 44 28');ix[f'{f}_0']=len(L)-1
        for b,a,z,nx,ny in LB:
            if a<=t<=z:
                x0=cx-nx*b/2 if b<24 else 60;L.append(f'{int(n)} 1 {b} {x0} {cy-ny*b/2} {nx} {ny}');ix[f'{f}_{b}']=len(L)-1
    open('cache/schB','w').write('\n'.join(L));json.dump(ix,open('cache/ixB.json','w'))
if __name__=='__main__':
    write();print(len(fA),nA[-1],len(fB),nB[-1])
