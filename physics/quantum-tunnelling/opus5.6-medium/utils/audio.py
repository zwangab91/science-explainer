import json,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt
src=open('PROJECT_FILES/general-relativity/source/audio.py').read()
SR=48000;TL=json.load(open('web/timeline.json'));L=TL['lines'];DUR=TL['dur'];N=int(DUR*SR)+SR
rng=np.random.default_rng(4);mus=np.zeros((N,2));fx=np.zeros((N,2));T=lambda i:L[i]['t0']
exec(src[src.index('def f(m)'):src.index('# sections')])          # synth voices shared with the relativity film
exec(src[src.index('def nz(d)'):src.index('# outdoor ambience')])
A=[[40,55,59,64,66],[36,55,60,64,67],[33,52,57,60,64],[35,54,57,63,66]]     # E minor, questioning
Bq=[[40,59,64,66,71],[43,59,62,66,71],[36,55,59,64,67],[38,57,62,66,69]]    # wave: flowing
Cd=[[33,52,55,60,64],[36,52,57,60,67],[40,52,55,59,66],[35,51,57,59,66]]
D=[[43,55,59,62,66],[38,57,62,66,69],[40,55,59,64,71],[36,55,60,64,67]]      # lift
secs=[(0,9.3,A,.8,.0),(9.3,T(5)-.6,Cd,.65,.35),(T(5)-.6,T(6)-.6,A,.5,.8),(T(6)-.6,T(10)-.4,Bq,.8,.7),(T(10)-.4,T(13)-.5,A,.6,.8),(T(13)-.5,T(15)-.5,Bq,.6,.7),(T(15)-.5,T(17)-.5,Cd,.75,.5),(T(17)-.5,T(18)-.5,D,.95,.8),(T(18)-.5,T(20)-.5,Cd,.75,.5),(T(20)-.5,T(22)-.5,Bq,.55,.85),(T(22)-.5,T(23)-.5,D,.8,.9),(T(23)-.5,DUR,D[1:]+D[:1],.95,.6)]
for a,b,ch,pg,pl in secs:
    n=max(1,round((b-a)/6.2));d=(b-a)/n
    for i in range(n):
        c=ch[i%4] if not(b==DUR and i==n-1) else D[0]
        for m in c[1:]:add(mus,pad(m,d+2.4),max(0,a+i*d-.3),.10*pg)
        s=np.arange(int((d+1.5)*SR))/SR;add(mus,(np.sin(2*np.pi*f(c[0])*s)+.35*np.sin(4*np.pi*f(c[0])*s))*env(len(s),1,1.4),a+i*d,.22*pg)
        pat=[1,2,3,4,3,2,4,3,1,3,2,4,3,4,2,3];st=d/16
        for k in range(16):
            if pl==0 or (rng.random()<.2 and k%4):continue
            tt=a+i*d+k*st
            if tt<DUR-4:add(mus,pluck(c[pat[k]]+12+(12 if k in(6,11) else 0),(.7+.3*(k%4==0))*rng.uniform(.75,1)),tt,.07*pl,rng.uniform(-.55,.55))
mus=filt(mus,5000)
def rumble(a,b,g,lo=110):x=filt(nz(b-a),lo)*4+filt(nz(b-a),[lo,500],'band')*.5;add(fx,x*env(len(x),.9,.9)[:,None],a,g)
rumble(0,9.6,.20);e=L[0]['t1'];add(fx,boom(4),e,.5);add(fx,ping(76,3),e+.05,.05);add(fx,ping(83,3),e+.05,.04);add(fx,whoosh(1.9,150,2200,.93),7.5,.6)
rumble(9.3,T(5)-1,.10);add(fx,whoosh(3,100,700,.6),13.2,.25);x=T(2)
add(fx,whoosh(2.8,150,1500,.9),x+.3,.35);add(fx,ping(88),x+3.7,.08);g0=T(3)-.3
add(fx,whoosh(4.4,100,900,.9),g0,.35)
for i in range(24):add(fx,ping(84+i%5*2,.3),g0+4.5+i*.11,.022,-.6+i*.05)
add(fx,whoosh(3,80,700,.4),g0+9,.3)
t0=T(5)-.5+.9;D0=7.11/1.45
for k in range(3):
    s=t0+k*D0
    if s+D0<T(6)+.3:n=int(D0*SR);q=np.linspace(0,1,n);v=np.abs(np.cos(np.pi*np.clip((q-.3)/.4,0,1)));add(fx,filt(filt(rng.standard_normal(n),[90,420],'band'),420)*(v**1.2)*env(n,.15,.15),s,.30)
# the wave: water-like swell
def swell(a,b,g):x=filt(nz(b-a),[180,900],'band');t=np.arange(len(x))/SR;x*=(.6+.4*np.sin(t*2.1))[:,None]*env(len(x),1.2,1.2)[:,None];add(fx,x,a,g)
swell(T(6)+1,T(7)+7.4,.13);add(fx,ping(76,2),T(7)+1.2,.06);add(fx,boom(3),T(8)-.4,.4);add(fx,thud(.6,60),T(8)-.4,.2);swell(T(8),T(9)+7,.05)
t1=T(11);dots=json.load(open('web/sim.json'))
for i,x in enumerate(dots['dots']):
    ta=t1+(.3+i*.75 if i<4 else 3.3+(i-4)*.047);r=x>1.3;add(fx,ping(91 if r else 74+rng.integers(0,3)*2,.8 if r else .25),ta,.07 if r else .025,.6 if r else -.5)
add(fx,ping(83,3),L[12]['t1']-.6,.06);add(fx,boom(3),L[12]['t1']-.7,.3)
for q in(5.4,7.1,9.7):add(fx,ping(79,1.5),T(13)+q,.06)
k0=T(14)-.4
for i in range(3):add(fx,filt(thud(1,130),1500),k0-.35+1.5*(i+.5),.55/(1+i*.6))
for i in range(60):
    q=3.1+i*.3 if i<10 else 6.1+(i-10)*.07
    if q<9.6:add(fx,ping(96,.12),k0+q,.02,rng.uniform(-.7,.7))
swell(T(15),T(16)-.3,.10);u=T(16)-.35
for i in range(3):add(fx,thud(.5,90),u-.7+1.75*(i+.5),.28)
add(fx,boom(4),u+6.3,.55);add(fx,ping(83,3),u+6.35,.09);add(fx,ping(88,3),u+6.35,.06)
rumble(T(17)-.4,T(18)-.6,.17);a0=T(18)-.4
for i in range(26):add(fx,filt(thud(.4,100),700),a0+3+i*.42,.07)
x=T(19)+6.95;add(fx,thud(1,60),x-.35,.5);add(fx,whoosh(2.5,200,1800,.12),x-.35,.35);add(fx,ping(86,2),x-.35,.07)
add(fx,whoosh(2.2,200,1800,.9),T(20)+2.4,.35);v=T(21)
add(fx,whoosh(1.2,90,700,.7),v+1.9,.4);add(fx,ping(64,2),v+2.0,.08)
for i in range(30):add(fx,ping(88+rng.integers(0,4)*2,.3),v+3.2+i*.09,.022,rng.uniform(0,.7))
add(fx,whoosh(1.2,90,600,.7),v+6.1,.35);add(fx,thud(.8,70),v+7.0,.4)
swell(T(22)+1,T(23)-.6,.09)
for a in(T(23)-.4,T(23)+4.2,T(23)+8.4):x=filt(nz(4.6),[200,1600],'band');add(fx,x*env(len(x),1.9,2.4)[:,None],a,.15)
exec(src[src.index('# reverb'):].replace("sf.write('out/mix.wav'","sf.write('out/mix0.wav'"))
