// Thin elastic sheet: constant-strain triangles (St Venant-Kirchhoff) + hinge bending, explicit time steps in double precision.
// KNOWN FLAW: the hinge bending is inaccurate. On the pizza's fan mesh it is 31% too stiff along the slice, 32% too soft across it, about
// three times too stiff in twist, and has an effective Poisson ratio of -0.25. A finer mesh does not cure it. See bending_check.py and BUILD.md.
// Do not reuse it where the numbers matter. The film's shapes fit a base 2.5 mm thick with a stiffness of 11 MPa, not the inputs in pizza_sim.py.
#include <vector>
#include <cmath>
#include <cstring>
#include <map>
#include <algorithm>
using namespace std; typedef double d;
struct V{d x,y,z;V operator+(V o)const{return{x+o.x,y+o.y,z+o.z};}V operator-(V o)const{return{x-o.x,y-o.y,z-o.z};}V operator*(d s)const{return{x*s,y*s,z*s};}};
static d dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static V cr(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
struct H{int a,b,c,e;d k;};struct T{int i,j,k;d D[4],A;};
static vector<T>tr;static vector<H>hg;static vector<d>m;static vector<V>v;static int n;static d Eh,nu,rho;
extern "C"{
void sh_init(int nv,int nt,const d*rest,const int*t,d Eh_,d nu_,d B,d rho_,const d*Bmul){n=nv;Eh=Eh_;nu=nu_;rho=rho_;tr.clear();hg.clear();m.assign(n,0);v.assign(n,{0,0,0});map<pair<int,int>,vector<int>>ed;
 for(int q=0;q<nt;q++){int i=t[3*q],j=t[3*q+1],k=t[3*q+2];d a=rest[2*j]-rest[2*i],c=rest[2*j+1]-rest[2*i+1],b=rest[2*k]-rest[2*i],e=rest[2*k+1]-rest[2*i+1];d det=a*e-b*c;T x{i,j,k,{e/det,-b/det,-c/det,a/det},fabs(det)/2};tr.push_back(x);for(int s:{i,j,k})m[s]+=rho*x.A/3;
  int w[3]={i,j,k};for(int s=0;s<3;s++){int p=w[s],r=w[(s+1)%3],o=w[(s+2)%3];ed[{min(p,r),max(p,r)}].push_back(o);ed[{min(p,r),max(p,r)}].push_back(q);}}
 for(auto&g:ed)if(g.second.size()==4){int a=g.first.first,b=g.first.second;d dx=rest[2*a]-rest[2*b],dy=rest[2*a+1]-rest[2*b+1];hg.push_back({a,b,g.second[0],g.second[2],B*.5*(Bmul[a]+Bmul[b])*(dx*dx+dy*dy)/(tr[g.second[1]].A+tr[g.second[3]].A)});}}
void sh_vel0(){for(auto&a:v)a={0,0,0};}
// advance: X positions; fixed flags with target start/end; gravity g; extra force on vertices
void sh_run(d*Xp,const int*fix,const d*X0,const d*X1,const d*ext,d g,d damp,d bdamp,d dt,int steps,d*strain,d*energy){V*X=(V*)Xp;vector<V>F(n);d eb=0,es=0;
 for(int s=0;s<=steps;s++){eb=es=0;for(int i=0;i<n;i++)F[i]=V{0,-g*m[i],0}+((V*)ext)[i];
  for(auto&t:tr){V a=X[t.j]-X[t.i],b=X[t.k]-X[t.i];V f1=a*t.D[0]+b*t.D[2],f2=a*t.D[1]+b*t.D[3];d e1=.5*(dot(f1,f1)-1),e2=.5*(dot(f2,f2)-1),e3=.5*dot(f1,f2);d c=Eh/(1-nu*nu);d s1=c*(e1+nu*e2),s2=c*(e2+nu*e1),s3=c*(1-nu)*e3;es+=.5*t.A*(s1*e1+s2*e2+2*s3*e3);
   V p1=f1*s1+f2*s3,p2=f1*s3+f2*s2;V fj=(p1*t.D[0]+p2*t.D[1])*(-t.A),fk=(p1*t.D[2]+p2*t.D[3])*(-t.A);F[t.j]=F[t.j]+fj;F[t.k]=F[t.k]+fk;F[t.i]=F[t.i]-fj-fk;
   if(s==steps&&strain){d tm=.5*(e1+e2),r=sqrt(.25*(e1-e2)*(e1-e2)+e3*e3);d*o=strain+4*(&t-&tr[0]);o[0]=tm+r;o[1]=tm-r;o[2]=e1;o[3]=e2;}}
  for(auto&h:hg){V x0=X[h.a],x1=X[h.b],x2=X[h.c],x3=X[h.e];V e=x1-x0;V n1=cr(x2-x0,x2-x1),n2=cr(x3-x1,x3-x0);d L=sqrt(dot(e,e)),a1=dot(n1,n1),a2=dot(n2,n2);V N1=n1*(-1/a1),N2=n2*(-1/a2);d sn=dot(cr(n1,n2),e)/(L*sqrt(a1*a2)),cs=dot(n1,n2)/sqrt(a1*a2);d th=atan2(sn,cs);
   V u0=N1*L,u1=N2*L;V g2=u0,g3=u1;V ga=N1*(dot(x2-x1,e)/L)+N2*(dot(x3-x1,e)/L),gb=(N1*(dot(x2-x0,e)/L)+N2*(dot(x3-x0,e)/L))*-1;
   d rate=dot(g2,v[h.c])+dot(g3,v[h.e])+dot(ga,v[h.a])+dot(gb,v[h.b]);
   d q=-(h.k*th+ -h.k*bdamp*rate*-1);eb+=.5*h.k*th*th;
   F[h.c]=F[h.c]+g2*(q);F[h.e]=F[h.e]+g3*(q);F[h.a]=F[h.a]+ga*(q);F[h.b]=F[h.b]+gb*(q);}
  if(s==steps)break;d u=(s+1.)/steps;
  for(int i=0;i<n;i++){if(fix[i]){V a=((V*)X0)[i],b=((V*)X1)[i];X[i]=a+(b-a)*u;v[i]=(b-a)*(1/(steps*dt));}else{v[i]=(v[i]+F[i]*(dt/m[i]))*(1/(1+damp*dt));X[i]=X[i]+v[i]*dt;}}}
 if(energy){energy[0]=eb;energy[1]=es;}}
}
