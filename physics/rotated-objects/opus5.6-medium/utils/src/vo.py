import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","This giant die is about to fly past you, at eighty percent of the speed of light.",.7),
("a2","Einstein says that at this speed, it gets squashed. Just sixty percent as long as before.",.7),
("a3","So take a photo as it goes by. You'd expect to see a squashed die.",2.6),
("a4","But this is what the camera gets.",1.5),
("a5","It doesn't look squashed. It looks turned. You can see the five on its tail, a side that never pointed at you.",.7),
("a6","And yet, the die never turned. So what happened?",5.2),
("b1","Start with what a photo is. It isn't a picture of one moment. It is a catch of light that arrives together.",.6),
("b2","And light that arrives together did not all leave together.",.9),
("b3","Look down from above. Here is the die, squashed. And far below, your camera. Light from the far corner has one meter more to travel than light from the near corner. So it has to leave first.",2.2),
("b4","And while that light covers its extra meter, the die flies on, at eighty percent of light speed. So it moves eighty centimeters.",.8),
("b5","Now the near side sends its light, and it all travels on together.",1.6),
("b6","Look at what lands. The far corner shows up eighty centimeters behind, where it used to be. And the whole tail is spread out in between.",1.1),
("c1","But isn't the die in the way? No. It keeps moving out of the way. Light leaves the tail, and the die slides off, before it can block it.",1.0),
("c2","At the front, it's the opposite. The die runs into its own light. So in this photo, you never see that side.",1.2),
("d1","So the photo has two parts. The near side, squashed to sixty centimeters. And the tail, eighty.",.8),
("d2","Now take an ordinary die. Not squashed. Not moving. Just turn it, by fifty-three degrees.",1.6),
("d3","The near side looks sixty wide. The tail, eighty. It's the same picture.",1.8),
("d4","And that's no accident. Square the two numbers, and they add up to exactly one. That is Pythagoras: the rule for a side one meter long, turned. And Einstein's squash is exactly the size that makes it work, at every speed.",1.2),
("d5","So the faster it goes, the more it seems to turn.",2.6),
("d6","Close to the speed of light, you'd see almost nothing but the tail. It flies past you sideways, and looks as if it's heading straight away from you.",1.2),
("e1","A ball is even stranger. Squash it, add the delay, and the outline comes out as a perfect circle. It just looks as if it has rolled to one side.",1.0),
("e2","For fifty years, most physicists thought you would see the squash. Then, in nineteen fifty-nine, Roger Penrose and James Terrell each showed that you wouldn't.",1.0),
("f1","But no one had ever made it happen in a lab. Getting one kilogram to this speed takes as much energy as a large hydrogen bomb.",.8),
("f2","So a team in Vienna found a trick. Nothing in their lab moved fast. They made light look slow.",.9),
("f3","They built a cube out of thin tubes, already squashed. They lit it with laser flashes. And their camera opened for less than a billionth of a second. So each shot caught light from just one thin slice of depth.",1.0),
("f4","They took every slice, near to far. Then they moved the cube five centimeters, and took them all again. And again. Thirty-two times.",.9),
("f5","Then they built one picture. The far slices, from where the cube was earlier. The near slices, from where it was later. Exactly what the delay of light would do.",1.0),
("f6","It's a world where light crawls at two meters a second. And here is their real picture.",1.6),
("f7","A cube that was never turned, looking turned.",1.3),
("f8","They put the squash in by hand, so this doesn't test Einstein. It shows what his world would look like. And the edges bend, because the camera was close. The perfect turn needs distance.",1.2),
("g1","So if a friend asks: a photo catches light that left at different times. The far parts of a fast thing show up where they used to be. Add the squash, and it looks exactly like a turn.",1.1),
("g2","The squash is real, but you don't see it. The turn is what you see. And it never happened.",5.5),
]
PH={'pɛnɹˈoʊz':'pˈɛnɹoʊz'}
if __name__=='__main__':
    T=Tokenizer();k=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin")
    sr=24000;t=1.6;out=[np.zeros(int(t*sr))];cues=[]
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
            if id=='c2' and i==len(S)-1: g=102.39775-t-len(a)/sr # this line was reworded after the fact-check; the rest of the film keeps its times
            cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph))
            out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
    w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
    json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
    for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"][:60],c['ph'] if any(x in c['text'] for x in('Terrell','close','Close','live','Pythag'))else '')
    print(len(w)/sr)
