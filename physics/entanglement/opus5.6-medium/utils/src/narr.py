from kokoro_onnx import Kokoro
import soundfile as sf,json,numpy as np,sys
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin')
S=[("a0","",1.0),
("a1","Two friends are about to play a game that they can't always win.",.4),
("a2","One is on Earth. The other is on the Moon.",.45),
("a3","Their answers have to line up. But they can't call, they can't signal. There just isn't time.",.5),
("a4","Logic says they can never expect to win more than seventy-five percent of the rounds.",.6),
("a5","Nature can beat that.",.7),
("a6","This is entanglement. And the theorem that showed how strange it really is.",2.3),
("b1","Here's the game. Each player has a lamp. Every round, it lights up blue, or red, completely at random.",.4),
("b2","Each player answers with an arrow. Up, or down.",.5),
("b3","To win, their arrows have to match. With one exception.",.4),
("b4","If both lamps are red, the arrows have to be different.",.7),
("b5","They can plan together for years beforehand. But once the lamps come on, they get one second to answer. And even light needs more than a second to cross.",.4),
("b6","So neither one can know what the other one saw.",.8),
("c1","What's a good plan? Easy. Always answer up.",.4),
("c2","There are four ways the lamps can light. Up and up wins three of them. It only loses when both are red.",.3),
("c3","Three out of four. Seventy-five percent.",.6),
("c4","Could a smarter plan win all four?",.5),
("c5","A plan is just four arrows, chosen in advance. Alice on blue. Alice on red. Bob on blue. Bob on red.",.5),
("c6","Say Alice goes up on blue. Then both of Bob's arrows have to match hers.",.4),
("c7","Alice on red has to match Bob on blue. So that's up, too.",.5),
("c8","But red and red have to be different. And they're not.",.7),
("c9","Flip any arrow you like. Some link is always broken.",.7),
("c10","There are only sixteen possible plans, and not one wins all four. Rolling dice doesn't help. That just picks one of these plans at random.",.4),
("c11","Seventy-five percent is a wall.",1.1),
("d1","Now give each player one particle, from an entangled pair.",.5),
("d2","Each detector can point in any direction you choose, and the particle gives one of two answers. Up, or down.",.4),
("d3","On its own, each particle is a coin toss. Fifty fifty.",.5),
("d4","But point both detectors the same way, and the answers match. Every single time.",.7),
("d5","Now tilt one of them. At forty-five degrees apart, they still match eighty-five percent of the time.",.4),
("d6","At a hundred and thirty-five, only fifteen percent.",.6),
("d7","And that is exactly what our players need.",.7),
("e1","Alice points her detector this way for blue, and this way for red. Bob points his here, and here.",.4),
("e2","Three of the four combinations are just forty-five degrees apart. Those are the ones that should match.",.4),
("e3","But red and red are a hundred and thirty-five degrees apart. So those usually differ.",.4),
("e4","Every combination wins eighty-five percent of the time.",.7),
("f1","Let's play ten thousand rounds.",.9),
("f2","The best possible plan settles at seventy-five.",.5),
("f3","The entangled pair sails right over the wall.",.9),
("f4","Eighty-five is the most that quantum physics allows.",.8),
("g1","So what's going on? Maybe the particles secretly agreed on every answer before they left.",.4),
("g2","But that's just a plan. And if the questions are truly random, no plan beats seventy-five.",.35),
("g3","That is Bell's theorem. John Bell found the first version in nineteen sixty-four.",.7),
("g4","Then could Alice use hers to message Bob? Look at Bob's answers alone. They're coin tosses, no matter what Alice does.",.4),
("g5","The pattern only appears when you bring the two lists together. So nobody can use it to send even a single word.",.9),
("h1","And experiments like this are real. In twenty fifteen, in the Dutch city of Delft, physicists entangled two electrons more than a kilometer apart, and finished each round before light could cross between them.",.4),
("h2","They played two hundred and forty-five rounds. The electrons won a hundred and ninety-six. Eighty percent.",.5),
("h3","Could that be luck? About a four percent chance. So, in twenty twenty-three, a team in Zurich played more than a million rounds. They beat the wall again. And this time, the chance of luck was a decimal point, followed by more than a hundred zeros.",.9),
("i1","So here's how to tell a friend.",.3),
("i2","Entangled particles aren't just carrying answers they agreed on in advance. And they can't be used to send messages.",.4),
("i3","Yet far apart, they line up more often than any plan could.",.7),
("i4","What that says about reality, physicists still debate. But not the score.",.7),
("i5","A plan can win seventy-five.",.45),
("i6","Nature wins eighty-five.",4.2)]
FIX=json.load(open('fix.json'))
t=0;out=[];T=[];SLOT=174183 # samples from the start of line g4 to the start of g5
for i,x,p in S:
    if x:
        ph=k.tokenizer.phonemize(x,'en-us')
        for a_,b_ in FIX.items(): ph=ph.replace(a_,b_)
        a,sr=k.create(ph,voice='af_heart',speed=1.025 if i=='g4' else 1.0,is_phonemes=True)
        nz=np.where(abs(a)>.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+2400]
        print(i,ph)
    else: a=np.zeros(0,np.float32)
    end=round(t+len(a)/24000,3)
    if i=='g4':
        # This line was corrected after the first cut and set into the finished recording: it starts 7 samples (0.3 ms) into the
        # old line's place, whose first 7 near-silent samples stayed, and fills exactly that place, so that every later line kept its time.
        end=round(round(t,3)+len(a)/24000,3)
        a=np.concatenate([np.array([-1,2,0,0,-1,-3,-1],np.float32)/32768,a]); assert len(a)<SLOT-6000
        a=np.concatenate([a,np.zeros(SLOT-len(a),np.float32)]); p=0
    T.append(dict(id=i,text=x.replace('nineteen sixty-four','1964').replace('twenty fifteen','2015').replace('twenty twenty-three','2023'),s=round(t,3),e=end))
    a=np.concatenate([a,np.zeros(int(p*24000),np.float32)]);out.append(a);t+=len(a)/24000
sf.write('voice.wav',np.concatenate(out),24000)
json.dump(dict(dur=t,cues=T),open('timing.json','w'),indent=0)
print(t); print(' '.join(f"{c['id']}={c['s']:.1f}" for c in T))
