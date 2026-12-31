#pragma once
#include <bits/stdc++.h>
#include "times.h"
using namespace std; typedef float F;
struct V{F x,y,z;V(F a=0,F b=0,F c=0):x(a),y(b),z(c){}};
inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
inline V operator*(V a,F s){return{a.x*s,a.y*s,a.z*s};}inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
inline F len(V a){return sqrtf(dot(a,a));}inline V norm(V a){return a*(1/(len(a)+1e-20f));}
inline F cl(F x,F a=0,F b=1){return x<a?a:x>b?b:x;}inline F mix(F a,F b,F t){return a+(b-a)*t;}inline V mix(V a,V b,F t){return a+(b-a)*t;}
inline F ss(F a,F b,F x){F t=cl((x-a)/(b-a));return t*t*(3-2*t);}
inline V roty(V p,F a){F c=cosf(a),s=sinf(a);return{c*p.x+s*p.z,p.y,-s*p.x+c*p.z};}inline V rotx(V p,F a){F c=cosf(a),s=sinf(a);return{p.x,c*p.y-s*p.z,s*p.y+c*p.z};}
struct R{uint64_t s;R(uint64_t a){a=(a^(a>>31))*0xD6E8FEB86659FD93ull;a^=a>>32;s=a*0xA24BAED4963EE407ull+0x1234567;u();}
 uint32_t n(){s+=0x9E3779B97F4A7C15ull;uint64_t z=s;z=(z^(z>>30))*0xBF58476D1CE4E5B9ull;z=(z^(z>>27))*0x94D049BB133111EBull;return (z^(z>>31))>>32;}
 F u(){return (n()+.5f)*(1.f/4294967296.f);}F g(){return sqrtf(-2*logf(u()+1e-9f))*cosf(6.2831853f*u());}
 V dir(){F z=2*u()-1,p=6.2831853f*u(),r=sqrtf(max(0.f,1-z*z));return{r*cosf(p),r*sinf(p),z};}V g3(){F a=g(),b=g(),c=g();return{a,b,c};}};
extern int W,H;extern F PS; // PS = px scale vs 1080p
const int NL=9;
struct Img{int w,h;vector<V>d;void init(int a,int b){w=a;h=b;d.assign(a*b,V());}void clr(){fill(d.begin(),d.end(),V());}};
extern Img L[NL];
// energy-conserving gaussian splat, r = sigma-ish radius in px
inline void splat(F x,F y,F r,V c){int l=0;while(r>2.2f&&l<NL-1){r*=.5f;x*=.5f;y*=.5f;l++;}
 Img&I=L[l];F e=1.f/(1<<(2*l)); if(r<.6f)r=.6f;if(r>6)r=6;int R=(int)ceilf(r*2.1f);x-=.5f;y-=.5f;int ix=(int)floorf(x+.5f),iy=(int)floorf(y+.5f);
 if(ix+R<0||iy+R<0||ix-R>=I.w||iy-R>=I.h)return;F k=1/(2*r*r);F gx[32],gy[32],sx=0,sy=0;
 for(int i=-R;i<=R;i++){F d=ix+i-x;sx+=gx[i+R]=expf(-d*d*k);d=iy+i-y;sy+=gy[i+R]=expf(-d*d*k);}F n=e/(sx*sy);
 for(int j=-R;j<=R;j++){int Y=iy+j;if(Y<0||Y>=I.h)continue;V*p=&I.d[Y*I.w];F g=gy[j+R]*n;for(int i=-R;i<=R;i++){int X=ix+i;if(X<0||X>=I.w)continue;F a=g*gx[i+R];p[X].x+=a*c.x;p[X].y+=a*c.y;p[X].z+=a*c.z;}}}
struct Cam{V p,r,u,f;F fl,foc,ap;// foc distance, ap aperture (px at infinity*foc)
 Cam(V pos,V tgt,F fov=40,V up=V(0,1,0)){p=pos;f=norm(tgt-pos);r=norm(cross(f,up));u=cross(r,f);fl=H*.5f/tanf(fov*.00872665f);foc=len(tgt-pos);ap=0;}
 bool pj(V q,F&x,F&y,F&z)const{V d=q-p;z=dot(d,f);if(z<foc*1e-3f)return 0;F k=fl/z;x=W*.5f+dot(d,r)*k;y=H*.5f-dot(d,u)*k;return 1;}
 // size in world units; brightness c = energy in px units at 1080p
 void pt(V q,F size,V c,F near=.12f)const{F x,y,z;if(!pj(q,x,y,z))return;F nf=cl((z/foc-near*.5f)/(near));if(nf<=0)return;F coc=ap*PS*fabsf(1-foc/z);if(coc>160*PS)coc=160*PS;F s=size*fl/z;splat(x,y,sqrtf(s*s+coc*coc+.3f),c*(nf*PS*PS));}};
// noise
inline F hs(int x,int y,int z){uint32_t h=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)*(1.f/16777215.f);}
inline F ns(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);F a=p.x-x,b=p.y-y,c=p.z-z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
 return mix(mix(mix(hs(x,y,z),hs(x+1,y,z),a),mix(hs(x,y+1,z),hs(x+1,y+1,z),a),b),mix(mix(hs(x,y,z+1),hs(x+1,y,z+1),a),mix(hs(x,y+1,z+1),hs(x+1,y+1,z+1),a),b),c);}
inline F fb(V p,int o){F s=0,a=.5,n=0;for(int i=0;i<o;i++){s+=a*ns(p);n+=a;a*=.5;p=p*2.03f+V(7.1,3.3,1.7);}return s/n;}
// timeline helpers
inline F ev(F t,F a,F b,F fi,F fo){return ss(a,a+fi,t)*(1-ss(b-fo,b,t));}
