import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
L=[
("a1","This is a galaxy. Billions of suns, all circling one center.",.7),
("a2","And it has a problem. It is spinning so fast that it should be flying apart.",.5),
("a3","If the only thing holding it together were the gravity of everything we can see, this is what would happen.",3.6),
("a4","But it doesn't. Something we can't see is holding on.",2.4),
("b1","To track it down, you need just one idea. Speed tells you how strong the pull is.",.6),
("b2","The Earth circles the Sun at thirty kilometers a second. The Sun's gravity is just strong enough to keep bending its path. Push it past forty-two, and the Sun loses it.",1.2),
("b3","Farther out, the pull is weaker, so planets have to go slower. Neptune does only five.",.6),
("b4","So if you know how fast something circles, and how far out it is, you can weigh whatever it is circling.",1.0),
("c1","Now weigh a galaxy. Most of its starlight is bunched up near the middle. So the outskirts should drift along slowly, like Neptune.",.6),
("c2","In the nineteen seventies, Vera Rubin and Kent Ford checked, in one galaxy after another. The side turning toward us looks slightly bluer. The side turning away looks slightly redder. The size of that shift gives you the speed.",.9),
("c3","Here is one well measured galaxy. This is how fast it should turn, if what we see is all there is. Up, and then down.",.8),
("c4","And this is how fast it really turns.",3.0),
("c5","It barely slows down at all. To hold on to its outer edge, you need about five times more gravity than everything we can see provides.",1.1),
("d1","So let's add what's missing. A huge, round cloud of extra mass, with the galaxy sitting inside it.",1.0),
("d2","Same stars. Same speeds. On the left, only what we can see. On the right, with the cloud.",4.4),
("d3","That cloud is called a halo. And whatever it is made of is called dark matter. Though dark is not quite the right word. It isn't black. It's see-through. Light goes straight through it, as if nothing were there.",.9),
("d4","And it's enormous. This is our own Milky Way. And this is its halo.",2.6),
("e1","Could it just be ordinary stuff that doesn't shine? Dead stars, stray planets, black holes?",.5),
("e2","Astronomers looked. When a dark object drifts in front of a star, its gravity bends the star's light, and the star brightens for a while.",1.0),
("e3","So they watched nearly eighty million stars, for twenty years. If the halo were full of dark stars, they should have seen hundreds of these flashes.",.8),
("e4","They saw thirteen. And ordinary stars explain them all.",1.3),
("f1","Or maybe we have gravity wrong? It's a fair question, and some physicists are still working on it. But look at what happened here.",.7),
("f2","Two giant clusters of galaxies ran into each other. The galaxies are so far apart that they slip right past. But the hot gas between them can't. It slams together, and gets left behind.",1.6),
("f3","That gas outweighs all the stars in those galaxies, several times over. So if there were no dark matter, most of the gravity should be here, with the gas.",.8),
("f4","But gravity bends light, so we can map it, by how it warps the galaxies in the background. And most of it isn't with the gas. It's out here, with the galaxies.",.7),
("f5","Most of the mass sailed straight through the crash, as if nothing were in the way.",1.6),
("g1","Add it all up, and the universe holds about five times more dark matter than ordinary matter.",.6),
("g2","It is probably streaming through you right now. But it's spread incredibly thin. Inside the whole Earth, at any moment, there is about one bag of sugar's worth.",1.2),
("g3","That's why you never notice it. But a galaxy is mostly empty space. Fill all of that, even this thinly, and it outweighs the stars.",1.0),
("h1","So what is it made of? Nobody knows. A mile underground, in South Dakota, tons of liquid xenon wait in the dark, for one particle of it to bump into one atom.",1.0),
("h2","In twenty twenty-six, the team reported a single flash they couldn't easily explain. One flash is not a discovery. They are still watching.",1.2),
("i1","So, why don't galaxies fly apart? Because the part we can see is the small part.",.8),
("i2","Switch off every star.",1.8),
("i3","Most of the galaxy is still there.",5.5),
]
T=Tokenizer();k=Kokoro("kok/kokoro-v1.0.onnx","kok/voices-v1.0.bin")
sr=24000;t=5.4;out=[np.zeros(int(t*sr))];cues=[]
for id,tx,gap in L:
    ss=re.split(r'(?<=[.?!:]) ',tx)
    for i,p in enumerate(ss):
        ph=T.phonemize(p,"en-us")
        cf='cache/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
        if os.path.exists(cf): a=np.load(cf)
        else: a,_=k.create(ph,voice="af_heart",speed=.97,is_phonemes=True);np.save(cf,a)
        nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
        g=gap if i==len(ss)-1 else (.5 if len(p)<14 else .34)
        if id=='d4' and i==1: g=.9
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p))
        out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"][:50])
print(len(w)/sr)
