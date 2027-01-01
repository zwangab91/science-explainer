// Real mechanics of a peg board: N steel balls as discs in a vertical plane (mm, s). Spring-dashpot contacts with friction and spin.
// usage: galton seed N out.bin tmax fps  [single]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <array>
#include <random>
using namespace std; typedef double D;
const D P=PP,DY=P*.8660254,PR=PRR,G=9810; const int ROWS=RR; const D BW=3; // pitch, row gap, peg radius, slot width
struct Seg{D x0,y0,x1,y1,r;};
int main(int c,char**v){int seed=atoi(v[1]),N=atoi(v[2]);D T=atof(v[4]);int fps=atoi(v[5]);bool single=c>6;mt19937_64 g(seed);uniform_real_distribution<D> U(0,1);
 const D R=.55,W=45,YB=-ROWS*DY-112; // half width, floor
 // pegs: row k at y=-k*DY
 vector<array<D,2>> pg;for(int k=0;k<ROWS;k++)for(D x=-60+(k%2)*P/2;x<=60;x+=P)if(fabs(x)<W-1.2)pg.push_back({x,-k*DY});
 vector<Seg> sg;sg.push_back({-W,60,-W,YB-5,0});sg.push_back({W,60,W,YB-5,0});sg.push_back({-W-5,YB,W+5,YB,0});
 D bt=-ROWS*DY-4;for(D x=-W+BW;x<W-.5;x+=BW)sg.push_back({x,bt,x,YB,.15});
 D ow=2.3; // half opening of the funnel
 sg.push_back({-W,34,-ow,7,.3});sg.push_back({W,34,ow,7,.3});sg.push_back({-ow,7,-ow,4.2,.3});sg.push_back({ow,7,ow,4.2,.3});
 // balls start as a loose heap in the funnel
 vector<D> x(N),y(N),vx(N),vy(N),w(N),a(N),fx(N),fy(N),tq(N);
 if(single){for(int i=0;i<N;i++){x[i]=(U(g)-.5)*1.5;y[i]=5;vy[i]=-150;}}
 else{int i=0;D yy=9;while(i<N){D hw=min(W-1,ow+(yy-7)*(W-ow)/27)-1.2;for(D q=-hw;q<=hw&&i<N;q+=1.16){x[i]=q+U(g)*.04;y[i]=yy+U(g)*.03;i++;}yy+=1.16;}
  for(int k=0;k<N;k++){vx[k]=(U(g)-.5)*60;vy[k]=(U(g)-.5)*60;} sg[0].y0=sg[1].y0=yy+30;}
 // mass 1 per ball; k from max overlap, damping from restitution .55
 const D K=1/(2.5e-5*2.5e-5)*1.0,e=EE,le=log(e),z=-le/sqrt(M_PI*M_PI+le*le),Cn=2*z*sqrt(K),Cnp=2*z*sqrt(K*.5)*1.0,mu=.18,Ct=Cn*.5,I=.4*R*R,dt=4e-6;
 const D cs=1.3;int nx=int((2*W+4)/cs)+1;D top=sg[0].y0+5;int ny=int((top-YB+4)/cs)+1;vector<int> hd(nx*ny),nxt(N);
 vector<vector<int>> cp(nx*ny),cg(nx*ny);auto cell=[&](D X,D Y){int i=int((X+W+2)/cs),j=int((Y-YB+2)/cs);i=max(0,min(nx-1,i));j=max(0,min(ny-1,j));return j*nx+i;};
 for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){D X=(i+.5)*cs-W-2,Y=(j+.5)*cs+YB-2;for(size_t p=0;p<pg.size();p++)if(hypot(pg[p][0]-X,pg[p][1]-Y)<PR+R+cs)cp[j*nx+i].push_back(p);
  for(size_t s=0;s<sg.size();s++){auto&S=sg[s];D dx=S.x1-S.x0,dy=S.y1-S.y0,t=((X-S.x0)*dx+(Y-S.y0)*dy)/(dx*dx+dy*dy);t=max(0.,min(1.,t));if(hypot(S.x0+t*dx-X,S.y0+t*dy-Y)<S.r+R+cs)cg[j*nx+i].push_back(s);}}
 FILE*f=fopen(v[3],"wb");vector<float> o(3*N);long ns=long(T/dt),ev=lround(1/dt/fps);
 vector<array<int,2>> pairs;vector<int> cl(N);
 auto fixc=[&](int i,D nxx,D nyy,D ov){D vn=vx[i]*nxx+vy[i]*nyy,tx=-nyy,ty=nxx,vt=vx[i]*tx+vy[i]*ty-w[i]*R;D Fn=K*ov-Cn*vn;if(Fn<0)Fn=0;D Ft=-Ct*vt,m=mu*Fn;if(Ft>m)Ft=m;if(Ft<-m)Ft=-m;fx[i]+=Fn*nxx+Ft*tx;fy[i]+=Fn*nyy+Ft*ty;tq[i]-=R*Ft;};
 for(long s=0;s<ns;s++){
  if(s%ev==0){for(int i=0;i<N;i++){o[3*i]=x[i];o[3*i+1]=y[i];o[3*i+2]=a[i];}fwrite(o.data(),4,3*N,f);}
  if(s%8==0){ // neighbour list, skin .12 mm
   fill(hd.begin(),hd.end(),-1);for(int i=0;i<N;i++){cl[i]=cell(x[i],y[i]);nxt[i]=hd[cl[i]];hd[cl[i]]=i;}
   pairs.clear();for(int i=0;i<N;i++){int q=cl[i],cx=q%nx,cy=q/nx;for(int b=max(0,cy-1);b<=min(ny-1,cy+1);b++)for(int d=max(0,cx-1);d<=min(nx-1,cx+1);d++)for(int j=hd[b*nx+d];j>=0;j=nxt[j])if(j<i){D ax=x[i]-x[j],ay=y[i]-y[j];if(ax*ax+ay*ay<(2*R+.15)*(2*R+.15))pairs.push_back({i,j});}}}
  for(int i=0;i<N;i++){fx[i]=0;fy[i]=-G;tq[i]=0;
   for(int p:cp[cl[i]]){D ax=x[i]-pg[p][0],ay=y[i]-pg[p][1],d2=ax*ax+ay*ay,r=PR+R;if(d2<r*r){D d=sqrt(d2);fixc(i,ax/d,ay/d,r-d);}}
   for(int p:cg[cl[i]]){auto&S=sg[p];D dx=S.x1-S.x0,dy=S.y1-S.y0,t=((x[i]-S.x0)*dx+(y[i]-S.y0)*dy)/(dx*dx+dy*dy);t=max(0.,min(1.,t));D ax=x[i]-S.x0-t*dx,ay=y[i]-S.y0-t*dy,d2=ax*ax+ay*ay,r=S.r+R;if(d2<r*r){D d=sqrt(d2);fixc(i,ax/d,ay/d,r-d);}}
   // faint rubbing on the glass and air drag
   fx[i]-=.6*vx[i];fy[i]-=.6*vy[i];}
  if(!single)for(auto&q:pairs){int i=q[0],j=q[1];D ax=x[i]-x[j],ay=y[i]-y[j],d2=ax*ax+ay*ay;if(d2<4*R*R){D d=sqrt(d2),nX=ax/d,nY=ay/d,ux=vx[i]-vx[j],uy=vy[i]-vy[j],vn=ux*nX+uy*nY,tx=-nY,ty=nX,vt=ux*tx+uy*ty-(w[i]+w[j])*R;D Fn=K*.5*(2*R-d)-Cnp*.5*vn;if(Fn<0)Fn=0;D Ft=-Ct*.5*vt,m=mu*Fn;if(Ft>m)Ft=m;if(Ft<-m)Ft=-m;D X=Fn*nX+Ft*tx,Y=Fn*nY+Ft*ty;fx[i]+=X;fy[i]+=Y;fx[j]-=X;fy[j]-=Y;tq[i]-=R*Ft;tq[j]-=R*Ft;}}
  for(int i=0;i<N;i++){vx[i]+=fx[i]*dt;vy[i]+=fy[i]*dt;w[i]+=tq[i]/I*dt;x[i]+=vx[i]*dt;y[i]+=vy[i]*dt;a[i]+=w[i]*dt;}
 }fclose(f);}
