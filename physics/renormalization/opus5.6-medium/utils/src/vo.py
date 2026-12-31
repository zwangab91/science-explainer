import json,numpy as np,soundfile as sf,re
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","Watch the water behind this post. Whirlpools. Left, right, left, right, like clockwork.",.8),
("a2","But a single drop of this stream holds over a billion trillion molecules. And not one of them knows what a whirlpool is. They just jiggle, and bump.",.8),
("a3","So who is drawing the swirls? And here is the stranger part. Engineers can calculate this pattern, and they never mention a molecule. To describe the water, they need just two numbers. How heavy it is, and how sticky.",.8),
("a4","So where did all the atoms go?",5.6),
("b1","Let's build a fake water, as silly as we can. Little dots, on a grid. At every tick, each dot hops one step. When dots meet, they scatter. No dot is ever lost, and their total push stays the same. Those are all the rules.",.7),
("b2","Does that look like water to you?",1.0),
("b3","Now, zoom out. Take each little patch of dots, and replace it with one arrow. The average. Then do it again. And again.",1.2),
("b4","The jitter fades. And something else comes through.",1.2),
("b5","Because upstream, there is a post in the way. Just like in the stream. Now add some dye.",3.2),
("b6","Whirlpools. Left, right, left, right. Nobody put them in the rules.",1.4),
("c1","Maybe we got lucky. So let's try a completely different fake world. No grid. These dots fly anywhere, at any speed, and neighbors shuffle their speeds. Zoom out.",3.4),
("c2","The same whirlpools. And here is the textbook equation for real water. The same again, to nearly the same rhythm.",.8),
("c3","Three different worlds underneath. One kind of flow on top.",1.4),
("d1","Why? Because zooming out is a filter. Random jiggles point every which way, so they cancel. Average a hundred dots, and the jitter is ten times smaller. Average a million, and it is a thousand times smaller.",.8),
("d2","But some things can't cancel. When two dots collide, they can't destroy their push. They can only pass it on. And no dot ever disappears. So when everything else has faded, that is what is left. How much stuff there is, and where it is going.",.9),
("d3","And the atoms? They haven't vanished. They are packed inside those two numbers. Honey is made of different molecules, so it gets different numbers. It is thousands of times stickier, so no whirlpools here. But it follows the same equation.",1.2),
("e1","This trick has a name. Zoom out. Work out the new numbers. Zoom out again. That is renormalization. Leo Kadanoff pictured it with blocks. Kenneth Wilson turned it into a working tool, and won the nineteen eighty-two Nobel Prize.",.8),
("e2","And it does more than erase. Here are three magnets. Each square is an atom, pointing up, or down. Their temperatures are just one percent apart. Can you see which is which?",1.2),
("e3","Now zoom out. Every block of nine takes a vote. And again. And again.",1.6),
("e4","The warm one dissolves into noise. The cool one settles on a single answer. And the one in the middle, right at the tipping point, keeps the same look at every zoom.",.7),
("e5","So most differences fade as you zoom out. But a few of them grow. Renormalization tells you which ones matter.",1.3),
("f1","That is why physics is possible at all. George Stokes wrote down the laws of flowing water in eighteen forty-five. It took about sixty more years for experiments to convince the last serious doubters that atoms exist. He didn't need them.",.9),
("f2","Does the trick ever fail? Yes. Squeeze water into a gap about three molecules wide, and there is no crowd left to average. Now every molecule matters again.",1.0),
("f3","But for a stream, you can forget the atoms. Step back far enough, and almost everything about them cancels. What is left over is what we call water.",5.5),
]
PH={}
T=Tokenizer();k=Kokoro("/tmp/kok/kokoro-v1.0.onnx","/tmp/kok/voices-v1.0.bin")
sr=24000;t=1.2;out=[np.zeros(int(t*sr))];cues=[]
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
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"],'|',c['ph'] if any(x in c['text'] for x in('Kadanoff','renorm','Renorm','Stokes'))else '')
print(len(w)/sr)
