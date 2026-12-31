import json,numpy as np,soundfile as sf,re
from kokoro_onnx import Kokoro
# (id, text, gap after)
L=[
("a1","These two worlds are mirror images of each other. One of them is real. The other cannot exist.",.7),
("a2","Can you tell which is which?",1.6),
("a3","For most of history, physicists would have told you that nobody can. Then, in December 1956, a thin layer of frozen cobalt gave the answer.",4.6),
("b1","Start with something ordinary. Put a mirror next to the world, and left becomes right. Planets circle the other way. Clock hands turn backward.",.6),
("b2","But nothing in there looks impossible. You could build that backward clock, and it would run perfectly well.",.7),
("b3","So physicists trusted a simple rule. If something can happen, its mirror image can happen too. They called it conservation of parity. And it seemed too obvious to question.",1.3),
("c1","Then came a puzzle. Two particles turned up with the same mass, and the same lifetime, as far as anyone could measure. They looked like twins. But one broke into two pieces, and the other broke into three.",.6),
("c2","By the mirror rule, a single particle could not do both. So, were these two different particles? Or was the rule wrong?",1.0),
("c3","In 1956, Tsung-Dao Lee and Chen-Ning Yang went back through the evidence. For electromagnetism, and for the strong force that holds nuclei together, the mirror rule had been checked. But for the weak force, the one behind these decays, they found no experiment that had tested it.",1.4),
("d1","So how do you test a mirror? You need something that spins. Watch this top. In the mirror, it spins the opposite way. But up is still up.",.9),
("d2","Now swap the top for a spinning atomic nucleus, one that shoots out electrons as it decays. If the electrons leave both ends equally, the mirror image looks just as natural.",.8),
("d3","But suppose they prefer one end. Then the mirror shows the opposite spin, with the electrons still flying the same way. Now the two worlds follow different rules.",1.4),
("e1","Testing that took a master experimenter: Chien-Shiung Wu. She chose radioactive cobalt sixty.",.7),
("e2","The trouble is heat. Normally, the nuclei point every which way, and any pattern is washed out. So Wu, and a team at the National Bureau of Standards, chilled them to within about a hundredth of a degree of absolute zero, and used a magnetic field to line up the spins.",1.2),
("f1","Above the cobalt, a single detector counted electrons. With the spins pointing up, the count was low. Then they ran it again, with the field reversed. Spins pointing down. And the count jumped.",.9),
("f2","More electrons left from the end opposite the spin than from the end along it. And as the cobalt warmed, and the spins fell out of line, the difference faded away.",1.4),
("g1","Now hold that up to the mirror. The spin flips. The electrons do not. In the mirror, most of them come out of the wrong end. Cobalt in our world never shows that pattern.",1.0),
("g2","The mirror rule was broken. Deep down, nature knows its left from its right.",1.8),
("h1","Just before the news arrived, the great physicist Wolfgang Pauli wrote that he did not believe God was a weak left-hander. He was wrong.",.7),
("h2","Before the year was out, Lee and Yang had won the Nobel Prize. Wu, whose experiment settled the question, was left out.",1.5),
("i1","So, back to our two worlds. Here is the trick. Look at the end where most of the electrons come out, so that they fly toward you. If the nucleus is turning clockwise, that is the real world. If it is turning counterclockwise, you are looking at a reflection.",.6),
("i2","So, which one is ours?",3.2),
("i3","The one on the right.",1.3),
("i4","The universe is not the same as its mirror image. And now, you can tell them apart.",5.5),
]
FIX={"Tsung-Dao":"Dzung Dow","Chen-Ning":"Chen Ning","Chien-Shiung Wu":"Chen Shyung Woo","Wu,":"Woo,","So Wu":"So Woo","Yang":"Yahng"}
PH={"dˈiːzˈʌŋ":"dzˈʊŋ","ʃˈaɪʌŋ":"ʃjˈʊŋ","pˈɔːli":"pˈaʊli"}
from kokoro_onnx.tokenizer import Tokenizer
T=Tokenizer()
k=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin")
sr=24000;t=1.8;out=[np.zeros(int(t*sr))];cues=[]
for id,tx,gap in L:
    s=tx
    for a,b in FIX.items(): s=s.replace(a,b)
    sents=re.split(r'(?<=[.?!:]) ',s);orig=re.split(r'(?<=[.?!:]) ',tx);assert len(sents)==len(orig)
    for i,(p,o) in enumerate(zip(sents,orig)):
        ph=T.phonemize(p,"en-us")
        for a_,b_ in PH.items(): ph=ph.replace(a_,b_)
        a,_=k.create(ph,voice="af_heart",speed=.95,is_phonemes=True)
        nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
        g=gap if i==len(sents)-1 else .38
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=o))
        out+= [a,np.zeros(int(g*sr))]; t+=len(a)/sr+int(g*sr)/sr
w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"])
print(len(w)/sr)
