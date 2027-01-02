"""Twin Paradox, the two trial cuts with a new scene (12:09 and 12:49): every frame against the published 11:33 film, at 192 x 108.
Before the new scene the same frame is compared, after it the frame that many places earlier (the best of a few offsets).
Prints each stretch where a block of 6 x 6 points differs by more than 3 of 255 brightness steps. The new scene itself is one of them.
Run: python3 compare_with_published.py PUBLISHED.mp4 TRIAL.mp4 OFFSETS FIRST_FRAME_AFTER
  12:09 cut: offsets 1091,1092,1093,1094 and first frame after the scene 7100; 12:49 cut: 2284,2285,2286 and 8290.
Needs numpy and ffmpeg, and about 2.7 GB of memory."""
import sys,subprocess,numpy as np
H,W=108,192
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-an','-sn','-vf',f'scale={W}:{H}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
A=load(sys.argv[1]);B=load(sys.argv[2]);OF=[int(q) for q in sys.argv[3].split(',')];AFTER=int(sys.argv[4])
ms=lambda i:'%d:%05.2f'%(i//1800,i/30%60)
def d(i,j):
    D=np.abs(A[j].astype(np.int16)-B[i]).astype(np.float32).reshape(18,6,32,6,3).mean((1,3,4));return D.mean(),D.max()
n=len(B);mx=np.zeros(n);mn=np.zeros(n);off=np.zeros(n,int)
for i in range(n):
    c=[0] if i<5970 else OF
    r=[(d(i,i-k)+(k,)) for k in c if 0<=i-k<len(A)]
    if r: mn[i],mx[i],off[i]=min(r,key=lambda q:q[1])
for a,b in((0,5400),(5400,5900),(AFTER,n)):
    print(ms(a),ms(b-1),'largest block difference, 50/99/100 percent of the frames',*('%.2f'%q for q in np.percentile(mx[a:b],[50,99,100])),'offsets',dict(zip(*[x.tolist() for x in np.unique(off[a:b],return_counts=True)])))
f=mx>3;i=0
while i<n:
    if f[i]:
        j=i
        while j+1<n and f[j+1:j+10].any(): j+=1
        print(ms(i),ms(j),j-i+1,'frames, max %.1f'%mx[i:j+1].max());i=j+1
    else:i+=1
