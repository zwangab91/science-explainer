import numpy as np,sys
O=sys.argv[1].rstrip('/')+'/out/'
d=np.load(O+'dev1.npz');print('dev1',{k:d[k].shape for k in d.files},float(d['VD']))
VG=np.array([0,.1,.2,.3,.4,.45,.5,.55,.6,.65,.7,.8]);VDS=[0,.05,.15,.3,.45,.65]
for iv in(1,3,5):
    t=np.load(O+f'tab{iv}.npz');E=t['E'];x=t['x'];h=(E-E[:,:1]).max(1);I=t['I']
    print('VD',VDS[iv],'hill',np.round(h,3)[[0,3,6,9,11]],'I0 %.2e I.65 %.2e ratio %.2e'%(I[0],I[9],I[9]/I[0]),'swing mV/dec',np.round(1e3*np.diff(VG)[:5]/np.diff(np.log10(np.abs(I)))[:5],1),'right side',round(float(E[0,-1]-E[0,0]),3))
q=1.602e-19;e0=8.854e-14;es=11.7*e0;Vt=.02585;ni=1e10;NA=3e18;Cox=3.9*e0/2e-7;pb=Vt*np.log(NA/ni);W=np.sqrt(4*es*pb/q/NA);m=1+es/W/Cox
Vth=-(.56+pb)+2*pb+q*NA*W/Cox;print('my charge-sheet: phiB %.3f W %.1f nm m %.3f swing %.1f mV Vth %.3f'%(pb,W*1e7,m,Vt*np.log(10)*m*1e3,Vth))
for dV in(0,.05,.08):
    v=Vth-dV;F=lambda u:np.log1p(np.exp(u/2))**2;Is=2*m*300*Cox*1e5*Vt**2   # EKV
    I=lambda g:Is*(F((g-v)/m/Vt)-F(((g-v)/m-.3)/Vt));print('  Vth shift',dV,'Ioff %.2e Ion %.2e ratio %.1e'%(I(0),I(.65),I(.65)/I(0)))
for i in range(7):
    if i in(0,6):
        a=np.load(O+f'and{i}.npz');E=a['E']-a['E'][:,:1];x=a['x'];mid=(x>160)&(x<180);print('AND a=',a['K'][i],'b=0/.65 I %.2e %.2e'%(a['I'][0],a['I'][-1]),'mid E',np.round(E[:,mid].mean(1),3)[[0,-1]],'hill1',np.round(E[:,x<165].max(1),3)[[0,-1]],'hill2',np.round(E[:,x>175].max(1),3)[[0,-1]])
print('density/mm2 %.3g'%(19e9/103.8),'under 0.5mm disc %.3g'%(19e9/103.8*np.pi/16),'square %.3g'%(19e9/103.8*.25))
print('per grain',1.3e22/7.5e18,'free/atoms',5e22/1e10, 'len 13e21',len('13,000,000,000,000,000,000,000'.replace(',',''))-2)
