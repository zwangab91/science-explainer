# builds narration: per-line wavs, timeline.json, full voice track. Run it inside sound/.
# Lines up to f3 keep the start times of the first cut (timeline_first_cut.json); from g0 on, times follow from the gaps below.
import soundfile as sf, numpy as np, json, os, hashlib
from kokoro_onnx import Kokoro
VOICE="af_heart"; SR=24000
# (id, gap_before_seconds, text, speed)
L=[
("h1",2.2,"Right now, you are moving at thirty kilometers per second."),
("h2",0.45,"That's how fast the Earth circles the Sun. New York to Boston, in ten seconds."),
("h3",0.6,"And you can't feel a thing."),
("h4",0.9,"But in 1887, two scientists set out to catch it happening, using nothing but a beam of light."),
("h5",0.7,"They failed."),
("h6",0.6,"And that failure helped change what we mean by space, and time."),
("a1",4.2,"Back then, the logic seemed airtight. Sound is a wave, in air."),
("a2",0.45,"Ripples are a wave, in water."),
("a3",0.45,"And light is a wave too. So it must be a wave, in something."),
("a4",0.8,"Nobody had ever seen this something. But it had a name. The ether."),
("a5",0.5,"An invisible ocean, filling all of space."),
("a6",0.6,"And if the Earth is racing through that ocean, there should be a wind. An ether wind, blowing through everything. Even through you."),
("b1",1.0,"So how do you catch a wind that nobody can feel? You hold a race."),
("b2",0.7,"Picture a river, and two identical boats. One goes straight across, and back. The other goes the same distance downstream, and back."),
("b3",0.5,"Same boats. Same distance. So, who wins?"),
("b4",2.0,"With the current behind it, this one flies ahead."),
("b5",0.35,"But then it has to turn around, and crawl home, against the flow."),
("b6",2.8,"The boat going across wins. Every time."),
("b7",2.4,"And here's the trick. Even if you couldn't see the water at all, the race would tell you it was moving."),
("c1",1.1,"Albert Michelson and Edward Morley built that race, for light."),
("c2",0.6,"One beam hits a half-silvered mirror, and splits in two. Each half runs down its own arm, bounces off a mirror, and comes home."),
("c3",0.6,"If there's an ether wind, one of them has to come home late."),
("c4",0.7,"How late? By about a thousandth of the width of a human hair."),
("c5",0.7,"No clock of their day could time that."),
("d1",0.8,"But light can time itself. When the two beams meet again, their waves add up."),
("d2",0.4,"Crest on crest, you get bright. Crest on trough, they cancel out. Dark."),
("d3",0.7,"Across the whole view, that makes a pattern of stripes. And if one beam falls behind, by even a fraction of a wave, the stripes slide."),
("e1",1.0,"Now, the clever part. They built it all on a heavy block of stone, floating on a pool of liquid mercury, so the whole thing could turn."),
("e2",0.5,"As it turns, the two beams trade places. First one is fighting the wind, then the other."),
("e3",0.5,"So the stripes should slide back and forth, by almost half a stripe. Far too big to miss."),
("e4",0.9,"They set it turning. And they looked."),
("f1",6.0,"Nothing."),
("f2",1.6,"This is what the ether predicted. And this, is what they measured."),
("f3",1.3,"Others tried again. On a mountaintop. In a balloon. And the better the instruments got, the more perfect the tie."),
("g0",1.1,"There was no wind. Some tried to rescue the ether. Maybe motion itself squeezes the stone, by just enough to hide the wind."),
("g1",0.9,"But in 1905, Albert Einstein took a bolder step. We don't need the ocean at all."),
("g2",0.6,"Light needs nothing to travel through. And in empty space, its speed is the same for everyone, no matter how fast they're moving."),
("g3",0.8,"That is deeply strange. Chase a boat, and you start to catch up. Chase a beam of light, as fast as you like, and it still races away from you at full speed."),
("g4",0.8,"And if the speed of light won't budge, something else has to. That something, is time and distance themselves."),
("i1",1.3,"So here's how to tell it to a friend."),
("i2",0.4,"If light were a ripple in some invisible ocean, the Earth's motion would make a wind, and light would be slower one way than another."),
("i3",0.4,"So two people raced light against itself. And it was a tie."),
("i4",0.6,"No wind. No ocean. Just light, at one speed, for everyone."),
("i5",1.8,"And since this video started, you've traveled more than seven thousand kilometers, around the Sun."),
("i6",0.7,"Did you feel it?"),
]
OLD={l['id']:l['s'] for l in json.load(open('timeline_first_cut.json'))['lines']}; PIN=[l[0] for l in L[:[l[0] for l in L].index('g0')]]
k=None; t=0; out=[]; tl=[]
os.makedirs("cache",exist_ok=True)
for id,gap,text in L:
    sp=0.95
    h="cache/"+hashlib.md5(('p2'+VOICE+str(sp)+text).encode()).hexdigest()+".wav"
    if not os.path.exists(h):
        k=k or Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin")
        a,sr=k.create(k.tokenizer.phonemize(text,'en-us').replace('mˈɪtʃɛlsən','mˈaɪkəlsən'),voice=VOICE,speed=sp,is_phonemes=True); sf.write(h,a,sr)
    a,_=sf.read(h)
    nz=np.where(abs(a)>0.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+2400]
    t0=t; t+=gap
    if id in PIN:
        t=OLD[id]; assert t>=t0+.12,(id,t0,t)
    tl.append(dict(id=id,s=round(t,3),e=round(t+len(a)/SR,3),text=text))
    out.append((t,a)); t+=len(a)/SR
tot=t+6
v=np.zeros(int(tot*SR))
for s,a in out: i=int(s*SR); v[i:i+len(a)]+=a
sf.write("voice.wav",v,SR,subtype="FLOAT")
json.dump(dict(total=round(tot,3),lines=tl),open("timeline.json","w"),indent=0)
for x in tl: print(x["id"],x["s"],x["e"],round(x["e"]-x["s"],1))
print("total",tot)
