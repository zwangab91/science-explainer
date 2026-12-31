# Foucault's pendulum followed from OUTSIDE the turning Earth: only gravity (toward the Earth's centre) and the wire act on the ball.
# No Coriolis term and no turning is put in. The turning seen from the floor is then measured.
from math import *
OM=7.2921159e-5;R=6371e3;GM=9.82*R*R
def run(lat,L,A,hours,dt=.02,swing='east'):
    la=radians(lat);sl,cl=sin(la),cos(la);H=R+L
    w2=OM*OM
    # plumb line: gravity minus the pull needed to go round with the Earth
    gx=-GM/H**2*cl+w2*H*cl;gz=-GM/H**2*sl;g=hypot(gx,gz);ux,uz=-gx/g,-gz/g      # "up" along the plumb line, in the meridian plane
    x0,z0=(A,-sqrt(L*L-A*A)) if swing=='east' else (0,0)
    def frame(t): c,s=cos(OM*t),sin(OM*t);return (H*cl*c,H*cl*s,H*sl),(-s,c,0.),(-uz*c,-uz*s,ux),(ux*c,ux*s,uz)   # hook, east, north, up
    h,e,n,u=frame(0);r=[h[i]+x0*e[i]+z0*u[i] for i in range(3)];v=[-OM*r[1],OM*r[0],0.]                          # let go at rest on the turning floor
    def acc(t,r,v):
        h,_,_,_=frame(t);d=[r[i]-h[i] for i in range(3)];w=[v[0]+OM*h[1],v[1]-OM*h[0],v[2]];q=r[0]**2+r[1]**2+r[2]**2;k=-GM/(q*sqrt(q))
        a=[k*r[0]+w2*h[0],k*r[1]+w2*h[1],k*r[2]]                                 # relative to the hook, which itself goes round
        lam=(a[0]*d[0]+a[1]*d[1]+a[2]*d[2]+w[0]**2+w[1]**2+w[2]**2)/(L*L)       # the wire keeps its length
        return [k*r[i]-lam*d[i] for i in range(3)]
    t=0.;P=[];N=int(hours*3600/dt)
    for i in range(N):
        h,e,n,u=frame(t);d=[r[j]-h[j] for j in range(3)];P.append((sum(d[j]*e[j] for j in range(3)),sum(d[j]*n[j] for j in range(3))))
        k1=acc(t,r,v);v2=[v[j]+dt/2*k1[j] for j in range(3)];k2=acc(t+dt/2,[r[j]+dt/2*v[j] for j in range(3)],v2)
        v3=[v[j]+dt/2*k2[j] for j in range(3)];k3=acc(t+dt/2,[r[j]+dt/2*v2[j] for j in range(3)],v3);v4=[v[j]+dt*k3[j] for j in range(3)];k4=acc(t+dt,[r[j]+dt*v3[j] for j in range(3)],v4)
        r=[r[j]+dt/6*(v[j]+2*v2[j]+2*v3[j]+v4[j]) for j in range(3)];v=[v[j]+dt/6*(k1[j]+2*k2[j]+2*k3[j]+k4[j]) for j in range(3)];t+=dt
    q=[hypot(*p) for p in P];ends=[i for i in range(1,N-1) if q[i]>q[i-1] and q[i]>=q[i+1]];lows=[i for i in range(1,N-1) if q[i]<q[i-1] and q[i]<=q[i+1]]
    ang=[];o=0;pa=0
    for i in ends:
        a=atan2(P[i][1],P[i][0]);a-=pi*round((a-pa)/pi);ang.append(a);pa=a
    T=2*(ends[-1]-ends[0])*dt/(len(ends)-1);rate=degrees(ang[-1]-ang[0])/((ends[-1]-ends[0])*dt)*3600
    miss=[]
    for i in lows:                                                               # nearest distance to the centre, on the straight piece between samples
        for a,b in((P[i-1],P[i]),(P[i],P[i+1])):
            dx,dy=b[0]-a[0],b[1]-a[1];s=-(a[0]*dx+a[1]*dy)/(dx*dx+dy*dy)
            if 0<=s<=1: miss.append(abs(a[0]*dy-a[1]*dx)/hypot(dx,dy));break
    return T,rate,sum(miss)/max(1,len(miss))*1000
SID=2*pi/OM/3600
for name,lat,L,A in(('Pantheon',48.8462,67,3.),('North Pole',90,67,3.),('equator',0,67,3.),('South Pole 2001',-90,33,1.)):
    T,rate,miss=run(lat,L,A,.5);s=sin(radians(lat))
    print('%-16s one swing %.2f s; turns %+.2f deg/h (rule %+.2f); each return %.2f mm further; passes %.2f mm from the centre'%(name,T,rate,-15.041*s,abs(radians(rate))*T/3600*A*1000,miss))
s=sin(radians(48.8462))
print('full turn: Paris %.2f h = %d h %02d min, pole %.2f h'%(SID/s,int(SID/s),round((SID/s%1)*60),SID))
print('Paris floor speed %.0f km/h; steering per lap: Paris %.1f deg = %.3f of a turn, latitude 80 %.1f'%(OM*6378137*cos(radians(48.8462))/sqrt(1-.00669438*s*s)*3.6,360*s,s,360*sin(radians(80))))
print('11.3 deg/h means latitude %.1f; 2.1 deg/h means %.1f'%(degrees(asin(11.3/15.041)),degrees(asin(2.1/15.041))))
print('28 kg ball: lead %.1f cm across'%(200*(3*28/(4*pi*11340))**(1/3)))
print('small pendulum, 26.2 cm: %.2f s a swing'%(2*pi*sqrt(.262/9.81)))
