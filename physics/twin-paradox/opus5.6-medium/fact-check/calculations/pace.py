"""Twin Paradox: how fast each sentence is spoken, measured from the clean narration track.
A sentence runs from its first to its last sound above a low threshold; pauses inside it count, the pause after it does not.
Run: python3 pace.py narration.flac cues.json (needs numpy and ffmpeg; both files are in the film's rebuild package)."""
import sys,json,re,subprocess,numpy as np
q=json.load(open(sys.argv[2]));sr=24000;h=240
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same')[::h]);th=e.max()*.012;act=e>th
R=[]
for l in q['lines']:
    S=l['s']+[l['e']+.3]
    for i,tx in enumerate(l['text']):
        a,b=int(S[i]*100)-5,int(S[i+1]*100)-2;k=np.nonzero(act[max(a,0):b])[0]
        if not len(k):continue
        d=(k[-1]-k[0])/100;n=len(re.findall(r"[A-Za-z0-9']+",tx));R.append((n/d*60,d,n,l['id'],S[i],tx,(b-a)/100-k[-1]/100))
print('speech total words',sum(r[2] for r in R));print('the fastest sentences')
for r in sorted(R,reverse=True)[:22]:print('%.0f wpm %.1fs %s %d:%04.1f %s'%(r[0],r[1],r[3],r[4]//60,r[4]%60,r[5]))
print('the passages with the ball (k), the turn and the detour (g), and her "now" (x4)')
for r in R:
    if r[3] in('k1','k2','k3','g2','g3','g5','x4'):print('%3.0f %s %d:%04.1f pause %.1f  %s'%(r[0],r[3],r[4]//60,r[4]%60,r[6],r[5]))
