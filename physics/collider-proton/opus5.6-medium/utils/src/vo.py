import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","You are a proton. And straight ahead, another proton is coming at you, at almost the speed of light.",.7),
("a2","What does it look like?",.8),
("a3","Physics books often draw it as a pancake, squashed flat by its own speed.",.9),
("a4","The books are right. And yet, you would never see a pancake.",5.6),
("b1","This is where you live. The Large Hadron Collider: a ring, twenty-seven kilometers around, buried under the border of France and Switzerland.",.8),
("b2","At full power, you are very nearly as fast as light. Race a flash of light for one second. It gets most of the way to the Moon.",.7),
("b3","And you are three meters behind.",1.5),
("b4","At that speed, distance and time are not what they were. The lab says each lap is twenty-seven kilometers. By your own clock, you cover less than four meters. Once around a hula hoop.",.9),
("b5","And a ten hour shift in the machine? For you, it lasts five seconds.",1.3),
("c1","Now, look ahead. You are inside a steel pipe, near absolute zero. To human eyes, it would be pitch black.",.7),
("c2","But speed does two things to light. It crowds the whole view toward the point you are heading for. And it turns faint heat into brilliant light.",1.1),
("c3","So the entire tunnel, ahead of you, beside you, almost everything behind you, shrinks into one blazing point.",.8),
("c4","Around most of the ring, the walls are within twenty degrees of absolute zero. Yet to you, they would glow like something up to fifty times hotter than the surface of the Sun.",0.2180),
("c5","And everywhere else, there is only darkness.",1.6),
("d1","Out of that point comes the other proton. So, is it a pancake?",.7),
("d2","If you measure it, yes. Measuring means marking where its front and its back are, at the same instant. Do that, and it is a hundred million times thinner than it is wide.",.7),
("d3","Blow it up to the width of the Earth, and it would be about as thick as a brick is long... no: twelve centimeters.",1.2),
("d4","But seeing is not measuring. You see light that arrives together. And light from the far side has farther to go, so it had to leave earlier, when the proton was still farther back.",.7),
("d5","That delay stretches the picture. And it stretches it by exactly enough to undo the squash.",.9),
("d6","So a ball, at any speed, still looks round. It only seems to turn. Roger Penrose and James Terrell worked this out in nineteen fifty-nine. In twenty twenty-five, a team in Vienna recreated it with laser pulses, and a very fast camera.",.9),
("d7","So what would you see? A tiny, round dot. Then, almost at the same moment as its light, the proton itself.",1.2),
("e1","And it is not a solid ball. Inside are three main quarks, in a storm of gluons, the particles that hold quarks together. The main quarks are squeezed into the pancake. The slowest gluons are not. They stay a soft haze around it.",.8),
("e2","To you, its time runs a hundred million times slow. So the storm is frozen. You meet a single snapshot.",1.0),
("e3","Usually, you don't meet it at all. You travel in a bunch of more than a hundred billion protons. Another hundred billion come the other way. And each time, only about sixty pairs collide.",.7),
("e4","You fly through that crowd billions of times. And then, once...",2.6),
("f1","One gluon from you meets one gluon from it.",1.6),
("f2","And the energy of all that motion turns into matter. Dozens of new particles, that did not exist a moment ago.",.9),
("f3","About once in a billion collisions, one of them is a Higgs boson.",.9),
("f4","And you? You are gone. Your quarks fly off, inside other particles.",1.4),
("g1","So, if a friend asks what it is like to be a proton in a collider:",.5),
("g2","Your world is a hoop, and your day is five seconds. All you can see is one bright point ahead.",.6),
("g3","What comes out of it measures flat, but looks round. And when you meet, motion becomes matter.",6.5),
]
L=[(a,b.replace("it would be about as thick as a brick is long... no: twelve centimeters.","it would be only twelve centimeters thick.") if a=="d3" else b,c) for a,b,c in L]
PH={'pɛnɹˈoʊz':'pˈɛnɹoʊz'}
if __name__=='__main__':
    T=Tokenizer();k=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin")
    sr=24000;t=2.6;out=[np.zeros(int(t*sr))];cues=[]
    for id,tx,gap in L:
        S=re.split(r'(?<=[.?!:]) ',tx)
        for i,p in enumerate(S):
            ph=T.phonemize(p,"en-us")
            for a_,b_ in PH.items(): ph=ph.replace(a_,b_)
            cf='cache/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
            if os.path.exists(cf): a=np.load(cf)
            else: a,_=k.create(ph,voice="af_heart",speed=.95,is_phonemes=True);np.save(cf,a)
            nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
            g=gap if i==len(S)-1 else .34
            cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph))
            out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
    w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
    json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
    for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"][:60],c['ph'] if any(x in c['text'] for x in('Terrell','gluon','Hadron','Higgs','close'))else '')
    print(len(w)/sr)
