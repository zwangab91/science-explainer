from kokoro_onnx import Kokoro
import soundfile as sf,json,numpy as np
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin')
J=json.load(open('timing.json'));C=J['cues'];v,sr=sf.read('voice.wav')
def syn(x,sp=1.0):
    p=k.tokenizer.phonemize(x,'en-us');a,_=k.create(p,voice='af_heart',speed=sp,is_phonemes=True);nz=np.where(abs(a)>.01)[0];return a[max(0,nz[0]-600):nz[-1]+2400],p
NEW={'a1':"On Earth Day, 1990, New York City closed Forty-second Street, a street that was always jammed.",
'a2':"Many predicted gridlock.",'a3':"Instead, traffic flow actually improved.",
'b1':"Let's build a toy city. Every morning, four thousand people drive from home to downtown.",
'd1':"Now the mayor gives the city a gift. A brand new shortcut, linking the two narrow bridges. It's so fast, we'll count it as zero minutes.",
'e3':"So losing a road can speed up a city. It's called Braess's paradox. It may be what happened in New York, though one day isn't proof.",
'f4':"In 1967, Sweden did exactly that. Early one Sunday morning, traffic across the country stopped, changed sides, and drove on.",
'g2':"If a striker always shoots left, the keeper's best reply is to dive that way.",
'g3':"So the only balance is a mix, tuned so that neither side can gain by changing it.",
'h3':"It isn't always fair. It isn't always good. It's just where nobody gains by moving alone."}
FIX=[('bɹˈeɪsᵻz','bɹˈaʊsᵻz')]
out=[];t=0;T=[];free=False
for i,c in enumerate(C):
    nx=C[i+1]['s'] if i+1<len(C) else J['dur'];slot=nx-c['s'];pause=nx-c['e'];x=c['text']
    old=v[int(c['s']*sr):int(c['e']*sr)]
    if c['id'] in NEW:
        x=NEW[c['id']];a,p=syn(x)
        if c['id']=='e3':
            print(p);import re
            p2=re.sub(r'bɹˈ\S+ pˈ',"bɹˈɛsᵻz pˈ",p);print(p2);a,_=k.create(p2,voice='af_heart',speed=1.0,is_phonemes=True)
            nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400]
        L=len(a)/sr
        if c['s']<C[[q['id'] for q in C].index('e3')]['s'] and L>slot-.15:a,_=syn(x,L/(slot-.2));L=len(a)/sr
        print(c['id'],'slot',round(slot,2),'old',round(c['e']-c['s'],2),'new',round(L,2))
        if c['s']>=153.8: slot=L+pause
        assert L<=slot
    else:a=old;L=len(a)/sr
    T.append(dict(id=c['id'],text=x,s=round(t,4),e=round(t+L,4)))
    n=round((t+slot)*sr)-round(t*sr);b=np.zeros(n);b[:len(a)]=a[:n];out.append(b);t+=slot
sf.write('voice2.wav',np.concatenate(out),sr);json.dump(dict(dur=t,cues=T),open('timing2.json','w'),indent=0);print(t)
print([ (a['id'],a['s'],b['s']) for a,b in zip(C,T) if abs(a['s']-b['s'])>.002][:2])
