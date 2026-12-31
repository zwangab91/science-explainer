#pragma once
#include "core.h"
// macro eye. p in cm centred on pupil; px = pixel footprint in cm
const F IR=.60f;
inline V irisCol(V p,F px,F rp){F r=hypotf(p.x,p.y),th=atan2f(p.y,p.x);F s=(r-rp)/(IR-rp);F s0=cl(s);
 F wob=(fb(V(cosf(th)*3,sinf(th)*3,s*2),3)-.5f);F a=th+wob*.10f;F ca=cosf(a),sa=sinf(a);F h=0,am=.5,n=0;
 F Ks[10]={9,21,47,105,230,520,1150,2600,5800,13000};
 for(int i=0;i<10;i++){F feat=r/Ks[i];F vis=ss(.7f,2.2f,feat/px);if(vis<=0)break;F v=ns(V(ca*Ks[i],sa*Ks[i],r*(i<3?5:6+Ks[i]*.09f)+i*9.f));v=1-fabsf(2*v-1);v*=v;if(i>=5)v=mix(v,1-fabsf(2*ns(V(p.x*Ks[i]*1.1f,p.y*Ks[i]*1.1f,i))-1),.35f);h+=am*mix(.45f,v,vis);n+=am;am*=i<5?.80f:.72f;}
 h/=max(n,.001f);
 F cr=ss(.60f,.80f,fb(V(ca*6,sa*6,r*11+4),3))*ss(.12f,.35f,s)*(1-ss(.75f,.95f,s)); // crypts
 F col=.30f+.05f*wob*4+.035f*sinf(th*7+wob*9);F ring=expf(-powf((s-col)/.075f,2)); // collarette
 V amber(.78f,.42f,.13f),teal(.10f,.44f,.50f),deep(.035f,.17f,.27f),pale(.52f,.86f,.86f);
 V c=mix(amber,teal,ss(col-.14f,col+.16f,s+wob*.25f));c=mix(c,deep,ss(.62f,1.0f,s+wob*.12f)*.8f);
 F b=.10f+2.1f*powf(h,1.7f);V o=c*b;o=o+mix(V(.95,.62,.25),pale,ss(col-.05f,col+.12f,s))*(powf(h,4.5f)*1.5f);o=o*(1-.72f*cr)*(1+.55f*ring*h);
 o=o*(1-.88f*ss(.86f,1.02f,s));o=o*ss(-.03f,.07f,s+.05f*(h-.4f)); // limbus, pupil ruff
 // conical light: brighter opposite key
 F li=.78f+.42f*cosf(th+2.1f)*ss(0,1,s0);return o*li;}
struct LashB{vector<F>a;int w=0,h=0;void init(){w=W;h=H;a.assign(w*h,0);}void clr(){fill(a.begin(),a.end(),0);}
 void disc(F x,F y,F r,F o){int R=ceilf(r+1.5f);int ix=x,iy=y;for(int j=-R;j<=R;j++)for(int i=-R;i<=R;i++){int X=ix+i,Y=iy+j;if(X<0||Y<0||X>=w||Y>=h)continue;F d=hypotf(X+.5f-x,Y+.5f-y);F v=o*cl((r-d)/1.6f+.5f);F&q=a[Y*w+X];q=max(q,v);}}};
inline F lidU(F x,F o){F xx=x-.05f;F open=.50f-.30f*xx*xx-.10f*xx*xx*xx*xx;return mix(-.40f+.10f*xx*xx,open,o);}
inline F lidD(F x,F o){F xx=x+.05f;return mix(-.44f+.10f*xx*xx,-.565f+.26f*xx*xx,o);}
// renders full image into L[0] (HDR). vw = view width cm, c= centre, open 0..1, bright
inline void eye(V c,F vw,F rp,F open,F br,F t){static LashB B;if(B.w!=W)B.init();F px=vw/W;bool lids=vw>.9f;
 if(lids){B.clr();R g(77);for(int k=0;k<170;k++){bool up=k<112;F x0=up?(-1.25f+2.5f*(k+g.u()*1.4f)/112):(-1.2f+2.4f*(k-112+g.u())/58);F y0=(up?lidU(x0,open)+.012f:lidD(x0,open)-.02f);F l=(up?.40f:.17f)*(.65f+.5f*g.u());F lean=x0*.55f+(g.u()-.5f)*.35f;F w0=(up?.0095f:.006f)*(.7f+.5f*g.u());
   F dn=up?mix(-1.0f,.35f,ss(.5f,1,open)):-.35f;for(int i=0;i<=90;i++){F s=i/90.f;F x=x0+lean*l*s*(1+.3f*s);F y=y0+(up?(dn*l*s*.6f+ (ss(.45f,1.f,open)*.87f)*l*s*s):(-l*(s*.75f-.28f*s*s)));F X=(x-c.x)/px+W*.5f,Y=H*.5f-(y-c.y)/px;B.disc(X,Y,max(.5f,w0*(1-.88f*s)/px),.93f);}}}
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){V p(c.x+(i+.5f-W*.5f)*px,c.y-(j+.5f-H*.5f)*px,0);F r=hypotf(p.x,p.y);V o;F yu=lidU(p.x,open),yd=lidD(p.x,open);F soft=.006f+px;
  F in=lids?ss(-soft,soft,yu-p.y)*ss(-soft,soft,p.y-yd):1;
  if(in>0){F e=ss(IR-.012f,IR+.022f,r);V ir;if(e<1){ir=irisCol(p,px,rp);}
   V sc;if(e>0){F v=fb(V(p.x*3+5,p.y*3,2),3);F ve=1-fabsf(2*fb(V(p.x*4+v*2.2f,p.y*7+v*2.2f,9),4)-1);ve=ss(.90f,.995f,ve)*ss(.62f,1.0f,r);sc=V(.40f,.40f,.43f)*(.75f+.2f*v);sc=mix(sc,V(.38f,.12f,.10f),ve*.55f);sc=sc*(1.0f-.86f*ss(.55f,1.25f,r))*(1-.55f*ss(.12f,0,r-IR));sc=sc*mix(V(1,1,1),V(1,.72f,.66f),ss(.75f,1.2f,fabsf(p.x)));}
   o=mix(ir,sc,e);
   if(lids){F sh=ss(0,.26f,yu-p.y);o=o*(.18f+.82f*sh);o=o*(.55f+.45f*ss(0,.10f,p.y-yd));}
   // softbox reflection (window), curved
   if(vw>.25f){V q(p.x+.20f,p.y-.20f,0);q.y+=.35f*q.x*q.x;q.x+=.15f*q.y;F bx=ss(.092f,.080f,fabsf(q.x))*ss(.115f,.103f,fabsf(q.y));F bars=1-.85f*(ss(.010f,.005f,fabsf(q.x))+ss(.010f,.005f,fabsf(q.y+.01f)));F refl=bx*cl(bars)*(.65f+.6f*ss(-.1f,.1f,q.y));
    F r2=expf(-(powf((p.x-.27f)/.10f,2)+powf((p.y+.30f)/.035f,2)))*.10f;o=o+V(.86f,.95f,1.05f)*(refl*1.7f+r2);
    o=o+V(.006f,.010f,.014f)*ss(.62f,.1f,r);}
   // tear line
   if(lids){F tl=expf(-powf((p.y-yd-.012f)/.007f,2))*(.3f+.9f*ns(V(p.x*9,1,1)));o=o+V(.55f,.5f,.48f)*tl*.55f;}}
  if(in<1){bool up=p.y>(yu+yd)*.5f;F d=up?p.y-yu:yd-p.y;F n=fb(V(p.x*9,p.y*16,3),5);F fine=ns(V(p.x*60,p.y*75,1));V sk=V(.30f,.155f,.115f)*(.55f+.5f*n+.13f*fine);
   F cre=up?expf(-powf((d-.20f*open-.03f)/.022f,2))*open:expf(-powf((d-.19f)/.03f,2))*.35f;sk=sk*(1-.75f*cre);F rim=ss(.045f,.0f,d);sk=mix(sk,V(.36f,.15f,.13f)*(.7f+.4f*n),rim*.7f);F li=up?.35f+.5f*ss(.0f,.35f,d)*(1-.4f*ss(.3f,.6f,d)):.75f*ss(.7f,.0f,d);li*=(1.0f-.45f*ss(-.2f,1.1f,p.x));sk=sk*(li*.62f*mix(.40f,1.f,open));
   o=mix(sk,o,in);}
  if(lids){F a=B.a[j*W+i];o=o*(1-a)+V(.012f,.009f,.008f)*a;}
  L[0].d[j*W+i]=L[0].d[j*W+i]+o*br;}}
