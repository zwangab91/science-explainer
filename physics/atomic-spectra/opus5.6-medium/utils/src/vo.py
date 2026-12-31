import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","This is a star. It is about two hundred and forty trillion kilometers away. Nobody has ever been there, and nobody has ever touched a piece of one.",.7),
("a2","In eighteen thirty-five, the philosopher Auguste Comte wrote that we would never be able to find out what the stars are made of.",.8),
("a3","It was a perfectly reasonable thing to say. And it was wrong. The answer was already here, written in the light.",2.0),
("b1","Start with the nearest star. Let a thin beam of sunlight pass through a glass prism, and it opens up into its colors.",1.0),
("b2","It looks smooth. But stretch it out, and look closer.",2.0),
("b3","It is full of gaps. Thousands of thin, dark lines. Exact colors where some of the sunlight is missing.",.8),
("b4","In eighteen fourteen, Joseph Fraunhofer began to map them. He counted more than five hundred. Nobody knew what they were.",1.1),
("c1","The first clue came from a flame. Sprinkle in a little salt, and it burns yellow.",1.0),
("c2","Now spread out that light. You don't get a rainbow. You get two thin yellow lines, side by side, and almost nothing else.",.7),
("c3","That is sodium, one of the two elements in salt. And sodium always gives this same pair.",.8),
("c4","Other elements give other lines. Hydrogen. Helium. Neon. Iron.",.9),
("c5","No two elements are alike. It is a bar code, written in color.",1.0),
("d1","Now hold the bar code of salt up against the light of the Sun.",1.6),
("d2","They match. There is sodium in the Sun.",.8),
("d3","Gustav Kirchhoff worked that out in eighteen fifty-nine. Comte had been dead for just two years.",1.3),
("e1","But why would an atom have a bar code? Look inside the simplest one, hydrogen. One electron, held by one proton.",.7),
("e2","That electron can't have just any energy. Think of a staircase. You can stand on this step, or on that one. But never in between.",.8),
("e3","When the electron drops to a lower step, the atom gives off the lost energy as a flash of light. And the size of the drop sets the color.",.6),
("e4","A small drop: red.",.9),
("e5","A bigger drop: blue-green.",.9),
("e6","Bigger still: violet.",1.0),
("e7","Only certain steps. So only certain drops. So only certain colors.",1.1),
("f1","Why steps at all? Because an electron in an atom behaves like a wave. And a trapped wave is like a guitar string. It can ring in one loop, or two, or three. But never two and a half.",.8),
("f2","Every element has its own nucleus, and its own number of electrons. So every element has its own staircase.",1.2),
("g1","Then why are the Sun's lines dark? Run the staircase backwards.",.6),
("g2","Light of exactly the right color can lift an electron up a step. The atom swallows it. Every other color sails past.",.9),
("g3","Deep down, the Sun shines in every color. On its way out, that light crosses a layer of cooler gas. And each kind of atom takes out its own colors.",.7),
("g4","But don't the atoms give that light back? Yes. But they send it in every direction, even back into the Sun. So less of that color ever reaches you. And you see a dark line.",1.3),
("h1","So now we could read. And in eighteen sixty-eight, astronomers found a word that nobody knew. A yellow line, at the edge of the Sun. Close to sodium's pair, but not the same.",.8),
("h2","It matched nothing on Earth. So they named it after the Greek word for the Sun, helios. Helium.",.7),
("h3","It was twenty-seven years before anyone held some in a bottle.",1.1),
("i1","Then, in nineteen twenty-five, Cecilia Payne worked out how to turn the lines into amounts. Her numbers said that stars are almost all hydrogen.",.7),
("i2","A leading astronomer told her that was clearly impossible. She was right.",1.1),
("i3","Here is the modern count. Take a thousand atoms from the Sun. About nine hundred and twenty are hydrogen. Nearly eighty are helium. And everything else, all the iron, the oxygen, the carbon, is about one.",1.5),
("j1","So, your turn. Remember that first star? This is its light.",.9),
("j2","Look at the dark lines. One red. One blue-green. Then violet, and violet. You have seen these before.",2.2),
("j3","Hydrogen.",1.6),
("k1","Every element has its own staircase. Every drop is one color. And the colors spell out its name.",.8),
("k2","Nobody has ever been to a star. We didn't have to go. They have been telling us what they are made of, all along.",6.5),
]
T=Tokenizer();k=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin")
FIX={'Comte':'kˈOnt','Fraunhofer':'fɹˈWnhˌOfəɹ','Kirchhoff':'kˈɪɹkhˌɔf'}
sr=24000;t=5.4;out=[np.zeros(int(t*sr))];cues=[]
for id,tx,gap in L:
    ss=re.split(r'(?<=[.?!]) ',tx)
    for i,p in enumerate(ss):
        ph=T.phonemize(p,"en-us")
        for w,f in FIX.items():
            if w in p: ph=ph.replace(T.phonemize(w,"en-us"),f)
        cf='cache/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
        if os.path.exists(cf): a=np.load(cf)
        else: a,_=k.create(ph,voice="af_heart",speed=.98,is_phonemes=True);np.save(cf,a)
        nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1500]
        g=gap if i==len(ss)-1 else .30
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph))
        out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"],'|',c['ph'] if any(x in c['text'] for x in FIX) else '')
print(len(w)/sr)
