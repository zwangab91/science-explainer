from kokoro_onnx import Kokoro
import soundfile as sf,json,numpy as np
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin')
# id, text, pause after (s)
S=[("a0","",1.2),
("a1","On Earth Day, 1990, New York City closed Forty-second Street, one of the busiest streets in Manhattan.",.35),
("a2","People expected gridlock.",.35),("a3","Instead, traffic flowed more smoothly than usual.",.8),
("a4","So how can taking a road away make the drive faster?",.8),
("a5","The answer is one of the most useful ideas of the last hundred years. It helps explain traffic jams, price wars, and penalty kicks.",.4),
("a6","It's called a Nash equilibrium.",2.0),
("b1","Let's build a small city. Every morning, four thousand people drive from home to downtown.",.5),
("b2","They have two choices. The north route starts with a narrow bridge, then joins a highway.",.3),
("b3","The south route is the reverse. Highway first, then a narrow bridge.",.5),
("b4","The highway is long, but wide. It always takes forty-five minutes.",.3),
("b5","The bridge is short, but it clogs. Every hundred cars adds one minute.",.8),
("c1","Suppose everybody goes north. The bridge is jammed, and the trip takes eighty-five minutes.",.4),
("c2","But the south route is wide open. So people start to switch.",.3),
("c3","And they keep switching, until both routes take the same time. Sixty-five minutes.",1.0),
("c4","Now freeze everything, and pick one driver.",.5),
("c5","Would this driver be better off on the other route?",.5),
("c6","No. They'd just add one more car to the other bridge, and arrive a fraction of a second later.",.5),
("c7","And the same is true for every single car.",.5),
("c8","Nobody can do better by changing only their own choice. That is a Nash equilibrium.",.9),
("c9","Nobody planned it. Nobody is in charge. It holds, because no one has a reason to move.",1.0),
("d1","Now the mayor gives the city a gift. A brand new shortcut, linking the two narrow bridges. It's so fast, it takes almost no time at all.",.5),
("d2","The first driver to try it skips both highways, and gets to work in forty minutes, instead of sixty-five.",.4),
("d3","So the next driver takes it. And the next.",.3),
("d4","Each one is making a smart choice. But each one also adds a car to both bridges, and slows down everybody else.",.5),
("d5","In the end, all four thousand take the shortcut. And the trip now takes eighty minutes.",.7),
("d6","Everyone is worse off than before the road was built.",.5),
("d7","So why not just go back? Because if you go back alone, your trip takes eighty-five.",.6),
("d8","This is a Nash equilibrium too. Everybody is being smart, and everybody is stuck.",.6),
("d9","Stable doesn't mean good. It only means that no one can fix it alone.",.9),
("e1","Now, close the shortcut.",.8),
("e2","The cars spread out again, and everyone gets fifteen minutes back.",.4),
("e3","That's how losing a road can speed up a city.",1.0),
("f1","Once you see it, you find it everywhere. Why does everyone in your country drive on the same side of the road?",.3),
("f2","Not because that side is better. Because everyone else does.",.5),
("f3","Left works. Right works. Both are equilibria. But to get from one to the other, everyone has to jump together.",.4),
("f4","In 1967, Sweden did exactly that. Early one Sunday morning, the whole country stopped, changed sides, and drove on.",.9),
("g1","And sometimes, the stable choice is to be unpredictable.",.3),
("g2","If a striker always shoots left, the keeper will always dive that way.",.5),
("g3","So the only balance is a mix, where neither side can guess the other.",.5),
("g4","In 1950, a twenty-one-year-old named John Nash proved that every game with a limited number of players and choices has at least one of these balance points, as long as mixing is allowed.",1.0),
("h1","So here's how to tell a friend.",.3),
("h2","A Nash equilibrium is when everyone looks at what everyone else is doing, and thinks: given that, I'll stay put.",.6),
("h3","It isn't always fair. It isn't always good. It's just where nobody moves first.",.7),
("h4","And if you don't like where you're stuck, don't ask for better drivers.",.45),
("h5","Change the roads.",4.5)]
t=0;out=[];T=[]
for i,x,p in S:
    if x:
        a,sr=k.create(x,voice='af_heart',speed=1.0,lang='en-us')
        nz=np.where(abs(a)>.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+2400]
    else: a=np.zeros(0,np.float32)
    T.append(dict(id=i,text=x,s=round(t,3),e=round(t+len(a)/24000,3)))
    a=np.concatenate([a,np.zeros(int(p*24000),np.float32)]);out.append(a);t+=len(a)/24000
sf.write('voice.wav',np.concatenate(out),24000)
json.dump(dict(dur=t,cues=T),open('timing.json','w'),indent=0)
print(t); print(' '.join(f"{c['id']}={c['s']:.1f}" for c in T))
