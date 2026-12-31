# camera and lights for the map shots.  usage: mapdrv.py shot width out.mp4 [frame list | step]
import sys,json,subprocess,numpy as np
from tl import *
from scipy.ndimage import gaussian_filter1d
KD=json.load(open('sim/kd.json'));TX,TY=KD['t'];shot,W=sys.argv[1],int(sys.argv[2]);ROME=(12.4568,41.9037)
a,b={'A':(CUT['mapA']-.6,CUT['crowd']+.8),'P':(CUT['pope']-.6,CUT['let']+.6),'Z':(CUT['mapZ']-.6,D)}[shot]
f0,f1=round(a*FPS),round(b*FPS);t=np.arange(f0-200,f1+200)/FPS;S=lambda x,y:np.array([sst(x,y,q) for q in t])
ones=np.ones((len(t),24));deadk=np.ones(len(t));sp=[[] for _ in t];ln=[[] for _ in t];head=0*t;shx=0*t
def smooth(x,s):return gaussian_filter1d(x,s*FPS,mode='nearest')
if shot=='A':
    # what each question's box needs: centre and width
    c=[];w=[]
    for q in range(24):
        b_=KD['box'][q];k=111.3*np.cos(np.radians((b_[2]+b_[3])/2));ww=max((b_[1]-b_[0])*k,(b_[3]-b_[2])*111.3*1.9)
        c.append(((b_[0]+b_[1])/2,(b_[2]+b_[3])/2));w.append(ww*(1.35 if q<21 else 1.35-.09*(q-20)))
    c[0]=(62,18);w[0]=15500;c[1]=(56,20);w[1]=14500;c[2]=(44,34);w[2]=10800;c[3]=(44,38);w[3]=8600
    lw=np.zeros(len(t));lo=np.zeros(len(t));la=np.zeros(len(t))
    for i,x in enumerate(t):
        q=sum(x>=Q[k]-.0 for k in range(1,24));lw[i]=np.log(w[q]);lo[i],la[i]=c[q]
    lw=smooth(lw,.75);kk=np.exp(lw);
    # offsets from the target shrink with the width, so the camera never outruns the zoom
    ox=smooth((lo-TX)/np.exp(np.log(1)+lw),.75)*kk;oy=smooth((la-TY)/np.exp(lw),.75)*kk
    lo=TX+ox;la=TY+oy;wd=kk*np.exp(-.035*np.clip(t-Q[23]-.5,0,9))
    e=1-S(a+.2,Q[1]-3);lo=lo-38*(1-S(a-1,Q[1]-2.2))+0*e;la=la;pit=8+34*S(Q[4],Q[11])-0*t;head=-6*S(Q[8],Q[20])+0*t
    for q in range(1,24):ones[:,q]=1-S(Q[q]-.02,Q[q]+(.55 if q<11 else .28))
    # each question's line, drawn just before its answer
    lead=[0,T('a2',2)-.2,T('a3',1)-1.0,Q[3]-1.6,Q[3]+.55]+[Q[k]-.38 for k in range(5,24)]
    dr=[0,1.4,.9,.7,.6]+[.22]*19
    for i,x in enumerate(t):
        for q in range(1,24):
            al=sst(lead[q],lead[q]+dr[q]*.6,x)*(1-sst(Q[q]+.25,Q[q]+(1.0 if q<5 else .55),x))
            if al>.004:
                ax,v,_=KD['cut'][q-1];B=KD['box'][q-1];lo_,hi_=(B[2],B[3]) if ax==0 else (B[0],B[1]);
                if q==1:lo_,hi_=-88,88
                g=sst(lead[q],lead[q]+dr[q],x);ln[i].append((ax,v,hi_-(hi_-lo_)*g if ax==0 else lo_,hi_ if ax==0 else lo_+(hi_-lo_)*g,al))
if shot=='P':
    no=T('d1',3)+.55;yes=T('d2',0)+1.55
    k=S(T('d1')-.6,T('d1',2)-.2);back=S(yes-.9,yes+4.6)
    lw=np.log(9500)*(1-k)+np.log(1.15)*k-.05*(t-T('d1',2)).clip(0,9);lw=lw*(1-back)+np.log(13800)*back;wd=np.exp(smooth(lw,.35));r=np.clip((np.log(wd)-np.log(1.15))/(np.log(9500)-np.log(1.15)),0,1.1)
    q=wd/9500;lo=ROME[0]-.0012*np.minimum(1,1/np.maximum(q,1e-9)*2e-4)+16*q*(1-back)+7*q*back;la=ROME[1]-14*q*(1-back)-14*q*back;pit=8+30*k*(1-back)
    shx=-.21*S(yes+2.2,yes+5.2)
    ones[:]=1-S(yes,yes+.7)[:,None];deadk[:]=1
    for i,x in enumerate(t):
        on=sst(T('d1',1)+.2,T('d1',1)+1.0,x)*(1-sst(no,no+.25,x));fl=.0
        on=max(on,sst(T('d2')+.1,T('d2')+1.0,x));sp[i]+=[(*ROME,2.4*on,3.2),(*ROME,.35*on,13)]
if shot=='Z':
    x0=T('g2',1);out=x0+1.35
    wd=np.exp(np.log(12800)+(np.log(15000)-np.log(12800))*S(a-1,b+1));lo=46-9*(t-a)/(b-a);la=24+0*t;pit=8+0*t
    ones[:]=1-S(out,out+1.3)[:,None];deadk[:]=1
    for i,x in enumerate(t):on=sst(out-.2,out+.8,x);sp[i]+=[(TX,TY,2.6*on,3.0),(TX,TY,.4*on*(1+.12*math.sin(x*2.2)),14)]
sel=range(f0,f1)
if len(sys.argv)>4:
    v=sys.argv[4];sel=[round(float(x)*FPS) for x in v[1:].split(',')] if v[0]=='=' else range(f0,f1,int(v))
def row(f):
    i=f-(f0-200);w=wd[i];m=W/1920
    s=f"{f} {lo[i]:.8f} {la[i]:.8f} {w:.6f} {pit[i]:.4f} {head[i]:.4f} 1.0 {shx[i]:.5f} "+' '.join(f'{x:.4f}' for x in ones[i,1:])+f" {1 if shot=='P' else ones[i,0] if shot=='Z' else 1:.4f} {deadk[i]:.3f} {len(ln[i])} "
    return s+' '.join(f'{A} {v:.8f} {p:.8f} {q:.8f} {al:.4f}' for A,v,p,q,al in ln[i])+f' {len(sp[i])} '+' '.join(' '.join(f'{z:.5f}' for z in q) for q in sp[i])+'\n'
def proj(f,lon,lat):
    i=f-(f0-200);R=6371;r=np.radians;u=lambda o,a:np.array([np.cos(r(a))*np.cos(r(o)),np.cos(r(a))*np.sin(r(o)),np.sin(r(a))]);T=u(lo[i],la[i]);E=np.cross([0,0,1],T);E/=np.linalg.norm(E);N=np.cross(T,E);h=r(head[i]);p=r(pit[i]);F=N*np.cos(h)+E*np.sin(h);D=wd[i]/2/np.tan(r(20));c=T*R+(T*np.cos(p)-F*np.sin(p))*D;w=T*R-c;w/=np.linalg.norm(w);rt=np.cross(w,F*np.cos(p)+T*np.sin(p));rt/=np.linalg.norm(rt);up=np.cross(rt,w);d=u(lon,lat)*R-c;fo=960/np.tan(r(20));z=d@w;return 1920*(.5+shx[i])+fo*(d@rt)/z,540-fo*(d@up)/z
if len(sys.argv)==4 and shot=='P' and W==1920:json.dump({f:proj(f,*ROME) for f in range(f0,f1)},open('seg/pope.json','w'))
rows=[]
for f in sel:
    r=row(f)
    if shot=='P':  # everybody shares one switch here
        i=f-(f0-200);p=r.split(' ');p[31]=f'{ones[i,0]:.4f}';r=' '.join(p)
    rows.append(r)
H=W*9//16
m=subprocess.Popen(['sim/map',str(W)],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
import threading;threading.Thread(target=lambda:(m.stdin.write(''.join(rows).encode()),m.stdin.close())).start()
if len(sys.argv)>4 and sys.argv[4][0]=='=':
    from PIL import Image
    for f in sel:Image.frombytes('RGB',(W,H),m.stdout.read(W*H*3)).save(f'{sys.argv[3]}_{f/FPS:06.2f}.png')
else:
    e=subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv444p',sys.argv[3]],stdin=m.stdout)
