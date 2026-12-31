# python finish.py labels : moves all labels 3.4 s later and adds the opening title;  python finish.py sound : same for the sound
import re,sys
D=3.4
def sh(m):
    h,mi,s=m.group(1).split(':');t=int(h)*3600+int(mi)*60+float(s)+D;return f"{int(t//3600)}:{int(t//60)%60:02d}:{t%60:05.2f}"
if sys.argv[1]=='labels':
    o=[]
    for l in open('out/o.ass'):
        if l.startswith('Dialogue'):
            if ',title,' in l:continue
            l=re.sub(r'(\d:\d\d:\d\d\.\d\d)',sh,l,count=2)
        o.append(l)
    o.append("Dialogue: 0,0:00:00.35,0:00:03.70,title,,0,0,0,,{\\an5\\pos(960,540)\\fad(800,600)\\fs104\\bord0}What if you were an atom?\n")
    open('out/o2.ass','w').writelines(o)
    def f(m):
        h,mi,s,ms=map(int,m.groups());t=h*3600+mi*60+s+ms/1000+D;return f"{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t%60):02d},{int(round(t%1*1000))%1000:03d}"
    open('out/captions2.srt','w').write(re.sub(r'(\d\d):(\d\d):(\d\d),(\d\d\d)',f,open('out/captions.srt').read()))
else:
    import numpy as np,soundfile as sf
    a,sr=sf.read('out/final.wav');n=int(D*sr);x=np.concatenate([np.zeros((n,2)),a]);d=6.5;t=np.arange(int(d*sr))/sr
    e=np.clip(t/1.6,0,1)**1.5*np.clip((d-t)/3,0,1)**1.5
    for c in(0,1):
        y=sum(g*np.sin(2*np.pi*440*2**((m-69)/12)*(1+(c-.5)*.0012)*t+m) for m,g in((38,.8),(50,.5),(57,.35),(62,.3),(66,.2),(69,.15)))*e
        b=np.clip(t-.6,0,None);y+=.35*np.sin(2*np.pi*880*b+c*.3)*np.exp(-b*1.3)*(t>.6)*np.clip(b/.006,0,1)*np.clip((d-t)/2,0,1)
        x[:len(t),c]+=y*.045
    sf.write('out/final2.wav',x,sr);print(abs(x).max())
