import {T,V,ss,lin,lerp,win,clamp,rng,hash,gauss,fbm,noise,ctex,pixtex,Streaks,Dots} from './kit.js';
export const K=(r,g,b)=>new T.Color(r,g,b);
export const BLUE=K(.22,.55,1.25),NU=K(.75,1.05,1.15),MU=K(1.25,.62,.18),CR=K(1.25,.34,.2),GOLD=K(1.2,.85,.4),PALE=K(.55,.75,1);
export const cam=(f=40,n=.01,F=500)=>new T.PerspectiveCamera(f,16/9,n,F);
export function look(c,p,q,f,roll=0){c.position.copy(p);c.up.set(0,1,0);if(f)c.fov=f;c.lookAt(q);if(roll)c.rotateZ(roll)}
const NS=256;export const NT=(()=>{const r=rng(11),b=new Uint8Array(NS*NS*4);for(let i=0;i<b.length;i++)b[i]=r()*255;const t=new T.DataTexture(b,NS,NS);t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t})();
export const N2=`uniform sampler2D nt;float n1(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return texture2D(nt,(i+f+.5)/256.).r;}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n1(p);p=p*2.03+17.;a*=.5;}return s;}
float h1(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}`;
// sky with stars, Milky Way and aurora curtains
export const SKY=N2+`uniform float tm,au;uniform mat4 ic,iv;
vec3 stars(vec3 d){vec3 c=vec3(0.);for(int k=0;k<2;k++){float s=k==0?90.:190.;vec3 q=d*s,i=floor(q);float h=h1(i+float(k)*31.);if(h>.965){vec3 f=vec3(h1(i+3.),h1(i+7.),h1(i+11.))*.6+.2;float r=length(q-i-f);float b=pow(h1(i+19.),7.);c+=mix(vec3(1.,.82,.65),vec3(.7,.83,1.),h1(i+23.))*smoothstep(.16,.0,r)*(.25+3.*b);}}
 vec3 m=normalize(vec3(.42,.62,.66));float g=dot(d,m);vec2 u=vec2(atan(d.x,-d.z)*5.,g*7.);float mw=exp(-g*g*16.)*(.35+.9*fb(u*1.7+3.));mw*=1.-.75*smoothstep(.42,.62,fb(u*vec2(1.1,2.2)+9.))*exp(-g*g*90.);return c*smoothstep(-.01,.12,d.y)+vec3(.075,.085,.12)*mw;}
vec4 aur(vec3 d){vec4 s=vec4(0.);if(d.y<.01)return s;for(int i=0;i<64;i++){float f=(float(i)+.6*fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5))/64.;float H=1.+1.6*f;vec2 p=d.xz/(d.y+.05)*H*.36;p.x+=tm*.012;
  float w=n1(p*1.1+4.)*2.4+n1(p*2.7-tm*.03)*.7;float l=sin(p.y*2.6+p.x*.8+w*2.4+tm*.05);float c=exp(-l*l*90.)*(.35+.9*n1(vec2(p.x*7.+w*3.,p.y*2.+tm*.2)))*smoothstep(.2,.7,n1(p*.7+tm*.02)+.25);
  float e=smoothstep(0.,.06,f)*exp(-f*3.1);vec3 k=mix(vec3(.12,1.,.42),vec3(.62,.16,.75),smoothstep(.12,.85,f));s+=vec4(k*c*e,c*e);}
 return s*smoothstep(.015,.2,d.y)*.09;}
vec3 ray(vec2 u){vec4 v=ic*vec4(u*2.-1.,1.,1.);return normalize((iv*vec4(v.xyz/v.w,0.)).xyz);}`;
const VS='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,1.,1.);}';
export class Bg{ // full-screen picture rendered at lower size, then shown behind the scene
 constructor(api,frag,un={},sc=.5){this.api=api;this.rt=new T.WebGLRenderTarget(api.W*sc,api.H*sc,{type:T.HalfFloatType,depthBuffer:false});this.U={nt:{value:NT},tm:{value:0},au:{value:1},ic:{value:new T.Matrix4()},iv:{value:new T.Matrix4()},cp:{value:V(0,0,0)},...un};
  this.m=new T.ShaderMaterial({uniforms:this.U,vertexShader:VS,fragmentShader:frag,depthTest:false,depthWrite:false});
  this.mesh=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({uniforms:{t:{value:this.rt.texture}},vertexShader:VS,fragmentShader:'uniform sampler2D t;varying vec2 u;void main(){gl_FragColor=vec4(texture2D(t,u).rgb,1.);}',depthTest:false,depthWrite:false}));this.mesh.frustumCulled=false;this.mesh.renderOrder=-100}
 draw(c,t){if(c){c.updateProjectionMatrix();c.updateMatrixWorld();this.U.ic.value.copy(c.projectionMatrixInverse);this.U.iv.value.copy(c.matrixWorld);this.U.cp.value.copy(c.position)}this.U.tm.value=t;this.api.fsq(this.m,this.rt)}}
export function rainbow(f,o=new T.Color()){f=clamp(f);const S=[[1.15,.06,.03],[1.2,.42,.03],[1.05,.95,.08],[.12,.95,.25],[.05,.75,1.1],[.16,.25,1.35]];const x=f*5,i=Math.min(4,x|0),k=x-i;return o.setRGB(...[0,1,2].map(j=>lerp(S[i][j],S[i+1][j],k)))}
export const cssRain=f=>{const c=rainbow(f);return`rgb(${[c.r,c.g,c.b].map(v=>Math.round(255*Math.pow(Math.min(1,v),1/2.2))).join(',')})`};
const TT={};export const tex=u=>TT[u]??=new T.TextureLoader().loadAsync('/tex/'+u).then(t=>{t.anisotropy=8;return t});
export const js=async u=>(await fetch('/tex/'+u)).json();
// the detector: 1 unit = 100 m, origin at its centre (1,948 m deep). Real sensor positions.
export class Det{
 constructor(doms){this.P=doms.map(p=>[p[0]/100,p[2]/100,-p[1]/100]);this.g=new T.Group();
  this.L=new Streaks(400);this.D=new Dots(5300);this.D.mesh.material.uniforms.mx.value=.0085;this.g.add(this.L.mesh,this.D.mesh);
  const g=new T.InstancedBufferGeometry().copy(new T.IcosahedronGeometry(1,3));this.N=3000;const mk=(n,s)=>{const a=new T.InstancedBufferAttribute(new Float32Array(this.N*s),s);a.setUsage(T.DynamicDrawUsage);g.setAttribute(n,a);return a};this.ip=mk('ip',4);this.ic=mk('ic',4);this.sg=g;
  this.S=new T.Mesh(g,new T.ShaderMaterial({vertexShader:'attribute vec4 ip,ic;varying vec3 n,v;varying vec4 c;void main(){n=normalMatrix*normal;vec4 q=modelViewMatrix*vec4(position*ip.w+ip.xyz,1.);v=-q.xyz;c=ic;gl_Position=projectionMatrix*q;}',fragmentShader:'varying vec3 n,v;varying vec4 c;void main(){float m=max(0.,dot(normalize(n),normalize(v)));float l=max(0.,dot(normalize(n),normalize(vec3(-.4,.7,.6))));gl_FragColor=vec4(c.rgb*(.22+.55*m*m+.5*l)*c.a+vec3(.5)*pow(l,24.)*min(1.,c.a),1.);}'}));this.S.frustumCulled=false;this.g.add(this.S);this.k=0;
  this.str=[];for(let s=0;s<86;s++)this.str.push(this.P.slice(s*60,s*60+60))}
 base(a=1,top=null,s=.055,la=.16){this.L.begin();for(const q of this.str){const b=q[59],A=top??q[0][1];this.L.add(b[0],A,b[2],b[0],b[1],b[2],PALE,la*a,.012,1)}this.L.end();this.D.begin();for(const p of this.P)this.D.add(p[0],p[1],p[2],s,PALE,.75*a);this.D.end()}
 begin(){this.k=0}
 ball(p,r,c,a=1){if(this.k>=this.N||r<=0)return;this.ip.setXYZW(this.k,p[0],p[1],p[2],r);this.ic.setXYZW(this.k,c.r,c.g,c.b,a);this.k++}
 end(){this.sg.instanceCount=this.k;this.ip.needsUpdate=this.ic.needsUpdate=true}
 hits(ev,tau,o={}){const c=new T.Color(),[a,b]=o.range||ev.range;for(const[i,t,q]of ev.hits){if(t>tau)continue;const g=tau-t;const e=1+1.6*Math.exp(-g/160);rainbow((t-a)/(b-a),c);this.ball(this.P[i],(o.s||.075)*Math.pow(q,o.p||.23)*ss(0,60,g)*(1+.25*Math.exp(-g/120)),c,(o.a??1)*.95*e)}}}
export async function event(n){const j=await js(n+'.json'),b=new Float32Array(await(await fetch(`/tex/${n}.bin`)).arrayBuffer());j.T=b;const s=j.hits.map(h=>h[1]).sort((a,b)=>a-b);j.range=[s[0],s[Math.floor(s.length*.93)]];return j}
export function photons(D,ev,tau,o={}){const KS=ev.KS,b=ev.T,tail=o.tail||0;for(let i=0;i<ev.keep*(o.f||1);i++){const s=i*KS*4;if(b[s+3]>tau)continue;let k=0;while(k<KS-1&&b[s+(k+1)*4+3]>-1e8&&b[s+(k+1)*4+3]<=tau)k++;const e=s+k*4,n=e+4;if(k>=KS-1||b[n+3]<-1e8)continue;const f=(tau-b[e+3])/(b[n+3]-b[e+3]);const x=lerp(b[e],b[n],f)/100,y=lerp(b[e+1],b[n+1],f)/100,z=lerp(b[e+2],b[n+2],f)/100;const age=tau-b[s+3];D.add(x,z,-y,(o.s||.05)*(1+.6*hash(i)),o.c||BLUE,(o.a||.7)*Math.exp(-age/(o.life||1500))*ss(0,40,age))}}
export function dust(D,cp,R,n,s,c,a,seed=1){for(let i=0;i<n;i++){const q=(v,o)=>((v-o+1e4*R)%(2*R))-R+o;const x=q(hash(i*3+seed)*2*R,cp.x),y=q(hash(i*3+1+seed)*2*R,cp.y),z=q(hash(i*3+2+seed)*2*R,cp.z);const d=Math.hypot(x-cp.x,y-cp.y,z-cp.z);if(d<R&&d>R*.06)D.add(x,y,z,s*(.6+hash(i+77)),c,a*(1-d/R)*ss(R*.06,R*.2,d))}}
export const ghost=(St,D,x,y,z,d,len,a=1,w=.02,c=NU)=>{St.add(x-d.x*len,y-d.y*len,z-d.z*len,x,y,z,c,1.3*a,w,0);D&&D.add(x,y,z,w*7,c,1.2*a)};
