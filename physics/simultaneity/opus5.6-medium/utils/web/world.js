import * as THREE from 'three';import {person} from './people.js';
// shared "light shell" illumination: a surface lights up when the flash sphere (radius = c * time since strike) reaches it
export const U={F0:{value:new THREE.Vector4(0,0,0,-1)},F1:{value:new THREE.Vector4(0,0,0,-1)},FI:{value:1},sky:{value:0}};
export const GOLD=new THREE.Color(1.0,.66,.26),ICE=new THREE.Color(.36,.62,1.0);
export function patch(m){const prev=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{prev&&prev(s,r);Object.assign(s.uniforms,{F0:U.F0,F1:U.F1,FI:U.FI});
 s.vertexShader='varying vec3 vWP;\n'+s.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
 {vec4 q=vec4(transformed,1.);
 #ifdef USE_INSTANCING
 q=instanceMatrix*q;
 #endif
 vWP=(modelMatrix*q).xyz;}`);
 s.fragmentShader=`varying vec3 vWP;uniform vec4 F0,F1;uniform float FI;
 vec3 flashL(vec4 F,vec3 col,vec3 N){if(F.w<=0.)return vec3(0.);float d=distance(vWP,F.xyz),s=F.w-d;if(s<0.)return vec3(0.);
  vec3 l=normalize((viewMatrix*vec4(F.xyz,1.)).xyz-(viewMatrix*vec4(vWP,1.)).xyz);float nl=abs(dot(N,l))*.75+.25;
  return col*nl*FI*(smoothstep(0.,.18,s)*exp(-s*.95)*5.5+.35*exp(-s*.12))/(1.+d*d*.010);}
 `+s.fragmentShader.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
 reflectedLight.directSpecular=min(reflectedLight.directSpecular,vec3(1.5));
 reflectedLight.directDiffuse+=diffuseColor.rgb*(flashL(F0,vec3(${GOLD.r},${GOLD.g},${GOLD.b}),normal)+flashL(F1,vec3(${ICE.r},${ICE.g},${ICE.b}),normal));`)};
 m.customProgramCacheKey=()=>'fl'+(m.ck||'');return m}
const S=(c,r=.6,mt=0,o={})=>patch(new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:mt,...o}));
const rnd=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(77);
function noiseTex(n,f){const d=new Uint8Array(n*n*4);for(let i=0;i<n*n;i++){const v=f(i%n,i/n|0);d[i*4]=v[0];d[i*4+1]=v[1];d[i*4+2]=v[2];d[i*4+3]=255}const t=new THREE.DataTexture(d,n,n);t.wrapS=t.wrapT=1000;t.magFilter=1006;t.minFilter=1008;t.generateMipmaps=true;t.needsUpdate=true;return t}
function vnoise(n){ // tileable fbm
  const g=[];for(let o=0;o<6;o++){const c=4<<o,a=new Float32Array(c*c).map(()=>rnd());g.push([c,a])}
  return(x,y)=>{let s=0,w=.5;for(const[c,a]of g){const u=x/n*c,v=y/n*c,i=u|0,j=v|0;let p=u-i,q=v-j;p=p*p*(3-2*p);q=q*q*(3-2*q);const A=(i,j)=>a[(j%c)*c+i%c];s+=w*((A(i,j)*(1-p)+A(i+1,j)*p)*(1-q)+(A(i,j+1)*(1-p)+A(i+1,j+1)*p)*q);w*=.5}return s}}
const box=(w,h,d,m,x=0,y=0,z=0)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d,w>20?Math.min(120,Math.ceil(w/1.5)):1,1,1),m);b.position.set(x,y,z);return b};
export async function makeWorld(){
 const scene=new THREE.Scene();scene.fog=new THREE.FogExp2(0x0a1220,.0085);
 // sky
 const fb=vnoise(512),ct=noiseTex(512,(x,y)=>{const v=fb(x,y)*255;return[v,v,v]});
 const sky=new THREE.Mesh(new THREE.SphereGeometry(400,48,24),new THREE.ShaderMaterial({side:1,depthWrite:false,fog:false,uniforms:{t:{value:ct},g:U.sky},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec3 d;uniform sampler2D t;uniform float g;void main(){vec3 n=normalize(d);float h=max(n.y,0.);vec2 u=n.xz/(h+.22)*.11;float a=texture2D(t,u).r,b=texture2D(t,u*2.7+.3).r;float c=smoothstep(.34,.68,a*.7+b*.35);
  vec3 lo=vec3(.050,.085,.15),hi=vec3(.012,.020,.045);vec3 k=mix(lo,hi,smoothstep(0.,.5,h));k=mix(k*.65,k*1.9+vec3(.012,.014,.022),c);k+=vec3(.10,.055,.03)*exp(-h*13.)*.9;
  k+=g*vec3(.42,.52,.85)*(c*.8+.12)*exp(-h*1.6)*.55;gl_FragColor=vec4(k,1.);
  #include <colorspace_fragment>
  }`}));sky.renderOrder=-5;scene.add(sky);
 // image based light: tiny env from sky + warm lamps
 const plat=new THREE.Group(),train=new THREE.Group();scene.add(plat,train);
 // ---- platform
 const pn=vnoise(512);const conc=noiseTex(512,(x,y)=>{const v=120+90*pn(x,y)+rnd()*26-13;return[v,v*.99,v*.96]});conc.colorSpace=THREE.SRGBColorSpace;conc.repeat.set(42,8);
 const pud=noiseTex(512,(x,y)=>{const v=pn((x*1)%512,(y+200)%512)*255;return[v,pn((x+90)%512,y)*255,pn(x,(y+77)%512)*255]});
 const RT=new THREE.WebGLRenderTarget(960,540,{type:THREE.HalfFloatType,samples:4});const TM=new THREE.Matrix4();
 const pm=S(0x8d9299,.75,0,{map:conc});const wet={rt:{value:RT.texture},TM:{value:TM},pud:{value:pud}};pm.ck='wet';
 {const p0=pm.onBeforeCompile;pm.onBeforeCompile=(s,r)=>{p0(s,r);Object.assign(s.uniforms,wet);s.vertexShader='uniform mat4 TM;varying vec4 vR;varying vec2 vL;\n'+s.vertexShader.replace('#include <fog_vertex>','#include <fog_vertex>\nvR=TM*vec4(vWP,1.);vL=position.xz;');
  s.fragmentShader='uniform sampler2D rt,pud;varying vec4 vR;varying vec2 vL;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`{vec3 q=texture2D(pud,vL*vec2(.055,.11)).rgb;float w=smoothstep(.40,.60,q.r);vec2 o=(texture2D(pud,vL*.6).gb-.5)*mix(.045,.006,w);
   float fr=pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),2.5);vec2 uv=vR.xy/vR.w+o;vec3 R=vec3(0.);float sw=mix(.030,.004,w);for(int i=-3;i<=3;i++)R+=min(texture2D(rt,uv+vec2(0.,float(i)*sw/3.)).rgb,vec3(1.6))*(i==0?.22:.13);
   outgoingLight=outgoingLight*mix(.75,.42,w)+R*mix(.14,.62,w)*(.35+.65*fr)*1.15;}
   #include <opaque_fragment>`)}}
 const slab=new THREE.Mesh(new THREE.BoxGeometry(260,.5,45,90,1,20),pm);slab.position.set(0,-.25,22.75);plat.add(slab);slab.userData.wet=1;
 const face=box(260,1.2,.3,S(0x5a5f68,.8),0,-.85,.42);plat.add(face);
 const yel=box(260,.012,.38,S(0xd9a92c,.55),0,.006,.75);plat.add(yel);
 const stud=new THREE.InstancedMesh(new THREE.CylinderGeometry(.03,.035,.014,8),S(0xe0b235,.5),2400);{const m=new THREE.Matrix4();for(let i=0;i<2400;i++){m.makeTranslation((i%1200-600)*.14,.016,.66+(i/1200|0)*.18);stud.setMatrixAt(i,m)}}plat.add(stud);
 // ballast + rails
 const bal=box(300,.3,9,S(0x2a2c30,1,0,{map:conc}),0,-1.75,-3.6);plat.add(bal);
 const railM=S(0x9aa3ad,.25,.9);for(const z of[-.95,-2.4])plat.add(box(300,.14,.08,railM,0,-1.5,z));
 {const sl=new THREE.InstancedMesh(new THREE.BoxGeometry(.24,.12,2.5),S(0x3a332c,.9),240),m=new THREE.Matrix4();for(let i=0;i<240;i++){m.makeTranslation((i-120)*.62,-1.6,-1.68);sl.setMatrixAt(i,m)}plat.add(sl)}
 // lamp posts at back of platform, bench, sign
 const iron=S(0x20262d,.4,.7),lampE=new THREE.MeshBasicMaterial({color:new THREE.Color(2.6,1.75,.95)});
 for(const x of[-37.5,-22.5,-7.5,7.5,22.5,37.5]){const g=new THREE.Group();const c=new THREE.Mesh(new THREE.CylinderGeometry(.05,.08,4.2,12),iron);c.position.y=2.1;g.add(c);const c2=new THREE.Mesh(new THREE.CylinderGeometry(.14,.18,.5,12),iron);c2.position.y=.25;g.add(c2);
  const h=new THREE.Mesh(new THREE.ConeGeometry(.42,.28,24,1,true),iron);h.material.side=2;h.position.y=4.3;g.add(h);const b=new THREE.Mesh(new THREE.SphereGeometry(.15,16,12),lampE);b.position.y=4.14;g.add(b);g.position.set(x,0,5.9);plat.add(g)}
 {const w=S(0x6b4426,.55);const g=new THREE.Group();for(let i=0;i<4;i++)g.add(box(2.4,.05,.11,w,0,.47,i*.13));for(let i=0;i<3;i++)g.add(box(2.4,.11,.04,w,0,.62+i*.15,.5+i*.03));for(const x of[-1,1]){g.add(box(.07,.47,.5,iron,x,.235,.2));g.add(box(.07,.5,.06,iron,x,.75,.55))}g.position.set(-15.5,0,4.6);plat.add(g);const g2=g.clone();g2.position.x=15.5;plat.add(g2)}
 const house=new THREE.Group();plat.add(house);{const bc=document.createElement('canvas');bc.width=bc.height=512;const x=bc.getContext('2d');x.fillStyle='#4a3f3a';x.fillRect(0,0,512,512);for(let j=0;j<16;j++)for(let i=-1;i<9;i++){const v=rnd();x.fillStyle=`rgb(${88+v*30|0},${60+v*22|0},${50+v*18|0})`;x.fillRect(i*64+(j%2)*32+2,j*32+2,60,28)}const bt=new THREE.CanvasTexture(bc);bt.wrapS=bt.wrapT=1000;bt.colorSpace=THREE.SRGBColorSpace;bt.repeat.set(16,2.6);
  house.add(box(34,5.2,.4,S(0x8a8a90,.9,0,{map:bt}),0,2.6,10.2));house.add(box(34,.5,.46,S(0x2c3036,.6),0,.25,10.16));house.add(box(35,.25,3.2,S(0x23282e,.5,.3),0,3.75,8.9));
  const wt=new THREE.MeshBasicMaterial({color:new THREE.Color(.85,.46,.17)}),fr=S(0xe4dcc8,.5);for(const x of[-13,-9,-5,3.4,7.4,11.4]){house.add(box(1.5,1.75,.05,wt,x,1.85,9.98));for(const[a,b,c,d]of[[1.7,.1,0,.92],[1.7,.12,0,-.92],[.1,1.9,.8,0],[.1,1.9,-.8,0],[.06,1.8,0,0],[1.6,.06,0,.2]])house.add(box(a,b,.12,fr,x+c,1.85+d,9.93))}
  house.add(box(1.3,2.5,.1,S(0x12464f,.4),-1,1.25,9.95));for(const x of[-15,-7.5,0,7.5,15]){const c=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,3.7,12),iron);c.position.set(x,1.85,7.6);house.add(c)}house.visible=false}
 // hills
 const hm=n=>new THREE.MeshBasicMaterial({color:n,fog:false});
 [[-70,9,0x0b1424,3],[-120,20,0x0f1a2e,5],[-190,36,0x142238,8]].forEach(([z,h,c,k],q)=>{const s=new THREE.Shape();s.moveTo(-640,-20);for(let i=0;i<=244;i++){const x=-640+i*5.25;s.lineTo(x,-6+h*(.35+.4*Math.sin(i*.09*k*.3+q*2)*Math.sin(i*.031+q)+.25*fb(((i*3*k)%512+512)%512,q*90)))}s.lineTo(640,-20);const m=new THREE.Mesh(new THREE.ShapeGeometry(s),hm(c));m.position.z=z;m.renderOrder=-4+q*-.1;plat.add(m)});
 {const n=70,p=new Float32Array(n*3);for(let i=0;i<n;i++){p[i*3]=(rnd()-.5)*260;p[i*3+1]=-3+rnd()*3.5;p[i*3+2]=-66}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));plat.add(new THREE.Points(g,new THREE.PointsMaterial({color:new THREE.Color(2.2,1.4,.7),size:.42,fog:false})))}
 plat.add(box(400,.2,60,new THREE.MeshStandardMaterial({color:0x0d1410,roughness:1}),0,-2.2,-38));
 // burns
 const burn=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{h:{value:0},c:{value:new THREE.Vector3()}},vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`uniform float h;uniform vec3 c;varying vec2 u;void main(){float r=length(u),a=atan(u.y,u.x);float e=.55+.16*sin(a*5.+1.)+.12*sin(a*11.+2.)+.08*sin(a*23.);float k=1.-smoothstep(e*.6,e,r);float g=smoothstep(e*.5,e*.8,r)*(1.-smoothstep(e*.8,e*1.1,r));vec3 q=vec3(.01)+c*(g*2.5+.9*exp(-r*r*14.))*h;gl_FragColor=vec4(q,max(k*.93,g*.8)*step(.001,h));}`});
 const burns=[12,-12].map((x,i)=>{const m=burn.clone();m.uniforms.c.value.set(...(i?ICE:GOLD).toArray());const b=new THREE.Mesh(new THREE.PlaneGeometry(1.9,1.0),m);b.rotation.x=-Math.PI/2;b.position.set(x,.03,.75);b.renderOrder=3;plat.add(b);return m});
 // rain: drops hang in the air
 const N=9000,rp=new Float32Array(N*3);for(let i=0;i<N;i++){rp[i*3]=(rnd()-.5)*70;rp[i*3+1]=rnd()*9;rp[i*3+2]=rnd()*17-.0}
 const rg=new THREE.BufferGeometry();rg.setAttribute('position',new THREE.BufferAttribute(rp,3));
 const rainM=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:2,uniforms:{F0:U.F0,F1:U.F1,fall:{value:0},st:{value:0},op:{value:1},px:{value:1}},vertexShader:`uniform vec4 F0,F1;uniform float fall,px;varying vec3 c;varying float vs;
  float f(vec4 F,vec3 p){float s=F.w-distance(p,F.xyz);return F.w>0.&&s>0.?exp(-s*.9)*3.2+.12*exp(-s*.1):0.;}
  void main(){vec3 p=position;p.y=mod(p.y-fall,9.);vec4 w=modelMatrix*vec4(p,1.);vec4 v=viewMatrix*w;gl_Position=projectionMatrix*v;float z=-v.z;gl_PointSize=clamp(px*46./z,1.6*px,20.*px);
  float lamp=0.;for(int i=0;i<4;i++){vec3 L=vec3(i==0?-22.5:i==1?-7.5:i==2?7.5:22.5,4.1,5.9);lamp+=.5/(1.+dot(p-L,p-L)*.5);}
  c=vec3(.16,.21,.30)*1.1+vec3(1.,.7,.4)*lamp+vec3(1.,.7,.32)*f(F0,w.xyz)+vec3(.42,.68,1.)*f(F1,w.xyz);c*=smoothstep(.6,2.5,z);}`,
  fragmentShader:`uniform float st,op;varying vec3 c;void main(){vec2 u=gl_PointCoord*2.-1.;u.x*=mix(2.2,7.,st);u.y*=mix(1.5,1.,st);float r=length(u);float a=smoothstep(1.,.2,r);vec2 h=u-vec2(-.2,-.35);a=a*.35+exp(-dot(h,h)*9.)*1.3;gl_FragColor=vec4(c*a*op,1.);}`});
 const rain=new THREE.Points(rg,rainM);rain.frustumCulled=false;plat.add(rain);
 // ---- train: 30 m at rest, |x|<=15, body z in [-2.95,-.15]
 const paint=S(0x0f5a66,.28,.35),cream=S(0xe9dfc6,.4,.1),roofM=S(0x2b3138,.4,.5),brass=S(0xc9973f,.42,.8),dark=S(0x14181c,.6,.3),inner=S(0xcbb592,.7),flo=S(0x4a3424,.55),seat=S(0x8e2f2a,.75);
 const zf=-.15,zb=-2.95;
 const bodyShape=(y0,y1,m,inset=0)=>{for(const z of[zf-.04-inset,zb+.04+inset])train.add(box(30,y1-y0,.08,m,0,(y0+y1)/2,z))};
 bodyShape(-.75,.62,paint);bodyShape(.62,.82,cream);bodyShape(2.28,2.5,cream);bodyShape(.80,.835,brass,-.012);bodyShape(-.06,-.03,brass,-.012);
 const pil=[-15,-12.6,-10.2,-7.8,-5.4,-2.4,2.4,5.4,7.8,10.2,12.6,15];for(const x of pil)for(const z of[zf-.05,zb+.05])train.add(box(.16,1.5,.1,paint,x+(x>14?-.08:x<-14?.08:0),1.55,z));
 // roof arch
 {const s=new THREE.Shape();const hw=1.4;s.moveTo(-hw,0);s.bezierCurveTo(-hw,.45,-.8,.62,0,.62);s.bezierCurveTo(.8,.62,hw,.45,hw,0);s.lineTo(hw-.08,0);s.bezierCurveTo(hw-.1,.36,.8,.52,0,.52);s.bezierCurveTo(-.8,.52,-hw+.1,.36,-hw+.08,0);const g=new THREE.ExtrudeGeometry(s,{depth:30,bevelEnabled:false,curveSegments:14});const m=new THREE.Mesh(g,roofM);m.rotation.y=Math.PI/2;m.position.set(-15,2.5,(zf+zb)/2);train.add(m);
  const e=new THREE.Shape();e.moveTo(-hw,0);e.bezierCurveTo(-hw,.45,-.8,.62,0,.62);e.bezierCurveTo(.8,.62,hw,.45,hw,0);for(const x of[-15,14.94]){const c=new THREE.Mesh(new THREE.ExtrudeGeometry(e,{depth:.06,bevelEnabled:false}),paint);c.rotation.y=Math.PI/2;c.position.set(x,2.5,(zf+zb)/2);train.add(c)}}
 for(const x of[-14.96,14.96]){train.add(box(.08,1.57,2.8,paint,x,.035,-1.55));train.add(box(.08,.22,2.8,cream,x,2.39,-1.55));for(const z of[-.75,-1.55,-2.35])train.add(box(.08,1.5,.1,paint,x,1.55,z));for(const z of[-.7,-2.4]){const l=new THREE.Mesh(new THREE.CylinderGeometry(.13,.13,.1,20),new THREE.MeshBasicMaterial({color:x>0?new THREE.Color(5,4,2.6):new THREE.Color(2.6,.2,.12)}));l.rotation.z=Math.PI/2;l.position.set(x+Math.sign(x)*.05,.15,z);train.add(l)}}
 train.add(box(29.8,.1,2.7,flo,0,-.05,-1.55));train.add(box(29.8,.05,2.6,inner,0,2.5,-1.55));train.add(box(29.6,.8,.04,inner,0,.4,zb+.12));
 for(const z of[-1.0,-2.1])train.add(box(29,.03,.14,new THREE.MeshBasicMaterial({color:new THREE.Color(3.2,2.35,1.4)}),0,2.45,z));
 for(const x of[-13.6,-11.4,-9,-6.6,6.6,9,11.4,13.6])for(const z of[-2.3]){const g=new THREE.Group();g.add(box(.5,.12,1.0,seat,0,.46,0));g.add(box(.12,.7,1.0,seat,-.24,.82,0));g.add(box(.4,.4,.08,dark,0,.2,.3));g.position.set(x,0,z);train.add(g)}
 for(const x of[-5.4,-2.4,2.4,5.4]){const p=new THREE.Mesh(new THREE.CylinderGeometry(.022,.022,2.5,10),brass);p.position.set(x,1.25,-1.55);train.add(p)}
 {const p=new THREE.Mesh(new THREE.CylinderGeometry(.018,.018,29,8),brass);p.rotation.z=Math.PI/2;p.position.set(0,2.15,-1.9);train.add(p)}
 const glass=new THREE.MeshStandardMaterial({color:0x9fc4d8,roughness:.35,metalness:.2,transparent:true,opacity:.075,depthWrite:false});const gl=box(29.8,1.5,.02,glass,0,1.55,zf-.05);gl.renderOrder=4;train.add(gl);
 train.add(box(28,.45,2.3,dark,0,-1.0,-1.55));
 const wh=new THREE.CylinderGeometry(.42,.42,.12,28);for(const x of[-12,-10,-1.2,1.2,10,12])for(const z of[-.75,-2.4]){const w=new THREE.Mesh(wh,railM);w.rotation.x=Math.PI/2;w.position.set(x,-1.05,z);train.add(w)}
 // people
 const maya=await person('maya','f_idle',patch),leo=await person('leo','m_idle',patch);
 maya.position.set(0,0,1.15);maya.rotation.y=Math.PI;plat.add(maya);leo.position.set(0,0,-.95);train.add(leo);
 // lights
 scene.add(new THREE.HemisphereLight(0x6f8fc4,0x1a1a22,.75));const moon=new THREE.DirectionalLight(0x9db8ee,.75);moon.position.set(-10,16,14);scene.add(moon);
 const pl=[];for(const x of[-7.5,7.5]){const l=new THREE.PointLight(0xffb870,34,0,2);l.position.set(x,4.0,5.6);plat.add(l);pl.push(l)}
 for(const x of[-7.5,0,7.5]){const l=new THREE.PointLight(0xffcf96,9,9,2);l.position.set(x,2.2,-1.3);train.add(l);pl.push(l)}
 // lightning bolts
 const bolts=[GOLD,ICE].map((c,i)=>{const g=new THREE.Group();const mat=new THREE.MeshBasicMaterial({transparent:true,blending:2,depthWrite:false,fog:false});mat.userData.c=c;let sd=i?911:417;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const path=(a,b,n,w,wd)=>{const P=[];for(let k=0;k<=n;k++){const u=k/n,e=Math.sin(Math.PI*Math.min(1,u*1.03))**.6;P.push(new THREE.Vector3(a.x+(b.x-a.x)*u+(r()-.5)*w*e,a.y+(b.y-a.y)*u,a.z+(b.z-a.z)*u+(r()-.5)*w*.5*e))}for(let k=0;k<n;k++){const d=P[k].distanceTo(P[k+1]);const s=new THREE.Mesh(new THREE.CylinderGeometry(wd*(1-.0*k/n),wd,d*1.03,5,1,true),mat);s.position.copy(P[k]).lerp(P[k+1],.5);s.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),P[k+1].clone().sub(P[k]).normalize());g.add(s)}return P};
  const M=path(new THREE.Vector3((r()-.5)*8,34,-6),new THREE.Vector3(0,0,.0),34,1.5,.055);for(let q=0;q<5;q++){const k=5+(r()*20|0),p=M[k];path(p,new THREE.Vector3(p.x+(r()-.5)*12,p.y-5-r()*6,p.z+(r()-.5)*4),9,.9,.022)}
  g.mat=mat;scene.add(g);return g});
 // light shells
 const shell=[GOLD,ICE].map(c=>{const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:2,side:2,uniforms:{c:{value:c},a:{value:1},hz:{value:1}},vertexShader:'varying vec3 n,v;varying vec3 w;void main(){vec4 p=modelViewMatrix*vec4(position,1.);n=normalMatrix*normal;v=-p.xyz;w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*p;}',
  fragmentShader:'uniform vec3 c;uniform float a,hz;varying vec3 n,v,w;void main(){float k=1.-abs(dot(normalize(n),normalize(v)));float e=pow(k,7.)*1.0+pow(k,2.)*.045*hz;gl_FragColor=vec4(c*e*a*smoothstep(-1.6,.2,w.y)*smoothstep(.2,1.6,length(v)),1.);}'});const s=new THREE.Mesh(new THREE.SphereGeometry(1,96,64),m);s.renderOrder=6;scene.add(s);return s});
 // baseballs
 const ballM=S(0xf4efe4,.55);const bt=document.createElement('canvas');bt.width=512;bt.height=256;{const c=bt.getContext('2d');c.fillStyle='#f3eee2';c.fillRect(0,0,512,256);c.strokeStyle='#b3262a';c.lineWidth=5;for(const s of[1,-1]){c.beginPath();for(let i=0;i<=80;i++){const u=i/80*512;c.lineTo(u,128+s*(50+38*Math.cos(u/512*Math.PI*4)))}c.stroke()}}ballM.map=new THREE.CanvasTexture(bt);ballM.map.colorSpace=THREE.SRGBColorSpace;
 const balls=[0,1].map(()=>{const b=new THREE.Mesh(new THREE.SphereGeometry(.2,28,20),ballM);b.visible=false;scene.add(b);return b});
 // reflection pass
 const rc=new THREE.PerspectiveCamera();const rw=new THREE.Vector3(),rt=new THREE.Vector3(),n=new THREE.Vector3();
 const reflect=(R,cam)=>{rw.setFromMatrixPosition(cam.matrixWorld);rc.copy(cam,false);cam.getWorldDirection(n);rt.copy(rw).add(n);rc.position.set(rw.x,-rw.y,rw.z);rc.up.set(0,-1,0);rc.lookAt(rt.x,-rt.y,rt.z);rc.updateMatrixWorld();rc.projectionMatrix.copy(cam.projectionMatrix);rc.up.set(0,1,0);
  // keep only what is above the platform: oblique near plane
  const pl=new THREE.Plane(new THREE.Vector3(0,1,0),-.02).applyMatrix4(rc.matrixWorldInverse),c4=new THREE.Vector4(pl.normal.x,pl.normal.y,pl.normal.z,pl.constant),e=rc.projectionMatrix.elements,q=new THREE.Vector4((Math.sign(c4.x)+e[8])/e[0],(Math.sign(c4.y)+e[9])/e[5],-1,(1+e[10])/e[14]);c4.multiplyScalar(2/c4.dot(q));e[2]=c4.x;e[6]=c4.y;e[10]=c4.z+1;e[14]=c4.w;
  TM.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(cam.projectionMatrix).multiply(rc.matrixWorldInverse);
  slab.visible=yel.visible=stud.visible=face.visible=bal.visible=false;burns.forEach(b=>b.visible=false);R.setRenderTarget(RT);R.clear();R.render(scene,rc);R.setRenderTarget(null);slab.visible=yel.visible=stud.visible=face.visible=bal.visible=true};
 // exact kinematics (metres, c = 1). frame 'P' platform, 'T' train, 'N' ordinary train seen from train, 'M' ordinary seen from platform
 const V=.6,G=1.25;
 const st={};
 const set=(fr,t,o={})=>{let f,b;balls.forEach(b=>b.visible=false);
  if(fr=='P'){train.position.x=V*t;train.scale.x=1/G;plat.position.x=0;plat.scale.x=1;f=[12,t];b=[-12,t]}
  else if(fr=='T'){train.position.x=0;train.scale.x=1;plat.position.x=-V*t;plat.scale.x=1/G;f=[15,t+9];b=[-15,t-9]}
  else{train.position.x=0;train.scale.x=1;plat.position.x=o.px||0;plat.scale.x=1;f=[15,-1];b=[-15,-1]}
  const fi=o.fi??1;U.F0.value.set(f[0],1.4,0,f[1]);U.F1.value.set(b[0],1.4,0,b[1]);U.FI.value=fi;
  [f,b].forEach((q,i)=>{const r=q[1];shell[i].visible=r>0;shell[i].position.set(q[0],1.4,0);shell[i].scale.setScalar(Math.max(r,.001));shell[i].material.uniforms.a.value=fi*(o.sh??1)*1.0/(1+r*.012);shell[i].material.uniforms.hz.value=o.hz??1;
   const B=bolts[i];const age=o.age?o.age[i]:r*.12;const on=r>0&&age<1.6;B.visible=on;B.position.x=q[0];if(on){const k=Math.exp(-age*3.2)*(1+.5*Math.sin(age*60)*Math.exp(-age*6));B.mat.color.copy(B.mat.userData.c).lerp(new THREE.Color(1,1,1),.55).multiplyScalar(7*k)}
   burns[i].uniforms.h.value=r>0?.25+1.4*Math.exp(-r*.10):0});
  const g=(r,a)=>r>0?Math.exp(-a*2.4):0;U.sky.value=Math.min(1.4,g(f[1],o.age?o.age[0]:f[1]*.12)+g(b[1],o.age?o.age[1]:b[1]*.12))*fi;
  Object.assign(st,{f,b,leo:train.position.x,maya:plat.position.x})};
 return{house,scene,plat,train,maya,leo,set,st,reflect,rainM,balls,burns,bolts,shell,sky,U,pl}}
