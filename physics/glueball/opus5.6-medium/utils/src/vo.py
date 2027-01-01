import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
# (id, text, pause after)
L=[
("a1","Push two magnets together, and you can feel something in between. It isn't metal. It isn't air. It's pure force.",.8),
("a2","Now imagine taking the magnets away. And keeping the push.",.9),
("a3","A little lump, made of nothing but force.",1.0),
("a4","With magnets, that can't happen. But there is one force in nature that might just do it.",4.6),
("b1","To see why, cross two beams of light. Light is what carries the electric and magnetic forces. And the beams pass straight through each other. Light ignores light. So it can't hold itself together.",.9),
("b2","But deep inside every atom is a stronger force. It's carried by gluons, and it binds quarks into protons. And gluons have a strange talent. They don't only pull on quarks. They pull on each other.",.8),
("b3","So when gluons meet, they don't pass. They grab. They tangle. And, the theory says, they can close up into a ball. No matter inside. Nothing but glue.",.7),
("b4","That's a glueball.",1.6),
("c1","Physicists predicted it in the nineteen seventies. But to find one, you need to know what it weighs.",.7),
("c2","A single gluon has no mass at all. But trap its energy in a ball, and that energy has weight. That's what E equals m c squared means.",.9),
("c3","So physicists chop a tiny block of empty space into a grid, and let a computer fill it with the gluon field. This is a real one, calculated for this film.",.7),
("c4","Then they set off a ripple in the glue, and see how fast it dies away. The faster it dies, the heavier the ball.",.7),
("c5","For one kind of glueball, the answers come out between about two and a half and three protons. All that weight, from pieces that weigh nothing.",1.1),
("d1","To make one, you need a place that's full of glue. In Beijing, a collider smashed electrons into their opposites, and made a particle called J-psi. When a J-psi dies, it sometimes gives off one flash of light, and everything else turns into pure glue. For an instant.",.8),
("d2","They made ten billion of them. Now, the particle we're after falls apart in less time than light needs to cross a proton. So you never see it. You only catch the pieces. But add up their energy, and you get the weight of the thing they came from.",.8),
("d3","Do that over and over, and watch what piles up. The peak on the far right is a particle we already knew. But this one? It's called X twenty-three seventy. And it weighs two and a half protons.",1.1),
("e1","The right weight. But is it glue? If there were quarks inside, they should give themselves away.",.7),
("e2","Clue one. Quarks carry electric charge, so things built from quarks can shine as they fall apart. Gluons have no charge. Glue should stay dark. These two particles shine. X twenty-three seventy? Not a flicker.",.9),
("e3","Clue two. Quarks come in flavors, so things built from quarks usually play favorites. Glue has no flavor, so it can't. And there is one way to break apart that only works if you have a favorite. They looked for it. Nothing.",.9),
("e4","So in the summer of twenty twenty-six, the Beijing team made the claim. This particle is mostly glueball.",1.0),
("f1","Is it settled? No. Few doubt that something is there. The argument is about what's inside.",.7),
("f2","One rival idea is two heavy cousins of the proton, clinging together. Their weight fits too. Another says that clue two may be a mirage, made by overlapping bumps.",.7),
("f3","And that predicted weight comes from a simpler world, with no quarks in it. In ours, glue and quarks can mix. So it could be partly both.",1.1),
("g1","So here's how to tell a friend. Light can't stick to light. But gluons stick to gluons. So they can make a ball, with no matter inside, that still weighs more than two protons.",.8),
("g2","And in Beijing, they may have caught the first one.",.9),
("g3","Everything you've ever touched is matter, held together by force. This would be force, holding on to itself.",5.5),
]
PH={}
if __name__=='__main__':
    T=Tokenizer();k=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin");os.makedirs('cache',exist_ok=True)
    sr=24000;t=1.6;out=[np.zeros(int(t*sr))];cues=[]
    for id,tx,gap in L:
        S=re.split(r'(?<=[.?!]) ',tx)
        for i,p in enumerate(S):
            ph=T.phonemize(p.replace('J-psi','jay sigh'),"en-us")
            for a_,b_ in PH.items(): ph=ph.replace(a_,b_)
            cf='cache/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
            if os.path.exists(cf): a=np.load(cf)
            else: a,_=k.create(ph,voice="af_heart",speed=.95,is_phonemes=True);np.save(cf,a)
            nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
            g=gap if i==len(S)-1 else .36
            cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph))
            out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
    w=np.concatenate(out);sf.write("../audio/vo.wav",w,sr)
    json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
    for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"][:70],'|',c['ph'])
    print(len(w)/sr)
