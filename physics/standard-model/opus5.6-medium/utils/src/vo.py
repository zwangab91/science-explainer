import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","Look at this apple. Its skin, its seeds, the table under it, and the hand that will pick it up, are all built from just three kinds of particle.",.7),
("a2","But nature has seventeen in all. So what are the other fourteen for?",4.2),
("b1","Let's fill this case, one piece at a time. Start with the apple, and look closer. And closer. All the way down to a single atom.",1.6),
("b2","Around the outside is a cloud of electrons. That's our first piece. And in the middle, tiny and heavy, is the nucleus. In there, we find two kinds of quark. Up quarks, and down quarks.",.8),
("b3","Two ups and a down make a proton. Two downs and an up make a neutron. Pack those together, add electrons, and you have an atom.",1.0),
("b4","Change the numbers, and you change the atom. Carbon. Iron. Gold. Apples, oceans, people. Three pieces, in different amounts.",1.2),
("c1","But something has to hold them together. Quarks are bound by the gluon, carrier of the strongest force we know. And electrons are held by the electric force. Its carrier is an old friend. The photon. Light itself.",1.1),
("d1","Now look up. The Sun shines by pressing protons together to build bigger nuclei. But two protons alone won't stick. One of them has to become a neutron. An up quark has to turn into a down.",.7),
("d2","Only one force can do that. The weak force, and its carrier, the W. For an instant, a W appears, and the up is a down. Out fly an anti-electron, and a ghost of a particle called the neutrino.",1.0),
("d3","The W has a partner, the Z, which lets even ghosts give other particles a nudge. And without that one rare swap, the Sun would not shine, and no apple would ever grow.",1.3),
("d4","Eight pieces. And every one has a job.",2.0),
("e1","The story could have ended there. But in nineteen thirty-six, in the rain of particles from space, physicists found this. The muon. It behaves just like an electron, except that it is two hundred and seven times heavier.",.5),
("e2","One flies straight through this apple about every second. When the physicist Isidor Rabi heard, he's said to have asked. Who ordered that?",1.0),
("e3","And it didn't stop. Nature had copied the whole set of four. And then, copied it again.",2.4),
("e4","The top quark weighs almost as much as a whole atom of gold, yet it is smaller than anything we can measure. But the heavy copies fall apart almost at once, into light ones. That's why there are none in your apple. Why three sets? Nobody knows.",1.1),
("f1","One place left. The Higgs. It's a ripple in a field that fills all of space. Particles that feel this field have mass. Light doesn't feel it, so it has none.",1.0),
("f2","Switch the field off, and electrons would weigh nothing. No nucleus could hold them. Every atom would come apart.",1.6),
("f3","Physicists predicted this piece in nineteen sixty-four. They found it in twenty twelve.",2.2),
("g1","Seventeen. This is the Standard Model, and it is astonishingly good. Every electron is a tiny magnet. Here is how strong the theory says it should be. And here is what we measure.",2.4),
("g2","That's like predicting the distance around the Earth, and being off by less than the width of a hair.",1.5),
("h1","But now, let go of the apple.",1.9),
("h2","Gravity. There is no piece for that in the case. And galaxies spin as if five sixths of all matter is something dark, that is none of these seventeen.",.6),
("h3","The case is full. But the collection isn't finished.",1.9),
("i1","So, what is everything made of? Three pieces build everything you can touch. Four carry the forces that hold it together, and light the Sun. One comes from the field that gives particles their mass. And the rest? One ghost, and eight copies that nobody ordered.",3.6),
]
PH={'ɹˈæbaɪ':'ɹˈɑːbi','ɡljˈuːɑːn':'ɡlˈuːɑːn'}
T=Tokenizer();k=None
sr=24000;t=1.6;out=[np.zeros(int(t*sr))];cues=[]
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
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph))
        out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"],'|',c['ph'] if any(x in c['text'] for x in('Planck','DNA','quark','X-ray','live','lives','close','muon','gluon','Rabi','neutrino','Higgs','W','Z'))else '')
print(len(w)/sr)
