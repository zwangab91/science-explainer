// Exact light paths around a non-spinning black hole (G=c=M=1) through thin glowing gas. Static camera at radius rc.
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define NB 1400
#define K 72
#define PI 3.14159265358979f
static float R[2][NB][K],PH[2][NB][K],WT[2][NB][K],PR[2][NB][K],TM[2][NB][K]; static double PINF[2][NB];
static double rc,psic,Rout; static const double S=9;
static double psi_of(int side,double s){double g=sinh(S*s)/sinh(S);return side?psic+(PI-psic)*g*.62:psic*(1-g);}
static double s_of(int side,double p){double g=side?(p-psic)/((PI-psic)*.62):1-p/psic;return asinh(g*sinh(S))/S;}
void init(double r,double ro){rc=r;Rout=ro;psic=asin(sqrt(27.)*sqrt(1-2/rc)/rc);
 static double tr[40000],tp[40000],tl[40000],ts[40000],tq[40000],tt[40000];
 for(int side=0;side<2;side++)for(int i=0;i<NB;i++){double psi=psi_of(side,(i+.5)/NB),L=rc*sin(psi)/sqrt(1-2/rc),x=rc,v=-sqrt(fmax(0,1-(1-2/rc)*L*L/(rc*rc))),ph=0,lam=0,sg=0,T=0;if(cos(psi)<0)v=-v;int n=0;
  #define ACC(q) (L*L*((q)-3)/((q)*(q)*(q)*(q)))
  double pinf=-1;
  for(int k=0;k<400000;k++){ if(x<ro&&n<40000){tr[n]=x;tp[n]=ph;tl[n]=lam;ts[n]=sg;tq[n]=v;tt[n]=T;n++;}
    double h=.012*x; double k1=v,a1=ACC(x),k2=v+.5*h*a1,x2=x+.5*h*k1,a2=ACC(x2),k3=v+.5*h*a2,x3=x+.5*h*k2,a3=ACC(x3),k4=v+h*a3,x4=x+h*k3,a4=ACC(x4);
    double xn=x+h/6*(k1+2*k2+2*k3+k4),vn=v+h/6*(a1+2*a2+2*a3+a4);ph+=h/6*L*(1/(x*x)+2/(x2*x2)+2/(x3*x3)+1/(x4*x4));lam+=h;sg+=h/x;T+=h/(1-2/x);x=xn;v=vn;
    if(x<2.02){break;} if(x>4000&&v>0){pinf=ph+L/x;break;}}
  PINF[side][i]=pinf;
  if(n<3){for(int k=0;k<K;k++){R[side][i][k]=ro*1.01;PH[side][i][k]=0;WT[side][i][k]=0;PR[side][i][k]=0;TM[side][i][k]=0;}continue;}
  double s0=ts[0],s1=ts[n-1];int j=0;for(int k=0;k<K;k++){double q=s0+(s1-s0)*(k+.5)/K;while(j<n-2&&ts[j+1]<q)j++;double f=(q-ts[j])/(ts[j+1]-ts[j]);
    #define LI(a) (a[j]+(a[j+1]-a[j])*f)
    R[side][i][k]=LI(tr);PH[side][i][k]=LI(tp);PR[side][i][k]=LI(tq);TM[side][i][k]=LI(tt);WT[side][i][k]=LI(tr)*(s1-s0)/K;}
 }}
void pinf(double*psi,double*o){int n=0;for(int side=0;side<2;side++)for(int i=0;i<NB;i++){psi[n]=psi_of(side,(i+.5)/NB);o[n++]=PINF[side][i];}}
double psicrit(void){return psic;}
// flow tables: angular speed and radial velocity
#define NV 1024
static float OM[NV+2],UR[NV+2],JE[NV+2];
void flow(double sub,double bph,double brr,double pw,double rin){for(int i=0;i<NV+2;i++){double r=2+(Rout-2)*i/(double)NV+1e-3,f=1-2/r,E,L,u;double r6=r<6?6:r;
   L=sub*r6/sqrt(r6-3);E=sqrt((1-2/r6)*(1+L*L/(r6*r6)));u=r<6?-sqrt(fmax(0,E*E-f*(1+L*L/(r*r)))):0;double Oc=f*L/(r*r*E);double uf=-sqrt(2/r);
   OM[i]=Oc*bph;UR[i]=u+(1-brr)*(uf-u);JE[i]=pow(r/5,-pw)/(1+pow(rin/r,6));double t=(r-.55*Rout)/(.45*Rout);if(t>0){t=t>1?1:t;JE[i]*=pow(1-t*t*(3-2*t),2);}}}
#define NR 96
#define NP 256
#define NZ 32
static float *TX;void noise(float*t){TX=t;}
typedef struct{int W,H,ss;float t,fov,inc,az,roll,h,turb,per,gp,cx,cy;}P;
static float ray(const P*p,float dx,float dy,const float*er,const float*e1,const float*e2){
  float rr=sqrtf(dx*dx+dy*dy)+1e-9f,psi=atanf(rr),c=dx/rr,s=dy/rr;float ec[3];for(int i=0;i<3;i++)ec[i]=c*e1[i]+s*e2[i];
  int side=psi>psic;float q=s_of(side,psi)*NB-.5f;if(q<0)q=0;if(q>=NB-1.001f){if(side)return 0;q=NB-1.001f;}int i=q;float f=q-i;
  const float*r0=R[side][i],*r1=R[side][i+1],*p0=PH[side][i],*p1=PH[side][i+1],*w0=WT[side][i],*w1=WT[side][i+1],*q0=PR[side][i],*q1=PR[side][i+1],*t0=TM[side][i],*t1=TM[side][i+1];
  if(w0[0]==0&&w1[0]==0)return 0;
  float b=rc*sinf(psi)/sqrtf(1-2/rc),Lz=-b*(er[0]*ec[1]-er[1]*ec[0]);float I=0;const float kr=NV/(Rout-2),h2=.5f/(p->h*p->h),lr0=log2f(2.f),lrs=(NR-1)/(log2f(Rout)-1.f);
  float per=p->per;
  #pragma omp simd reduction(+:I)
  for(int k=0;k<K;k++){float r=r0[k]+(r1[k]-r0[k])*f,ph=p0[k]+(p1[k]-p0[k])*f,w=w0[k]+(w1[k]-w0[k])*f,pr=q0[k]+(q1[k]-q0[k])*f,tm=t0[k]+(t1[k]-t0[k])*f;
    float cp=cosf(ph),sp=sinf(ph),x=er[0]*cp+ec[0]*sp,y=er[1]*cp+ec[1]*sp,z=er[2]*cp+ec[2]*sp;
    float v=(r-2)*kr;v=v<0?0:v>NV?NV:v;int vi=(int)v;float vf=v-vi;float om=OM[vi]+(OM[vi+1]-OM[vi])*vf,ur=UR[vi]+(UR[vi+1]-UR[vi])*vf,je=JE[vi]+(JE[vi+1]-JE[vi])*vf;
    float fr=1-2/r,s2=x*x+y*y,om2=om/(.35f+.65f*s2);float den=fr-r*r*s2*om2*om2;den=den<.004f?.004f:den;float ut=sqrtf((1+ur*ur/fr)/den);
    float nu=ut*(1-om2*Lz)+pr/fr*ur;nu=nu<.05f?.05f:nu;float g=1/nu; // photon p_r = -traced p_r
    float az=atan2f(y,x),T=p->t-(tm-rc);float a1=T/per;float f1=a1-floorf(a1),a2=a1+.5f,f2=a2-floorf(a2);float W1=1-fabsf(2*f1-1),W2=1-W1;
    float lr=(log2f(r)-lr0)*lrs;lr=lr<0?0:lr>NR-1.01f?NR-1.01f:lr;int li=(int)lr;float lf=lr-li;float zz=(z*.5f+.5f)*(NZ-1);int zi=(int)zz;zi=zi>NZ-2?NZ-2:zi;float zf=zz-zi;
    float n=0;
    for(int m=0;m<2;m++){float a=(az-om*((m?f2:f1)-.5f)*per)*(NP/(2*PI))+(m?97.3f:0)+4096;int ai=(int)a;float af=a-ai;int A0=ai&(NP-1),A1=(ai+1)&(NP-1);
      #define TT(L,A,Z) TX[((L)*NP+(A))*NZ+(Z)]
      float c00=TT(li,A0,zi)*(1-af)+TT(li,A1,zi)*af,c10=TT(li+1,A0,zi)*(1-af)+TT(li+1,A1,zi)*af,c01=TT(li,A0,zi+1)*(1-af)+TT(li,A1,zi+1)*af,c11=TT(li+1,A0,zi+1)*(1-af)+TT(li+1,A1,zi+1)*af;
      n+=((c00*(1-lf)+c10*lf)*(1-zf)+(c01*(1-lf)+c11*lf)*zf)*(m?W2:W1);}
    n/=sqrtf(W1*W1+W2*W2);
    float j=je*expf(-z*z*h2+p->turb*n*(s2<.12f?s2*s2*69.4f:1));I+=powf(g,p->gp)*j*w;}
  return I;}
void render(const P*p,float*o){float ci=cosf(p->inc),si=sinf(p->inc),ca=cosf(p->az),sa=sinf(p->az);float er[3]={si*ca,si*sa,ci},E1[3]={-sa,ca,0},E2[3]={-ci*ca,-ci*sa,si};
  float cr=cosf(p->roll),sr=sinf(p->roll),e1[3],e2[3];for(int i=0;i<3;i++){e1[i]=cr*E1[i]+sr*E2[i];e2[i]=-sr*E1[i]+cr*E2[i];}
  float k=tanf(p->fov/2)*2/p->H;float pc=tanf(psic);
  for(int y=0;y<p->H;y++)for(int x=0;x<p->W;x++){float X=(x+.5f-p->W*.5f-p->cx)*k,Y=-(y+.5f-p->H*.5f-p->cy)*k;float rr=sqrtf(X*X+Y*Y);
    int n=(p->ss>1&&fabsf(rr-pc)<.055f*pc+1.2f*k)?p->ss:1;
    if(n==1){o[y*p->W+x]=ray(p,X,Y,er,e1,e2);continue;}float s=0;for(int j=0;j<n;j++)for(int i=0;i<n;i++)s+=ray(p,X+((i+.5f)/n-.5f)*k,Y+((j+.5f)/n-.5f)*k,er,e1,e2);o[y*p->W+x]=s/(n*n);}}

void strip(const P*p,float*o){float ci=cosf(p->inc),si=sinf(p->inc),ca=cosf(p->az),sa=sinf(p->az);float er[3]={si*ca,si*sa,ci},E1[3]={-sa,ca,0},E2[3]={-ci*ca,-ci*sa,si};
  float cr=cosf(p->roll),sr=sinf(p->roll),e1[3],e2[3];for(int i=0;i<3;i++){e1[i]=cr*E1[i]+sr*E2[i];e2[i]=-sr*E1[i]+cr*E2[i];}
  float k=tanf(p->fov/2)*2/p->H,pc=tanf(psic);
  for(int y=0;y<p->H;y++)for(int x=0;x<p->W;x++){float X=(x+.5f-p->W*.5f-p->cx)*k,Y=-(y+.5f-p->H*.5f-p->cy)*k,d=fabsf(sqrtf(X*X+Y*Y)-pc);
    if(d>.075f*pc+8*k)continue;int n=d<.045f*pc+1.2f*k?p->ss:1;float s=0;for(int j=0;j<n;j++)for(int i=0;i<n;i++)s+=ray(p,X+((i+.5f)/n-.5f)*k,Y+((j+.5f)/n-.5f)*k,er,e1,e2);o[y*p->W+x]=s/(n*n);}}
