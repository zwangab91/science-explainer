# Records the narration from script.txt and writes a/vo.wav and cues.json.
#   python tts.py eleven <voice id>     ElevenLabs (the film's voice; needs a key, see BUILD.md)
#   python tts.py kokoro af_heart       free stand-in, for timing previews only
# script.txt: id|gap|text. gap = silence before the line, in seconds. "+" = the same take as the line before,
# so that the melody carries on. ">" = a take of its own, set into the pause before the next line (">+" continues it).
# {-} = recorded, but left out of the film up to the end of the line (a later correction that keeps the rest of the take).
# {~.9} = the piece after it is played a little slower (x 0.9), on top of the take's own pace.
# {1.5} = a silence of 1.5 s. {#name} = a mark the animation can use.
import subprocess,json,re,sys,os,hashlib,numpy as np,soundfile as sf
ENG,V=sys.argv[1:3];SR=24000;os.makedirs('a',exist_ok=True);os.makedirs('tc',exist_ok=True)
TITLE=(1.7,4.0,.3)   # after the hook: held picture, title card (moved to the front), a breath
# pace by difficulty: (tempo, factor on the pauses inside the take), by the id of the take's first line.
# Eleven v4 has no speed setting, so the recording itself is slowed by a few percent at the same pitch.
SLOW=(.9,1.35);HARD=(.93,1.25);MID=(.965,1.1)
PACE=dict(c1=HARD,c4=SLOW,k1=(.855,1.3),c6=HARD,d1=HARD,a1=HARD,q1=MID,g3=HARD,m1=HARD,n1=HARD,n3=HARD,n4=HARD,i1=HARD,x4=HARD,h1=MID,p1=MID,f1=MID,g1=MID,j1=HARD,v1=MID,r2=MID)
takes=[];INS={};pend=None   # INS: take number -> {line id: the take set in before that line}
for l in open('script.txt'):
    i,g,s=l.rstrip('\n').split('|')
    if g.startswith('>'):
        if g[1]!='+':pend=[]
        pend.append((i,float(g[1:]),s.strip()));continue
    new=not g.startswith('+');gap=sum(TITLE) if g=='title' else float(g)
    if new:takes.append([])
    takes[-1].append((i,gap,s.strip()))
    if pend:INS.setdefault(len(takes)-1,{})[i]=pend;pend=None
slow={}   # first position of a piece -> its own extra tempo
drop={}   # first position of a left-out part -> line id
# a take becomes one plain text; brk = silences, mk = marks, st = line starts, all as positions in that text
def flat(take):
    T='';brk={};mk={};st=[];drop.clear();slow.clear()
    for n,(i,gap,s) in enumerate(take):
        if n:T+=' '
        st.append((i,len(T)));
        if n:brk[len(T)]=gap
        for p in re.split(r'(\{[^}]*\})',s):
            if p.startswith('{#'):mk[p[2:-1]]=len(T)
            elif p.startswith('{~'):slow[len(T)]=float(p[2:-1]);brk.setdefault(len(T),0) if T else 0
            elif p=='{-}':drop[len(T)]=i;brk[len(T)]=0
            elif p.startswith('{'):brk[len(T)]=float(p[1:-1])
            else:
                if T.endswith(' ') or not T:p=p.lstrip()
                T+=p
        T=T.rstrip()
    return T,brk,mk,st
def trim(x,a=.008):
    e=np.where(np.abs(x)>a)[0];return max(0,e[0]-int(.0125*SR)),min(len(x),e[-1]+int(.07*SR))
def kokoro(T,brk):   # returns pieces: (first char, audio, start time of every char)
    global K
    try:K
    except NameError:
        from kokoro_onnx import Kokoro;K=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin')
    c=[0]+sorted(brk)+[len(T)];out=[]
    for a,b in zip(c,c[1:]):
        q=T[a:b].strip()
        if not q:continue
        p='takes/'+hashlib.md5((V+q).encode()).hexdigest()+'.npy'
        if not os.path.exists(p):np.save(p,K.create(q,voice=V,speed=.97,lang='en-us')[0])
        x=np.load(p);i,j=trim(x);x=x[i:j];d=len(x)/SR-.08;out.append((a,x,[.0125+d*k/len(q) for k in range(b-a+1)]))
    return out
def eleven(T,brk,tempo=1):
    import base64,subprocess
    cfg=json.load(open('voice.json'));h=hashlib.md5((V+T+json.dumps(cfg,sort_keys=True)).encode()).hexdigest();p='takes/'+h
    if not os.path.exists(p+'.json'):
        import requests
        r=requests.post(f'https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128',headers={'xi-api-key':os.environ.get('ELEVENLABS_API_KEY','x')},json=dict(text=cfg.get('prefix','')+T,**cfg['body']),timeout=300)
        if r.status_code!=200:sys.exit(r.text[:600])
        r=r.json();open(p+'.mp3','wb').write(base64.b64decode(r['audio_base64']));json.dump(r['alignment'],open(p+'.json','w'))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p+'.mp3',*(['-af',f'rubberband=tempo={tempo}:pitchq=quality'] if tempo!=1 else []),'-ac','1','-ar',str(SR),p+'.wav'],check=True);x,_=sf.read(p+'.wav');A=json.load(open(p+'.json'))
    o=len(cfg.get('prefix',''));ch=''.join(A['characters'])[o:];assert ch==T,('the returned text differs',ch[:80],T[:80])
    t0=[v/tempo for v in A['character_start_times_seconds'][o:]];t1=[v/tempo for v in A['character_end_times_seconds'][o:]];c=[0]+sorted(brk)+[len(T)];out=[]
    # cut between two pieces: the middle of the longest quiet stretch near the boundary (the reported times can be
    # early or late by a tenth of a second, and a cut inside a word leaves a click)
    h=int(.005*SR);e=np.sqrt(np.convolve(np.mean(x[:len(x)//h*h].reshape(-1,h)**2,1),np.ones(3)/3,'same'));cuts={0:max(0,t0[0]-.05),len(T):len(x)/SR}
    for b in c[1:-1]:
        n=b-1
        while not T[n].isalnum():n-=1
        lo,hi=t0[n]+.02,min(t0[b]+.2,t1[min(b+2,len(T)-1)]+.05);w=e[int(lo*SR/h):int(hi*SR/h)+1];q=w<.004;best=(0,0);k=0
        for i,v in enumerate(list(q)+[False]):
            if v:k+=1
            else:
                if k>best[0]:best=(k,i-k/2)
                k=0
        if best[0]<6:print('no clear silence before:',T[b:b+40],'| ms',best[0]*5);best=(1,float(np.argmin(w)))
        cuts[b]=lo+best[1]*h/SR
    for a,b in zip(c,c[1:]):
        if not T[a:b].strip():continue
        lo,hi=cuts[a],cuts[b];y=x[int(lo*SR):int(hi*SR)];i,j=trim(y);off=lo+i/SR;out.append((a,y[i:j],[min((j-i)/SR,max(0,t-off)) for t in t0[a:b]]+[(j-i)/SR]))
    return out
t=0;full=[];L=[];M={}
def add(x):
    global t;full.append(x);t+=len(x)/SR
def emit(take,ins={}):
    T,brk,mk,st=flat(take);dr=dict(drop);sl=dict(slow);ins={dict(st)[i]:q for i,q in ins.items()};tp,pf=PACE.get(take[0][0],(1,1)) if ENG=='eleven' else (1,1);brk={k:(v*pf if v<4 and v>=.4 else v) for k,v in brk.items()};add(np.zeros(int(take[0][1]*SR)));at={};end={}
    for a,x,ct in (eleven(T,brk,tp) if ENG=='eleven' else kokoro(T,brk)):
        if a in ins:emit(ins[a])
        if a in dr:continue
        if a and a in brk:add(np.zeros(int(brk[a]*SR)))
        if a in sl:
            sf.write('a/_p.wav',x,SR);subprocess.run(['ffmpeg','-y','-loglevel','error','-i','a/_p.wav','-af',f'rubberband=tempo={sl[a]}:pitchq=quality','-ar',str(SR),'a/_q.wav'],check=True);x,_=sf.read('a/_q.wav');ct=[v/sl[a] for v in ct]
        x=x*np.minimum(1,np.arange(len(x))[::-1]/900)
        for k in range(len(ct)):at.setdefault(a+k,t+ct[k])
        at[a]=t+ct[0];add(x);end[a+len(ct)-1]=t-.05
    for m,p in mk.items():M[m]=round(at[p],3)
    for n,(i,p) in enumerate(st):
        q=st[n+1][1] if n+1<len(st) else len(T);q=min([d for d,v in dr.items() if v==i]+[q]);s=T[p:q];cs=[0]+[m.end() for m in re.finditer(r'(?<=[.?!])\s+',s.rstrip())]
        E_=max(v for k,v in end.items() if k<=q and k>p)
        # the line may end inside a piece only if no silence follows it, which the format does not allow
        L.append(dict(id=i,t=round(at[p],3),e=round(E_,3),s=[round(at[p+c],3) for c in cs],text=[s[a:b].strip() for a,b in zip(cs,cs[1:]+[None])]))
for n,take in enumerate(takes):emit(take,INS.get(n,{}))
L.sort(key=lambda l:l['t'])
add(np.zeros(5*SR));sf.write('a/vo.wav',np.concatenate(full),SR)
h5=next(l for l in L if l['id']=='h5')['e'];ca=int(np.ceil((h5+TITLE[0])*30))
json.dump(dict(lines=L,marks=M,cut=[ca,ca+round(TITLE[1]*30)],dur=round(t,2)),open('cues.json','w'),indent=0)
W=sum(len(x.split()) for l in L for x in l['text'])
print('words',W,'length',round(t,1),'s')
for l in L:
    w=sum(len(x.split()) for x in l['text']);print(l['id'],l['t'],l['e'],round(w/(l['e']-l['t'])*60),end=' | ')
