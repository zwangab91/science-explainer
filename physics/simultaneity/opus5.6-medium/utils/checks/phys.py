# First-principles check of every number in the film. Lengths in metres, c-time in metres unless noted.
import numpy as np
c=299792458.;v=.6;g=1/np.sqrt(1-v*v);ns=1e9/c
L=lambda t,x,v=v:((t-v*x)/np.sqrt(1-v*v),(x-v*t)/np.sqrt(1-v*v))
f=(0,12.);b=(0,-12.)
print('gamma',g,'train rest length',24*g,'platform marks seen from train',24/g)
print('strikes in train frame (t ns, x m): front',L(*f)[0]*ns,L(*f)[1],' back',L(*b)[0]*ns,L(*b)[1])
print('delay ns',(L(*b)[0]-L(*f)[0])*ns,'= gamma v L/c^2',g*v*24*ns)
# meetings, platform frame: front 12-t=vt ; back -12+t=vt ; Maya t=12
ev={'front->Leo':(12/(1+v),v*12/(1+v)),'back->Leo':(12/(1-v),v*12/(1-v)),'both->Maya':(12.,0.)}
for k,e in ev.items():print(k,'platform t %.2f ns x %.2f'%(e[0]*ns,e[1]),'| train t %.2f ns x %.2f'%(L(*e)[0]*ns,L(*e)[1]))
# in train frame each flash covers 15 m to Leo at c
assert np.isclose(L(*ev['front->Leo'])[0]-L(*f)[0],15) and np.isclose(L(*ev['back->Leo'])[0]-L(*b)[0],15)
assert np.isclose(L(*ev['both->Maya'])[0]-L(*f)[0],15+9) and np.isclose(L(*ev['both->Maya'])[0]-L(*b)[0],15-9)
# opposite train
print('train going the other way: front/right bolt %.1f ns, back/left bolt %.1f ns'%(L(*f,-v)[0]*ns,L(*b,-v)[0]*ns))
# causal order: strike -> light at Maya, all frames
for w in np.linspace(-.999,.999,2001):assert L(12,0,w)[0]>L(0,12,w)[0]
print('bolts interval^2 = %.0f (spacelike)'%(0-24**2))
# baseballs (Galilean) train 20 m/s, balls 40 m/s, Leo 15 m from each end
print('balls: arrive',15/(40+20),15/(40-20),'s; residual relativity effect',20*30/c**2,'s')
print('airliner 250 m/s x 4000 km:',250*4e6/c**2*1e9,'ns')
a=6378137.;Om=7.2921151467e-5;print('equator Sagnac',2*Om*np.pi*a*a/c**2*1e9,'ns')
ly=c*365.25*86400
for d in(2.5e6,2.54e6):print('Andromeda walk 1.4 m/s, %g ly:'%d,1.4*d*ly/c**2/86400,'days')
