// Own simulation of metronomes on a rolling board, written for this check (different variables and step scheme from the film's).
// State: swing angle and speed of each hidden weight, and the total sideways momentum of everything, which only rolling friction changes.
// build: g++ -O3 -o metronomes metronomes.cpp    run: ./metronomes
#include <cstdio>
#include <cmath>
#include <vector>
#include <random>
using namespace std; const double G=9.81,D=57.29578;
struct R{double sync30,sync60,sync300;int stopped;double a0,a1,b0,b1,gap7,trav0,trav1;};
R run(int n,double board,bool held,bool plain,double odd,unsigned seed,double gap,double T,double h=1e-4,bool say=false){
 const double m=.0226,r=.0225,box=.0828,A=.785,kick=.24,f0=1.73,mu=5e-4; mt19937_64 g(seed);uniform_real_distribution<double>U(0,1);normal_distribution<double>N(0,1);
 vector<double>q(n),w(n),I(n),w0(n),c(n),J(n);double mb=board*1e-3+n*box,M=mb+n*m,x=0,V=0,P=0;
 for(int i=0;i<n;i++){w0[i]=6.283185307*f0*(1+(n>2?.002*N(g):0));if(odd&&i==0)w0[i]*=1+odd;I[i]=m*G*r/(w0[i]*w0[i]);c[i]=.5*I[i];J[i]=M_PI*c[i]*A*A/(2*sqrt(A*A-kick*kick));double p=n==2?(i?-gap/D:0):6.283185307*U(g);q[i]=A*cos(p);w[i]=-A*w0[i]*sin(p);}
 // P = mb*V + sum m (V + r cos q w): starts at zero
 auto vel=[&](){double s=0;for(int i=0;i<n;i++)s+=m*r*cos(q[i])*w[i];return held?0.:(P-s)/M;};V=vel();
 auto rest=[&](double a){return plain?a:sin(a);};
 auto order=[&]{double C=0,S=0;for(int i=0;i<n;i++){double p=plain?atan2(-w[i]/w0[i],q[i]):atan2(-w[i]/w0[i],2*sin(q[i]/2));C+=cos(p);S+=sin(p);}return hypot(C,S)/n;};
 auto swing=[&](int i){double e=w[i]*w[i]/(2*w0[i]*w0[i]);return D*(plain?sqrt(q[i]*q[i]+2*e):acos(max(-1.,cos(q[i])-e)));};
 R o{};double lo=1e9,hi=-1e9;long K=T/h;vector<int>last(n,0);
 for(long k=0;k<K;k++){double t=k*h;
  // force: solve for board acceleration a from total momentum balance
  double s1=0,s2=0;vector<double>f(n);for(int i=0;i<n;i++){f[i]=(-m*G*r*rest(q[i])-c[i]*w[i])/I[i];double k_=m*r*cos(q[i]);s1+=k_*f[i]-m*r*sin(q[i])*w[i]*w[i];s2+=k_*k_/I[i];}
  double F=held?0:-mu*mb*G*tanh(V/1e-4),a=held?0:(F-s1)/(M-s2);
  for(int i=0;i<n;i++){w[i]+=h*(f[i]-m*r*cos(q[i])*a/I[i]);double old=q[i];q[i]+=h*w[i];int z=(old<kick&&q[i]>=kick)?1:(old>-kick&&q[i]<=-kick)?-1:0;if(z){w[i]+=z*J[i]/I[i];last[i]=k; // kick inside the metronome: total momentum stays, so the board recoils and every pendulum feels it
    if(!held){double k0=m*r*cos(q[i]),d=-k0*z*J[i]/I[i]/(M-s2);for(int j=0;j<n;j++)w[j]-=m*r*cos(q[j])*d/I[j];}}}
  P+=h*F;V=vel();x+=h*V*1e3;lo=min(lo,x);hi=max(hi,x);
  if((k+1)%(long)(1/h)==0){int s=(k+1)*h+.5;if(s==2)o.trav0=hi-lo;if(s==(int)T)o.trav1=hi-lo;lo=1e9;hi=-1e9;if(s==30)o.sync30=order();if(s==60)o.sync60=order();if(s==300)o.sync300=order();
   if(say&&(s<=8||s%4==0)&&s<=32)printf("   %2d s: gap %6.1f deg, swing %.0f and %.0f\n",s,D*remainder(atan2(-w[0]/w0[0],2*sin(q[0]/2))-atan2(-w[1]/w0[1],2*sin(q[1]/2)),6.283185307),swing(0),swing(1));}}
 for(int i=0;i<n;i++)if((K-last[i])*h>2)o.stopped++;return o;}
int main(){
 puts("1. 24 metronomes, board free to roll, eight new random starts: agreement at 30 s, 60 s (1 = perfect); board travel mm early and late");
 for(int s=1;s<=8;s++){R a=run(24,800,0,0,0,s,0,60);printf("   start %d: %.3f %.3f  travel %.1f to %.1f  stopped %d\n",s,a.sync30,a.sync60,a.trav0,a.trav1,a.stopped);}
 puts("2. same, board held still, after 5 minutes");for(int s=1;s<=4;s++){R a=run(24,800,1,0,0,s,0,300);printf("   start %d: %.3f %.3f %.3f\n",s,a.sync30,a.sync60,a.sync300);}
 puts("3. same, rolling board, but big and small swings made equally fast (the film's 'key' removed), after 30 s, 60 s, 5 min");for(int s=1;s<=6;s++){R a=run(24,800,0,1,0,s,0,300);printf("   start %d: %.3f %.3f %.3f  stopped %d\n",s,a.sync30,a.sync60,a.sync300,a.stopped);}
 puts("4. two metronomes, one 52 degrees ahead");run(2,300,0,0,0,1,51.6,32,1e-4,true);
 puts("5. heavier boards (kg): agreement at 30 s, 60 s, 5 min");for(double b:{.8,2.,5.,20.}){R a=run(24,b*1e3,0,0,0,1,0,300);printf("   %.1f: %.3f %.3f %.3f\n",b,a.sync30,a.sync60,a.sync300);}
 puts("6. step half as long, start 1:");R a=run(24,800,0,0,0,1,0,60,5e-5);printf("   %.3f %.3f\n",a.sync30,a.sync60);}
