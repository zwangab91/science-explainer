import json,numpy as np,soundfile as sf,re
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","This coil is a magnet. When it's on, its field stays locked inside.",.7),
("a2","An electron goes past, on the outside. There is no field out here. Nothing pushes it. Nothing pulls it.",.8),
("a3","So the magnet should make no difference.",.9),
("a4","But switch it on, and watch where the electrons land.",3.6),
("a5","The field never touched them. So how did they know?",1.6),
("b1","First, how do you lock up a magnetic field? An ordinary magnet can't. Its field spills out, and every compass nearby feels it.",.9),
("b2","So wind a wire into a coil, and run a current through it. Then make the coil longer. And longer. Outside, the field fades away. Inside, it stays strong.",1.0),
("b3","The compasses swing back to north. As far as they can tell, there is no magnet here.",1.3),
("c1","Now, the electrons. Fire them one at a time at a wall with two openings.",.9),
("c2","Each one lands as a single dot. But thousands of dots build up stripes.",1.4),
("c3","That is because an electron travels as a wave. The wave goes through both openings, and the two halves meet on the far side.",.6),
("c4","Where crest meets crest, electrons land. Where crest meets trough, they don't.",1.3),
("d1","Here is the trick. Hide the coil just behind the wall, between the openings. The wave passes on both sides of it, but never gets in.",.9),
("d2","Magnet off.",1.3),
("d3","Magnet on. The stripes slide sideways.",2.2),
("d4","And look closely. The patch of light, as a whole, stays where it was. A push would have moved all of it. Here, only the stripes inside it move.",1.0),
("d5","Turn the magnet up, and they keep sliding, until each stripe sits exactly where its neighbor used to be. And the pattern looks as if the magnet were off.",1.8),
("e1","So what is reaching the electron? Not the field. But physicists also use a second quantity, to calculate fields. It is called the potential. And it does not stop at the coil. It swirls around the outside, even where the field is zero.",.8),
("e2","For generations, it was treated as a mathematical tool. Handy, but not real.",1.1),
("e3","Now picture each half of the wave carrying a little arrow. It turns as the wave travels, like the hand of a clock. Pointing up is a crest. Pointing down is a trough.",.8),
("e4","With the magnet off, both arrows reach the middle of the screen in step.",1.2),
("e5","Switch it on. One way around the coil, the arrow gets turned a little extra. The other way, a little less. So when they meet, they no longer agree.",.8),
("e6","A crest now meets a trough, where crests used to meet. And the stripes have to move.",1.5),
("f1","But how can going around something matter, if there is nothing along the way? Try it with paper.",.7),
("f2","Cut out a wedge, and close the gap. You get a cone. But away from the tip, it is still just flat paper, gently rolled.",.9),
("f3","Now send two ants around the tip, one on each side. Each carries an arrow, and never turns it.",1.6),
("f4","And yet, when they meet, their arrows disagree. By exactly the angle of the wedge you cut out.",1.0),
("f5","Neither ant touched the tip. But between them, they went all the way around it. In the same way, the electron's wave goes all the way around the magnet.",1.4),
("g1","Yakir Aharonov and David Bohm made this case in nineteen fifty-nine. Two others had published the idea ten years earlier, and hardly anyone noticed.",.7),
("g2","Experiments soon found the shift. But doubters had a fair point. Real magnets leak.",.9),
("g3","So, in nineteen eighty-six, Akira Tonomura's team in Japan made a magnet shaped like a ring, a few thousandths of a millimeter wide. They sealed it in a superconductor, to keep the field in. And coated that with copper, to keep the electrons out.",.9),
("g4","Then they sent an electron wave past it. Some went through the hole. Some went around the outside. If only the field mattered, the stripes would line up.",1.5),
("g5","They didn't. In the hole, every stripe sat halfway between the stripes outside.",2.0),
("h1","So what does it mean? Physicists still argue about that. Maybe the potential is real. Maybe the magnet acts at a distance. Maybe it is something subtler.",.9),
("h2","But the result is not in doubt. Where an electron can land is not decided only by the pushes it feels along the way.",1.3),
("h3","Nothing touched it. All it did was go around.",6.5),
]
PH={'tˌɑːnəmjˈʊɹɹəz':'tˌoʊnəmˈʊɹəz','ˈæhɐɹˌɑːnɑːv':'ˌɑːhəɹˈoʊnɔːv','jˈækɪɹ':'jɑːkˈɪɹ'}
T=Tokenizer();k=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin")
sr=24000;t=5.0;out=[np.zeros(int(t*sr))];cues=[]
for id,tx,gap in L:
    ss=re.split(r'(?<=[.?!]) ',tx)
    for i,p in enumerate(ss):
        ph=T.phonemize(p.replace("momentums","momenta") if 0 else p,"en-us")
        for a_,b_ in PH.items(): ph=ph.replace(a_,b_)
        import hashlib,os
        cf='cache/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
        if os.path.exists(cf): a=np.load(cf)
        else: a,_=k.create(ph,voice="af_heart",speed=.95,is_phonemes=True);np.save(cf,a)
        nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
        g=gap if i==len(ss)-1 else .36
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph))
        out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"],'|',c['ph'] if any(x in c['text'] for x in('Heisenberg','A.','Vienna','momentum'))else '')
print(len(w)/sr)
