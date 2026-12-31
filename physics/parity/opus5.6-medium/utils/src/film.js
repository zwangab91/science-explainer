import {THREE,clamp,ss,lerp,win,V,hash,C,Streaks,Dots,std,glow,arrow,Nucleus,electrons,tally,cosThermal,wDir,dust,Pane,pack} from './kit.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
const qs=new URLSearchParams(location.search),SC=+(qs.get('s')||1),W=1920*SC,H=1080*SC;
const {cues,dur}=await (await fetch('cues.json')).json();
const T=(id,i=0)=>cues.find(c=>c.id==id&&c.i==i).t0, E=(id,i=0)=>cues.find(c=>c.id==id&&c.i==i).t1;
const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});
R.setSize(W,H,false);document.body.append(R.domElement);R.toneMapping=THREE.NoToneMapping;R.outputColorSpace=THREE.LinearSRGBColorSpace;
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;
const cam=new THREE.PerspectiveCamera(34,16/9,.1,120);
// studio lighting baked to an environment map
function env(warm,cool){const s=new THREE.Scene();const b=(x,y,z,w,h,c,k)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(...c).multiplyScalar(k),side:THREE.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);s.add(m)};
 s.add(new THREE.Mesh(new THREE.SphereGeometry(30,16,12),new THREE.MeshBasicMaterial({color:new THREE.Color(.012,.016,.028),side:THREE.BackSide})));
 b(0,9,2,8,4,[1,.96,.9],7*warm);b(-9,2,3,2,8,cool?[.4,.65,1]:[1,.8,.6],5);b(9,1,-2,1.6,8,[.45,.7,1],7);b(3,-7,5,6,2,[.5,.4,.8],1.2);b(-4,5,9,2,2,[1,.9,.8],6);
 const g=new THREE.PMREMGenerator(R);return g.fromScene(s,.03).texture}
const ENV=env(1,true);
const S=new Streaks(9000),D=new Dots(6000);
const bgM=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{a:{value:new THREE.Color()},b:{value:new THREE.Color()},t:{value:0}},
 vertexShader:`varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}`,
 fragmentShader:`varying vec3 d;uniform vec3 a,b;uniform float t;float h(vec3 p){return fract(sin(dot(p,vec3(12.98,78.23,37.7)))*43758.5);}
 float n(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
 void main(){vec3 q=normalize(d);float c=n(q*2.2+t*.01)*.6+n(q*5.+3.)*.3+n(q*11.)*.1;float k=exp(-q.y*q.y*2.5);gl_FragColor=vec4(mix(a*.25,b,smoothstep(.35,.95,c)*k)+a*k*.55,1.);}`});
const bg=new THREE.Mesh(new THREE.SphereGeometry(50,48,32),bgM);bg.frustumCulled=false;bg.renderOrder=-10;
const root=new THREE.Scene();root.environment=ENV;root.add(bg,S.mesh,D.mesh);
const key=new THREE.SpotLight(0xffe8cc,260,40,.5,.8,2);key.position.set(5,9,7);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.bias=-.0006;key.shadow.normalBias=.03;root.add(key,key.target);
const rim=new THREE.DirectionalLight(0x6fa8ff,1.6);rim.position.set(-6,3,-7);root.add(rim);
// post
const rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});
const comp=new EffectComposer(R,rt);comp.addPass(new RenderPass(root,cam));
const bloom=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.55,.7,.82);comp.addPass(bloom);
const ov=document.createElement('canvas');ov.width=W;ov.height=H;const g=ov.getContext('2d');const ovT=new THREE.CanvasTexture(ov);ovT.minFilter=THREE.LinearFilter;ovT.generateMipmaps=false;ovT.premultiplyAlpha=true;
const fin=new ShaderPass({uniforms:{tDiffuse:{value:null},ov:{value:null},t:{value:0},fade:{value:1},flash:{value:0},sat:{value:1},ex:{value:1}},
 vertexShader:`varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse,ov;uniform float t,fade,flash,sat,ex;
 vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
 void main(){vec2 c=u-.5;float r2=dot(c,c);vec2 o=c*r2*.006;vec3 x=vec3(texture2D(tDiffuse,u+o).r,texture2D(tDiffuse,u).g,texture2D(tDiffuse,u-o).b);
 x+=flash*vec3(.8,.92,1.);x*=1.-r2*1.05;x=aces(x*ex);x=pow(x,vec3(1./2.2));float l=dot(x,vec3(.3,.6,.1));x=mix(vec3(l),x,sat);
 x+=(h(gl_FragCoord.xy+fract(t*7.13)*917.)-.5)*.022;x*=fade;vec4 q=texture2D(ov,u);x=x*(1.-q.a)+q.rgb;gl_FragColor=vec4(x,1.);}`});
fin.uniforms.ov.value=ovT;comp.addPass(fin);
// text
await Promise.all(['500 40px CG','italic 500 40px CG','600 40px CG','500 40px IN','600 40px IN'].map(f=>document.fonts.load(f)).concat(document.fonts.load('500 40px GK','θτ')));
const Q0=T('b1')-26.801,ZE=dur-243.11;const CR='#f4eee2',AM='#ffb04a',CY='#7fe3ff',DIM='#a9b4c6';
function tx(s,x,y,sz,o={}){const a=o.a??1;if(a<.004)return;g.globalAlpha=a;g.font=`${o.i?'italic ':''}${o.w||500} ${sz}px ${o.f||'IN'}`;g.letterSpacing=(o.ls||0)+'px';g.textAlign=o.al||'center';g.textBaseline='alphabetic';g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=o.sb??18;g.fillStyle=o.c||CR;g.fillText(s,x+(o.al&&o.al!='center'?0:(o.ls||0)/2),y);g.shadowBlur=0;g.globalAlpha=1}
const big=(s,x,y,sz,o={})=>tx(s,x,y,sz,{f:'CG',...o});
const pj=(x,y,z)=>{const v=V(x,y,z).project(cam);return[(v.x*.5+.5)*1920,(.5-v.y*.5)*1080]};
const shot=(p,q,f=34,up=[0,1,0])=>{cam.position.set(...p);cam.up.set(...up);cam.lookAt(...q);cam.fov=f;cam.clearViewOffset();cam.updateProjectionMatrix();cam.updateMatrixWorld()};
const mix3=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
const P={fade:1,flash:0,sat:1.12,ex:.8};
const bgc=(a,b)=>{bgM.uniforms.a.value.setRGB(...a);bgM.uniforms.b.value.setRGB(...b)};
const lights=(k,r,pos=[5,9,7],tg=[0,0,0])=>{key.intensity=k;rim.intensity=r;key.position.set(...pos);key.target.position.set(...tg)};
const mk=()=>{const G=new THREE.Group();G.visible=false;root.add(G);return G};
const floorTex=(()=>{const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');const r=x.createRadialGradient(256,256,20,256,256,256);r.addColorStop(0,'#fff');r.addColorStop(.5,'#666');r.addColorStop(1,'#000');x.fillStyle=r;x.fillRect(0,0,512,512);return new THREE.CanvasTexture(c)})();
function floor(y){const f=new THREE.Mesh(new THREE.CircleGeometry(16,64),new THREE.MeshStandardMaterial({color:0x141a26,roughness:.85,metalness:0,envMapIntensity:.15,alphaMap:floorTex,transparent:true}));f.rotation.x=-Math.PI/2;f.position.y=y;f.receiveShadow=true;f.renderOrder=-5;return f}
const shadow=o=>{o.traverse(m=>{if(m.isMesh){m.castShadow=true;m.receiveShadow=true}});return o};

/* ---------- A + I : the two worlds ---------- */
const A={G:mk(),real:new Nucleus(false),mir:new Nucleus(true),pane:new Pane(5.2,4.6)};A.real.g.position.x=2.45;A.mir.g.position.x=-2.45;A.G.add(A.real.g,A.mir.g,A.pane.g);
function twoWorlds(t,o={}){const {l=1,r=1,ring=1,axis=0}=o;A.G.visible=true;A.real.set(t,{ring:ring*r,axis:axis*r,dim:r});A.mir.set(t,{ring:ring*l,axis:axis*l,dim:l});A.mir.g.visible=l>.02;A.real.g.visible=r>.02;
 electrons(S,D,t,{wall:l,ymin:-2.75,o:[2.45,0,0],al:r,...o.e});electrons(S,D,t,{wall:1,ymin:-2.75,o:[-2.45,0,0],mirror:true,al:l,...o.e})}
function sceneA(t){const tt=t;bgc([.012,.02,.045],[.05,.045,.12]);lights(170,1.6,[4,8,8]);
 const k=ss(0,22,t),z=ss(T('a3',1)-1,T('a3',1)+7.5,t);
 shot([Math.sin(t*.13)*1.5*(1-z),1.5-.9*z,lerp(12.4,10.6,k)-z*4.2],[0,-.25,0],36);
 const d=1-ss(T('a3',1)+4,(22.4+Q0),t);twoWorlds(t,{l:d,r:d});A.pane.set(t,.9,S,0,0,1);dust(D,t,{n:300,R:[9,5,7],al:.3});
 const q=win(t,T('a2')-.1,T('a3')+1.2,.5,.7);big('Which one is real?',960,1012,74,{i:1,a:q});
 const op=win(t,.25,6.6,.7,.8);big('Parity Violation',960,945,120,{a:op,ls:2});tx('THE DAY THE MIRROR BROKE',960,1010,29,{a:op*ss(.9,1.6,t),ls:9,c:AM});
 const m=win(t,T('a3',1)+.2,(22.2+Q0),.7,.5);tx('DECEMBER 1956',960,960,34,{a:m,ls:10,c:DIM});
 const ti=win(t,(22.5+Q0),(26.5+Q0),.8,.6);if(ti>0){big('The Day the Mirror Broke',960,560,132,{a:ti,w:500,ls:lerp(6,1,ss((22.5+Q0),26+Q0,t))});tx('PARITY VIOLATION, 1956 TO 1957',960,640,28,{a:ti*ss((23.2+Q0),(24.2+Q0),t),ls:9,c:DIM})}
 P.fade=ss(0,.5,t)*(1-.72*ti)*(1-ss((26.1+Q0),(26.6+Q0),t));}

/* ---------- B : everyday mirror ---------- */
const brass=()=>new THREE.MeshPhysicalMaterial({color:0xd9a050,metalness:1,roughness:.26,emissive:0x6a3c10,emissiveIntensity:.35});
function gear(n,r,th=.12){const s=new THREE.Shape();const N=n*4;for(let i=0;i<N;i++){const a=i/N*6.28318,q=(i%4<2)?r:r*.86;s[i?'lineTo':'moveTo'](Math.cos(a)*q,Math.sin(a)*q)}s.closePath();
 for(let k=0;k<5;k++){const h=new THREE.Path();h.absarc(Math.cos(k*1.2566)*r*.5,Math.sin(k*1.2566)*r*.5,r*.19,0,6.3,true);s.holes.push(h)}
 const ge=new THREE.ExtrudeGeometry(s,{depth:th,bevelSize:.015,bevelThickness:.015,bevelSegments:2,curveSegments:14});return new THREE.Mesh(ge,brass())}
function dial(){const c=document.createElement('canvas');c.width=c.height=1024;const x=c.getContext('2d');x.translate(512,512);x.fillStyle='#efe6d2';x.beginPath();x.arc(0,0,512,0,7);x.fill();x.globalCompositeOperation='destination-out';x.beginPath();x.arc(0,0,270,0,7);x.fill();x.globalCompositeOperation='source-over';
 x.fillStyle=x.strokeStyle='#1b1712';for(let i=0;i<60;i++){x.save();x.rotate(i*Math.PI/30);x.fillRect(-(i%5?2:5),-492,(i%5?4:10),i%5?18:34);x.restore()}
 x.font='600 118px CG';x.textAlign='center';x.textBaseline='middle';for(let i=1;i<=12;i++){const a=i*Math.PI/6;x.fillText(String(i),Math.sin(a)*376,-Math.cos(a)*376+6)}
 const T=new THREE.CanvasTexture(c);T.anisotropy=4;T.colorSpace=THREE.SRGBColorSpace;return T}
const dialT=dial();
class Clock{constructor(){const g=this.g=new THREE.Group();const rimm=new THREE.Mesh(new THREE.TorusGeometry(1.58,.13,24,96),brass());g.add(rimm);
 const f=new THREE.Mesh(new THREE.CircleGeometry(1.5,80),new THREE.MeshStandardMaterial({map:dialT,transparent:true,alphaTest:.5,roughness:.6}));f.position.z=.05;g.add(f);
 const back=new THREE.Mesh(new THREE.CircleGeometry(1.52,64),std(0x0c1018,{roughness:.5}));back.position.z=-.32;g.add(back);
 this.g1=gear(24,.52);this.g1.position.set(-.16,.2,-.2);this.g2=gear(14,.315);this.g2.position.set(.5,-.24,-.2);this.g3=gear(10,.22);this.g3.position.set(-.28,-.5,-.18);g.add(this.g1,this.g2,this.g3);
 const hm=std(0x15120e,{metalness:.7,roughness:.25});const hand=(l,w)=>{const h=new THREE.Group(),m=new THREE.Mesh(new THREE.BoxGeometry(w,l,.035),hm);m.position.y=l/2-.12;h.add(m);h.position.z=.16;return h};
 this.h=hand(.85,.085);this.m=hand(1.3,.055);this.m.position.z=.2;this.s=new THREE.Group();const sm=new THREE.Mesh(new THREE.BoxGeometry(.024,1.6,.02),std(0xd0341c));sm.position.y=.5;this.s.add(sm);this.s.position.z=.24;const cap=new THREE.Mesh(new THREE.SphereGeometry(.085,24,16),brass());cap.position.z=.24;g.add(this.h,this.m,this.s,cap);
 const st=new THREE.Mesh(new THREE.CylinderGeometry(.5,.75,.22,48),brass());st.position.y=-1.83;g.add(st);shadow(g)}
 set(t){const q=Math.floor(t)+ss(0,.22,t%1);this.s.rotation.z=-q*Math.PI/30;const m=9+t*.06;this.m.rotation.z=-m*Math.PI/30*1;this.h.rotation.z=-(10+m/60)*Math.PI/6;this.g1.rotation.z=-q*.13;this.g2.rotation.z=q*.13*24/14+.1;this.g3.rotation.z=-q*.3}}
class Orrery{constructor(){const g=this.g=new THREE.Group();const sun=new THREE.Mesh(new THREE.SphereGeometry(.34,40,28),glow(new THREE.Color(1,.5,.13),1.7));g.add(sun);this.l=new THREE.PointLight(0xffb060,6,9,1.6);g.add(this.l);
 this.p=[[.85,.1,0x9a7a5c,1.4],[1.35,.17,0x2f6fd0,.70],[1.98,.27,0xcf8a4c,.394]].map(([r,s,c,w],i)=>{const o=new THREE.Mesh(new THREE.TorusGeometry(r,.008,8,128),brass());o.rotation.x=Math.PI/2;g.add(o);const h=new THREE.Group(),m=new THREE.Mesh(new THREE.SphereGeometry(s,36,24),std(c,{roughness:.55}));m.position.x=r;h.add(m);
   if(i==2){const q=new THREE.Mesh(new THREE.RingGeometry(.36,.54,64),new THREE.MeshStandardMaterial({color:0xe0c090,side:THREE.DoubleSide,transparent:true,opacity:.75,roughness:.7}));q.rotation.x=-1.25;m.add(q)}g.add(h);return{h,w,i}});
 const post=new THREE.Mesh(new THREE.CylinderGeometry(.03,.05,1.7,16),brass());post.position.y=-1.15;const ba=new THREE.Mesh(new THREE.CylinderGeometry(.5,.62,.12,48),brass());ba.position.y=-1.95;g.add(post,ba);shadow(g);sun.castShadow=false}
 set(t){for(const p of this.p)p.h.rotation.y=t*p.w+p.i*2.1+.6}}
const B={G:mk(),R:new THREE.Group(),M:new THREE.Group(),pane:new Pane(5.2,6.5)};
for(const g of['R','M']){B[g].o=new Orrery();B[g].c=new Clock();B[g].o.g.position.set(-2.75,0,1.2);B[g].c.g.position.set(-2.35,.0,-3.6);B[g].add(B[g].o.g,B[g].c.g);B.G.add(B[g])}B.M.scale.x=-1;B.G.add(B.pane.g,floor(-2.02));
function sceneB(t){B.G.visible=true;bgc([.02,.02,.03],[.09,.055,.035]);P.ex=.62;lights(190,.35,[-3,9,8],[0,0,-1]);
 for(const g of[B.R,B.M]){g.o.set(t);g.c.set(t)}
 const on=ss(T('b1',1)-.2,T('b1',1)+1.6,t);B.pane.set(t,on,S,.58,-.9,on);B.M.visible=on>.35;
 // hand the image over as the pane rises
 const c=ss(T('b1',3)-1.3,T('b1',3)+.7,t),w=ss(T('b3')-1.2,T('b3')+2,t);
 let p=mix3([-3.4,1.9,8.6],[.5,2.1,9.8],ss((26.6+Q0),(31.5+Q0),t)),q=mix3([-2.7,-.1,1],[0,-.15,.8],ss((27.5+Q0),31+Q0,t));
 p=mix3(p,[.0,1.7,5.2],c);q=mix3(q,[0,-.05,-3.6],c);const cl=ss(T('b2')-.5,T('b2',1)+1.5,t);p=mix3(p,[1.2,.9,3.4],cl);q=mix3(q,[1.9,0,-3.6],cl);
 p=mix3(p,[0,3.3,11.4],w);q=mix3(q,[0,-.95,-1],w);const ho=ss(T('b1',3)-1.2,T('b1',3)-.2,t)*(1-ss(T('b3')-.4,T('b3')+.8,t));
 for(const g of[B.R,B.M]){g.o.g.position.y=-7*ho;g.o.l.intensity=6*(1-ho);g.o.g.visible=ho<.99}
 shot(p,q,36);dust(D,t,{n:200,R:[7,3.5,6],c:[0,1,0],al:.22,col:C.gold});
 const lab=win(t,T('b1',1)+1.2,T('b1',3)-1.0,.5,.4);let a=pj(-2.75,2.15,1.2),b=pj(2.75,2.15,1.2);tx('WORLD',a[0],a[1],30,{a:lab,ls:8});tx('MIRROR IMAGE',b[0],b[1],30,{a:lab,ls:8,c:CY});
 const r1=win(t,T('b3',1),(53.7+Q0),.6,.4);big('If it can happen, its mirror image can happen too.',960,940,66,{i:1,a:r1});tx('CONSERVATION OF PARITY',960,1005,30,{a:r1*ss(T('b3',2)+.6,T('b3',2)+1.4,t),ls:9,c:AM});
 P.fade=ss((26.6+Q0),(27.2+Q0),t)*(1-ss((53.4+Q0),(53.95+Q0),t))}

/* ---------- C : the puzzle ---------- */
const orbM=(c)=>new THREE.MeshPhysicalMaterial({color:c,roughness:.12,metalness:.1,clearcoat:1,emissive:c,emissiveIntensity:.55});
const orb=(r,c)=>new THREE.Mesh(new THREE.SphereGeometry(r,56,40),orbM(c));
const K={G:mk(),a:orb(.8,new THREE.Color(.42,.2,.95)),b:orb(.8,new THREE.Color(.42,.2,.95)),pi:[...Array(5)].map(()=>orb(.36,C.gold))};K.G.add(K.a,K.b,...K.pi);
const F={G:mk(),nuc:new Nucleus(false,{ring:false,axis:false}),wk:new Nucleus(false,{ring:false,axis:false}),q1:orb(.42,new THREE.Color(1,.25,.12)),q2:orb(.42,new THREE.Color(.1,.4,1)),ped:[]};
F.nuc.g.scale.setScalar(.85);F.wk.g.scale.setScalar(.85);F.wk.g.position.x=4.1;F.q1.position.set(-4.75,0,0);F.q2.position.set(-3.45,0,0);F.G.add(F.nuc.g,F.wk.g,F.q1,F.q2);
for(let i=-1;i<2;i++){const d=new THREE.Mesh(new THREE.CylinderGeometry(1.35,1.42,.12,72),new THREE.MeshPhysicalMaterial({color:0x202838,metalness:.7,roughness:.3}));d.position.set(i*4.1,-1.75,0);F.G.add(d)}
function sceneC(t){bgc([.018,.014,.045],[.09,.03,.13]);lights(200,.5,[4,8,8]);dust(D,t,{n:240,R:[9,5,6],al:.28});
 const tf=T('c3',1)-.7;
 if(t<tf){K.G.visible=true;const d2=T('c1',3)+.55,d3=T('c1',3)+2.05;const back=ss(T('c2')-.3,T('c2')+.9,t),mg=ss(T('c2')+.9,T('c2')+2.4,t),one=T('c2',1);
  const sep=2.6*(1-mg);K.a.position.set(-sep,0,0);K.b.position.set(sep,0,0);
  const b1=ss(d2,d2+.12,t)*(1-back),b2=ss(d3,d3+.12,t)*(1-back);const s=1+.02*Math.sin(t*3);K.a.scale.setScalar(Math.max(.001,s*(1-b1)));K.b.scale.setScalar(Math.max(.001,s*(1-b2)*(mg>.999?.0:1)));K.b.visible=mg<.999;
  const fl=(t0,x)=>{const a=t-t0;if(a>0&&a<1.2)D.add(x,0,0,2.2+a*5,C.white,1.6*Math.exp(-a*5))};fl(d2,-2.6);fl(d3,2.6);
  const go=(m,i,t0,x,ang)=>{const a=t-t0;const e=1-Math.exp(-Math.max(0,a)*1.6);const r=(.25+1.75*e)*(1-back);m.visible=a>0&&back<.98;m.scale.setScalar(Math.max(.01,ss(0,.2,a)*(1-back)));m.position.set(x+Math.cos(ang)*r,Math.sin(ang)*r,.2*Math.sin(i*2));if(m.visible)S.add(x,0,0,m.position.x,m.position.y,m.position.z,C.gold,.55,.035,0)};
  go(K.pi[0],0,d2,-2.6,Math.PI*.78);go(K.pi[1],1,d2,-2.6,-Math.PI*.22);[1.57,3.66,5.76].forEach((q,i)=>go(K.pi[2+i],2+i,d3,2.6,q));
  shot([Math.sin(t*.12)*.9,.5,lerp(12.5,11,ss(54+Q0,64+Q0,t))-2*mg],[0,0,0],36);
  const la=win(t,(54.4+Q0),T('c2')+.6,.6,.5);let p=pj(-2.6,1.35,0),q=pj(2.6,1.35,0);const yy=lerp(p[1],150,Math.max(ss(d2-.4,d2,t),0)*(1-back));
  tx('θ',p[0],yy,80,{f:'GK',a:la});tx('τ',q[0],yy,80,{f:'GK',a:la});
  const sm=win(t,T('c1',1)+1.5,T('c1',3)+.3,.5,.4);tx('SAME MASS',960,900,30,{a:sm,ls:8,c:DIM});tx('SAME LIFETIME',960,950,30,{a:sm*ss(T('c1',1)+2.6,T('c1',1)+3.2,t),ls:8,c:DIM});
  tx('TWO PIONS',p[0],960,30,{a:win(t,d2+.2,T('c2')+.3,.4,.4),ls:8,c:AM});tx('THREE PIONS',q[0],960,30,{a:win(t,d3+.2,T('c2')+.3,.4,.4),ls:8,c:AM});
  const x=win(t,T('c2',1)-.1,T('c3')-.1,.5,.4);big('Two different particles?',560,870,64,{i:1,a:x});big('Or is the rule wrong?',1360,870,64,{i:1,a:win(t,T('c2',2)-.1,T('c3')-.1,.4,.4),c:AM});
  const n=win(t,T('c3')+.6,tf-.05,.6,.4);tx('1956',960,790,30,{a:n,ls:10,c:DIM});big('Tsung-Dao Lee  &  Chen-Ning Yang',960,880,84,{a:n});
  P.fade=ss((53.95+Q0),(54.4+Q0),t)*(1-ss(tf-.35,tf,t))}
 else{F.G.visible=true;const o=[ss(tf,tf+.8,t),ss(T('c3',1)+1.4,T('c3',1)+2.3,t),ss(T('c3',2),T('c3',2)+.9,t)];const wk=ss(T('c3',2),T('c3',2)+1.4,t);
  F.nuc.set(t,{speed:.35,dim:1-.75*wk});F.wk.set(t,{speed:.35});F.wk.g.visible=o[2]>.02;F.nuc.g.visible=o[1]>.02;F.nuc.g.scale.setScalar(.85*Math.max(.01,o[1]));F.wk.g.scale.setScalar(.85*Math.max(.01,o[2]));const dm=(1-.8*wk);[F.q1,F.q2].forEach(q=>{q.material.emissiveIntensity=.55*dm;q.material.color.setScalar(1);q.material.color.copy(q.material.emissive).multiplyScalar(dm)});
  for(let k=0;k<10;k++){const a=(k/10)*6.283,y=(k%5-2)*.0;const pts=[];const hh=((k%5)+.4)*.32*(k<5?1:-1);for(let i=0;i<=16;i++){const u=i/16;pts.push(V(lerp(-4.75,-3.45,u),Math.sin(Math.PI*u)*hh,Math.sin(Math.PI*u)*.12*(k%3-1)))}S.poly(pts,C.el,.28*o[0]*dm,.018)}
  electrons(S,D,t,{o:[4.1,0,0],rate:16,pol:0,v:3.4,R:2.3,r0:.8,al:o[2]});
  shot(mix3([-1.2,1.1,12.4],[2.1,.7,10.2],wk),mix3([0,-.1,0],[1.9,-.1,0],wk),36);
  ['ELECTROMAGNETISM','STRONG FORCE','WEAK FORCE'].forEach((s,i)=>{const p=pj((i-1)*4.1,1.75,0);tx(s,p[0],p[1],29,{a:o[i]*(i<2?1-.5*wk:1),ls:6})});
  const ck=ss(E('c3',1)-1.3,E('c3',1)-.7,t);[0,1].forEach(i=>{const p=pj((i-1)*4.1,-2.35,0);tx('MIRROR RULE TESTED ✓',p[0],p[1],27,{a:ck*(1-.5*wk),c:'#9fe0a8',ls:3})});
  const p=pj(4.1,-2.4,0);big('no test on record',p[0],p[1]+12,66,{i:1,a:ss(T('c3',2)+3.7,T('c3',2)+4.4,t),c:AM});
  P.fade=ss(tf,tf+.45,t)*(1-ss(T('d1')-.6,T('d1')-.1,t))}}

/* ---------- D : top, then nucleus, in the mirror ---------- */
function topMesh(){const pr=[[0,-1.15],[.05,-1.05],[.12,-.8],[.5,-.35],[1.05,.12],[1.12,.28],[1.02,.42],[.45,.6],[.14,.72],[.1,1.25],[.15,1.32],[.12,1.42],[0,1.45]].map(p=>new THREE.Vector2(...p));
 const c=document.createElement('canvas');c.width=1024;c.height=256;const x=c.getContext('2d');for(let i=0;i<8;i++){x.fillStyle=i%2?'#efe2c8':(i%4?'#b3321d':'#1d4f8f');x.fillRect(i*128,0,128,256)}x.fillStyle='#d9a050';x.fillRect(0,0,1024,26);x.fillRect(0,95,1024,8);const tX=new THREE.CanvasTexture(c);tX.colorSpace=THREE.SRGBColorSpace;tX.wrapS=THREE.RepeatWrapping;
 const m=new THREE.Mesh(new THREE.LatheGeometry(new THREE.SplineCurve(pr).getPoints(70),96),std(0xffffff,{map:tX,roughness:.22,clearcoat:1,side:THREE.DoubleSide}));m.castShadow=m.receiveShadow=true;const g=new THREE.Group();g.add(m);g.m=m;return g}
class TopX{constructor(){this.g=new THREE.Group();this.t=topMesh();this.t.m.position.y=1.15;this.t.position.y=-1.15;this.g.add(this.t);const n=new Nucleus();this.ring=n.ring;this.rm=n.rm;this.g.add(this.ring)}
 set(t,r){this.t.m.rotation.y=t*4.2;this.t.rotation.set(.07*Math.cos(t*.9),0,-.07*Math.sin(t*.9));this.ring.rotation.y=t*2;this.ring.position.y=.2;this.ring.scale.setScalar(1.05);this.rm.opacity=r;this.ring.visible=r>.01}}
const X={G:mk(),top:new THREE.Group(),R:new TopX(),M:new TopX(),nr:new Nucleus(false),nm:new Nucleus(true),pane:new Pane(5.2,4.6),ups:[]};
X.R.g.position.x=-2.4;const MM=new THREE.Group();MM.scale.x=-1;X.M.g.position.x=-2.4;MM.add(X.M.g);X.fl=floor(-1.17);X.top.add(X.R.g,MM,X.fl);X.nr.g.position.x=-2.45;X.nm.g.position.x=2.45;X.G.add(X.top,X.nr.g,X.nm.g,X.pane.g);
const upM=glow(C.white,1.3);for(const x of[-2.4,2.4]){const a=arrow(1.1,.035,upM);a.position.set(x,1.75,0);X.top.add(a)}
function mirrorShot(t,o){X.G.visible=true;X.top.visible=false;X.nr.g.visible=X.nm.g.visible=true;const{l=1,r=1,pol=1,axis=1,ring=1,tmin=-1e9}=o;X.nr.set(t,{dim:l,ring,axis});X.nm.set(t,{dim:r,ring:ring*r,axis:axis*r});X.nm.g.visible=r>.02;
 electrons(S,D,t,{wall:1,ymin:-2.3,o:[-2.45,0,0],pol,al:l,tmin});electrons(S,D,t,{wall:1,ymin:-2.3,o:[2.45,0,0],pol,mirror:true,al:r,tmin})}
function sceneD(t){const cut=T('d2')-.25;dust(D,t,{n:240,R:[8,5,6],al:.25});
 if(t<cut){X.G.visible=true;X.top.visible=true;X.nr.g.visible=X.nm.g.visible=false;bgc([.016,.022,.036],[.05,.05,.08]);lights(170,.7,[-2,9,7]);
  const on=ss(T('d1',2)+.6,T('d1',3)+.6,t);const rr=ss(T('d1',2),T('d1',2)+.8,t);X.R.set(t,rr);X.M.set(t,rr*ss(T('d1',3)+.2,T('d1',3)+1,t));MM.visible=on>.4;X.pane.set(t,on,S,1.35,0,on);
  const u=ss(T('d1',4)-.1,T('d1',4)+.5,t);upM.opacity=u;X.top.children.slice(3).forEach(a=>{a.visible=u>.01;a.scale.y=Math.max(.01,u)});
  const k=ss(T('d1',2)-.3,T('d1',3)+.8,t);shot(mix3([-1.2,2.3,6.6],[.2,2.7,10.2],k),mix3([-2.4,.15,0],[0,.55,0],k),36);
  const a=pj(-2.4,-1.5,1.2),b=pj(2.4,-1.5,1.2);const L=win(t,T('d1',3)+.9,cut-.1,.5,.4);tx('SPINS ONE WAY',a[0],940,30,{a:L,ls:7,c:AM});tx('SPINS THE OTHER WAY',b[0],940,30,{a:L,ls:7,c:AM});
  tx('up is still up',960,1010,0.001,{});big('Up is still up.',960,1015,56,{i:1,a:win(t,T('d1',4),cut-.1,.4,.4)});
  P.fade=ss(T('d1')-.1,T('d1')+.4,t)*(1-ss(cut-.35,cut,t))}
 else{bgc([.012,.02,.045],[.05,.045,.12]);lights(170,1.6,[-4,8,8]);const sw=T('d3')+.5,t0=cut+2.6;X.pane.set(t,ss(T('d2',1)-1,T('d2',1)+.6,t),S,0,0);const m=ss(T('d2',1)-.6,T('d2',1)+1,t);
  mirrorShot(t,{r:m,pol:te=>te<sw?0:1,tmin:t0,axis:ss(T('d2')+1.2,T('d2')+2,t)});
  const k=ss(T('d2',1)-1.4,T('d2',1)+1,t);shot(mix3([-1.4,.9,8.2],[Math.sin((t-104)*.12)*1.2,1.1,12.2],k),mix3([-2.45,0,0],[0,-.1,0],k),36);
  tallies(t0,Math.min(t,sw-.3),win(t,T('d2',1)+1,sw-.1,.5,.3),0);tallies(sw,t,win(t,sw+.6,T('e1')-.7,.5,.4));const rh=win(t,T('d2')+1.4,T('d2',1)-.9,.6,.5);tx('SPIN ARROW',1420,470,30,{a:rh,al:'left',ls:7,c:AM});tx('Curl your right hand with the turn.',1420,525,27,{a:rh,al:'left'});tx('Your thumb is the arrow.',1420,565,27,{a:rh,al:'left'});
  const ev=win(t,T('d2',1)+1.6,T('d3')-.1,.6,.4);big('Same rule on both sides',960,985,60,{i:1,a:ev});
  const L=win(t,T('d3',1)+.3,T('e1')-.7,.6,.4);const a=pj(-2.45,-2.6,0),b=pj(2.45,-2.6,0);tx('electrons leave',a[0],930,30,{a:L,c:CY});big('opposite the spin arrow',a[0],985,54,{i:1,a:L});tx('electrons leave',b[0],930,30,{a:L*ss(T('d3',1)+2,T('d3',1)+2.6,t),c:CY});big('along the spin arrow',b[0],985,54,{i:1,a:L*ss(T('d3',1)+2,T('d3',1)+2.6,t)});
  P.fade=ss(cut,cut+.45,t)*(1-ss(T('e1')-.6,T('e1')-.1,t))}}

/* ---------- E : Wu, cold, field ---------- */
const Wn=new Nucleus(false,{ring:false,axis:false});const EG=mk();EG.add(Wn.g);
const LN=[];for(let i=0;i<5;i++)for(let j=0;j<3;j++)for(let k=0;k<5;k++)LN.push([(i-2)*1.15,(j-1)*1.2,(k-2)*1.15]);
const sph=new THREE.SphereGeometry(.21,28,20);
class Lattice{constructor(sites,sc=1){this.s=sites;this.sc=sc;const n=sites.length;this.G=new THREE.Group();this.b=new THREE.InstancedMesh(sph,std(0xb8c4d8,{roughness:.25,metalness:.35}),n);
 this.a=new THREE.InstancedMesh(new THREE.CylinderGeometry(.028,.028,.62,12),glow(C.spin,.95),n);const cg=new THREE.ConeGeometry(.085,.2,20);cg.translate(0,.4,0);this.h=new THREE.InstancedMesh(cg,glow(C.spin,.95),n);this.G.add(this.b,this.a,this.h);[this.b,this.a,this.h].forEach(m=>m.frustumCulled=false);this.dirs=sites.map(()=>V(0,1,0))}
 // P: polarisation along +y (signed). Each nucleus sits on the thermal distribution for that P and precesses about the field.
 at(i,t,P,shake){const h=k=>hash(i*9+k+77),w=(h(1)+t*(.03+.05*shake)*(.6+h(2)))%1,u=((i*.618034)%1+(w<.5?w:1-w))%2,uu=u>1?2-u:u,c=clamp(cosThermal(P,clamp(uu,.002,.998)),-1,1),f=h(3)*6.283+t*(.7+.3*h(4)),sn=Math.sqrt(1-c*c);return V(sn*Math.cos(f),c,sn*Math.sin(f))}
 set(t,P,shake=0){const M=new THREE.Matrix4(),q=new THREE.Quaternion(),Y=V(0,1,0);this.s.forEach((p,i)=>{const d=this.at(i,t,P,shake),jit=shake;this.dirs[i].copy(d);
  q.setFromUnitVectors(Y,d);const js=.03*jit*this.sc;M.compose(V(p[0]+Math.sin(t*23+i)*js,p[1]+Math.sin(t*27+i*2)*js,p[2]),q,V(this.sc,this.sc,this.sc));this.b.setMatrixAt(i,M);this.a.setMatrixAt(i,M);this.h.setMatrixAt(i,M)});[this.b,this.a,this.h].forEach(m=>m.instanceMatrix.needsUpdate=true)}}
const Lt=new Lattice(LN),LG=mk();LG.add(Lt.G);
const coilM=new THREE.MeshPhysicalMaterial({color:0xc8662e,metalness:1,roughness:.25,emissive:0xff7a20,emissiveIntensity:0});
const coil=(r,y0,y1,n,th=.075)=>{const G=new THREE.Group();for(let i=0;i<n;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(r,th,16,120),coilM);m.rotation.x=Math.PI/2;m.position.y=lerp(y0,y1,i/(n-1));G.add(m)}return G};
const c1=coil(4,-2.9,-1.75,5),c2=coil(4,1.75,2.9,5);LG.add(c1,c2);
function fieldLines(t,a,dir,R=2.6,h=4){if(a<.01)return;for(let k=0;k<14;k++){const q=k/14*6.283+.2,r=R*(k%2?1:.55);for(let i=0;i<22;i++){const u=i/22,y=lerp(-h,h,u),b=1+.12*(y*y)/4;const p=((u*4-t*.6*dir+k*.37)%1+1)%1;S.add(Math.cos(q)*r*b,y,Math.sin(q)*r*b,Math.cos(q)*r*b,y+2*h/22,Math.sin(q)*r*b,C.el,a*(.05+.38*Math.pow(1-Math.abs(p*2-1),4)),.022)}}}
const icy=new THREE.Color(.55,.8,1);
function sceneE(t){const cut=T('e2')-.15;
 if(t<cut){EG.visible=true;bgc([.012,.02,.04],[.08,.04,.03]);lights(260,2.4,[4,6,7]);Wn.set(t,{speed:.35});electrons(S,D,t,{rate:24,pol:0,v:3.4,R:3});dust(D,t,{n:220,R:[7,4,5],al:.28});
  const k=ss(T('e1')-.3,cut,t);shot([lerp(1.6,.9,k),.5,lerp(6.6,5.6,k)],[-1.75,0,0],34);
  const n=win(t,T('e1',1)-.15,cut-.1,.7,.4);tx('THE EXPERIMENTER',150,455,28,{al:'left',a:n,ls:8,c:DIM});big('Chien-Shiung Wu',146,560,116,{al:'left',a:n});tx('Columbia University, 1956',150,622,32,{al:'left',a:n*ss(T('e1',1)+.5,T('e1',1)+1.2,t),c:DIM});
  const c=win(t,T('e1',2)+.8,cut-.1,.5,.4);const p=pj(0,-1.35,0);big('cobalt-60',p[0],p[1]+75,64,{i:1,a:c,c:AM});tx('27 protons, 33 neutrons',p[0],p[1]+122,28,{a:c,c:DIM});
  P.fade=ss(T('e1')-.1,T('e1')+.4,t)*(1-ss(cut-.35,cut,t))}
 else{LG.visible=true;const t1=T('e2',2)+2.9,t2=T('e2',2)+7.2,tb=E('e2',2)-2.9;const cold=ss(t1,t2,t),fld=ss(tb,tb+1,t),al=ss(tb+.5,tb+2.4,t);
  bgc(mix3([.05,.018,.012],[.008,.022,.05],cold),mix3([.2,.05,.02],[.03,.08,.16],cold));P.ex=.62;lights(170,1.2,[4,8,7]);Lt.b.material.color.copy(new THREE.Color(.95,.45,.25)).lerp(icy,cold);
  Lt.set(t,.6*al,1-cold);coilM.emissiveIntensity=.5*fld;const cv=ss(tb-1.6,tb,t);c1.position.y=-4*(1-cv);c2.position.y=4*(1-cv);c1.visible=c2.visible=cv>.01;fieldLines(t,fld,1);
  const lock=1-al;for(let i=0;i<LN.length;i++){const te=Math.floor((t+hash(i)*3)/3),a=(t+hash(i)*3)-te*3;if(a<1.1&&hash(i*31+te)>.55){const t9=te*3-hash(i)*3,d=wDir(Lt.at(i,t9,.6*ss(tb+.5,tb+2.4,t9),1-ss(t1,t2,t9)),1,hash(i+te*3),hash(i+te*5),hash(i+te*11));const p=LN[i],r=.25+a*3,q=Math.max(.2,r-.5),e=Math.sin(Math.PI*a/1.1);S.add(p[0]+d.x*q,p[1]+d.y*q,p[2]+d.z*q,p[0]+d.x*r,p[1]+d.y*r,p[2]+d.z*r,C.el,e,.018,0);D.add(p[0]+d.x*r,p[1]+d.y*r,p[2]+d.z*r,.13,C.el,e*1.4)}}
  dust(D,t,{n:300,R:[7,5,6],al:.15+.35*cold,col:cold>.5?icy:C.gold});
  const an=.5+(t-cut)*.045,rr=lerp(11.5,14.5,cv);shot([Math.sin(an)*rr,1.5+1.2*cv,Math.cos(an)*rr],[0,0,0],36);cam.setViewOffset(1920,1080,-290,0,1920,1080);
  const K=Math.exp(lerp(Math.log(293),Math.log(.01),cold));const s=(cold>=1?'≈ ':'')+(K>=10?K.toFixed(0):K>=1?K.toFixed(1):K.toFixed(2));const x=win(t,T('e2',1)-.2,T('f1')-.6,.6,.4);
  tx('TEMPERATURE',150,430,28,{al:'left',a:x,ls:8,c:DIM});tx(s,146,535,104,{al:'left',a:x,c:cold>.5?CY:'#ffb38a',w:500});const wd=(g.font='500 104px IN',g.letterSpacing='0px',g.measureText(s).width);tx('K',168+wd,535,50,{al:'left',a:x,c:DIM});
  const n=win(t,T('e2',2)+.3,t2+.2,.5,.5);tx('with the low-temperature team at the',150,620,28,{al:'left',a:n,c:DIM});tx('National Bureau of Standards',150,660,28,{al:'left',a:n});
  tx('MAGNETIC FIELD ON',150,620,28,{al:'left',a:win(t,tb+.3,T('f1')-.6,.4,.4),ls:6,c:CY});tx('Spins line up: about 60% polarized',150,665,32,{al:'left',a:win(t,tb+1.4,T('f1')-.6,.4,.4),c:AM});
  P.fade=ss(cut,cut+.45,t)*(1-ss(T('f1')-.6,T('f1')-.1,t))}}

/* ---------- F : the count ---------- */
const FS=[[0,0]];for(let i=0;i<6;i++)FS.push([Math.cos(i*1.0472)*.62,Math.sin(i*1.0472)*.62]);for(let i=0;i<12;i++)FS.push([Math.cos(i*.5236+.26)*1.2,Math.sin(i*.5236+.26)*1.2]);
const La=new Lattice(FS.map(p=>[p[0],.12,p[1]]),.8),FG=mk();FG.add(La.G);
const cry=new THREE.Mesh(new THREE.CylinderGeometry(1.6,1.6,.8,8),new THREE.MeshPhysicalMaterial({color:0x9fd0ff,transparent:true,opacity:.2,roughness:.08,metalness:.1,clearcoat:1,side:THREE.DoubleSide,depthWrite:false}));cry.position.y=-.52;
const det=new THREE.Mesh(new THREE.CylinderGeometry(1.15,1.15,.3,72),new THREE.MeshPhysicalMaterial({color:0x7fb8ff,transparent:true,opacity:.6,roughness:.1,clearcoat:1,emissive:0x3fc8ff,emissiveIntensity:.1}));det.position.y=2.75;
const pipe=new THREE.Mesh(new THREE.CylinderGeometry(.75,1.1,2.4,72,1,true),new THREE.MeshPhysicalMaterial({color:0xbfdcff,transparent:true,opacity:.13,roughness:.4,clearcoat:0,side:THREE.DoubleSide,depthWrite:false}));pipe.position.y=4.12;
const c3=coil(2.75,-2.2,-.95,6,.07),c4=coil(2.75,1.0,1.9,4,.07);FG.add(cry,det,pipe,c3,c4);const bArrow=arrow(2,.05,glow(C.el,1.3));FG.add(bArrow);
function sceneF(t){FG.visible=true;bgc([.008,.02,.045],[.03,.07,.14]);lights(240,2.2,[5,7,7]);dust(D,t,{n:260,R:[7,5,6],al:.3,col:icy});
 const rv=T('f1',2)+.35,rv2=T('f1',3)+.5,rvm=(rv+rv2)/2;const wt=T('f2',1)+.3,we=E('f2',1)-.2,warm=ss(wt,we,t);const Pf=te=>.6*(1-ss(rv,rvm,te)-ss(rvm,rv2,te))*(1-ss(wt,we,te)),fd=1-ss(rv,rvm,t)-ss(rvm,rv2,t);
 La.set(t,Pf(t),warm);La.b.material.color.copy(icy).lerp(new THREE.Color(.95,.5,.3),warm);coilM.emissiveIntensity=.5;fieldLines(t,.7*Math.abs(fd),fd>0?1:-1,2.1,2.6);
 bArrow.position.set(-3.4,-fd,0);bArrow.rotation.z=fd>0?0:Math.PI;bArrow.scale.setScalar(Math.max(.01,Math.abs(fd)));
 
 FS.forEach((p,i)=>electrons(S,D,t,{o:[p[0],.14,p[1]],rate:5,seed:i*131,pol:Pf,v:5.5,life:3,R:4.2,r0:.2,w:.014,size:.1,hit:(x,y,z,o,r)=>{if(y<=0)return .9/Math.max(.15,-y);const q=(2.6-o[1])/y;const X1=o[0]+x*q,Z1=o[2]+z*q;return X1*X1+Z1*Z1<1.3?q:null}}));
 // relative rate, after the published curves: about 0.8 and 1.2, meeting at 1 when warm
 const rr=1-.2*fd*(1-warm);
 det.material.emissiveIntensity=.15+1.1*(rr-.75)*(1+.25*Math.sin(t*31)*Math.sin(t*17));
 const gp=ss(T('f2',1)-1.2,T('f2',1)-.2,t);shot(mix3([1.6,2.1,12.6],[2.4,1.9,13.6],ss(T('f1'),T('f2'),t)),[1.9,1.0,0],36);
 const p=pj(1.2,2.75,0);const dl=win(t,T('f1')+.9,rv,.5,.5);tx('ELECTRON DETECTOR',p[0]+40,p[1]+8,28,{al:'left',a:dl,ls:5});const q=pj(2.9,.12,0);tx('COBALT-60 LAYER',q[0]+40,q[1]+8,28,{al:'left',a:win(t,T('f1')+.7,T('f1',1)-.35,.4,.3),ls:5});
 const b=pj(-3.4,0,0);tx('FIELD',b[0]-40,b[1]-0,26,{al:'right',a:win(t,T('f1')+.3,T('g1')-.5,.7,.4),ls:5,c:CY});
 const m=win(t,T('f1',1)-.3,T('f2',1)-.7,.6,.5);const X0=1330,Y0=560;tx('ELECTRONS COUNTED',X0,Y0-120,28,{al:'left',a:m,ls:6,c:DIM});
 if(m>.01){g.globalAlpha=m;const w=430;g.fillStyle='rgba(255,255,255,.12)';g.fillRect(X0,Y0-60,w,26);const f=(rr+.012*Math.sin(t*19)*Math.sin(t*7.3))/1.3;g.fillStyle=rr>1?CY:'#6f9fc8';g.fillRect(X0,Y0-60,w*f,26);g.globalAlpha=1;
  tx(t<rv?'low':t>rv2+.2?'high':'',X0,Y0+50,84,{f:'CG',i:1,al:'left',a:m,c:t<rv?DIM:CY});tx(t<rv?'spins up':t>rv2?'spins down':'second run, field reversed',X0,Y0+110,32,{al:'left',a:m,c:AM})}
 const G=win(t,T('f2',1)-.4,T('g1')-.5,.6,.4);if(G>.01){const x0=1300,y0=690,w=470,h=340;g.globalAlpha=G;g.fillStyle='rgba(4,8,16,.55)';g.fillRect(x0-110,y0-h-90,w+170,h+215);g.strokeStyle='rgba(255,255,255,.45)';g.lineWidth=2;g.beginPath();g.moveTo(x0,y0-h);g.lineTo(x0,y0);g.lineTo(x0+w,y0);g.stroke();
  const yy=v=>y0-(v-.7)/.6*h;g.setLineDash([5,8]);g.strokeStyle='rgba(255,255,255,.25)';g.beginPath();g.moveTo(x0,yy(1));g.lineTo(x0+w,yy(1));g.stroke();g.setLineDash([]);
  const pr=clamp((t-wt+.3)/(we-wt+.2)),fn=u=>.2/(1+Math.pow(u/.33,4));for(const[s,c]of[[1,CY],[-1,'#7f9fd8']]){g.strokeStyle=c;g.lineWidth=5;g.beginPath();for(let i=0;i<=90*pr;i++){const u=i/90;g[i?'lineTo':'moveTo'](x0+u*w,yy(1+s*fn(u)))}g.stroke();g.fillStyle=c;g.beginPath();g.arc(x0+pr*w,yy(1+s*fn(pr)),8,0,7);g.fill()}g.globalAlpha=1;
  tx('spins down',x0+130,yy(1.2)-18,26,{al:'left',a:G,c:CY});tx('spins up',x0+130,yy(.8)+38,26,{al:'left',a:G,c:'#a9bdf0'});tx('COUNT RATE (WARM = 1)',x0-4,y0-h-34,24,{al:'left',a:G,ls:4,c:DIM});['0.8','1.0','1.2'].forEach((s,i)=>tx(s,x0-16,yy(.8+.2*i)+8,24,{al:'right',a:G,c:DIM}));
  tx('minutes, as the cobalt warms',x0+w,y0+68,25,{al:'right',a:G,c:DIM});['0','6','12'].forEach((q,i)=>tx(q,x0+i*w/2,y0+34,24,{a:G,c:DIM}));tx('Schematic, after Fig. 2 of Wu et al., 1957',x0+w,y0+100,21,{al:'right',a:G*.8,c:DIM})}
 P.fade=ss(T('f1')-.1,T('f1')+.4,t)*(1-ss(T('g1')-.6,T('g1')-.1,t))}

/* ---------- G : verdict ---------- */
const SH=[];{const N=9,M=11,pt=(i,j)=>[(i/N-.5)*5.2+(i>0&&i<N?(hash(i*50+j)-.5)*.55:0),(j/M-.5)*4.6+(j>0&&j<M?(hash(i*50+j+999)-.5)*.35:0)];for(let i=0;i<N;i++)for(let j=0;j<M;j++){const a=pt(i,j),b=pt(i+1,j),c=pt(i+1,j+1),d=pt(i,j+1);for(const q of(hash(i*9+j)>.5?[[a,b,c],[a,c,d]]:[[a,b,d],[b,c,d]]))SH.push(q)}}
const shM=new THREE.MeshPhysicalMaterial({color:0xbfe0ff,transparent:true,opacity:.42,roughness:.05,metalness:.5,clearcoat:1,side:THREE.DoubleSide,emissive:0x5fa8e0,emissiveIntensity:.25});const SG=mk();
for(const q of SH){const cx=(q[0][0]+q[1][0]+q[2][0])/3,cz=(q[0][1]+q[1][1]+q[2][1])/3;const ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.Float32BufferAttribute(q.flatMap(p=>[0,p[0]-cx,p[1]-cz]),3));ge.computeVertexNormals();const m=new THREE.Mesh(ge,shM);m.c=[cx,cz];m.q=q.map(p=>[p[0]-cx,p[1]-cz]);SG.add(m)}
function sceneG(t){bgc([.012,.02,.045],[.05,.045,.12]);lights(180,1.7,[-4,8,8]);dust(D,t,{n:240,R:[8,5,6],al:.28});const br=T('g2')+.62,a=t-br;
 const on=ss(T('g1')+.1,T('g1')+1.2,t);const bad=ss(T('g1',4)-.2,T('g1',4)+.8,t);const gone=a>0?1-ss(0,.7,a):1;
 mirrorShot(t,{r:on*(1-.35*bad)*gone});X.pane.set(t,a>0?0:on,S,0,0);
 // cracks race out just before it goes
 const cr=ss(-.55,0,a);if(a<0&&cr>0)for(const m of SG.children){const d=Math.hypot(m.c[0],m.c[1]);if(d<cr*4.2)for(let i=0;i<3;i++){const p=m.q[i],q=m.q[(i+1)%3];S.add(0,m.c[0]+p[0],m.c[1]+p[1],0,m.c[0]+q[0],m.c[1]+q[1],icy,.5,.012)}}
 SG.visible=a>0&&a<4.5;if(SG.visible){shM.opacity=.42*(1-ss(2.2,4.2,a));SG.children.forEach((m,i)=>{const h=k=>hash(i*8+k+300);const s=1-Math.exp(-a*1.1);m.position.set((h(0)-.35)*7*s,m.c[0]*(1+.5*s)+ (h(1)-.4)*1.5*s-.55*a*a*.5,m.c[1]*(1+.7*s)+(h(2)-.4)*3*s);m.rotation.set(a*(h(3)-.5)*5,a*(h(4)-.5)*5,a*(h(5)-.5)*5);if(h(6)>.7)D.add(...m.position.toArray(),.1,icy,.6*(1-ss(1,3,a))*Math.abs(Math.sin(a*6+i)))})}
 P.flash=a>0?.55*Math.exp(-a*7):0;const sk=a>0?.09*Math.exp(-a*4):0;
 const k=ss(.3,4.2,a);shot(mix3([1.4*Math.cos((t-T('g1'))*.1)+Math.sin(a*60)*sk,1.1+Math.cos(a*53)*sk,12],[-1.7,.7,8.2],k),mix3([0,-.1,0],[-2.45,-.15,0],k),36);
 tallies(T('g1'),t,win(t,T('g1')+1.2,br-.1,.6,.3));const A1=pj(-2.45,0,0)[0],B1=pj(2.45,0,0)[0],L=win(t,T('g1',1),br-.1,.4,.2),L2=win(t,T('g1',2),br-.1,.4,.2);tx('SPIN FLIPPED',B1,150,30,{a:L,ls:7,c:AM});tx('ELECTRONS STILL DOWN',B1,T('g1',4)>t?970:930,30,{a:L2*(1-bad),ls:7,c:CY});big('never observed',B1,985,68,{i:1,a:win(t,T('g1',4)+.3,br-.05,.5,.1),c:'#ff8f78'});tx('REAL COBALT',A1,970,30,{a:win(t,T('g1')+.2,br-.1,.5,.3),ls:7});
 big('Nature knows its left from its right.',960,975,70,{i:1,a:win(t,T('g2',1)+.1,T('h1')-.7,.7,.5)});
 P.fade=ss(T('g1')-.1,T('g1')+.4,t)*(1-ss(T('h1')-.65,T('h1')-.15,t))}

/* ---------- H : Pauli, the prize ---------- */
const HG=mk();const discM=new THREE.MeshPhysicalMaterial({color:0xf0b64a,metalness:.85,roughness:.38,emissive:0x8a5410,emissiveIntensity:.5});const disc=()=>{const G=new THREE.Group();const m=new THREE.Mesh(new THREE.CylinderGeometry(1,1,.1,96),discM);m.rotation.x=Math.PI/2;const r=new THREE.Mesh(new THREE.TorusGeometry(.98,.06,20,96),discM);const r2=new THREE.Mesh(new THREE.TorusGeometry(.72,.018,12,96),discM);r2.position.z=.055;G.add(m,r,r2);return G};
const d1=disc(),d2=disc(),e3=new THREE.Mesh(new THREE.TorusGeometry(.98,.016,12,96),glow(icy,.8));HG.add(d1,d2,e3);d1.position.x=-3.3;e3.position.x=3.3;
function sceneH(t){bgc([.014,.012,.03],[.06,.035,.07]);const cut=T('h2')-.2;dust(D,t,{n:420,R:[9,5,7],al:.35,col:t<cut?C.white:C.gold});lights(260,2,[3,6,8]);
 if(t<cut){shot([0,0,11],[0,0,0],36);const a=win(t,T('h1')+.4,cut-.05,.9,.4),b=ss(T('h1')+3.6,T('h1')+4.8,t),x=ss(T('h1',1),T('h1',1)+.55,t);
  big('“I do not believe that the Lord',960,455,98,{i:1,a:a*ss(T('h1')+1.6,T('h1')+2.8,t)});big('is a weak left-hander.”',960,570,98,{i:1,a:a*b});tx('WOLFGANG PAULI, JANUARY 1957',960,690,30,{a:a,ls:8,c:DIM});
  if(x>0){g.globalAlpha=a;g.strokeStyle='#ff8f78';g.lineWidth=5;g.beginPath();g.moveTo(560,542);g.lineTo(lerp(560,1360,x),lerp(542,536,x));g.stroke();g.globalAlpha=1}
  P.fade=ss(T('h1')-.15,T('h1')+.4,t)*(1-ss(cut-.35,cut,t))}
 else{HG.visible=true;const s=[ss(cut+.2,cut+1.2,t),ss(cut+.6,cut+1.6,t),ss(T('h2',1)-.1,T('h2',1)+1,t)];d1.rotation.y=(1-s[0])*3+.35*Math.sin(t*.8);d2.rotation.y=(1-s[1])*3+.35*Math.sin(t*.8+.5);d1.scale.setScalar(Math.max(.01,s[0]));d2.scale.setScalar(Math.max(.01,s[1]));e3.material.opacity=s[2]*.8;d1.position.y=d2.position.y=e3.position.y=.35;
  shot([0,.2,lerp(11.6,10.6,ss(cut,cut+8,t))],[0,-.1,0],36);const nm=(n,x,a,sub,c)=>{const p=pj(x,-1.05,0);big(n,p[0],p[1]+30,58,{a});tx(sub,p[0],p[1]+82,27,{a,c:c||AM})};
  nm('Tsung-Dao Lee',-3.3,s[0],'Nobel Prize, 1957');nm('Chen-Ning Yang',0,s[1],'Nobel Prize, 1957');nm('Chien-Shiung Wu',3.3,s[2],'not included',DIM);
  P.fade=ss(cut,cut+.45,t)*(1-ss(T('i1')-.65,T('i1')-.15,t))}}

/* ---------- I : the viewer gets the answer ---------- */
function turnIcon(x,y,r,cw,t,a,c){if(a<.01)return;g.save();g.globalAlpha=a;g.translate(x,y);g.strokeStyle=g.fillStyle=c;g.lineWidth=6;g.lineCap='round';const s=cw?1:-1;g.rotate(s*t*1.5);for(let k=0;k<2;k++){g.rotate(Math.PI);g.beginPath();g.arc(0,0,r,0,s*2.2,!cw);g.stroke();g.save();g.rotate(s*2.35);g.translate(r,0);g.beginPath();g.moveTo(0,s*20);g.lineTo(-15,-s*6);g.lineTo(15,-s*6);g.fill();g.restore()}g.restore()}
function sceneI(t){bgc([.012,.02,.045],[.05,.045,.12]);const m0=T('i1',2)-.3,mv=ss(m0,m0+4.2,t),an=T('i3')+.15,rs=ss(T('i4')-.6,T('i4')+4.5,t);lights(lerp(170,120,mv),1.6,[4,lerp(8,-6,mv),8]);
 const l=1-ss(an+.3,an+1.5,t);
 // swing under the pair: from front to directly below, so the electrons come at the viewer
 const th=lerp(.12,-Math.PI/2+.02,mv)*(1-rs)+rs*.08,rad=lerp(lerp(11.6,12.6,mv),8.6,rs);const tg=[lerp(0,2.45,rs),lerp(-.2,-.1,rs),0];
 shot([tg[0]+Math.sin(t*.2)*.5*(1-mv),tg[1]+Math.sin(th)*rad,Math.cos(th)*rad],tg,36,[0,Math.cos(th),-Math.sin(th)]);
 const below=mv*(1-rs);twoWorlds(t,{l,r:1,e:{ymin:rs>.35?lerp(-4,-1.55,ss(.35,.9,rs)):lerp(-2.75,-99,ss(.02,.3,mv)),v:5}});
 A.mir.mat.color.setScalar(l);A.pane.set(t,.9*l,S,0,0);dust(D,t,{n:300,R:[9,6,7],al:.3});
 const kA=win(t,T('i1',3)-.1,T('i4')-.6,.6,.6),kB=win(t,T('i1',4)-.1,T('i4')-.6,.6,.6);const y=880;
 const kp=Math.max(kA,win(t,T('i1',2)+2.6,T('i4')-.6,.6,.6));if(kp>.01){g.globalAlpha=kp*.94;g.fillStyle='#05080f';g.beginPath();g.roundRect(500,36,920,196,18);g.fill();g.globalAlpha=1}
 tx('COBALT-60, MOST ELECTRONS TOWARD YOU',960,84,24,{a:kp,ls:5,c:CY});
 turnIcon(590,160,36,true,t,kA,AM);tx('clockwise',650,152,32,{al:'left',a:kA});big('real world',650,200,48,{i:1,al:'left',a:kA,c:AM});turnIcon(1000,160,36,false,t,kB,DIM);tx('counterclockwise',1060,152,32,{al:'left',a:kB});big('reflection',1060,200,48,{i:1,al:'left',a:kB,c:DIM});
 const q=win(t,T('i2')-.05,an,.4,.25);big('Which one is ours?',960,985,84,{i:1,a:q});if(q>.01&&t>E('i2')){const f=clamp((an-t)/(an-E('i2')));g.globalAlpha=q;g.strokeStyle='rgba(255,255,255,.18)';g.lineWidth=6;g.beginPath();g.arc(960,870,28,0,7);g.stroke();g.strokeStyle=CR;g.beginPath();g.arc(960,870,28,-1.571,-1.571+6.283*f);g.stroke();g.globalAlpha=1}
 const p=pj(2.45,0,0);const an2=win(t,an,T('i4')-.4,.4,.5);if(an2>.01){g.globalAlpha=an2*.9;g.strokeStyle=AM;g.lineWidth=4;g.beginPath();g.arc(p[0],p[1],lerp(330,300,ss(an,an+.6,t)),0,7);g.stroke();g.globalAlpha=1}
 const e=win(t,E('i4',1)+.4,(242.2+ZE),1,.9);big('The Day the Mirror Broke',960,930,84,{a:e});tx('Based on Lee & Yang (1956) and Wu, Ambler, Hayward, Hoppes & Hudson (1957)',960,990,26,{a:e,c:DIM});
 P.fade=ss(T('i1')-.15,T('i1')+.4,t)*(1-ss((241.3+ZE),(242.6+ZE),t))}

const cuts=[[T('b1')-.2,sceneA],[(53.95+Q0),sceneB],[T('d1')-.1,sceneC],[T('e1')-.1,sceneD],[T('f1')-.1,sceneE],[T('g1')-.1,sceneF],[T('h1')-.15,sceneG],[T('i1')-.15,sceneH],[1e9,sceneI]];
function tallies(t0,t,a,pol=1,both=1){if(a<.01)return;const[u,d]=tally(t0,Math.max(t0,t),{pol}),n=Math.max(1,u+d);const f=(x,al,A)=>{for(const[v,y,s]of[[u,1.25,'up'],[d,-1.25,'down']]){const p=pj(x,y,0);tx(Math.round(100*v/n)+'%',p[0],p[1]+10,50,{al,a:a*A,c:CY,w:600});tx(s+' · '+v,p[0],p[1]+48,25,{al,a:a*A,c:DIM})}};f(-4.7,'right',1);f(4.7,'left',both)}
window.draw=t=>{for(const o of root.children)if(o.isGroup)o.visible=false;P.fade=1;P.flash=0;P.sat=1.14;P.ex=.78;S.begin();D.begin();g.setTransform(SC,0,0,SC,0,0);g.clearRect(0,0,1920,1080);bgM.uniforms.t.value=t;
 cuts.find(c=>t<c[0])[1](t);S.end();D.end();ovT.needsUpdate=true;const u=fin.uniforms;u.t.value=t;u.fade.value=clamp(P.fade);u.flash.value=P.flash;u.sat.value=P.sat;u.ex.value=P.ex;comp.render()};
window.grab=(t,q=.95)=>{draw(t);return R.domElement.toDataURL('image/jpeg',q)};window.ready=true;
