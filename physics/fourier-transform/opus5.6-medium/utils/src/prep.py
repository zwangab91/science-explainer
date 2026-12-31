"""numbers behind the pictures: landscape, stars, index look-up, slide test, photo waves, clef path"""
from dsp import *
import json,sys
from scipy.fft import dctn,idctn
k=sys.argv[1:] or['stars','photo','clef']
if 'stars' in k:
    y=sf.read('data/ode16.wav')[0];c=resample_poly(sf.read('data/cafe48.wav')[0].mean(1),1,3);n=int(TL*FS);i0=int(T0*FS);ic=int(TC*FS);s=y[i0:i0+n+WIN];c=c[ic:ic+n+WIN];g=np.sqrt((s[:n]**2).mean()/(c[:n]**2).mean());print('cafe gain for 0 dB',g)
    # landscape: complex slices of song and cafe on a log-pitch grid, so any cafe level can be shown exactly
    HP=256;WL=4096;w=np.hanning(WL);nt=(n+WIN-WL)//HP+1;ii=np.arange(WL)+HP*np.arange(nt)[:,None];q=np.fft.rfft(s[ii]*w,4*WL,axis=1)/(w.sum()/2),np.fft.rfft(c[ii]*g*w,4*WL,axis=1)/(w.sum()/2)
    F=110*2**np.linspace(0,np.log2(3000/110),320);b=F/FS*4*WL;b0=np.round(b).astype(int);np.savez('data/land.npz',S=q[0][:,b0].astype('c8'),C=q[1][:,b0].astype('c8'),F=F,tt=(np.arange(nt)*HP+WL/2)/FS)
    x=s[:n]+c[:n]*g;Sx=spec(x);t,f,a=peaks(Sx);h,tt,P=pairs(t,f);D=np.load('data/lib.npz');o=np.argsort(D['h'],kind='stable');H,TT,SS=D['h'][o],D['t'][o],D['s'][o];lo,hi=np.searchsorted(H,h),np.searchsorted(H,h,'right')
    Q=np.concatenate([np.arange(u,v) for u,v in zip(lo,hi)]);qi=np.repeat(np.arange(len(h)),hi-lo);so=SS[Q];off=TT[Q]-tt[qi];tot=np.bincount(so,minlength=NLIB+1)
    best=np.array([np.unique(off[so==z],return_counts=True)[1].max() if (so==z).any() else 0 for z in range(NLIB+1)]);u,cn=np.unique(off[so==NLIB],return_counts=True);O=int(u[cn.argmax()]);print('offset',O,O*HOP/FS,'true',T0,'in line',cn.max(),'best wrong',best[:-1].max(),'wrong with a hit',(tot[:-1]>0).sum(),'median hits',np.median(tot[:-1]),'right hits',tot[-1])
    ts,fs_,as_=peaks(spec(y));cl=peaks(spec(s[:n]));near=lambda T,F_,A,B:np.array([((abs(A-a_)<=1)&(abs(B-b_)<=1)).any() for a_,b_ in zip(T,F_)])
    m=near(t+O,f,ts,fs_);print('stars',len(t),'on a library star',m.sum());cm=near(cl[0],cl[1],t,f);oa=np.argsort(-cl[2]);print('clean peaks',len(cm),'still there with cafe',cm.sum(),'of the 60 strongest',cm[oa[:60]].sum())
    z=sung();z=z[int(6*FS):int(14*FS)];tz,fz,az=peaks(spec(z));hz_,tz_,_=pairs(tz,fz);l2,h2=np.searchsorted(H,hz_),np.searchsorted(H,hz_,'right');Q2=np.concatenate([np.arange(u,v) for u,v in zip(l2,h2)]);q2=np.repeat(np.arange(len(hz_)),h2-l2);so2=SS[Q2];o2=TT[Q2]-tz_[q2]
    b2=np.array([np.unique(o2[so2==i],return_counts=True)[1].max() if (so2==i).any() else 0 for i in range(NLIB+1)]);uu,cc=np.unique(o2[so2==NLIB],return_counts=True);print('sung: right song',b2[-1],'best other',b2[:-1].max(),'rank',(b2>b2[-1]).sum()+1)
    al=[int(near(tz+d,fz,ts,fs_).sum()) for d in range(0,ts.max()-tz.max())];d2=int(np.argmax(al));mz=near(tz+d2,fz,ts,fs_);print('sung stars',len(tz),'most on library stars',mz.sum(),'at',d2)
    inl=(so==NLIB)&(off==O);pin=np.unique(qi[inl])
    np.savez('data/stars.npz',t=t,f=f,a=a,P=P,h=h,ts=ts,fs=fs_,as_=as_,m=m,O=O,ho=off[so==NLIB],tot=tot,best=best,pin=pin,tz=tz,fz=fz,az=az,d2=d2,mz=mz,qs=so,qi=qi)
    json.dump(dict(gain=float(g),inline=int(cn.max()),wrong=int(best[:-1].max()),nhit=int((tot[:-1]>0).sum()),sung=int(b2[-1]),n=len(t)),open('data/num.json','w'))
if 'clef' in k:
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    F_=TTFont('fonts/noto-music.ttf');gs=F_.getGlyphSet();p=DecomposingRecordingPen(gs);gs[F_.getBestCmap()[0x1D11E]].draw(p);C_=[];c=[]
    for op,a in p.value:
        if op=='moveTo':c=[np.array(a[0],float)]
        elif op=='lineTo':c+=[c[-1]+(np.array(a[0])-c[-1])*u for u in np.linspace(0,1,12)[1:]]
        elif op=='curveTo':p0,(p1,p2,p3)=c[-1],map(np.array,a);c+=[(1-u)**3*p0+3*(1-u)**2*u*p1+3*(1-u)*u*u*p2+u**3*p3 for u in np.linspace(0,1,16)[1:]]
        elif op=='qCurveTo':
            pts=[np.array(q,float) for q in a];p0=c[-1]
            for i in range(len(pts)-1):p1=pts[i];p2=pts[i+1] if i==len(pts)-2 else (pts[i]+pts[i+1])/2;c+=[(1-u)**2*p0+2*(1-u)*u*p1+u*u*p2 for u in np.linspace(0,1,14)[1:]];p0=p2
        elif op=='closePath':c.append(c[0]);C_.append(np.array(c))
    L=lambda c:np.linalg.norm(np.diff(c,axis=0),axis=1).sum();C_.sort(key=L,reverse=True);print('contours',[round(L(c)) for c in C_]);M=C_[0];hop=np.zeros(len(M),bool)
    for c in C_[1:]:
        d=np.linalg.norm(M[:,None]-c[None],axis=2);i,j=np.unravel_index(d.argmin(),d.shape);b=M[i]+(c[j]-M[i])*np.linspace(0,1,8)[:,None];lp=np.concatenate([b,c[j:],c[1:j+1],b[::-1]]);hp=np.r_[np.ones(8),np.zeros(len(lp)-16),np.ones(8)]>0;M=np.concatenate([M[:i+1],lp,M[i+1:]]);hop=np.concatenate([hop[:i+1],hp,hop[i+1:]])
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(M,axis=0),axis=1))];s+=np.arange(len(s))*1e-9;u=np.linspace(0,s[-1],4096,endpoint=False);z=np.interp(u,s,M[:,0])+1j*np.interp(u,s,M[:,1]);z-=z.mean();z/=(z.imag.max()-z.imag.min())/2;np.savez('data/clef.npz',z=z,hop=np.interp(u,s,hop.astype(float)))
if 'photo' in k:
    from PIL import Image
    im=np.array(Image.open('data/photo.png').convert('YCbCr')).astype(float)[:1080];H_,W_=im.shape[:2];D=[dctn(im[...,i],norm='ortho') for i in range(3)];N=H_*W_
    al=np.sort(np.abs(np.stack(D)).ravel())[::-1];out=[]
    for fr in(9,60,400,3000,.01,.04):
        n=int(fr if fr>=1 else fr*N*3);th=al[n-1];r=np.stack([idctn(np.where(np.abs(d)>=th,d,0),norm='ortho') for d in D],-1);rgb=np.array(Image.fromarray(np.clip(r,0,255).round().astype('u1'),'YCbCr').convert('RGB'));o=np.array(Image.open('data/photo.png').convert('RGB'))[:1080];print(n,n/N/3,'PSNR',10*np.log10(255**2/((rgb.astype(float)-o)**2).mean()));out.append(rgb)
    np.save('data/photo_w.npy',np.stack(out))
    y=D[0].copy();y[0,0]=0;ix=np.argsort(-np.abs(y).ravel())[:12];np.save('data/photo_c.npy',np.array([(i//W_,i%W_,y.ravel()[i]) for i in ix]));print(np.load('data/photo_c.npy'))
