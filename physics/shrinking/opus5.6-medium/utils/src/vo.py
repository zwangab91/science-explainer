import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","Look at the tip of your finger. Now imagine shrinking. Ten times smaller. Then ten times smaller again. And again. And you never stop.",.8),
("a2","Would you ever reach the bottom?",5.6),
("b1","You could not really do it. You are built from atoms, and atoms don't come in smaller sizes. So let's send a camera instead, straight down, with everything at its true size.",.6),
("b2","The ladder on the left keeps count. Each rung down means ten times smaller.",1.0),
("c1","Two rungs. The ridges of your fingerprint, about half a millimeter apart. Those little pits are pores, where the sweat comes out.",.9),
("c2","Three rungs. And everything you see here is dead. The surface of your skin is a wall of flat, empty cells, flaking away all day long. To find something alive, we have to go down through it.",2.6),
("d1","Here. A living skin cell, about a hundredth of a millimeter across. And in the middle, its nucleus, where it keeps your DNA.",1.0),
("d2","Around the fifth rung, something ends. Ordinary seeing. Waves of visible light are about half a micrometer long, and they can't pick out things much smaller than that.",.8),
("d3","So from here down, the shapes and sizes come from other tools. X-rays, electrons, particle colliders. The colors are invented.",1.0),
("e1","This is your DNA, wound around spools of protein. There are about two meters of it, folded into this one cell.",.9),
("e2","Closer. The double helix. It is two nanometers wide. And look, it is bumpy. Every bump is an atom.",1.0),
("f1","Pick one. A carbon atom, nine rungs down. It has no surface. What looked solid is a cloud of electrons, dense in the middle, and fading away at the edges.",.8),
("f2","So let's go in.",2.4),
("f3","Ten times smaller. Nothing.",1.6),
("f4","Ten times smaller again. Still nothing, but a thin haze of electrons.",1.4),
("f5","I'm not skipping anything. This is what the inside of an atom is like. And your finger is made of this.",2.2),
("g1","There. The nucleus. Six protons and six neutrons. It holds more than ninety-nine point nine percent of the atom's mass, and it is tens of thousands of times narrower than the atom.",.9),
("g2","Now choose one proton. Inside it are three quarks. But add up the masses of those three, and you get only about one percent of the proton. The rest is energy. The energy of quarks in motion, and of the field that holds them together.",1.0),
("h1","So pick one quark. And keep going.",3.4),
("h2","It doesn't get any bigger. However closely we have looked, a quark has shown no size, and no parts. If it were even one thousandth as wide as a proton, our colliders would have noticed.",.9),
("h3","Maybe it really is a point. Maybe it is made of something smaller still. Nobody knows. After about eighteen rungs, this is as far down as any experiment has seen.",1.3),
("i1","But it is not the end of the ladder.",3.2),
("i2","To see smaller things, you have to hit them with more energy. Down here, another sixteen rungs below, one single particle would need as much energy as a full tank of gasoline.",.9),
("i3","Pack that much energy into so small a spot, and our best theories suggest it collapses into a black hole. The harder you look, the more it hides.",1.3),
("i4","This is called the Planck length. Here, gravity and quantum physics both matter at once, and we have no tested theory that can handle both. Below it, the word smaller may not even mean anything.",1.5),
("j1","So, would you ever reach the bottom? We have been down about eighteen rungs, and found no floor. The next sixteen are dark.",1.0),
("j2","And all of it, the quarks, the empty space, and whatever lies beneath, is right here. At the tip of your finger.",5.5),
]
PH={}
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
            k=k or Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin")
            a,_=k.create(ph,voice="af_heart",speed=.96,is_phonemes=True);np.save(cf,a)
        nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
        g=gap if i==len(ss)-1 else .34
        if id=='a1' : g=max(g,.42)
        if id=='i3' and i==len(ss)-1: g=219.938-(t+len(a)/sr)
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph))
        out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"],'|',c['ph'] if any(x in c['text'] for x in('Planck','DNA','quark','X-ray','live','spool','wound'))else '')
print(len(w)/sr)
