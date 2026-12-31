import json,numpy as np,soundfile as sf,re,hashlib,os
L=[
("a1","Let's drop you into the Sun.",.7),
("a2","We'll give you a suit that can't burn, and a visor dark enough to look straight at it.",.6),
("a3","Now, let go.",4.6),
("b1","If you started from rest, as far out as the Earth, the fall would take sixty-five days. The Sun grows. And it isn't yellow. Seen from space, the Sun is white.",.9),
("b2","Near the end, you fall through its outer atmosphere, the corona. The gas here is over a million degrees. But it is so thin that it hardly heats you at all. A NASA spacecraft flies through it, again and again. What would cook you is the sunlight.",1.0),
("c1","And then, the surface. It looks like a pot at a simmer. Each of these cells is hot gas, rising, cooling, and sinking back. A typical one is about as wide as Texas. And it's gone in about ten minutes.",.9),
("c2","You are coming in at more than two million kilometers an hour. So you brace for impact.",2.3),
("c3","Nothing. There is no ground. And the gas here is thousands of times thinner than the air you breathe. But at this speed, hitting it would still crush you in an instant. So for now, let's switch that off.",.6),
("c4","The Sun has no surface. It is a ball of glowing fog. What looked like an edge is just the depth where the fog gets too thick to see through.",1.0),
("d1","Hold out your hand.",1.0),
("d2","Within three seconds of falling in, it's gone. The fog is now so thick that it hides your own fingers.",.8),
("d3","Every direction looks the same. No shapes. No shadows. Just light, growing brighter, and bluer. Deeper still, most of it becomes X-rays, which your eyes can't see at all.",1.1),
("e1","Now, a surprise. You would not sink to the center. The deeper you go, the harder the gas is squeezed. Almost halfway in, it is as dense as you are. So you float, like a cork in water.",.9),
("e2","A ball of iron would float too, two thirds of the way down. Even gold, if it could stay solid, would stop three quarters of the way in.",.8),
("e3","So we'll have to drag you the rest of the way.",1.3),
("f1","The center. Fifteen million degrees. One liter of this gas weighs a hundred and fifty kilograms. But you weigh nothing. The Sun is pulling on you from every side at once, and it all cancels out.",.8),
("f2","This is where sunshine begins. Hydrogen is fusing into helium. You might expect an endless explosion. But a piece of the core as big as you makes less than twenty watts. Your own body gives off about a hundred.",.8),
("f3","The Sun isn't bright because it burns fiercely. It's bright because it is enormous.",1.0),
("g1","So how does the light get out? Follow one flash. It goes less than a tenth of a millimeter, and hits something. Off it goes, in a random direction. And again. And again. It has no idea which way is out.",.8),
("g2","In a straight line, light would leave the Sun in just over two seconds. Zigzagging like this, it takes tens of thousands of years.",1.2),
("g3","And no single ray makes the whole trip. It's a relay. The gas swallows light, and gives out new light, over and over. One X-ray from the center ends up as thousands of rays of ordinary sunlight.",.7),
("g4","All that time, the gas holds on to most of the heat. So the energy itself takes far longer. Tens of millions of years.",1.1),
("h1","How can anyone know what happens in there? Because fusion also makes something that doesn't zigzag. Neutrinos. They fly straight out, as if the Sun weren't there.",.6),
("h2","Eight minutes later, they reach the Earth. Tens of billions pass through your thumbnail every second. Deep under a mountain in Japan, this giant tank of water catches about twenty a day. They are how we know that the center of the Sun is burning right now.",1.2),
("i1","So the next time you feel the Sun on your face, remember. That light left the Sun eight minutes ago. But its energy set out from the center long before there was anyone to feel it.",.9),
("i2","And it had to find its way out through the fog.",6.0),
]
if __name__=='__main__':
    from kokoro_onnx import Kokoro;from kokoro_onnx.tokenizer import Tokenizer
    T=Tokenizer();k=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin");sr=24000;t=1.6;out=[np.zeros(int(t*sr))];cues=[]
    for id,tx,gap in L:
        ss=re.split(r'(?<=[.?!]) ',tx)
        for i,p in enumerate(ss):
            ph=T.phonemize(p,"en-us");cf='cache/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
            if os.path.exists(cf): a=np.load(cf)
            else: a,_=k.create(ph,voice="af_heart",speed=.95,is_phonemes=True);np.save(cf,a)
            nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800];g=gap if i==len(ss)-1 else .34
            if p=='Nothing.': g=1.0
            if id=='c3' and i==len(ss)-1: # pad so every later line moves by a whole number of frames (first cut: 69.605 s)
                e=t+len(a)/sr+g-69.605;g+=np.ceil(e*30-1e-6)/30-e
            cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p));out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
    w=np.concatenate(out);sf.write("audio/vo.wav",w,sr);json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
    for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"][:60])
    print(len(w)/sr)
