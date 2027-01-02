"""Twin Paradox: looks through every frame of a film for single frames that flash up and vanish, and for dark frames.
"One-frame blips" are frames where at least 14 points (of 240 x 135) jump and return in the next frame. Small moving things, such as
dots, numbers and rings, do this too, so each stretch in the list was looked at by eye.
Run: python3 flash_scan.py FILM.mp4 (needs numpy and ffmpeg)."""
import sys,subprocess,numpy as np
W,H=480,270
p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-an','-sn','-vf',f'scale={W}:{H}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=10**8)
def g():
    b=p.stdout.read(W*H*3)
    return None if len(b)<W*H*3 else np.frombuffer(b,np.uint8).reshape(H//2,2,W//2,2,3).mean((1,3)).astype(np.uint8).astype(np.int16).max(-1)
T=lambda i:'%d:%05.2f'%(i//1800,i/30%60)
p2,p1=g(),g();hit=[];blk=[];i=2
while (c:=g()) is not None:
    a=np.abs(p1-p2);b=np.abs(c-p2);b1=np.abs(c-p1)
    k=((a>22)&(b1>22)&(b<9)).sum()
    if k>=14:hit.append((i-1,int(k)))
    if p1.mean()<4:blk.append(i-1)
    p2,p1=p1,c;i+=1
print('frames',i);q=[]
for i,k in hit:
    if q and i-q[-1][1]<=6:q[-1][1]=i;q[-1][2]=max(k,q[-1][2])
    else:q.append([i,i,k])
print('one-frame blips (from, to, most points)')
for a,b,k in q:print(' ',T(a),T(b),k)
r=[]
for i in blk:
    if r and i-r[-1][1]<=1:r[-1][1]=i
    else:r.append([i,i])
print('dark stretches (from, number of frames)')
for a,b in r:print(' ',T(a),b-a+1)
