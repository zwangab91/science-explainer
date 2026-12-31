# The narration: python vo.py  (run inside src/). Writes audio/vo.wav and the timings cues.json. -v prints the phonemes.
import json,re,os,hashlib,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
START=4.6
L=[
("h1","Hold out your hand.",.5),
("h2","About once every second, a tiny particle, born high in the sky, falls straight through it. You never feel a thing.",.7),
("h3","It's called a muon. And by every ordinary rule, it should have died on the way down.",1.6),
("b1","Here is where they come from. Fast particles from deep space slam into the air, about fifteen kilometers up. The wreckage rains down on us at almost the speed of light.",.8),
("b2","But muons don't last. On average, a muon lives for about two millionths of a second. Then it falls apart.",.7),
("b3","Even at the speed of light, that is only enough time to travel about six hundred and sixty meters. The ground is fifteen thousand meters down.",.8),
("b4","At that rate, fewer than one in a billion should ever reach you. So what are they doing in your hand?",1.6),
("m1","In the early nineteen sixties, two physicists, David Frisch and James Smith, turned this puzzle into a race. The starting line was the top of Mount Washington, in New Hampshire. The finish line was sea level, nineteen hundred meters below.",1.0),
("m2","When a muon dies is pure luck, so one muon tells you nothing. But a crowd of them is a clock. Every one and a half millionths of a second, half the crowd is gone.",1.0),
("m3","On the summit, they counted muons moving at ninety nine point five percent of the speed of light. On average, five hundred and sixty three every hour.",.7),
("m4","From there down to the sea takes a little over six millionths of a second. That's time for the crowd to be cut in half four times. So at the bottom, about thirty should be left.",.9),
("m5","Then they took the detector down to sea level, and counted again.",1.5),
("m6","Four hundred and eight.",2.0),
("m7","The clocks on the ground said six millionths of a second had gone by. But the crowd had aged by less than one. For the falling muons, time itself had run almost nine times slower.",1.6),
("w1","Why would speed slow down time? Let's build the simplest clock there is. A flash of light, bouncing from side to side. Now let it fall, right beside the muon.",.8),
("w2","Here is the strange rule at the heart of it all. Light always moves at the same speed, no matter who is measuring.",.6),
("w3","So, seen from the ground, this flash has a fixed amount of speed to spend. Just to keep up with the muon, it spends nearly all of it going down. For going across, only a tenth of its speed is left.",.6),
("w4","So every tick takes ten times as long.",.8),
("w5","And it can't be only this clock. If the muon's own clock didn't slow down in step, the two would disagree, and the muon could tell that it was the one moving. Nothing in nature can do that.",1.5),
("r1","But wait. Ride along with the muon. It doesn't feel slow. To the muon, its own clock is perfectly normal, and it still has only its two millionths of a second. So how does it make it down?",1.0),
("r2","Look at the mountain. From here, the muon is standing still, and it's the mountain that is racing upward, at almost the speed of light. And things that move are shorter, along the way they move.",.7),
("r3","To the muon, those nineteen hundred meters are only a little over two hundred. An easy trip.",1.0),
("r4","We say the muon's time was stretched. The muon says the mountain was squashed. And both agree on who makes it to the bottom.",1.6),
("e1","So this was never really about muons. Any clock that moves past you ticks slower than your own. Cars, planes, people. It's just that at our speeds, the difference is far too small to notice.",1.0),
("e2","So, hold out your hand again.",1.7),
("e3","That one should have died, kilometers above your head.",1.2),
("e4","It's here, because its time is not your time.",6.0),
]
os.makedirs('tc',exist_ok=True)
T=Tokenizer();k=None
def say(s):
    global k
    p='tc/'+hashlib.md5(s.encode()).hexdigest()+'.npy'
    if not os.path.exists(p):
        k=k or Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin")
        ph=T.phonemize(s,"en-us")
        if '-v' in sys.argv:print(ph)
        a,_=k.create(ph,voice="af_heart",speed=.95,is_phonemes=True)
        nz=np.where(abs(a)>.008)[0];np.save(p,a[max(0,nz[0]-600):nz[-1]+1800])
    return np.load(p)
sr=24000;t=START;out=[np.zeros(int(t*sr))];cues=[]
for id,tx,gap in L:
    S=re.split(r'(?<=[.?!]) ',tx)
    for i,o in enumerate(S):
        a=say(o);a=a*np.minimum(1,np.arange(len(a))[::-1]/900)
        g=gap if i==len(S)-1 else .34
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=o))
        z=np.zeros(int(g*sr));out+=[a,z];t+=(len(a)+len(z))/sr
w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
json.dump(dict(dur=round(len(w)/sr,2),cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"][:50])
print(len(w)/sr)
