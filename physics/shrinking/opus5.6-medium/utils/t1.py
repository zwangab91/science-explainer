import sys,time
from gl3 import *
from PIL import Image
D=np.load('cache/dna.npz');cen=D['cen']
hs=np.array([.42,.42,.62])
def dcol(d): d=np.asarray(d)[:,None];return np.where(d==0,hs,np.where(d==1,[1.,.55,.16],[1.,.80,.46]))
CP={6:(.42,.44,.48),7:(.22,.42,.95),8:(.95,.25,.18),15:(1.,.6,.1),16:(.9,.8,.2),1:(.85,.87,.9)}
ec=np.array([CP[z] for z in D['Z']]);cc=np.where(D['isd'][:,None],np.where(D['bb'][:,None],[1.,.55,.16],[1.,.80,.46]),hs)
atoms=Sph(D['pos'],D['r'],cc);hi=Sph(D['hp'],D['hr'],dcol(D['hd']));mid=Sph(D['mp'],D['mr'],dcol(D['md']));far=Sph(D['far'],5.2,(.75,.5,.36));lnk=Sph(D['lp'],np.where(D['lc']==1,.36,.55),dcol(D['lc']))
for i,(Wn,m) in enumerate([(400,0),(60,0),(6,.3),(.9,1)]):
    for k in range(2):
        t0=time.time();V=View(Wn,(0,0,0),.12,.1);atoms.up(c=cc*(1-m)+ec*m);begin()
        for o in ([atoms,hi,mid,far,lnk] if Wn>5 else [atoms,hi]): o.draw(V)
        shade(0);fb.use();finish(1);fxaa();a=read();ctx.finish();print(Wn,time.time()-t0)
    Image.fromarray(a).resize((960,540),3).save(f'/tmp/g{i}.png')
Image.fromarray(np.concatenate([np.concatenate([np.array(Image.open(f'/tmp/g{i}.png')) for i in p],1) for p in((0,1),(2,3))])).save('/tmp/g.png')
