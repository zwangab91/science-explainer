import subprocess,json,re,numpy as np,soundfile as sf,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;m,_=sf.read('cache/mix.wav');n=int(3*SR);r=np.random.default_rng(2)
x=np.arange(int(5.5*SR))/SR;p=np.zeros((len(x),2))
for k in(38,50,57,62,66,69):
    for c in(0,1):
        f=440*2**((k-69)/12)*(1+r.uniform(-.003,.003));p[:,c]+=sum(np.sin(2*np.pi*f*h*x+r.uniform(0,6))/h**1.6 for h in range(1,6))
p*=(np.clip(x/1.1,0,1)*np.clip((5.5-x)/2.8,0,1)**1.4)[:,None]*.018
for t,k in((.35,81),(.75,86),(1.15,90)):
    i=int(t*SR);y=x[:len(x)-i];b=np.sin(2*np.pi*440*2**((k-69)/12)*y)*np.exp(-y*1.7)*np.clip(y/.005,0,1)*.03;p[i:,0]+=b*(1.2 if k!=86 else .7);p[i:,1]+=b*(.7 if k!=86 else 1.2)
o=np.zeros((n+len(m),2));o[n:]=m;o[:len(p)]+=p;sf.write('cache/full.wav',o,SR,subtype='FLOAT')
f='loudnorm=I=-15:TP=-1.2:LRA=11'
e=subprocess.run(['ffmpeg','-hide_banner','-i','cache/full.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(e[e.rindex('{'):]);f+=f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
open('cache/list.txt','w').write("file 'title.mp4'\n"+''.join(f"file 'seg/{k:03d}.mp4'\n" for k in range(57)))
s=open('out/electron.srt').read()
def sh(q): h,mi,se,ms=map(int,re.split('[:,]',q[0]));t=((h*60+mi)*60+se)*1000+ms+3000;return '%02d:%02d:%02d,%03d'%(t//3600000,t//60000%60,t//1000%60,t%1000)
open('out/final.srt','w').write(re.sub(r'\d\d:\d\d:\d\d,\d\d\d',sh,s))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','cache/list.txt','-i','cache/full.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f+',aresample=48000','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest','out/final.mp4'],check=True)
