import json,numpy as np,soundfile as sf,re
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","Shine a laser through a gap. Now, start closing the gap.",.9),
("a2","The spot on the wall gets narrower. Just as you would expect.",.7),
("a3","But keep going.",3.4),
("a4","Now it spreads. The harder you squeeze the light, the wider it gets.",1.0),
("a5","You are watching one of the deepest rules in physics, drawn on a wall.",1.7),
("b1","The rule is about particles. The more tightly a particle's position is pinned down, the less certain its momentum must be. In other words: where it is, and how it is moving, can't both be sharp.",.9),
("b2","Why not? You may have heard that measuring is clumsy. To see an electron, you have to hit it with light. And the light knocks it off course.",1.1),
("b3","Werner Heisenberg himself started from that picture, in nineteen twenty-seven. And measuring can disturb things. But it misses the point. It suggests that the electron had an exact position, and an exact momentum, all along, and we spoiled one by looking.",.9),
("b4","The real reason is stranger. And you can hear it.",1.0),
("c1","This is a note.",2.7),
("c2","Which note? Easy. It's an A. But when did it happen? Not at any one moment. It was spread out.",.6),
("c3","So make it shorter.",1.3),
("c4","And shorter.",1.0),
("c5","And as short as it can be.",1.5),
("c6","Now you know exactly when it happened. But which note was it?",1.6),
("c7","There is no good answer. And nobody disturbed anything. The click is not a note whose pitch we lost. It is many pitches at once.",1.3),
("d1","Here is why. Take one pure wave, with one exact wavelength. Where is it? Everywhere. It just goes on.",.8),
("d2","Now add more waves, each with a slightly different wavelength. In one place, all the crests line up. Everywhere else, crests meet troughs.",.7),
("d3","Add them together, and almost everything cancels. What is left sits in one place.",1.1),
("d4","To make it narrower, you have to mix in a wider range of wavelengths. There is no way around that. It is simply how waves work.",1.3),
("e1","And here is the leap that quantum physics makes. Matter does this too. An electron travels as a wave, and its wavelength tells you its momentum. Short waves, more momentum. Long waves, less.",.9),
("e2","So an electron squeezed into one place has to be a mix of many momentums. And an electron with one exact momentum has to be spread out everywhere.",1.0),
("e3","Prepare the same electron thousands of times, and measure. You can make the positions agree, or the momentums agree. Never both.",1.6),
("f1","So, back to our gap. Squeezing the light pins down its sideways position. Its sideways momentum has to spread. And the beam fans out.",1.0),
("f2","Physicists in Vienna did the same with whole molecules, seventy carbon atoms each. When they narrowed the slit from just over a micrometer to less than a tenth of one, the beam came out two and a half times wider.",1.3),
("g1","Then why don't you see this every day? Because for big things, the limit is absurdly small. Pin down a tennis ball to the width of an atom. The rule could let it drift, but so slowly that, since the Big Bang, it would not have crossed a human hair.",.9),
("g2","Pin down an electron that tightly, and its speed is uncertain by hundreds of kilometers per second.",.9),
("g3","That is what keeps atoms from collapsing. Squeeze an electron in toward the nucleus, and its momentum spreads. Its energy shoots up. Let go, and it springs back out.",1.5),
("h1","So, is nature hiding the answer from us? Some interpretations do keep a hidden, exact position. But none of them lets anyone beat the limit.",.7),
("h2","And in standard quantum theory, nothing is hidden. Asking for the exact position and the exact momentum of an electron, is like asking a click which note it is.",1.7),
("h3","The answer is not a secret. There is no answer to know.",7.0),
]
PH={}
T=Tokenizer();k=Kokoro("/tmp/kok/kokoro-v1.0.onnx","/tmp/kok/voices-v1.0.bin")
sr=24000;t=4.8;out=[np.zeros(int(t*sr))];cues=[]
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
