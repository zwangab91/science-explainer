# final cut: untouched 8 s segments copied as they are, everything else re-encoded with the same settings
import json,subprocess
from concurrent.futures import ThreadPoolExecutor
P=json.load(open('patch.json'));F=P['shift'];J=[tuple(map(int,l.split())) for l in open('jobs.txt')]
V='-an -c:v libx264 -preset faster -crf 16 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709'
out=[];cmd=[];tot=0
def old(a,b):
    global tot
    while a<b:
        k=a//240;e=min(b,(k+1)*240,7412);src=f'seg/{k:03d}.mp4'
        if a==k*240 and e==min((k+1)*240,7412): out.append(src)
        else:
            o=f'seg3/o{a}.mp4';cmd.append(f'ffmpeg -v error -y -i {src} -vf "trim=start_frame={a-k*240}:end_frame={e-k*240},setpts=PTS-STARTPTS" -r 30 {V} {o}');out.append(o)
        tot+=e-a;a=e
t=0
for a,b in P['ranges']:
    old(t-(F if t else 0),a-(F if t else 0))
    for x,y in J:
        if a<=x<b: o=f'seg3/n{x}.mp4';cmd.append(f'ffmpeg -v error -y -i seg2/{x}.mp4 -r 30 {V} {o}');out.append(o);tot+=y-x
    t=b
old(t-F,7412)
list(ThreadPoolExecutor(4).map(lambda c:subprocess.run(c,shell=True,check=True),cmd))
open('list.txt','w').write(''.join(f"file '{o}'\n" for o in out));print(tot,len(out))
