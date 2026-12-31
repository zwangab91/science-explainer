"""First-principles numbers for 'What If You Fell Into the Sun?' from Model S (Christensen-Dalsgaard et al. 1996)."""
import numpy as np,re,json
from scipy.integrate import cumulative_trapezoid as ct, trapezoid as tz
s=open('/root/ref/ms/fgong').read().split('\n')
nn,ic,iv,iver=map(int,s[4].split())
v=[float(l[i:i+16]) for l in s[5:] for i in range(0,len(l.rstrip()),16) if l[i:i+16].strip()]
g=v[:ic];m=np.array(v[ic:ic+nn*iv]).reshape(nn,iv)[::-1]
G,c,a,sb,k,mu_=6.674e-8,2.998e10,7.5657e-15,5.6704e-5,1.3807e-16,1.6605e-24
M,R,L=g[0],g[1],g[2]
r=m[:,0];T=m[:,2];P=m[:,3];rho=m[:,4];Lr=m[:,6];kap=m[:,7];eps=m[:,8];q=np.exp(m[:,1])*M
q[0]=0;l=1/(kap*rho)
np.savez('/root/sun/model.npz',r=r/R,T=T,P=P,rho=rho,l=l,q=q/M,L=Lr/L,kap=kap,eps=eps)
if __name__=='__main__':
    at=lambda x,y:np.interp(x*R,r,y)
    print('M,R,L',M,R,L,'n',nn)
    print('centre T %.3e rho %.1f P %.3e bar %.3e eps*rho W/m3 %.1f l_c um %.1f'%(T[0],rho[0],P[0],P[0]/1e6,eps[0]*rho[0]*.1,l[0]*1e4))
    for x in(0,.1,.2,.3,.4,.5,.6,.7,.713,.8,.9,.95,.98,.99,.995,.998,.999,.9995,1): print(x,'T %.3g rho %.3g mfp cm %.3g gravity/g_sun %.2f'%(at(x,T),at(x,rho),at(x,l),(at(x,q)/M/max(x,1e-9)**2)))
    d=(R-r)/1e5
    for y in(0,100,200,300,500,1000,2000,3000,5000,7000): print('depth km',y,'T %.4g rho %.3g mfp m %.3g'%tuple(np.interp(y,d[::-1],z[::-1]) for z in(T,rho,l/100)))
    for n,h in(('half metre',50),('10m',1000),('1km',1e5)): i=np.where((l<h)&(r/R>.7))[0][-1];print('mfp <',n,'below depth km',d[i],'fraction',1-r[i]/R)
    # floating depths
    for n,w in(('human',.985),('water',1),('aluminium',2.7),('iron',7.87),('lead',11.34),('gold',19.3),('osmium',22.6)): x=np.interp(-w,-rho,r/R);print(n,'floats r/R %.3f, %.0f%% of way down'%(x,100*(1-x)), 'T %.2e'%at(x,T))
    # infall from rest at 1 au to surface, seconds
    AU=1.496e13;GM=G*M;x=R/AU
    t=np.sqrt(AU**3/(2*GM))*(np.sqrt(x*(1-x))+np.arccos(np.sqrt(x)));vv=np.sqrt(2*GM*(1/R-1/AU));print('fall days',t/86400,'speed km/s',vv/1e5,'km/h',vv/1e5*3600, 'light crossing s',R/c,'to earth s',(AU-R)/c)
    phi=ct(G*q[1:]/r[1:]**2,r[1:],initial=0);v2=vv**2+2*(phi[-1]-phi);print('no-drag time to centre min',tz(1/np.sqrt(v2),r[1:])/60,'centre speed',np.sqrt(v2[0])/1e5)
    # photon random walk: mean first exit time/number of steps/path from centre to rb
    for rb in(.713,.98): 
        j=r<=rb*R;tt=tz(r[j]/(l[j]*c),r[j]);N=tz(r[j]/l[j]**2,r[j]);print('walk to',rb,'yr',tt/3.156e7,'steps %.2e'%N,'mean step cm',tt*c/N,'path ly',tt/3.156e7)
        # energy: heat stored in gas slows it: D_eff = D * (4aT^3)/(rho cp)
        cp=2.5*k/(.6*mu_);cr=(4*a*T**3/(rho*cp))[j];print('  energy pulse yr %.2e'%(tz(r[j]/(l[j]*c*cr/(1+cr)),r[j])/3.156e7))
    Uth=tz(1.5*P*4*np.pi*r**2,r);print('thermal/L yr %.2e'%(Uth/L/3.156e7),'Urad/L yr %.2e'%(tz(a*T**4*4*np.pi*r**2,r)/L/3.156e7))
    print('check L rad at .5: ratio',(-16*np.pi*(.5*R)**2*a*c*at(.5,T)**3/3*at(.5,l)*np.interp(.5*R,r,np.gradient(T,r)))/at(.5,Lr))
    i=np.where(Lr>.5*L)[0][0];print('half of light made inside r/R',r[i]/R, '99%',r[np.where(Lr>.99*L)[0][0]]/R)
    print('photon multiplication ~',T[0]/5772)
    # visible brightness and colour of black body
    from math import exp
    B=lambda w,T:1/(w**5*(np.exp(1.43878e-2/(w*T))-1))
    w=np.arange(380,781,5)*1e-9;wn=w*1e9
    gs=lambda x,m,a,b:np.exp(-.5*((x-m)*np.where(x<m,a,b))**2)
    X=1.056*gs(wn,599.8,.0264,.0323)+.362*gs(wn,442,.0624,.0374)-.065*gs(wn,501.1,.049,.0382);Y=.821*gs(wn,568.8,.0213,.0247)+.286*gs(wn,530.9,.0613,.0322);Z=1.217*gs(wn,437,.0845,.0278)+.681*gs(wn,459,.0385,.0725)
    XR=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]]);Y0=(B(w,5772)*Y).sum()
    out={}
    for t_ in(3800,4500,5000,5772,6500,8000,1e4,2e4,5e4,1e5,1e6,1.55e7):
        S=np.array([(B(w,t_)*z).sum() for z in(X,Y,Z)]);rgb=XR@S;print('T',t_,'lum x surface %.3g'%(S[1]/Y0),'rgb',np.round(rgb/rgb.max(),3))
    # scale height => sight length at the surface
    H=k*5772/(1.3*mu_*2.74e4);print('scale height km',H/1e5)
    i=np.argmin(abs(T-5772));print('surface: rho',rho[i],'mfp km',l[i]/1e5,'air/that',1.225e-3/rho[i]); print('person 70kg core W',.07*eps[0]*rho[0]*.1, '1m^3 at centre kg',rho[0]*1000)
