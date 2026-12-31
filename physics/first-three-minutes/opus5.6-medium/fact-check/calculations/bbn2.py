import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bbn.py')).read().split("f=lambda tt")[0])
tt=out[:,0];TT=out[:,1]
def rhob(TK): a=((4*np.pi**2/45*(2.7255/K)**3)/ent(TK/K))**(1/3); return .02237*1.878e-29*1e3/a**3*1e-3 # g/cm3
def R(T9):
    a=T9**(1/3)
    pn=4.742e4*(1-.8504*T9**.5+.4895*T9-.09623*T9**1.5+8.471e-3*T9**2-2.8e-4*T9**2.5)
    inv=4.71e9*T9**1.5*np.exp(-25.82/T9)*pn
    ddn=3.95e8/a**2*np.exp(-4.259/a)*(1+.098*a+.765*a*a+.525*T9+9.61e-3*a**4+.0167*a**5)
    ddp=4.17e8/a**2*np.exp(-4.258/a)*(1+.0978*a+.518*a*a+.355*T9-.0111*a**4-.0181*a**5)
    hnp=7.21e8*(1-.508*T9**.5+.228*T9)
    td=1.063e11/a**2*np.exp(-4.559/a-(T9/.0754)**2)*(1+.092*a-.375*a*a-.242*T9+33.82*a**4+55.42*a**5)+8.047e8/a**2*np.exp(-.4857/T9)
    hd=5.021e10/a**2*np.exp(-7.144/a-(T9/.27)**2)*(1+.058*a+.603*a*a+.245*T9+6.97*a**4+7.19*a**5)+5.212e8/T9**.5*np.exp(-1.762/T9)
    return pn,inv,ddn,ddp,hnp,td,hd
def rhs(Y,r,lnp,lpn,rh):
    n,p,d,t3,h,a4=Y; pn,inv,ddn,ddp,hnp,td,hd=r
    f1=rh*pn*n*p-inv*d; f2=rh*ddn*d*d/2; f3=rh*ddp*d*d/2; f4=rh*hnp*h*n; f5=rh*td*t3*d; f6=rh*hd*h*d; w_=lnp*n-lpn*p
    return np.array([-w_-f1+f2-f4+f5, w_-f1+f3+f4+f6, f1-2*f2-2*f3-f5-f6, f3+f4-f5, f2-f4-f6, f5+f6])
i0=np.argmin(abs(TT-5e9)); Y=np.array([out[i0,2],1-out[i0,2],1e-12,0,0,0]); t=tt[i0]; res=[]
lt=np.log(tt)
Llnp=np.interp(lt,lt,L[:len(tt),0]);Llpn=L[:len(tt),1]
while t<1500:
    dt=min(t*2e-3,1.0); t1=t+dt; TK=np.interp(t1,tt,TT); r=R(TK/1e9); rh=rhob(TK); a_=np.interp(t1,tt,Llnp); b_=np.interp(t1,tt,Llpn)
    Z=Y.copy()
    for _ in range(12):
        F=Z-Y-dt*rhs(Z,r,a_,b_,rh); J=np.eye(6)
        for j in range(6):
            e_=max(abs(Z[j])*1e-6,1e-20); D=Z.copy(); D[j]+=e_; J[:,j]-=dt*(rhs(D,r,a_,b_,rh)-rhs(Z,r,a_,b_,rh))/e_
        dZ=np.linalg.solve(J,F); Z-=dZ
        if np.max(abs(dZ))<1e-13: break
    Y=np.maximum(Z,0); t=t1; res.append((t,TK,*Y))
res=np.array(res); He=4*res[:,7]; fin=He[-1]
print('final Yp %.4f D/H %.3g'%(fin,res[-1,4]/res[-1,3]))
for q in (.1,.5,.9): k=np.argmax(He>q*fin); print('He %d%% at %.0f s = %d:%02d, T=%.3g'%(q*100,res[k,0],res[k,0]//60,res[k,0]%60,res[k,1]))
for s in (180,200,222,240,291,300): k=np.argmin(abs(res[:,0]-s)); print(s,'free n',res[k,2],'n/p total',(res[k,2]+res[k,4]+2*res[k,5]+res[k,6]+2*res[k,7]),'He',He[k])
