import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","This is a sliver of silicon, the stuff of computer chips. Up close, it is full of flaws, and no two are alike.",.6),
("a2","One night in February, nineteen eighty, Klaus von Klitzing had one like it in a huge magnet, chilled to near absolute zero, and measured its electrical resistance.",.6),
("a3","He found one special number, divided by a whole number. Never anything in between.",.7),
("a4","Labs have since tried other chips, and other materials. They get the same number, to ten digits.",.7),
("a5","How can something so messy count so perfectly?",1.3),
("b1","Start with something ordinary. Send electrons along a strip, and switch on a magnet. It bends their paths, so they pile up along one edge. And that pile makes a voltage across the strip.",.8),
("b2","So ask: for each volt across, how much current flows along? Add more electrons, and the answer should climb in a smooth ramp.",.8),
("b3","But with a strong enough magnet, and deep cold, it climbs a staircase. One. Two. Three. Four. And every step is flat.",1.8),
("c1","Why steps? In a magnet this strong, electrons in the middle of the chip can't get anywhere. Their paths are bent into tiny loops.",.6),
("c2","But at the edge, there is no room to finish a loop. They hit the wall, and hop along it. And only one way. To the right on this edge, to the left on the other.",1.5),
("c3","And electrons are also waves. Only certain wave patterns fit, so the edge holds whole lanes. One lane, or two, or three. Never half a lane.",.9),
("c4","Each lane carries exactly the same current per volt. Where electrons move fast, they are spread out. Where they move slowly, they are packed together. It evens out perfectly.",.8),
("c5","So that special number is simply the resistance of one lane. Two lanes, divide by two. Three lanes, divide by three.",1.2),
("d1","But what about the flaws? In an ordinary wire, an electron can hit a flaw, and bounce back.",1.3),
("d2","Here, there is no lane to bounce back into. The only one going the other way is on the far side of the chip. So the wave slips around the flaw, and carries on.",3.6),
("d3","The flaws even help. Add a few more electrons, and they get trapped, circling the hills and hollows that the flaws make. They carry nothing across. So the reading stays put, and the step is flat.",1.6),
("e1","But is it exactly whole? Mathematicians know numbers like this. A doughnut has one hole. Squash it. Stretch it. Turn it into a coffee mug. Still one hole, in the handle. You can never have one and a half.",1.0),
("e2","In nineteen eighty-two, David Thouless and three colleagues found that the number in the chip is just as stubborn. But it doesn't count holes. It counts twists, in the electrons' waves.",.8),
("e3","Picture a ribbon, gold on one side, blue on the other. To join the ends, gold has to meet gold. So the number of full turns has to be whole.",.7),
("e4","Now bend it. Crumple it. The number can't change. And that is all the flaws can do: crumple the ribbon.",1.5),
("e5","To get from one to two, you have to cut it. In the chip, that is the jump between steps. For a moment, the trapped electrons link up, right across the middle. And a new lane opens.",2.2),
("f1","Today, measurement labs use this effect to set the ohm. It even helps to weigh the kilogram.",.6),
("f2","And in the very cleanest chips, some fractions show up too, when electrons act as a team. That is a story of its own.",1.1),
("f3","So, why a whole number? Because the chip isn't measuring how much. It is counting how many.",.9),
("f4","Dirt can spoil a measurement. It can't spoil a count.",5.5),
]
T=Tokenizer();k=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin")
PH={}
sr=24000;t=5.2;out=[np.zeros(int(t*sr))];cues=[]
for id,tx,gap in L:
    ss=re.split(r'(?<=[.?!:]) ',tx)
    for i,p in enumerate(ss):
        ph=T.phonemize(p,"en-us").replace('klˈɪtzɪŋ','klˈɪtsɪŋ')
        if 'Klitz' in p or 'Thoul' in p: print(ph)
        ph=ph.replace('θˈaʊləs','θˈaʊləs')
        cf='cache/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
        if os.path.exists(cf): a=np.load(cf)
        else: a,_=k.create(ph,voice="af_heart",speed=.95,is_phonemes=True);np.save(cf,a)
        nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
        g=gap if i==len(ss)-1 else (3.6 if p.startswith('To get from one') else .55 if len(p)<12 else .34)
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p))
        out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"])
print(len(w)/sr)
