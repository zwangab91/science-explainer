import numpy as np,re,sys
S=sys.argv[1].rstrip('/')+'/'
sh=open(S+'web/shots.js').read()+open(S+'web/real.js').read()+open(S+'web/sets.js').read()
for m in sorted(set(re.findall(r"0\.0{5,}\d+(?: joules)?",sh))):
    n=m.split()[0];print(m,'=',float(n),'zeros',len(n.split('.')[1])-1)
k=1.380649e-23;q=k*293.15*np.log(2);print('kTln2 %.3e  TB %.2e  mosquito %.1e  N2 mean %.0f rms %.0f'%(q,8e12*q,.5*1e-6*.4**2,np.sqrt(8*8.314*293.15/np.pi/.028),np.sqrt(3*8.314*293.15/.028)))
S0=3.2
def T(z,h):v2=(z[h,2]**2);return 293.15*v2.mean()/(2*S0*S0)-273.15
for f in('hook','sort','open','open2','flap'):
    a=np.fromfile(S+f'web/sim/{f}.bin','<f4');n=(len(a)*4-0);
    print(f,len(a),len(a)/242)
