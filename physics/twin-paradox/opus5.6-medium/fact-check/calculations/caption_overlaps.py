"""Twin Paradox: looks for words or drawings that fade over each other: places where something disappears and something else
appears within a few points, both half faded (at 192 x 108). Moving things set it off too, so its list was gone through by eye.
Prints: time of the strongest frame, (frame, points that overlap, points going, points coming), number of frames looked at in a row.
Run: python3 caption_overlaps.py FILM.mp4 (needs numpy and ffmpeg)."""
import sys,subprocess,numpy as np
W,H=192,108
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-an','-sn','-vf',f'scale={W}:{H}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
n=len(m); y=np.empty((n,H,W),np.int16)
for i in range(0,n,2000): y[i:i+2000]=m[i:i+2000].max(-1)
def dil(a):
    b=a.copy()
    for dy in(-1,0,1):
        for dx in(-2,-1,0,1,2): b|=np.roll(np.roll(a,dy,0),dx,1)
    return b
hits=[]
k=9
for f in range(k,n-k,2):
    A=y[f-k];B=y[f+k];F=y[f]
    d=B-A
    lo=(d<-35);ga=(d>35)
    if lo.sum()<8 or ga.sum()<8: continue
    midl=lo&(F<A-8)&(F>B+8); midg=ga&(F>A+8)&(F<B-8)
    ov=(dil(midl)&midg).sum()+(dil(midg)&midl).sum()
    if ov>=10: hits.append((f,int(ov),int(lo.sum()),int(ga.sum())))
g=[]
for h in hits:
    if g and h[0]-g[-1][-1][0]<=8: g[-1].append(h)
    else: g.append([h])
for q in g:
    b=max(q,key=lambda h:h[1]); t=b[0]/30
    print('%d:%05.2f'%(t//60,t%60),b,len(q))
