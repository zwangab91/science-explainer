import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","A black hole gives off no light.",1.0),
("a2","So how can there be a photograph of one?",5.2),
("b1","Here is the problem. A black hole, alone in the dark, looks like this.",1.7),
("b2","Nothing. But most black holes we know of are not alone. Gas swirls in toward them, and gets so hot that it glows.",.7),
("b3","So you don't photograph the hole. You photograph the glow around it. And the hole shows up as a silhouette.",1.2),
("c1","But why a ring? Follow the light.",.8),
("c2","Pass the hole at a distance, and light only bends a little.",.6),
("c3","Come closer, and it swings right around, and heads back.",.7),
("c4","Closer still, and it circles the hole, before it gets away.",.8),
("c5","And any closer than that, it never comes out.",1.0),
("c6","So there is a sharp edge, between the light that escapes, and the light that doesn't. And that edge is a circle, more than two and a half times as wide as the hole itself.",.9),
("c7","Inside it, darkness. But look just outside. There, your line of sight wraps around the hole, through extra glowing gas. So it looks brighter. Add the nearby gas, and you get the ring.",'c7'),
("d1","And it isn't a flat ring, like Saturn's, that happens to be facing us. Look from above. Look from the side. There is always a ring, and it always faces you.",1.2),
("e1","So, point a telescope at one. The black hole in the galaxy M eighty-seven is huge. Every planet's orbit would fit inside, with room to spare.",.7),
("e2","But it is fifty-five million light-years away. From here, that enormous ring looks as small as a doughnut, lying on the Moon.",1.5),
("f1","How sharp a telescope can see depends on how wide it is. A dish the size of a building sees only a blur. A dish the size of a country, still a blur.",.5),
("f2","To see that ring in radio waves, you would need a dish about as wide as the Earth.",1.4),
("g1","Nobody can build that. So astronomers built a few small pieces of it.",.6),
("g2","In April twenty seventeen, telescopes in Spain, Arizona, Mexico, Chile, and Hawaii, all watched the same black hole, at the same time. Each one recorded the incoming radio waves, stamped by an atomic clock.",.7),
("h1","Here is the trick. Combine the recordings from two telescopes, and you get one ingredient of the picture. A pattern of stripes.",.6),
("h2","Telescopes close together give broad stripes. Far apart, fine ones. And as the Earth turns, every pair collects new ones.",.6),
("h3","Add the stripes together, and something starts to appear.",3.2),
("i1","But there were only a few telescopes, so there are gaps. A computer has to find a picture that fits. How do we know that it didn't just invent a ring?",.8),
("i2","Four teams worked separately, without comparing notes. All four got a ring.",.7),
("i3","And their data is public, so we tried it ourselves. Start from a blob. Start from a plain disc. Start from two spots. The data pulls every one of them into a ring.",1.3),
("i4","Now feed the same program fake data, from a plain disc. And you get back a disc. The ring is not in the program. It is in the data.",1.3),
("j1","The size fits, too. The stars in that galaxy had already told us how heavy the black hole should be. Einstein's theory turns that weight into a size for the ring. And the picture matched.",.8),
("j2","One side is brighter, because there, the whirling gas is rushing toward us.",.7),
("j3","The telescopes have looked again since then. The bright patch moves around. The ring stays the same size.",1.3),
("k1","So, how do you photograph something that gives off no light?",.8),
("k2","You catch the light that only just got away.",.9),
("k3","And the darkness in the middle, is the light that didn't.",6.5),
]
if __name__=='__main__':
    T=Tokenizer();k=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin");sr=24000;t=2.2;out=[np.zeros(int(t*sr))];cues=[]
    for id,tx,gap in L:
        ss=re.split(r'(?<=[.?!]) ',tx)
        for i,p in enumerate(ss):
            ph=T.phonemize(p,"en-us");cf='cache/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
            if os.path.exists(cf): a=np.load(cf)
            else: a,_=k.create(ph,voice="af_heart",speed=.95,is_phonemes=True);np.save(cf,a)
            nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800];g=((73.736-t-len(a)/sr) if gap=='c7' else gap) if i==len(ss)-1 else .24 if gap=='c7' else .38   # c7 is tightened so that everything after it keeps its place
            cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph));out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
    w=np.concatenate(out);sf.write("audio/vo.wav",w,sr);json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
    for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"],'|',c['ph'] if re.search('close|eighty|record|live|Hawaii|doughnut',c['text'],re.I) else '')
    print(len(w)/sr)
