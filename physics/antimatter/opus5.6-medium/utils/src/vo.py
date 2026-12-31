import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","This banana is making antimatter.",4.6),
("a2","Not much. But every few hours, one of its potassium atoms breaks down, and shoots out a single particle of antimatter. It travels barely a millimeter, meets a piece of ordinary matter, and both are gone, in a flash of invisible light.",.8),
("a3","Your body does it too. Once or twice a minute.",1.3),
("b1","So what is it? Take an electron. It has a twin, with exactly the same mass, but the opposite charge. The twin is called the positron. That's antimatter.",.9),
("b2","And here's the strange part. Nobody went looking and found it. It fell out of an equation.",1.0),
("c1","Cambridge, 1928. Paul Dirac writes one equation for the electron that obeys both quantum physics and Einstein's relativity. It works beautifully. But it gives him too many answers.",.7),
("c2","You've met this problem at school. A square room covers nine square meters. How long is each side? Three. But minus three works too. Minus three, times minus three, is also nine. You just throw that answer away, because no room is minus three meters long.",.8),
("c3","Einstein's energy formula has a square in it too. So for every electron with positive energy, the math offers another with negative energy.",.6),
("c4","And this one, Dirac can't throw away.",.8),
("d1","Because electrons fall to lower energy whenever they can, giving off light on the way. If there were empty steps below zero, every electron would tumble down them, forever. No atoms. No you.",.8),
("d2","So Dirac makes a wild guess. What if those steps are already full? Packed with electrons that we never notice, because they're everywhere.",.8),
("e1","Now, knock one out. It leaves a hole. And watch what the hole does. Push the electrons to the left, and the hole moves to the right. Exactly as if it were a particle with a positive charge.",.9),
("e2","At first, Dirac hoped the hole was a proton. But the mass had to match the electron. So in 1931, he said it plainly. This would be a new kind of particle, unknown to experimental physics. An anti-electron.",1.1),
("f1","A year later, in California, Carl Anderson isn't looking for it at all. He's photographing cosmic rays, particles from space, as they fly through a chamber of mist. Each one leaves a thin white trail.",.6),
("f2","A magnet bends the trails. Falling electrons curve one way. Falling positive particles curve the other. And in August 1932, he gets this.",1.6),
("f3","So which is it? An electron, coming down? Or something positive, going up?",.7),
("f4","Anderson had set a trap. A plate of lead, across the middle. Crossing it costs energy, and a particle with less energy bends more. Look. The bend is tighter on top. So it crossed from the bottom to the top. It was going up. It was positive.",.8),
("f5","Then maybe a proton? No. A proton that bends this much would stop within about half a centimeter. This trail goes on ten times farther.",.7),
("f6","It was an electron, with its charge flipped. The answer you throw away was real.",1.4),
("g1","And when a positron meets an electron, both disappear. All of their mass becomes gamma rays, usually two of them, flying off in opposite directions.",.8),
("g2","Hospitals use that every day. In a PET scan, you're given a sugar that sends out positrons. Hungry cells, like many tumors, soak it up. Each pair of gamma rays marks a line. Collect millions of lines, and you can see where they came from.",1.0),
("h1","CERN has made whole atoms of antihydrogen. They absorb the same colors of light as hydrogen, as precisely as anyone has checked. And when you drop them, they fall down.",.8),
("i1","So, as far as we know, an anti-banana would look just like a banana. Only, don't touch it. Together, they would release as much energy as a five megaton bomb.",.8),
("i2","Luckily, nobody can make one. All the antiprotons CERN can make in a year would light one bulb for a few seconds.",.9),
("j1","We no longer need Dirac's hidden steps. But his two answers are still there. Put quantum physics and relativity together, and matter has to come with antimatter.",.9),
("j2","An equation had two answers. One was the world we know. Dirac took the other one seriously. And it was sitting in the fruit bowl all along.",4.6),
]
PH={}
# corrected lines: length in samples of the slot (voice + pause) of the first recording, so that everything after them stays in place
SLOT={('h1',0):77100,('i2',1):130766}
T=Tokenizer();k=None
sr=24000;t=2.2;out=[np.zeros(int(t*sr))];cues=[]
for id,tx,gap in L:
    ss=re.split(r'(?<=[.?!]) ',tx)
    for i,p in enumerate(ss):
        ph=T.phonemize(p,"en-us")
        for a_,b_ in PH.items(): ph=ph.replace(a_,b_)
        cf='cache/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
        if os.path.exists(cf): a=np.load(cf)
        else:
            k=k or Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
            a,_=k.create(ph,voice="af_heart",speed=1.0,is_phonemes=True);np.save(cf,a)
        nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
        g=gap if i==len(ss)-1 else .34
        if id=='a1' : g=max(g,.42)
        if (id,i) in SLOT: g=SLOT[id,i]/sr-len(a)/sr+.5/sr; assert g>.2,(id,i,g)
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph))
        out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"],'|',c['ph'] if any(x in c['text'] for x in('Planck','DNA','quark','X-ray','live','spool','wound'))else '')
print(len(w)/sr)
