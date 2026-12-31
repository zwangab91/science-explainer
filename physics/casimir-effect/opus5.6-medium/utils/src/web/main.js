import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
const W=1920,H=1080,PI=Math.PI;
const cues=await (await fetch('cues.json')).json();
const C=id=>cues[id][0],E=id=>cues[id][1];
await Promise.all(['64px ISerif','64px ISerifI','32px Int'].map(f=>document.fonts.load(f)));
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const ss=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*(3-2*u)};
const lerp=(a,b,u)=>a+(b-a)*u;
const env=(t,a,b,f=.6)=>ss(a,a+f,t)*(1-ss(b-f,b,t));
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const gauss=()=>Math.sqrt(-2*Math.log(rnd()+1e-9))*Math.cos(2*PI*rnd());

const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});
R.setSize(W,H,false);R.toneMapping=THREE.NoToneMapping;R.localClippingEnabled=true;
const S=new THREE.Scene(),cam=new THREE.PerspectiveCamera(30,W/H,.1,200);
// studio environment
{const e=new THREE.Scene();e.background=new THREE.Color(.012,.017,.028);
 const box=(x,y,z,w,h,c,i)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);e.add(m)};
 box(0,9,2,10,4,0xfff0dd,7);box(-10,1,2,9,12,0xffd2a0,1.5);box(10,1,2,9,12,0xffd9ae,1.35);box(-9,3,5,1.2,9,0xffe0bb,6);box(9,3,6,1.2,9,0xffe6c8,5);box(9,2,-9,9,11,0xffc98f,1.7);box(-9,2,-9,9,11,0xffc98f,1.5);box(0,-6,-8,8,2,0x7fb4ff,3);box(3,1,11,5,2,0xffe8cc,2.2);box(0,-9,0,14,10,0x6a5a48,.8);box(0,5,-11,8,3,0xffd9ae,1.6);
 const g=new THREE.PMREMGenerator(R);S.environment=g.fromScene(e,.03).texture;}
// materials
const brushed=(()=>{const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.fillStyle='#999';x.fillRect(0,0,512,512);for(let i=0;i<5000;i++){const v=110+rnd()*110|0;x.fillStyle=`rgba(${v},${v},${v},.22)`;x.fillRect(rnd()*600-90,rnd()*512,40+rnd()*260,1)}const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=1000;t.anisotropy=8;return t})();
const gold=()=>new THREE.MeshStandardMaterial({color:new THREE.Color(1,.66,.27),metalness:1,roughness:.42,roughnessMap:brushed,bumpMap:brushed,bumpScale:.25,transparent:true});
const steel=(c=0x8c95a5,r=.35)=>new THREE.MeshStandardMaterial({color:c,metalness:1,roughness:r,transparent:true});
const key=new THREE.DirectionalLight(0xffe2bd,1.6);key.position.set(-4,7,6);S.add(key);
const groups=[];const G=()=>{const g=new THREE.Group();S.add(g);groups.push(g);g.visible=false;return g};
const setOp=(g,o)=>{g.visible=o>.003;g.traverse(m=>{if(m.material&&m.material.isMeshStandardMaterial)m.material.opacity=o*(m.userData.o??1)})};
const slab=(w,h,d,m,r=.05)=>new THREE.Mesh(new RoundedBoxGeometry(w,h,d,4,r),m);
// background glow
const bg=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{c:{value:new THREE.Color(.02,.045,.09)},p:{value:new THREE.Vector2(.5,.5)},k:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,1.,1.);}',fragmentShader:'varying vec2 u;uniform vec3 c;uniform vec2 p;uniform float k;void main(){vec2 d=(u-p)*vec2(1.5,1.);gl_FragColor=vec4(vec3(.0016,.0024,.005)*k+c*k*exp(-dot(d,d)*4.),1.);}'}));
bg.renderOrder=-100;bg.frustumCulled=false;S.add(bg);
const setBg=(r,g,b,k=1,x=.5,y=.5)=>{bg.material.uniforms.c.value.setRGB(r,g,b);bg.material.uniforms.k.value=k;bg.material.uniforms.p.value.set(x,y)};
// lines
const pool=[];let used=0;const NP=260;
const ribIdx=[];for(let i=0;i<NP-1;i++)ribIdx.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);
function line(fn,col,width,a=1,n=NP,fade=null){
 if(a<=.004)return;let L=pool[used];
 if(!L){const g=new THREE.BufferGeometry();const mk=(n,s)=>{const b=new THREE.BufferAttribute(new Float32Array(NP*2*s),s);g.setAttribute(n,b);return b};L={p:mk('position',3),q:mk('prv',3),r:mk('nxt',3),c:mk('c',3),s:mk('sd',1)};for(let i=0;i<NP;i++){L.s.array[i*2]=-1;L.s.array[i*2+1]=1}g.setIndex(ribIdx);
  L.m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:THREE.AdditiveBlending,uniforms:{w:{value:3}},vertexShader:'attribute vec3 prv,nxt,c;attribute float sd;uniform float w;varying vec3 v;varying float s;void main(){v=c;s=sd;mat4 M=projectionMatrix*modelViewMatrix;vec4 P=M*vec4(position,1.),A=M*vec4(prv,1.),B=M*vec4(nxt,1.);vec2 r=vec2(960.,540.);vec2 d=normalize((B.xy/B.w-A.xy/A.w)*r+1e-6);P.xy+=vec2(-d.y,d.x)*sd*w*1.1/r*P.w;gl_Position=P;}',fragmentShader:'varying vec3 v;varying float s;void main(){float q=abs(s);gl_FragColor=vec4(v*(1.-smoothstep(.35,1.,q)),1.);}'}));L.m.frustumCulled=false;L.m.renderOrder=20;S.add(L.m);pool.push(L)}
 used++;L.m.visible=true;L.m.material.uniforms.w.value=width;const P=[];
 for(let i=0;i<NP;i++){const u=i/(NP-1),f=a*(fade?fade(u):1);P.push(fn(u));for(const j of[0,1])L.c.array.set([col[0]*f,col[1]*f,col[2]*f],(i*2+j)*3)}
 for(let i=0;i<NP;i++)for(const j of[0,1]){L.p.array.set(P[i],(i*2+j)*3);L.q.array.set(P[Math.max(0,i-1)],(i*2+j)*3);L.r.array.set(P[Math.min(NP-1,i+1)],(i*2+j)*3)}
 for(const k of'pqrc')L[k].needsUpdate=true;return L}
const ICE=[.25,.95,1.5],DEEP=[.1,.42,1.1],RED=[1.9,.22,.16],AMB=[1.25,.5,.1],WHITE=[1.1,1.15,1.25];
// dots
const ND=2600,dotG=new THREE.BufferGeometry();dotG.setAttribute('position',new THREE.BufferAttribute(new Float32Array(ND*3),3));dotG.setAttribute('c',new THREE.BufferAttribute(new Float32Array(ND*4),4));
const dots=new THREE.Points(dotG,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,vertexShader:'attribute vec4 c;varying vec3 v;void main(){v=c.rgb;vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;gl_PointSize=c.a*2000./-m.z;}',fragmentShader:'varying vec3 v;void main(){float r=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(v*(smoothstep(1.,.55,r)*.8+.5*exp(-r*r*4.))*step(r,1.),1.);}'}));dots.frustumCulled=false;dots.renderOrder=19;S.add(dots);let nd=0;
const dot=(x,y,z,c,a,s)=>{if(nd>=ND||a<.004)return;dotG.attributes.position.array.set([x,y,z],nd*3);dotG.attributes.c.array.set([c[0]*a,c[1]*a,c[2]*a,s],nd*4);nd++};
// arrows (flat glowing)
const arrows=[];let ua=0;const aShape=new THREE.Shape([[0,.055],[.72,.055],[.72,.16],[1,0],[.72,-.16],[.72,-.055],[0,-.055]].map(p=>new THREE.Vector2(...p)));const aGeo=new THREE.ShapeGeometry(aShape);
function arrow(x,y,z,ang,len,th,col,a,out=null){if(a<.004||len<.01)return;let m=arrows[ua];if(!m){m=new THREE.Mesh(aGeo,new THREE.MeshBasicMaterial({transparent:true,side:2,depthWrite:false,blending:THREE.AdditiveBlending}));m.renderOrder=22;S.add(m);arrows.push(m)}ua++;m.visible=true;m.position.set(x,y,z);m.quaternion.identity();if(out)m.quaternion.setFromUnitVectors(new THREE.Vector3(1,0,0),out);else m.rotation.set(0,0,ang);m.scale.set(len,th,1);m.material.color.setRGB(col[0]*a,col[1]*a,col[2]*a)}

// ===== the sea: a real mode sum, amplitudes falling with wavenumber, pinned to zero at the plates
const NF=44,NI=16,KM=9;const kA=[],kB=[],kI=[];
for(let i=0;i<NF;i++){const k=.55*Math.pow(KM/.55,(i+rnd())/NF),th=rnd()*2*PI,A=.098*Math.pow(k,-.56);kA.push(new THREE.Vector4(k*Math.cos(th),k*Math.sin(th),A,rnd()*2*PI));kB.push(new THREE.Vector2(k,rnd()*2*PI))}
for(let i=0;i<NI;i++)kI.push(new THREE.Vector4(rnd()*2.2,rnd()*2*PI,rnd()*2*PI,1));

const seaU={t:{value:0},a:{value:3},w:{value:.3},pin:{value:0},amp:{value:1},op:{value:1},pulse:{value:-99},pk:{value:0},ext:{value:new THREE.Vector2(11,4)},cp:{value:new THREE.Vector3()},A:{value:kA},B:{value:kB},I:{value:kI}};
const seaV=`uniform float t,a,w,pin,amp,pulse,pk;uniform vec4 A[${NF}];uniform vec2 B[${NF}];uniform vec4 I[${NI}];varying vec3 P,N;varying float hh,inn;
float om(float k){return .95*k;}
float hgt(vec2 p){float ho=0.,hp=0.;float ax=abs(p.x),h2=a*.5;
 if(pin<.999)for(int i=0;i<${NF};i++)ho+=A[i].z*sin(dot(A[i].xy,p)+A[i].w-om(B[i].x)*t);
 if(pin>.001){if(ax>h2){float d=max(ax-h2-w,0.)*1.;float s=sign(p.x);for(int i=0;i<${NF};i++)hp+=1.4*A[i].z*sin(abs(A[i].x)*d)*cos(A[i].y*p.y+B[i].y*s)*cos(om(B[i].x)*t+A[i].w*s);}
 else{float d=p.x+h2;for(int n=0;n<${NI};n++){float k=float(n+1)*3.14159265/a;float f=1.-smoothstep(${KM}.*.75,${KM}.,k);if(f<=0.)break;hp+=f*.125*pow(k,-.56)*sin(k*d)*cos(I[n].x*p.y+I[n].y)*cos(om(length(vec2(k,I[n].x)))*t+I[n].z);}}}
 float g=p.x*.94+p.y*.34-pulse;return amp*mix(ho,hp,pin)+pk*.5*exp(-g*g*.35)*cos(g*3.2);}
void main(){vec3 q=position;vec2 p=vec2(q.x,q.z);float e=.03;float h=hgt(p);
 N=normalize(vec3(h-hgt(p+vec2(e,0.)),e,h-hgt(p+vec2(0.,e))));q.y+=h;hh=h;inn=step(abs(p.x),a*.5)*pin;P=q;gl_Position=projectionMatrix*modelViewMatrix*vec4(q,1.);}`;
const seaFr=`uniform vec3 cp;uniform float op,pulse,pk;uniform vec2 ext;varying vec3 P,N;varying float hh,inn;
vec3 envc(vec3 r){vec3 c=mix(vec3(.004,.012,.03),vec3(.03,.10,.22),smoothstep(-.1,.7,r.y));
 c+=vec3(.55,.95,1.35)*smoothstep(.1,.0,abs(r.y-.42))*smoothstep(1.,.2,abs(r.x+.15))*.55;
 c+=vec3(1.5,.75,.3)*pow(max(dot(r,normalize(vec3(-.75,.4,-.5))),0.),40.)*1.3;
 c+=vec3(.5,.9,1.5)*pow(max(dot(r,normalize(vec3(.6,.45,-.65))),0.),60.)*1.6;return c;}
void main(){vec3 n=normalize(N),v=normalize(cp-P);vec3 r=reflect(-v,n);r.y=abs(r.y);float f=.05+.95*pow(1.-max(dot(n,v),0.),4.);
 vec3 c=vec3(.002,.012,.03)+envc(r)*(.18+f);
 float cr=smoothstep(.02,.34,hh);c+=vec3(.015,.27,.42)*cr*.5+vec3(.3,.9,1.1)*smoothstep(.26,.7,hh)*.38;
 vec2 g=vec2(P.x,P.z)*3.;vec2 l=abs(fract(g)-.5);vec2 fw=fwidth(g);vec2 gl=smoothstep(.5-fw*1.2,vec2(.5),l);c+=vec3(.04,.22,.34)*max(gl.x,gl.y)*(.22+cr);
 float gg=P.x*.94+P.z*.34-pulse;c+=pk*vec3(1.6,1.05,.5)*exp(-gg*gg*.5)*(.25+max(hh,0.)*1.6);
 float e=smoothstep(ext.x,ext.x*.55,abs(P.x))*smoothstep(ext.y,ext.y*.86,abs(P.z));gl_FragColor=vec4(c*e*op,e*op);}`;
const sea=new THREE.Mesh(new THREE.PlaneGeometry(22,8,560,200).rotateX(-PI/2),new THREE.ShaderMaterial({uniforms:seaU,vertexShader:seaV,fragmentShader:seaFr,transparent:true,side:2}));sea.frustumCulled=false;S.add(sea);sea.renderOrder=2;
function showSea(t,o){sea.visible=o.op>.003;seaU.t.value=t;seaU.a.value=o.a??3;seaU.w.value=o.w??.3;seaU.pin.value=o.pin??0;seaU.amp.value=o.amp??1;seaU.op.value=o.op;seaU.pulse.value=o.pulse??-99;seaU.pk.value=o.pk??0;seaU.ext.value.set(o.ex??11,o.ez??4);}

// ===== props
const V=G();const vL=slab(.32,3.6,3.6,gold()),vR=slab(.32,3.6,3.6,gold());V.add(vL,vR);
const Q=G();const qL=slab(.3,3.0,8.1,gold(),.04),qR=slab(.3,3.0,8.1,gold(),.04);Q.add(qL,qR);
const F=G();const fL=slab(.34,6.4,1.6,gold(),.05),fR=slab(.34,6.4,1.6,gold(),.05);F.add(fL,fR);
const setGap=(l,r,w,a,y=0)=>{l.position.set(-a/2-w/2,y,0);r.position.set(a/2+w/2,y,0)};
const Z=G();const zB=slab(5.4,.3,4,gold(),.05),zT=slab(5.4,.3,4,gold(),.05);Z.add(zB,zT);
const hair=new THREE.Mesh(new THREE.CylinderGeometry(1,1,1,160,1),new THREE.MeshStandardMaterial({color:0x5a3823,roughness:.5,metalness:.1,transparent:true}));hair.rotation.x=PI/2;const HG=G();HG.add(hair);
const PG=G();const sheets=[];for(let i=0;i<8;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(5.1,.05,3.7),new THREE.MeshStandardMaterial({color:i%2?0xb9b3a6:0x9d978b,roughness:.85,transparent:true}));m.userData.r=gauss()*.035;PG.add(m);sheets.push(m)}
// torsion balance
const T=G(),TB=new THREE.Group(),LG=new THREE.Group();T.add(TB,LG);
{const wire=new THREE.Mesh(new THREE.CylinderGeometry(.012,.012,8,8),steel(0xdfe6f2,.25));wire.position.y=4;T.add(wire);
 const bar=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,5.2,24),steel(0xaab3c2,.28));bar.rotation.z=PI/2;TB.add(bar);
 const hub=new THREE.Mesh(new THREE.SphereGeometry(.2,32,24),steel(0xaab3c2,.25));TB.add(hub);
 const pl=new THREE.Mesh(new THREE.CylinderGeometry(.95,.95,.16,96),gold());pl.rotation.x=PI/2;pl.position.set(2.6,0,.12);TB.add(pl);
 const cw=new THREE.Mesh(new THREE.CylinderGeometry(.42,.42,.6,48),steel(0x6f7888,.4));cw.rotation.z=PI/2;cw.position.x=-2.6;TB.add(cw);
 const RR=2.1,pts=[];for(let i=0;i<=40;i++){const th=i/40*.62;pts.push(new THREE.Vector2(RR*Math.sin(th),RR*(1-Math.cos(th))))}pts.push(new THREE.Vector2(RR*Math.sin(.62),.75),new THREE.Vector2(0,.75));
 const lens=new THREE.Mesh(new THREE.LatheGeometry(pts,96),gold());lens.material.side=2;lens.rotation.x=PI/2;LG.add(lens);
 const st=slab(1.0,.5,1.0,steel(0x3c4452,.45),.05);st.position.set(0,0,1.25);LG.add(st);const ft=slab(.35,2.4,.35,steel(0x3c4452,.45),.04);ft.position.set(0,-1.3,1.25);LG.add(ft);const bs=slab(1.8,.2,3.2,steel(0x2c3340,.5),.05);bs.position.set(0,-2.5,1.6);LG.add(bs);}
// micro machines
const M=G();const cant=[];{const sub=slab(16,.4,9,steel(0x2a3140,.42),.05);sub.position.y=-.62;M.add(sub);for(let i=0;i<7;i++){const p=slab(5.6,.03,.62,gold(),.01);p.position.set(-.6,-.41,(i-3)*1.15);M.add(p)}
 for(let i=0;i<7;i++){const an=slab(.9,.62,.9,steel(0x59606e,.45),.04);an.position.set(-4.2,-.13,(i-3)*1.15);M.add(an);const N=60,g=new THREE.BoxGeometry(6.4,.07,.42,N,1,1);g.translate(3.2,0,0);const b=new THREE.Mesh(g,gold());b.position.set(-4.2,.22,(i-3)*1.15);b.base=g.attributes.position.array.slice();M.add(b);cant.push(b)}}
// hollow ball
const B=G();const cutP=new THREE.Plane(new THREE.Vector3(-.75,-.45,-.75).normalize(),.95);const bm=gold();bm.roughnessMap=bm.bumpMap=null;bm.roughness=.24;bm.side=2;bm.clippingPlanes=[cutP];const ball=new THREE.Mesh(new THREE.SphereGeometry(1.7,128,96),bm);const bi=gold();bi.roughnessMap=bi.bumpMap=null;bi.roughness=.4;bi.side=1;bi.clippingPlanes=[cutP];bi.color.setRGB(.5,.3,.12);const ball2=new THREE.Mesh(new THREE.SphereGeometry(1.62,128,96),bi);B.add(ball,ball2);{const rm=new THREE.Mesh(new THREE.RingGeometry(Math.sqrt(1.62**2-.95**2),Math.sqrt(1.7**2-.95**2),128),gold());rm.material.side=2;const n=cutP.normal.clone().negate();rm.position.copy(n).multiplyScalar(.95);rm.lookAt(n.clone().multiplyScalar(5));B.add(rm)}
// vacuum chamber
const air=[];for(let i=0;i<420;i++)air.push([rnd()*2-1,rnd()*2-1,rnd()*2-1,gauss()*.5,gauss()*.5,gauss()*.5,rnd()]);
const tri=x=>{x=((x+1)%4+4)%4;return x<2?x-1:3-x};
const el=[];for(let i=0;i<70;i++)el.push([rnd(),rnd()*2-1,rnd()*2-1,rnd()*6.28,rnd()*6.28,2+rnd()*3]);

// ===== text overlay
const out=document.getElementById('out'),X=out.getContext('2d');let txt=[];
const T2=(s,x,y,o={})=>{if((o.a??1)>.004)txt.push([s,x,y,o])};
const proj=(x,y,z)=>{const v=new THREE.Vector3(x,y,z).project(cam);return[(v.x+1)*W/2,(1-v.y)*H/2]};
function drawText(){for(const[s,x,y,o]of txt){X.save();X.globalAlpha=clamp(o.a??1);X.font=`${(o.s??34)*(o.f?1:1.16)}px ${o.f??'Int'}`;X.fillStyle=o.c??'#e9f0f7';X.textAlign=o.al??'center';X.textBaseline='middle';X.letterSpacing=(o.ls??0)+'px';X.shadowColor='rgba(0,0,0,.85)';X.shadowBlur=18;X.fillText(s,x,y);X.restore()}}
const look=(px,py,pz,tx,ty,tz,f=30)=>{cam.position.set(px,py,pz);cam.fov=f;cam.updateProjectionMatrix();cam.lookAt(tx,ty,tz);cam.updateMatrixWorld()};
// ===== post
const rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});const comp=new EffectComposer(R,rt);comp.addPass(new RenderPass(S,cam));const bloom=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.34,.6,.8);bloom.setSize=()=>{};comp.addPass(bloom);
const fin=new ShaderPass({uniforms:{tDiffuse:{value:null},t:{value:0},fade:{value:1},fl:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;uniform float t,fade,fl;
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){vec2 d=u-.5;float r=dot(d,d);vec3 c=vec3(texture2D(tDiffuse,u+d*r*.004).r,texture2D(tDiffuse,u).g,texture2D(tDiffuse,u-d*r*.004).b);c+=fl*vec3(1.,.8,.55);c*=1.-.75*r;c*=1.05;
c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=clamp(c,0.,1.)*fade;c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));c+=(h(gl_FragCoord.xy+fract(t*7.13)*517.)-.5)*.022;gl_FragColor=vec4(c,1.);}`});
comp.addPass(fin);

// ===== wave helpers (side view)
const wave=(x0,x1,y,L,amp,t,ph,col,w,a,z=0,fade)=>line(u=>{const d=(x1-x0)*u;return[x0+d,y+amp*Math.sin(PI*Math.abs(d)/L)*Math.cos(t*4.6/L+ph),z]},col,w,a,NP,fade);
// resonance: does half-wavelength L fit a whole number of times into gap a?
const fits=(a,L)=>{const q=a/L,n=Math.round(q);return n<1?0:Math.exp(-Math.pow((q-n)/(.05*Math.max(1,n*.6)),2))};
const LS=[8,5.6,4,2.8,2,1.62,4/3,1.15,1];
function ladder(t,a,o){ // all waves outside, only fitting waves inside
 let inside=0;const wd=.34;LS.forEach((L,j)=>{const y=2.72-j*.68,am=.2*(o.am??1),ph=j*1.7;const ro=clamp(o.out*LS.length-j*.0);
  const oa=clamp(o.out)*(o.dim??1);
  wave(a/2+wd,a/2+wd+9,y,L,am,t,ph,DEEP,3.2,oa*1.5,0,u=>Math.pow(1-u,.8));wave(-a/2-wd,-a/2-wd-9,y,L,am,t,ph+.9,DEEP,3.2,oa*1.5,0,u=>Math.pow(1-u,.8));
  const f=fits(a,L);inside+=f;wave(-a/2,a/2,y,L,am,t,ph,ICE,4,f*(o.in??1)*(o.dim??1));
  if(o.miss)line(u=>[-a/2+a*u,y,0],RED,2,(1-f)*o.miss*.45,NP,u=>Math.sin(u*PI*14*a/4)>0?1:0);
  if(o.push){const pu=.93+.07*Math.sin(t*3+j);arrow(a/2+wd+.98*1,y,.9,PI,.9*pu,.8,AMB,o.push);arrow(-a/2-wd-.98,y,.9,0,.9*pu,.8,AMB,o.push);
   const q=Math.min(1.72,a*.43);arrow(a/2-q-.03,y,.9,0,q*pu,.8,ICE,o.push*f*.5);arrow(-a/2+q+.03,y,.9,PI,q*pu,.8,ICE,o.push*f*.5)}});return inside}
const fmtGap=m=>m>=.01?`${(m*100).toPrecision(2)} cm`:m>=1e-3?`${(m*1e3).toFixed(1)} mm`:m>=9.95e-7?`${+(m*1e6).toPrecision(2)} µm`:`${+(m*1e9).toPrecision(2)} nm`;
const TS=E('h6')+.75;
const BRIGHT=location.search.includes('bright'); // the first, brighter flash; those frames are cut out of the film (see BUILD.md)
const cuts=[C('b1')-.25,C('b6')-.4,C('b8')-.35,C('e1')-.45,C('f1')-.5,C('f2')-.35,C('f4')-.4,C('g1')-.5,C('g2')-.3,C('g3')-.35,C('g4')-.35,C('i1')-.6];
const sub='#9fb4c8';

function scene(t){
 let fade=1,fl=0;for(const c of cuts)fade*=1-Math.max(0,1-Math.abs(t-c)/.3);
 fade=fade*fade*(3-2*fade)*ss(0,1.4,t);
 const vis=(g,o=1)=>setOp(g,o);
 if(t<cuts[0]){ // hook
  let a=3.3-.3*ss(0,C('h6'),t);a=lerp(a,1.5,ss(C('h6'),E('h6'),t));const u=clamp((t-E('h6')+.1)/(TS-E('h6')+.1));a*=1-u*u*u*u;a=Math.max(a,.004);
  const sh=t>TS?Math.exp(-(t-TS)*5)*.09:0;const tc=t-2.8,o=.75-.032*tc;
  vis(V);setGap(vL,vR,.32,a);const dist=12.5-.16*tc;
  look(Math.sin(o)*dist+sh*Math.sin(t*90),1.7-.03*tc+sh*Math.cos(t*77),Math.cos(o)*dist,0,-.4*(1-ss(TS,TS+1.5,t)),0);
  setBg(.022,.045,.085,1);fl=t>TS?(BRIGHT?Math.exp(-(t-TS)*9)*.5:Math.exp(-(t-TS)*7)*.035):0;
  fade*=.26+.74*ss(3.1,4.2,t);T2('The Casimir Effect',W/2,520,{a:env(t,.5,3.9,.7),s:170,f:'ISerif',c:'#fff6e6'});if(t>TS)fade*=1-ss(E('h7')+.1,E('h7')+.9,t)*.86;
  [['h2','no charge'],['h3','no magnets'],['h4','no air']].forEach(([k,s],i)=>T2(s,W/2+(i-1)*330,1015,{a:env(t,C(k),C('h5')+2.2,.4),s:36,c:'#d5e2ee'}));
  const tt=E('h7')+.55;T2('What pushes when nothing is there?',W/2,540,{a:env(t,tt,cuts[0]-.05,.8),s:104,f:'ISerif',c:'#fff6e6'});
 }else if(t<cuts[1]){ // chamber
  const s0=cuts[0],o=.5+.03*(t-s0);look(Math.sin(o)*11,2.6,Math.cos(o)*11,0,-.05,0);
  const heat=1-ss(C('b3')+.3,E('b3')+.4,t),airO=1-ss(E('b2')-.6,E('b2')+.3,t),suck=ss(C('b2')+.2,E('b2'),t);
  setBg(.02+.14*heat,.035+.055*heat,.06+.01*heat,.25+.75*heat);
  const bx=2.6,by=1.6,bz=1.9,ed=.16+.5*heat;
  for(const y of[-1,1])for(const z of[-1,1])line(u=>[(u*2-1)*bx,y*by,z*bz],WHITE,2.6,ed);for(const x of[-1,1])for(const z of[-1,1])line(u=>[x*bx,(u*2-1)*by,z*bz],WHITE,2.6,ed);for(const x of[-1,1])for(const y of[-1,1])line(u=>[x*bx,y*by,(u*2-1)*bz],WHITE,2.6,ed);
  const tt=t-s0;air.forEach(p=>{const k=clamp(suck*1.9-p[6]*.9);const x=tri(p[0]+p[3]*tt)*bx*.96*(1-k),z=tri(p[2]+p[5]*tt)*bz*.96*(1-k),y=lerp(tri(p[1]+p[4]*tt)*by*.96,by+2.5,k*k);dot(x,y,z,[.9,.95,1.1],airO*(1-ss(.75,1,k)),.017)});
  for(let i=0;i<9;i++){const p=(tt*.55+i*.37)%1.6-.3,y=(i*.61%1*2-1)*by*.8,z=(i*.37%1*2-1)*bz*.8;line(u=>{const x=(-1+2*(p+u*.3))*bx;return[x,y+.07*Math.sin(x*14),z]},AMB,3,heat*.8*ss(0,.8,tt),NP,u=>Math.sin(PI*u)*ss(bx,bx-.4,Math.abs((-1+2*(p+u*.3))*bx)))}
  T2('air: gone',W/2,930,{a:env(t,E('b2')-.2,C('b3')+.3,.3),s:36,c:sub});T2('heat and light: gone',W/2,930,{a:env(t,E('b3'),C('b5')-.4,.4),s:36,c:sub});
  const q=ss(C('b5')+.3,E('b5'),t);sea.scale.set(1,1,1);sea.scale.set(bx/11,.42,bz/4);seaU.cp.value.copy(cam.position);showSea(t,{op:q*1.4,amp:1,ex:11.5,ez:4.3});sea.keep=true;
 }else if(t<cuts[2]){ // strings
  look(0,0,12,0,0,0);setBg(.018,.04,.08,1);const n=14;
  const str=(y,t0,quantum,a,lab)=>{const w=t-t0,amp=w<0?0:.62*Math.exp(-w*(quantum?.95:1.15));
   for(let i=0;i<n;i++){const tt=w+i/n*.075;line(u=>{let h=0;if(w>0){for(const[m,c]of[[1,1],[2,.35],[3,.22]])h+=c*Math.sin(m*PI*u)*Math.cos(m*2*PI*5.3*tt)*Math.exp(-w*(m-1)*.6);h*=amp}
     if(quantum){let r=0;for(let m=1;m<9;m++)r+=.075/Math.sqrt(m)*Math.sin(m*PI*u)*Math.cos(m*7.1*(t+i/n*.03)+m*m*1.3);h+=r}
     return[-3.9+7.8*u,y+h,0]},quantum?ICE:WHITE,3.4,a*(quantum?.24:.2))}
   for(const s of[-1,1])dot(s*3.95,y,0,[1.6,1.0,.4],a,.075);T2(lab,W/2,proj(0,y,0)[1]+150,{a,s:36,c:sub})};
  const up=ss(C('b7')-.7,C('b7')+.3,t);str(lerp(0,1.55,up),C('b6')+1.35,false,(1-.55*up),'everyday string: goes quiet');
  str(-1.35,C('b7')+.35,true,up,'quantum string: never fully still');
 }else if(t<C('c3')+1){ // the sea
  const p0=cuts[2],b=ss(C('c1')-.6,E('c1')+.6,t),c=ss(C('c2')+1,C('c2')+5.5,t),e=ss(C('c3')-.6,C('c3')+.9,t);
  const o=.5-.012*(t-p0);const A=[Math.sin(o)*13,2.5+.05*(t-p0),Math.cos(o)*13,0,-.35,0],B1=[4.2,4.4,12.4,0,-.1,0],D=[0,.35,17.85,0,0,3.25];
  const m=A.map((v,i)=>lerp(lerp(v,B1[i],b),D[i],c));look(...m);
  setBg(.012,.035,.07,.9,.5,lerp(.62,.5,c));const drop=ss(C('c1')+.6,E('c1')+1.3,t);const a=4;vis(Q,ss(C('c1')+.2,C('c1')+1,t)*(1-e));setGap(qL,qR,.3,a,lerp(5.2,0,drop));
  const pt=C('b8')+3.1;showSea(t,{a,pin:ss(.62,1,drop),op:(1-e)*ss(p0,p0+1.5,t),amp:lerp(.75,1.05,ss(C('b9'),E('b9'),t))*(1+.25*b),pulse:-14+(t-pt)*7.5,pk:env(t,pt-1,pt+5.2,1)});
  T2('light: a wave in the field',W/2,930,{a:env(t,C('b8')+3.6,C('b8')+6.4,.5),s:36,c:sub});T2('in the dark: still trembling',W/2,930,{a:env(t,E('b8')-1.1,C('b9')+2.4,.5),s:36,c:sub});
  const q=env(t,C('c2')+2.2,C('c3')-.1,.5);for(const s of[-1,1]){const y=[0,.12];dot(s*a/2,0.02,4.02,[2,1.1,.35],q,.07)}
  T2('pinned to zero',W/2,proj(0,-.75,4)[1]+70,{a:q,s:36,c:'#ffd9a0'});
  if(e>0){vis(F,e);F.position.z=3.25;setGap(fL,fR,.34,4)}
 }else if(t<cuts[3]){ // fitting + pushing (side view)
  const c7=ss(C('c7')-.3,C('c7')+1.4,t),d=ss(C('d1')-.7,C('d1')+.5,t);let a=4;
  a=lerp(a,3.1,0);const sq=ss(C('d5')+.2,E('d5'),t);a=lerp(4,4/3,sq);const d6=ss(C('d6')-.45,C('d6')+.3,t);
  look(0,lerp(.35,0,c7),lerp(14.6,17.2,c7),0,0,0);setBg(.014,.036,.075,1);
  vis(F,1-d6);setGap(fL,fR,.34,a);
  if(t<C('d1')+.6){const k=1-d;const oo=1-ss(C('c5')-.3,C('c5')+.2,t)*.0;
   [['c4',1],['c4b',2],['c4c',3]].forEach(([id,n],i)=>{const v=ss(C(id)-.05,C(id)+.35,t)*k*(1-.65*ss(C('c5')-.2,C('c5')+.3,t));const y=1.95-i*1.15;wave(-2,2,y,4/n,.42,t,i,ICE,5,v);T2(['one hump','two humps','three humps'][i],proj(2.6,0,0)[0]+30,proj(0,y,0)[1],{a:v*(1-c7),s:32,al:'left',c:'#bfe9f5'})});
   const w=env(t,C('c5')+.05,E('c5')+.35,.3),br=ss(C('c5')+1.1,E('c5')+.2,t);line(u=>{const j=br*.14*Math.sin(u*190+t*50)*Math.sin(t*37+u*31);return[-2+4*u,-1.75+.42*Math.sin(1.5*PI*u)*(1-br*.5)+j,0]},br>.02?RED:ICE,5,w*(1-br*.4));
   T2("one and a half: doesn't fit",proj(2.6,0,0)[0]+30,proj(0,-1.75,0)[1],{a:w,s:32,al:'left',c:'#ff9d8a'});
   const l=env(t,C('c6')-.1,E('c6')+.5,.5),ct=ss(C('c6')+1.4,E('c6'),t);line(u=>{const x=-8+16*u;const ax=Math.abs(x),ts=Math.cos((t-C('c6'))*.55),fr=Math.cos(PI*x/9),pn=ax>2.34?Math.sin(PI*(ax-2.34)/9):fr;return[x,-1.75+.75*lerp(fr,pn,ct)*ts,0]},DEEP,5,l*1.5,NP,u=>Math.abs(-8+16*u)<2.34?1-ct:.8);
   T2('too long for the gap',proj(2.6,0,0)[0]+30,proj(0,-2.75,0)[1],{a:l,s:32,al:'left',c:'#ff9d8a'});
   ladder(t,a,{out:c7,in:d});
  }else ladder(t,a,{out:1-d6,in:1-d6,miss:env(t,C('d3')+.2,C('d5')+.4,.5),push:(d*ss(C('d1')+.8,C('d1')+1.6,t))*(1-d6),dim:1-.55*env(t,C('d4')-.1,C('d5')-.1,.5)});
  {const ba=env(t,E('d3')-5.4,C('d4')-.1,.5),gr=ss(E('d3')-5.2,E('d3')-3.6,t),bw=760;extra.push(()=>{if(ba<.01)return;X.globalAlpha=ba;for(const[y,f,cc]of[[972,1,'#ffb45c'],[1014,.965,'#7fe3f5']]){X.fillStyle=cc;X.beginPath();X.roundRect(620,y-11,Math.max(24,bw*f*gr),22,11);X.fill()}X.globalAlpha=1});
   T2('push from outside',595,972,{a:ba,al:'right',s:28,c:'#ffd9a0'});T2('push from inside',595,1014,{a:ba,al:'right',s:28,c:'#bfe9f5'});T2('almost equal',1405,993,{a:ba*ss(E('d3')-3.6,E('d3')-3,t),al:'left',s:30,c:sub})}
  const d4=env(t,C('d4')-.05,C('d5')-.1,.6);
  T2('every size',proj(-6.2,0,0)[0],985,{a:c7*(1-ss(E('d3')-6,E('d3')-5.5,t)),s:34,c:sub});T2('every size',proj(6.2,0,0)[0],985,{a:c7*(1-ss(E('d3')-6,E('d3')-5.5,t)),s:34,c:sub});T2('only what fits',W/2,985,{a:ss(C('d2')+2.8,C('d2')+3.4,t)*(1-ss(E('d3')-6,E('d3')-5.5,t)),s:34,c:'#bfe9f5'});
  T2('a push from changing what’s allowed',W/2,985,{a:d4,s:58,f:'ISerifI',c:'#ffe3b5'});
  if(d6>0){const pr=(x,ga,o)=>{for(const s of[-1,1]){const m=s<0?fL:fR;} };
   // two pairs of plates drawn as glowing bars + arrow counts
   const v=d6*(1-0),second=ss(C('d6')+1.1,C('d6')+1.7,t);const bar=(x,o)=>{for(let k=0;k<5;k++)line(u=>[x-.08+k*.04,-1.7+3.4*u,0],[1.5,.85,.3],6,o*.55)};
   bar(-5.6,v);bar(-3.2,v);arrow(-6.9,0,0,0,1.1,2.2,AMB,v);arrow(-1.9,0,0,PI,1.1,2.2,AMB,v);
   bar(3.4,second);bar(4.6,second);const cnt=ss(C('d6')+1.5,E('d6')-.1,t)*16;for(let i=0;i<16;i++){const o=clamp(cnt-i)*second,y=1.42-(i%8)*.405,x=i<8?0:1;arrow(3.2-.25-.55-x*.68-.12,y,0,0,.6,.95,AMB,o);arrow(4.8+.25+.55+x*.68+.12,y,0,PI,.6,.95,AMB,o)}
   T2('gap (perfect mirrors)',proj(-4.4,0,0)[0],845,{a:v,s:36,c:sub});T2('half the gap',proj(4,0,0)[0],845,{a:second,s:36,c:sub});T2('1×',proj(-4.4,0,0)[0],235,{a:v,s:84,f:'ISerif',c:'#ffe3b5'});T2('16×',proj(4,0,0)[0],235,{a:ss(E('d6')-.9,E('d6')-.4,t),s:110,f:'ISerif',c:'#ffc877'})}
 }else if(t<cuts[4]){ // scale
  const z1=ss(C('e1')+1.8,E('e1'),t),z2=ss(E('e2')+.2,C('e3')+2.6,t),z3=ss(E('e3')+.4,C('e4')+1.7,t);
  const lg=lerp(lerp(lerp(-.7,-4,z1),-7,z2),-8,z3),gm=Math.pow(10,lg),P=1.3001e-27/Math.pow(gm,4);
  const g=lerp(3.4,1.2,z1)-z3*0;const o=.42;look(Math.sin(o)*15,2.4,Math.cos(o)*15,1.35,.35,0);setBg(.02,.042,.08,1);
  vis(Z);zB.position.y=-g/2-.15;zT.position.y=g/2+.15;zB.position.x=zT.position.x=0;
  const ho=ss(C('e2')-.5,C('e2')+.3,t)*(1-ss(.55,.85,z2));vis(HG,ho);const s=Math.pow(1000,z2);const sl=ss(0,.12,z2);const rh=.58*Math.pow(s,.8);hair.scale.set(rh,7+10*z2,rh);hair.position.set(lerp(0,-3.4-rh,sl),0,0);
  vis(PG,ss(C('e3')+3.4,C('e3')+3.8,t)*(1-ss(.0,.35,z3)));sheets.forEach((m,i)=>{const t0=C('e3')+4.2+i*.3,u=clamp((t-t0)/.45),f=1-Math.pow(1-u,3);m.visible=PG.visible&&u>0;m.position.set(z3*4*(i%2?1:-1),lerp(4.6,g/2+.34+i*.075,f)+z3*3,0);m.rotation.y=m.userData.r;m.rotation.z=(1-f)*.12*(i%2?1:-1)});
  const at=ss(C('e4')+1.7,C('e4')+2.5,t);if(at>0)air.concat(air).forEach((p,i)=>{const y=g/2+.4+(((p[1]+1)*2.2+(i>419?1.1:0)-(t*3.2*(.6+p[6])))%4.4+4.4)%4.4;dot(p[0]*2.55,y,p[2]*1.9,i%3?[.5,.85,1.3]:AMB,at*.7*ss(g/2+4.8,g/2+3.4,y),.02)});
  if(at>0)for(let i=0;i<7;i++)arrow(-2.4+i*.8,g/2+1.75+.12*Math.sin(t*4+i),1.9,-PI/2,1.25,2.2,AMB,at);
  const hx=1330;const ha=ss(cuts[3]+.3,cuts[3]+1,t);T2('gap',hx,338,{a:ha,al:'left',s:32,c:sub});T2(fmtGap(gm),hx,425,{a:ha,al:'left',s:104,f:'ISerif',c:'#fff6e6'});
  T2('push',hx,565,{a:ha,al:'left',s:32,c:sub});// a push value is shown only while the gap is standing still at the value it was calculated for
  const L=[['nothing you could feel',cuts[3]+.3,C('e2')],['practically nothing',C('e2'),E('e2')+.2],['≈ 8 sheets of paper',C('e3')+3.9,E('e3')+.4],['≈ 1/7 atmosphere',C('e4')+1.7,cuts[4]+9]];
  for(const[s,x,y]of L)T2(s,hx,640,{a:ha*env(t,x,y,.3),al:'left',s:62,f:'ISerif',c:'#ffc877'});
  T2('calculated for smooth, real gold',hx,725,{a:.8*Math.max(env(t,L[2][1],L[2][2],.3),env(t,L[3][1],L[3][2],.3)),al:'left',s:24,c:sub});
  T2('width of a hair',proj(0,0,0)[0],proj(0,-g/2-.3,2)[1]+75,{a:env(t,C('e2')+.5,E('e2')+.5,.4),s:34,c:sub});
 }else if(t<cuts[5]){ // prediction
  look(1.5,.4,15,0,0,0);setBg(.02,.04,.08,.8);const x0=430,x1=1490,y=760;const u=ss(C('f1')+2.9,E('f1')-.6,t);
  vis(V,ss(cuts[4]+.2,cuts[4]+1.4,t));setGap(vL,vR,.32,1.1);V.scale.setScalar(.5);V.position.y=2.35;
  T2('F / A  =  π²ħc / 240 a⁴',W/2,490,{a:ss(C('f1')+.9,C('f1')+1.8,t),s:92,f:'ISerif',c:'#fff6e6'});T2('push per area',W/2-265,580,{a:ss(C('f1')+1.6,C('f1')+2.3,t),s:27,c:sub});T2('a = the gap',W/2+275,580,{a:ss(C('f1')+1.6,C('f1')+2.3,t),s:27,c:sub});
  const a=ss(C('f1')+1.6,C('f1')+2.4,t);extra.push(()=>{X.globalAlpha=a;X.strokeStyle='#38526b';X.lineWidth=3;X.beginPath();X.moveTo(x0,y);X.lineTo(x1,y);X.stroke();X.strokeStyle='#ffc877';X.lineWidth=5;X.beginPath();X.moveTo(x0,y);X.lineTo(lerp(x0,x1,u),y);X.stroke();X.fillStyle='#ffc877';for(const x of[x0,lerp(x0,x1,u)]){X.beginPath();X.arc(x,y,10,0,7);X.fill()}X.globalAlpha=1});
  T2('1948',x0,y+62,{a,s:58,f:'ISerif'});T2('predicted',x0,y+115,{a,s:28,c:sub});T2('1997',x1,y+62,{a:ss(.85,1,u),s:58,f:'ISerif'});T2('first modern test',x1,y+115,{a:ss(.85,1,u),s:28,c:sub});
 }else if(t<cuts[6]){ // torsion balance
  const v=t-cuts[5],k=ss(C('f2')+6.5,E('f2')+.1,t),z=ss(C('f2')+7.5,E('f2'),t);const f3=ss(C('f3')+.1,C('f3')+1.6,t);
  const o=lerp(.95-.02*v,1.32,z);const A=[Math.sin(o)*13,2.6,Math.cos(o)*13+.4,0,-.15,.4],D=[2.6+7.4*Math.sin(1.32),1.0,.5+7.4*Math.cos(1.32),2.5,-.15,.55];const m=A.map((q,i)=>lerp(q,D[i],z));look(...m);
  setBg(.022,.045,.085,1);vis(T);TB.rotation.y=-.028*f3-.004*Math.sin(t*1.3)*(1-f3*.7);LG.position.set(2.6,0,lerp(3.4,.33,k)-.0);
  T2('thin wire',proj(0,1.75,0)[0]-95,proj(0,1.75,0)[1],{a:env(t,C('f2')+3.6,C('f2')+7,.5),s:32,c:sub});T2('gold-coated plate',proj(2.6,1.3,0)[0],proj(2.6,1.3,0)[1]-22,{a:env(t,C('f2')+2,C('f2')+6.6,.5),s:32,c:sub});T2('curved lens',proj(2.6,.95,4.4)[0],proj(2.6,1.15,4.4)[1]-60,{a:env(t,C('f2')+5.6,C('f2')+8.4,.5),s:32,c:sub});
  T2('gap: under 0.001 mm',W/2,930,{a:env(t,E('f2')-2.4,C('f3')+3.6,.4),s:38,c:'#d5e2ee'});T2('later experiments: within about 1% of theory',W/2,930,{a:ss(C('f3')+4.6,C('f3')+5.3,t),s:42,c:'#ffd9a0'});
 }else if(t<cuts[7]){ // micro machines
  const v=t-cuts[6];look(6.2-.25*v,2.6-.08*v,6.6-.1*v,-.4,-.75,.2,34);setBg(.012,.035,.075,1);vis(M);
  cant.forEach((b,i)=>{const t0=C('f4')+[4.4,99,3.5,5.1,99,4.7,99][i],w=t-t0,u=clamp(w/.22),dn=w<0?.02*Math.sin(t*2.2+i):.5*u*u*u;const p=b.geometry.attributes.position;for(let j=0;j<p.count;j++){const s=b.base[j*3]/6.4,q=s*s*(3-s)/2;p.array[j*3+1]=b.base[j*3+1]-(w<0?dn*q:Math.min(dn*1.6*q,.5)*1.0)}p.needsUpdate=true;b.geometry.computeVertexNormals()});
  T2('microscopic parts, stuck',1500,965,{a:ss(C('f4')+5.2,C('f4')+5.9,t),s:36,c:'#d5e2ee'});
 }else if(t<cuts[8]){ // warning
  look(0,0,17.2,0,0,0);setBg(.014,.036,.075,.9);const q=ss(C('g1')+2.4,C('g1')+3.6,t);vis(F,1-.75*q);setGap(fL,fR,.34,4);ladder(t,4,{out:1,in:1,push:.7*(1-q),dim:1-.86*q});
  T2('a helpful picture,',W/2,495,{a:ss(C('g1')+2.2,C('g1')+2.9,t),s:96,f:'ISerif',c:'#fff6e6'});T2('not the whole story',W/2,605,{a:ss(C('g1')+3.3,C('g1')+4,t),s:96,f:'ISerifI',c:'#ffd9a0'});
 }else if(t<cuts[9]){ // electrons
  const v=t-cuts[8];look(2.6-.16*v,.9,11.2,0,-.25,0);setBg(.018,.04,.08,1);vis(V,.38);const lk=ss(C('g2')+3.6,C('g2')+4.8,t),sq=ss(C('g2')+5.6,C('g2')+10,t);const a=lerp(2.6,1.7,sq);setGap(vL,vR,.32,a);
  el.forEach((p,i)=>{const y0=p[1]*1.65,z0=p[2]*1.4,jx=.07*Math.sin(p[5]*t*2+p[3]),jy=.13*Math.sin(p[5]*t*1.7+p[4])+.06*Math.sin(p[5]*t*4+p[3]);const xl=-a/2-.1+jx,xr=a/2+.1+lerp(.07*Math.sin(p[5]*t*2.3+p[4]*3),jx,lk),yr=y0+lerp(.13*Math.sin(p[5]*t*1.9+p[3]*5),jy,lk);
   dot(xl,y0+jy,z0,ICE,1.3,.05);dot(xr,yr,z0,ICE,1.3,.05);if(i%2==0){const pp=(t*.9+p[0])%1;line(u=>[lerp(xl,xr,u),lerp(y0+jy,yr,u)+.05*Math.sin(u*PI)*Math.sin(t*5+i),z0],AMB,2.2,lk*.42,NP,u=>.35+.65*Math.exp(-Math.pow((u-pp)*6,2)))}});
  T2('two stories, one force',W/2,985,{a:ss(C('g2')+11,C('g2')+11.6,t),s:36,c:'#ffd9a0'});T2('jiggling electrons',W/2,985,{a:env(t,C('g2')+1.6,C('g2')+4.9,.5),s:36,c:sub});T2('tugging on each other: same force',W/2,985,{a:ss(C('g2')+5.6,C('g2')+6.3,t)*(1-ss(C('g2')+10.4,C('g2')+10.9,t)),s:36,c:'#ffd9a0'});
 }else if(t<cuts[10]){ // ball
  const v=t-cuts[9];look(3.6+.1*v,1.4,13.2,0,-.35,0);setBg(.02,.045,.085,1);vis(B);const q=ss(C('g3')+3.6,C('g3')+4.6,t);B.scale.setScalar(1+.07*q+.008*q*Math.sin(t*5));cutP.constant=.95*B.scale.x;
  for(let i=0;i<30;i++){const y=1-2*(i+.5)/30,ph=i*2.39996,r=Math.sqrt(1-y*y),n=new THREE.Vector3(r*Math.cos(ph),y,r*Math.sin(ph));if(n.dot(cam.position.clone().normalize())>.55)continue;const l=1.95+.09*Math.sin(t*4+i);arrow(n.x*l,n.y*l,n.z*l,0,.9*q,1.5,AMB,q,n)}
  T2('calculated by Boyer, 1968',W/2,1038,{a:q*.85,s:24,c:sub});T2('ideal hollow ball (cutaway): pushed outward',W/2,985,{a:q,s:36,c:'#ffd9a0'});
 }else if(t<cuts[11]){ // energy
  look(0,.5,13,0,.35,0);setBg(.018,.04,.08,1);const t1=C('g4')+1.0,cl=clamp((t-t1)/.5),op=ss(C('g4')+2.4,C('g4')+5.2,t);let a=1.9*(1-cl*cl*cl);a=Math.max(a,1.9*op,.004);vis(V);V.scale.setScalar(.78);setGap(vL,vR,.32,a);V.position.y=.75;
  fl=t>t1+.5?.012*Math.exp(-(t-t1-.5)*9):0;const bw=430,y1=842,y2=918;const f1=cl*cl*cl,f2=op;const oa=ss(cuts[10]+.2,cuts[10]+.9,t);
  extra.push(()=>{X.globalAlpha=oa;for(const[y,f,c]of[[y1,f1*.85,'#7fe3f5'],[y2,f2*.93,'#ffb45c']]){X.fillStyle='#14202e';X.beginPath();X.roundRect(860,y-13,bw,26,13);X.fill();if(f>.03){X.fillStyle=c;X.beginPath();X.roundRect(860,y-13,bw*f,26,13);X.fill()}}X.globalAlpha=1});
  T2('energy out, snapping shut',830,y1,{a:oa,al:'right',s:32,c:'#bfe9f5'});T2('energy in, pulling apart',830,y2,{a:oa,al:'right',s:32,c:'#ffd9a0'});
  if(op>0&&op<1){arrow(a/2*.78+.55,.75,1.5,0,.9,2.2,AMB,env(op,0,1,.2));arrow(-a/2*.78-.55,.75,1.5,PI,.9,2.2,AMB,env(op,0,1,.2))}
 }else{ // recap
  const v=t-cuts[11],b=ss(C('i3')-.6,C('i3')+2,t),q=ss(C('i4')-.3,C('i4')+.6,t),cl=ss(C('i4')+1.8,E('i4')+1,t),e=ss(C('i5')-.5,C('i5')+.5,t);const o=-.75+.03*v;
  const A=[Math.sin(o)*13,1.9+.05*v,Math.cos(o)*13,0,-.3,0],D=[-3.4+.12*v,4.6,12.2,0,-.1,0];const m=A.map((z,i)=>lerp(z,D[i],b));look(...m);setBg(.012,.035,.07,.9,.5,.62);
  const a=Math.max(.01,lerp(2.6,.02,Math.pow(cl,1.8)));const drop=ss(C('i3')-.2,C('i3')+1.9,t);vis(Q,ss(C('i3')-.4,C('i3')+.3,t)*(1-.75*e));setGap(qL,qR,.3,a,lerp(5.2,0,drop));
  showSea(t,{a,pin:ss(.62,1,drop),op:ss(cuts[11]+.2,cuts[11]+2.4,t)*(1-.7*e),amp:1.12});
  for(let i=0;i<5;i++)for(const s of[-1,1]){const x=s*(a/2+.3+1.35+.12*Math.sin(t*4+i));arrow(x,.75,-3+i*1.5,s>0?PI:0,1.15,1.9,AMB,q*(1-e))}
  T2('Change what fits, and you get a force.',W/2,500,{a:ss(C('i5')-.1,C('i5')+.8,t),s:112,f:'ISerif',c:'#fff6e6'});
  T2('Casimir 1948  ·  Boyer 1968  ·  Lamoreaux 1997  ·  Genet et al. 2003  ·  Jaffe 2005',W/2,960,{a:ss(E('i5')+1.6,E('i5')+2.4,t)*.85,s:26,c:sub});
  fade*=1-ss(cues.END[0]-1.6,cues.END[0]-.1,t);
 }
 return{fade,fl};
}
let extra=[];const tag=(t,s,a)=>T2(s,1880,1048,{a:a*.7,al:'right',s:20,c:sub});
window.renderAt=t=>{used=0;nd=0;ua=0;txt=[];extra=[];for(const l of pool)l.m.visible=false;for(const a of arrows)a.visible=false;for(const g of groups)g.visible=false;sea.visible=false;sea.scale.set(1,1,1);V.scale.setScalar(1);V.position.y=0;F.position.z=0;
 const o=scene(t);if(t>cuts[2]&&t<C('c3')||t>cuts[11]&&t<C('i5'))tag(t,'illustration: wave heights not to scale',1);if(t>cuts[5]&&t<cuts[7])tag(t,'not to scale',1);if(t>C('c3')+.5&&t<C('d4'))tag(t,'shown: waves running straight across the gap',ss(C('c3')+.5,C('c3')+1,t)*(1-ss(E('d3')-6.2,E('d3')-5.7,t)));for(const g of groups)if(g.visible)g.traverse(m=>{if(m.material?.isMeshStandardMaterial)m.material.depthWrite=m.material.opacity>.5});
 seaU.cp.value.copy(cam.position);dotG.setDrawRange(0,nd);dotG.attributes.position.needsUpdate=dotG.attributes.c.needsUpdate=true;
 fin.uniforms.t.value=t;fin.uniforms.fade.value=o.fade;fin.uniforms.fl.value=o.fl;comp.render();
 X.globalAlpha=1;X.drawImage(R.domElement,0,0);
 const f=clamp(o.fade*1);const c0=t<cuts[0]?1:f;for(const x of txt)x[3].a=(x[3].a??1)*c0;extra.forEach(g=>g());drawText();};
window.dur=cues.END[0];
window.grab=async(t,q=.95,scale=1)=>{renderAt(t);let c=out;if(scale!=1){c=document.createElement('canvas');c.width=W*scale;c.height=H*scale;c.getContext('2d').drawImage(out,0,0,c.width,c.height)}return c.toDataURL('image/jpeg',q).split(',')[1]};
window.ready=true;
