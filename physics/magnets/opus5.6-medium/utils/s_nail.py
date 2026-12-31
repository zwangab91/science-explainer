from gfx import *
import OpenEXR,os
from scipy.ndimage import gaussian_filter,map_coordinates
from PIL import Image
_x={}
def L(n):
    if n not in _x:
        with OpenEXR.File(f'nail/{n}.exr') as f:
            c=f.channels();k='RGBA' if 'RGBA' in c else 'RGB';_x[n]=np.clip(np.nan_to_num(c[k].pixels[...,:3].astype('f4')),0,50)
        if n.startswith(('fall','snap')):
            a=_x[n];e=L('empty') if n.startswith('snap') else L('empty')
            m=np.zeros((H,W),'f4');x0,x1=int(.27*W)+3,int(.68*W)-3;y0=int(.2*H)+3;m[y0:,x0:x1]=1
            from scipy.ndimage import uniform_filter
            s=np.ones((H,W),'f4');s[:, :x0]=0;s[:,x1:]=0;s[:y0]=0;s=np.clip(np.minimum(np.minimum((np.arange(W)-x0)/50,(x1-np.arange(W))/50)[None,:],((np.arange(H)-y0)/20)[:,None]),0,1).astype('f4')[...,None]
            _x[n]=a*s+e*(1-s)
        if len(_x)>14:
            for q in list(_x):
                if q.startswith(('fall','snap')) and q!=n:del _x[q];break
    return _x[n]
yy,xx=np.mgrid[0:H:2,0:W:2].astype('f4')
_ns=gaussian_filter(np.random.default_rng(0).normal(size=(256,1024)),(7,9),mode='wrap');_ns/=_ns.std()
def flame(t,a):
    """additive linear image; torch from the left pointing at the nail body"""
    ox,oy=418,668;th=math.radians(-7);u=(xx-ox)*math.cos(th)+(yy-oy)*math.sin(th);v=-(xx-ox)*math.sin(th)+(yy-oy)*math.cos(th)
    n=map_coordinates(_ns,[(v*.55+90)%256,(u*.5-t*1500)%1024],order=1,mode='wrap')
    n2=map_coordinates(_ns,[(v*.9+30)%256,(u*.9-t*2300)%1024],order=1,mode='wrap')
    v2=v+n*np.clip(u/360,0,1)*13
    q=np.clip(u/400,0,1);w=15+30*np.sqrt(q);out=np.exp(-(v2/w)**2)*(u>-2)*np.clip(1.15-q*.9,0,1)*np.clip((412+n*16-u)/70,0,1)
    core=np.clip(1-u/(165+6*math.sin(t*50)),0,1);cw=12*core+.5;c=np.exp(-(v/cw)**4)*(u>0)*(core>0)
    sh=np.exp(-((np.abs(v2)-cw)/4.)**2)*(core>0)*(u>0)*.8
    im=out[...,None]*(np.array((.05,.13,.62))*(.85+.3*n2)[...,None]+q[...,None]**2*np.array((.55,.16,.12)))+c[...,None]*np.array((.10,.42,1.3))+sh[...,None]*np.array((.35,.8,1.5))
    # nozzle
    R=25;noz=(u<0)&(np.abs(v)<R+5*(u>-26));k=np.clip(v/R,-1,1)
    sh_=np.exp(-((k+.55)/.16)**2)*.8+np.exp(-((k-.6)/.2)**2)*.25+.06
    met=np.where(noz,sh_,0)[...,None]*np.array((1.,.62,.30))*.55+np.where(noz&(u>-26),.05,0)[...,None]*np.array((.3,.5,1.))
    f=lambda z:np.asarray(Image.fromarray(z.astype('f4')).resize((W,H),Image.BILINEAR))
    return np.stack([f(im[...,i]) for i in range(3)],-1)*a,np.stack([f(met[...,i]) for i in range(3)],-1),f(noz*1.)
def temp(t):return float(np.interp(t,[0,3.6,5.3,7.6,9.0,11.4,13.6,15.9,16.6,17.5,28,31],[20,20,300,480,600,650,742,769,771,765,690,680]))
def heatcol_old(T):
    k=max(0,(T-470)/300.);r=min(1,(T-500)/280)
    return np.array((1.,.045+.075*max(0,r),.004+.010*max(0,r)))*1.9*k**2.2
def heatcol(T):
    """hot iron: hue from Planck's law (deep red, almost no green or blue at 600-770 C), brightness rising with T"""
    k=max(0,(T-470)/300.)
    return np.array((1.,.022,.0015))*NK*k**1.5
NK=float(os.environ.get('NK','.75'))
def regrade(im,T):
    """plates with the glow baked in: swap the old glow colour for the new one"""
    d=im-L('empty');e=np.clip(d[...,0]-np.clip(d[...,2],0,None)*1.1,0,None)[...,None]
    o=heatcol_old(T);return np.clip(im-e/o[0]*(o-heatcol(T)),0,None).astype('f4')
def crop(im,z,cx,cy):
    if z<=1.0005:return im
    w,h=W/z,H/z;x=min(max(cx*W-w/2,0),W-w);y=min(max(cy*H-h/2,0),H-h)
    return np.stack([np.asarray(Image.fromarray(im[...,i]).resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h))) for i in range(3)],-1).clip(0)
ov=Ov();REL=16.62;EX=.82
def hook(t):
    T=temp(t);c=heatcol(T).astype('f4');ov.clear()
    if t<REL:
        k=smooth((t-11.5)/4.5);im=L('hang_base')+(L('hang_g1')*(1-k)+L('hang_g2')*k)*c
        a=smooth((t-3.3)/.7)*(1-smooth((t-16.0)/.35));px=-520*(1-smooth((t-2.5)/1.2))-0*smooth((t-16)/1)
        if t>2.4:
            fl,me,no=flame(t,a)
            if px<-.5:
                s=int(-px);fl,me,no=[np.concatenate([q[:,s:],np.zeros_like(q[:,:s])],1) for q in(fl,me,no)]
            im=im*(1-no[...,None])+me+fl;im=im+L('hang_g2')*np.array((.004,.012,.04),'f4')*a*(.9+.1*math.sin(t*61))
        z=1+.10*smooth(t/16.5);cx,cy=.45,.55
    else:
        i=int(round((t-REL)*24));px=0
        if i<38:im=regrade(L(f'fall{i:03d}'),770)
        else:im=L('lie_base')+L('lie_g2')*c
        if i<38:im=im
        fl,me,no=flame(t,0);im=im*(1-no[...,None])+me
        z=1.10+.55*smooth((t-18.6)/9.5);cx=.45+.02*smooth((t-18.6)/8);cy=.55+.4*smooth((t-18.6)/6)
        if t>28.7:e=((t-28.7)/1.9)**2;z*=math.exp(2.3*e)
    im=crop(im.astype('f4'),z,cx,cy)
    f=win(t,.5,4.0,.6)
    if f>0:ov.text(1400,590,'Magnets and',92,UIW,f,.5);ov.text(1400,695,'Phase Transitions',92,UIG,f,.5)
    f=win(t,3.9,22.2,.5)
    if f>0:
        s=f'{int(round(T/ (10 if T<760 else 1))*(10 if T<760 else 1))}';hot=np.clip((T-300)/470,0,1);col=tuple(np.array(UIW)*(1-hot)+np.array((1,.42,.16))*hot)
        ov.text(1690,905,s,120,col,f,1);ov.text(1702,905,'°C',56,col,f,0)
    f=win(t,4.3,15.9,.4);ov.text(1772,958,'time sped up',26,UID,f,1)
    f=win(t,16.65,18.7,.25);ov.text(1772,958,'slow motion',26,UID,f,1)
    return post_np(im,bloom=.09,expo=EX,vig=.7,ov=ov.done(),seed=int(t*24),fade=smooth(t/.7))
SN=226.6
def _up(n):
    k=n+'@'
    if k not in _x:_x[k]=np.stack([np.asarray(Image.fromarray(_raw(n)[...,i]).resize((W,H),Image.BICUBIC)) for i in range(3)],-1).clip(0)
    if len(_x)>16:
        for q in list(_x):
            if q.endswith('@') and q!=k:del _x[q];break
    return _x[k]
def _raw(n):
    with OpenEXR.File(f'nail/{n}.exr') as f:
        c=f.channels();return np.clip(np.nan_to_num(c['RGBA' if 'RGBA' in c else 'RGB'].pixels[...,:3].astype('f4')),0,50)
def end(t):
    ov.clear()
    if t<215:im=L('hang_base');z=1.02+.05*(t-209)/5;im=crop(im,z,.42,.35)
    else:
        i=int(round((t-SN)*24))
        if i<1:im=L('lie_base')+L('lie_g2')*heatcol(np.interp(t,[225,226.6],[640,470])).astype('f4')
        elif i<84:
            im=_up(f'end{i:03d}')
            if i<5:im=im*(i/5)+L('lie_base')*(1-i/5)
        else:im=_up('final084')
        z=1.02+.05*smooth((t-SN)/7);im=crop(im,z,.46,.5)
        f=smooth((t-230.6)/.9)*(1-smooth((t-234.2)/.8))
        ov.text(1440,640,'A magnet is',66,UIW,f,.5);ov.text(1440,722,'agreement.',66,UIG,f,.5)
    return post_np(im,bloom=.09,expo=EX,vig=.7,ov=ov.done(),seed=int(t*24),fade=1-smooth((t-234.3)/.9))
