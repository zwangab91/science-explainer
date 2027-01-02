"""Twin Paradox, the corrected 11:44 cut: speed of the light on screen, in pixels a second at 1920 wide.
Run: python3 light_speed_corrected.py FILM.mp4 cues.json (needs numpy and ffmpeg; cues.json is in the film's source folder).
The cue times and the drawn places only choose where and when to look. The speed comes from the picture."""
import sys,json,numpy as np,light_tracker
from light_tracker import go
light_tracker.FILM=sys.argv[1]
def meas(nm,t0,T,x0,y0,x1,y1,a=.2,b=.8,pad=46):
    # expected straight leg (x0,y0)->(x1,y1) during t0..t0+T ; only used to place the window
    f=lambda w:(x0+(x1-x0)*w,y0+(y1-y0)*w)
    p,q=f(a),f(b);xa,xb=sorted((p[0],q[0]));ya,yb=sorted((p[1],q[1]))
    bx=[int(xa-pad)//2*2,int(ya-pad)//2*2,int(xb-xa+2*pad)//2*2,int(yb-ya+2*pad)//2*2]
    return go(nm,round((t0+a*T)*30)/30,int((b-a)*T*30),tuple(bx))
c=json.load(open(sys.argv[2]));M=c['marks'];L={l['id']:l for l in c['lines']}
s=lambda k:L[k]['s'][0];e=lambda k:L[k]['e']
TW=[s('c3')+.35,M['c_two']-.9,M['c_two']+.35];T5=s('c4')-1.85-TW[2]
yb,yt=706,444
for nm,t0,d in(('run 1',TW[0],TW[1]-TW[0]),('run 2',TW[2],T5)):
    A=[]
    A.append(meas(nm+' Ben clock up',t0+d/5*2,d/5,330,yb,330,yt))
    A.append(meas(nm+' Ben clock down',t0+d/5*3,d/5,330,yt,330,yb))
    A.append(meas(nm+' Ada clock leg1',t0,d/3,735,yb,735+349.3,yt))
    A.append(meas(nm+' Ada clock leg2',t0+d/3,d/3,735+349.3,yt,735+698.7,yb))
    print('   Ada/Ben %.3f'%(np.mean(A[2:])/np.mean(A[:2])))
BA=M['k_up']+.6;BCR=(M['k_meet']+.25-BA)/4;BB=M['k_too']+.05
v=[meas('race ship leg1',BA,BCR,960,530,960,295),meas('race ship leg2',BA+BCR,BCR,960,295,960,530)]
T=BCR/.6;x0=960-2*313.33
w=[meas('race Ben leg%d'%(i+1),BB+i*T,T,x0+i*313.33,530-235*(i%2),x0+(i+1)*313.33,295+235*(i%2)) for i in range(4)]
print('   Ben/ship %.3f'%(np.mean(w)/np.mean(v)),[float(round(z/np.mean(v),3)) for z in w])
# the faster ball and the heart: both are played faster on purpose, so only the steady speed and the slant (4 across, 3 up) count
BY=M['k_any']+.35;BYR=(M['k_g']-.9-BY)/6;BG=M['k_g']+.35;TH=(e('k3')-.2-BG)/4
for i in range(0,6):meas('faster leg%d'%(i+1),BY+i*BYR,BYR,360+i*200,530-150*(i%2),560+i*200,380+150*(i%2))
for i in range(4):meas('heart leg%d'%(i+1),BG+i*TH,TH,333.3+i*313.33,530-235*(i%2),333.3+(i+1)*313.33,295+235*(i%2))
