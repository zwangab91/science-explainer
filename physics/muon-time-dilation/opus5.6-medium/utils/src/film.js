import * as T from 'three';import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {LoopSubdivision} from './node_modules/three-subdivide/build/index.module.js';import {mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
import {clamp,ss,lin,lerp,win,hash,AM,CY,ST,CR,RD,WH,rgba,Pen} from './kit.js';
const S=+(new URLSearchParams(location.search).get('s')||1),W=1920,H=1080;
const cv=document.getElementById('c');cv.width=W*S;cv.height=H*S;const main=cv.getContext('2d');
const mk=()=>{const c=document.createElement('canvas');c.width=W*S;c.height=H*S;const g=c.getContext('2d');g.scale(S,S);return[c,g]};
const[lc,lg]=mk();const P=new Pen(lg);const g=lg;
const CU=await(await fetch('cues.json')).json();window.DUR=CU.dur;
const q=(id,i=0)=>CU.cues.find(c=>c.id==id&&c.i==i),a_=(id,i=0)=>q(id,i).t0,z_=(id,i=0)=>q(id,i).t1;
for(const f of['400 20px IN','500 20px IN','600 20px IN','400 20px FR','600 20px FR','italic 400 20px FR'])await document.fonts.load(f);
// ---------- GL ----------
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});R.setPixelRatio(1);R.setSize(W*S,H*S);R.outputColorSpace=T.SRGBColorSpace;R.toneMapping=T.ACESFilmicToneMapping;
const TL=new T.TextureLoader(),tex=(n,s=1)=>new Promise(r=>TL.load('data/'+n,t=>{if(s)t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;r(t)}));
const V=(x,y,z)=>new T.Vector3(x,y,z);
const gl=(sc,cam,crop)=>{R.render(sc,cam);if(crop)g.drawImage(R.domElement,crop[0]*S,0,crop[1]*S,H*S,crop[2],0,crop[1],H);else g.drawImage(R.domElement,0,0,W,H)};
const pr=(v,cam)=>{const p=v.clone().project(cam);return[(p.x*.5+.5)*W,(-p.y*.5+.5)*H]};
function starField(n,Rr,seed=1){const p=[],c=[],s=[];for(let i=0;i<n;i++){const u=2*hash(i*5+seed)-1,a=hash(i*5+1+seed)*6.283,k=Math.sqrt(1-u*u);p.push(Rr*k*Math.cos(a),Rr*u,Rr*k*Math.sin(a));const b=.1+1.5*Math.pow(hash(i*5+2),6),w=hash(i*5+3);c.push(b*(w<.3?1.1:.85),b*.93,b*(w<.3?.8:1.15));s.push(1.1+2.2*Math.pow(hash(i*5+4),7))}
 const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(p,3));ge.setAttribute('col',new T.Float32BufferAttribute(c,3));ge.setAttribute('sz',new T.Float32BufferAttribute(s,1));
 const m=new T.Points(ge,new T.ShaderMaterial({uniforms:{k:{value:1},s:{value:S}},vertexShader:'attribute vec3 col;attribute float sz;uniform float s;varying vec3 c;void main(){c=col;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_PointSize=sz*2.4*s;}',fragmentShader:'varying vec3 c;uniform float k;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c*k*exp(-d*d*4.),1.);}',transparent:true,depthWrite:false,blending:T.AdditiveBlending}));m.frustumCulled=false;return m}
const skyMat=()=>new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{lo:{value:new T.Color(.78,.30,.15)},mi:{value:new T.Color(.085,.07,.185)},hi:{value:new T.Color(.005,.009,.036)},sunaz:{value:V(-.94,0,.34)},h:{value:.0},k:{value:1}},
 vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`varying vec3 d;uniform vec3 lo,mi,hi,sunaz;uniform float h,k;float n(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}
 void main(){vec3 v=normalize(d);float e=v.y-h;float az=.5+.5*dot(normalize(vec3(v.x,0.,v.z)),sunaz);vec3 L=mix(lo*vec3(.62,.62,.95),lo*1.15,az);
 vec3 c=mix(L,mi,smoothstep(-.045,.115,e));c=mix(c,hi,smoothstep(.10,.52,e));gl_FragColor=vec4(c*k+(n(gl_FragCoord.xy)-.5)*.006,1.);
 #include <colorspace_fragment>
 }`});
// terrain: real elevation data around Mount Washington, 24 km square, units = km, x east, z south
const M=513,HM=new Float32Array(await(await fetch('data/h513.bin')).arrayBuffer());
const TS=new T.Scene(),tsky=new T.Mesh(new T.SphereGeometry(900,48,32),skyMat()),tstar=starField(2600,800);tsky.renderOrder=-3;tstar.renderOrder=-2;TS.add(tsky,tstar);
const tg=new T.PlaneGeometry(24,24,M-1,M-1);tg.rotateX(-Math.PI/2);{const p=tg.attributes.position;for(let i=0;i<M*M;i++)p.setY(i,HM[i]/1000)}
const TU={mi:{value:new T.Color(.085,.07,.185)},lo:{value:new T.Color(.78,.30,.15)},saz:{value:V(-.94,0,.34)},fd:{value:.028},dim:{value:1},vs:{value:1}};
const tmat=new T.ShaderMaterial({uniforms:{...TU,map:{value:await tex('terrain.jpg')}},vertexShader:'varying vec2 u;varying float D,hh;varying vec2 xz;varying vec3 wd;void main(){u=uv;hh=position.y;wd=(modelMatrix*vec4(position,1.)).xyz-cameraPosition;xz=position.xz;vec4 p=modelViewMatrix*vec4(position,1.);D=length(p.xyz);gl_Position=projectionMatrix*p;}',
 fragmentShader:`varying vec2 u;varying float D,hh;varying vec2 xz;uniform sampler2D map;uniform vec3 lo,saz,mi;uniform float fd,dim;varying vec3 wd;vec3 fogC(vec3 w){vec3 h=normalize(vec3(w.x,0.,w.z));float az=.5+.5*dot(h,saz);return mix(mix(lo*vec3(.62,.62,.95),lo*1.15,az),mi,.195);}void main(){vec3 fogc=fogC(wd)*.72;vec3 c=texture2D(map,u).rgb;c=c*c*1.35+c*.35;float f=1.-exp(-D*fd*mix(1.6,.55,smoothstep(.3,1.9,hh)));float e=smoothstep(10.2,12.,max(abs(xz.x),abs(xz.y)));gl_FragColor=vec4(mix(c*dim,fogc*dim,max(f,e)),1.);
 #include <colorspace_fragment>
 }`});
const TER=new T.Group(),tm=new T.Mesh(tg,tmat);tm.frustumCulled=false;const gp=new T.Mesh(new T.CircleGeometry(700,64),new T.ShaderMaterial({uniforms:TU,vertexShader:'varying float D;varying vec3 wd;void main(){wd=(modelMatrix*vec4(position,1.)).xyz-cameraPosition;vec4 p=modelViewMatrix*vec4(position,1.);D=length(p.xyz);gl_Position=projectionMatrix*p;}',fragmentShader:'uniform vec3 lo,saz,mi;uniform float dim;varying float D;varying vec3 wd;vec3 fogC(vec3 w){vec3 h=normalize(vec3(w.x,0.,w.z));float az=.5+.5*dot(h,saz);return mix(mix(lo*vec3(.62,.62,.95),lo*1.15,az),mi,.195);}void main(){gl_FragColor=vec4(fogC(wd)*dim*mix(.72,1.,smoothstep(8.,90.,D)),1.);\n#include <colorspace_fragment>\n}'}));gp.rotation.x=-Math.PI/2;gp.position.y=.2;TER.add(tm,gp);TS.add(TER);
const cam=new T.PerspectiveCamera(35,W/H,.05,2000);
function setCam(c,p,l,fov,shift=[0,0]){c.fov=fov;c.position.set(...p);c.up.set(0,1,0);c.lookAt(...l);c.setViewOffset(W,H,-shift[0],-shift[1],W,H);c.updateProjectionMatrix();c.updateMatrixWorld()}
const hAt=(x,z)=>{const i=clamp((x+12)/24*(M-1),0,M-1.01),j=clamp((z+12)/24*(M-1),0,M-1.01);return HM[Math.floor(j)*M+Math.floor(i)]/1000};
// earth
const ES=new T.Scene();{const[d,w,cl]=await Promise.all([tex('earth-blue-marble.jpg'),tex('earth-water.png',0),tex('clouds.png')]);const sun=V(-.75,.42,.5).normalize();const U={d:{value:d},w:{value:w},cl:{value:cl},sun:{value:sun},co:{value:0}};
 const vs='varying vec3 n,p;varying vec2 u;void main(){u=uv;n=normalize(mat3(modelMatrix)*normal);vec4 q=modelMatrix*vec4(position,1.);p=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}';
 const e=new T.Mesh(new T.SphereGeometry(1,220,140),new T.ShaderMaterial({uniforms:U,vertexShader:vs,fragmentShader:`uniform sampler2D d,w,cl;uniform vec3 sun;uniform float co;varying vec3 n,p;varying vec2 u;void main(){vec3 N=normalize(n),v=normalize(cameraPosition-p);float l=max(dot(N,sun),0.);float day=smoothstep(-.1,.3,dot(N,sun));vec3 c=texture2D(d,u).rgb;float k=texture2D(cl,u+vec2(co,0.)).a,ks=texture2D(cl,u+vec2(co+.0015,.001)).a;
  c*=l*1.7*(1.-.5*ks);c+=texture2D(w,u).r*pow(max(dot(N,normalize(sun+v)),0.),70.)*vec3(1.,.8,.55)*.5;c=mix(c,vec3(1.,.97,.93)*(l*1.35+.004),k*.9);float f=pow(1.-max(dot(N,v),0.),3.2);c+=f*vec3(.22,.5,1.)*(.03+1.1*day);gl_FragColor=vec4(c,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  }`}));e.rotation.set(.25,1.2,0);ES.earth=e;ES.U=U;
 const at=new T.Mesh(new T.SphereGeometry(1.06,160,100),new T.ShaderMaterial({uniforms:U,side:T.BackSide,transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:vs,fragmentShader:`uniform vec3 sun;varying vec3 n,p;void main(){vec3 v=normalize(cameraPosition-p);float f=max(-dot(normalize(n),v),0.);float i=pow(smoothstep(0.,.36,f),2.8);float l=smoothstep(-.3,.6,dot(normalize(n),sun));gl_FragColor=vec4(vec3(.2,.48,1.)*i*(.03+1.4*l),1.);}`}));
 ES.add(starField(3000,500,9),e,at)}
// hand
const HS=new T.Scene(),hsky=new T.Mesh(new T.SphereGeometry(400,48,32),skyMat()),hstar=starField(2400,380,4);hsky.renderOrder=-3;hstar.renderOrder=-2;HS.add(hsky,hstar);
const HG=new T.Group();HS.add(HG);{const gltf=await new GLTFLoader().loadAsync('data/hand.glb');gltf.scene.updateMatrixWorld(true);let sk;gltf.scene.traverse(n=>{if(n.isSkinnedMesh)sk=n});sk.skeleton.update();
 // bake the pose, turn palm up with fingers pointing away, then smooth by Loop subdivision
 const p=sk.geometry.attributes.position,out=[],v=V(0,0,0);for(let k=0;k<p.count;k++){v.fromBufferAttribute(p,k);sk.applyBoneTransform(k,v);v.applyMatrix4(sk.matrixWorld);out.push((-v.z+.012)*100,(-v.x+.022)*100,v.y*100)}
 let ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(out,3));ge.setIndex(sk.geometry.index.clone());for(const k of Object.keys(ge.attributes))if(k!='position')ge.deleteAttribute(k);ge=mergeVertices(ge,2e-3);ge=LoopSubdivision.modify(ge,2,{split:false,uvSmooth:false,preserveEdges:false,flatOnly:false});ge.deleteAttribute('normal');ge.deleteAttribute('uv');ge=mergeVertices(ge,1e-3);ge.scale(.01,.01,.01);ge.computeVertexNormals();
 const m=new T.MeshPhysicalMaterial({color:new T.Color(.50,.27,.18),roughness:.56,sheen:.5,sheenColor:new T.Color(1,.35,.2),sheenRoughness:.5});
 m.onBeforeCompile=q=>{q.fragmentShader=q.fragmentShader.replace('#include <opaque_fragment>','float fr=pow(1.-saturate(dot(normal,normalize(vViewPosition))),3.);outgoingLight+=fr*vec3(.10,.20,.52);\n#include <opaque_fragment>')};
 HS.m=new T.Mesh(ge,m);HG.add(HS.m)}
const hk=new T.DirectionalLight(0xffa060,4.6);hk.position.set(-3,1.5,-.4);const hf=new T.HemisphereLight(0x6a80d8,0x2a1a22,1.15);const hr=new T.DirectionalLight(0x7fa8ff,1.7);hr.position.set(2,2,-3);const hp=new T.PointLight(0xffb050,0,3,2);HS.add(hk,hf,hr,hp);
{const p=[],c=[],z=[];for(let i=0;i<150;i++){const a=(hash(i*5+70)-.5)*1.9,d=14+60*hash(i*5+71);p.push(Math.sin(a)*d,-7.5-2*hash(i*5+74),-Math.cos(a)*d);const w=hash(i*5+72),k=.05+.24*Math.pow(hash(i*5+73),2);c.push(...(w<.7?[1,.55,.22]:w<.88?[.45,.65,1]:[1,.3,.25]).map(v=>v*k));z.push(26+44*hash(i*5+75))}
 const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(p,3));ge.setAttribute('col',new T.Float32BufferAttribute(c,3));ge.setAttribute('sz',new T.Float32BufferAttribute(z,1));const m=new T.Points(ge,new T.ShaderMaterial({uniforms:{s:{value:S}},vertexShader:'attribute vec3 col;attribute float sz;uniform float s;varying vec3 c;void main(){c=col;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_PointSize=sz*s;}',fragmentShader:'varying vec3 c;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c*(1.-smoothstep(.86,1.,d))*(.75+.35*d*d),1.);}',transparent:true,depthWrite:false,blending:T.AdditiveBlending}));m.frustumCulled=false;m.renderOrder=-1;HS.add(m);
 const gd=new T.Mesh(new T.CircleGeometry(350,48),new T.ShaderMaterial({vertexShader:'varying float D;void main(){vec4 p=modelViewMatrix*vec4(position,1.);D=length(p.xyz);gl_Position=projectionMatrix*p;}',fragmentShader:'varying float D;void main(){gl_FragColor=vec4(mix(vec3(.006,.008,.022),vec3(.10,.045,.05),smoothstep(20.,260.,D)),1.);\n#include <colorspace_fragment>\n}'}));gd.rotation.x=-Math.PI/2;gd.position.y=-11;gd.renderOrder=-2;HS.add(gd)}
const cam2=new T.PerspectiveCamera(30,W/H,.01,1000);
// ---------- helpers ----------
const grad=(stops,a=1)=>{const r=g.createLinearGradient(0,0,0,H);stops.forEach(([k,c])=>r.addColorStop(k,c));g.fillStyle=r;g.fillRect(0,0,W,H)};
const night=()=>{const r=g.createRadialGradient(960,470,60,960,560,1250);r.addColorStop(0,'#172244');r.addColorStop(.5,'#0c1430');r.addColorStop(1,'#050817');g.fillStyle=r;g.fillRect(0,0,W,H)};
const dust=(t,n=90,a=.4,vy=-6,seed=0,c=CY)=>{for(let i=0;i<n;i++){const x=hash(i*4+seed)*W,y=((hash(i*4+1+seed)*H+t*vy*(.4+hash(i*4+2)))%H+H)%H;P.dot(x,y,.6+1.3*hash(i*4+3),c,a*(.2+.5*hash(i*4+2)))}};
const rainUp=(t,v,a,seed=0,n=70)=>{for(let i=0;i<n;i++){const x=hash(i*3+seed)*W,L=60+260*hash(i*3+1+seed),y=H+300-((hash(i*3+2+seed)*1700+t*v*(.6+.7*hash(i+99)))%1700);P.glow([[x,y+L],[x,y]],1.1+hash(i)*1.1,CY,a*(.12+.3*hash(i*3+5)),{tail:1})}};
const fmt=n=>Math.round(n).toLocaleString('en-US');
const TAU=2.197,FL=6.39;
// ---------- shots ----------
function sTitle(t){
 const k=t/5;setCam(cam,[2.2-1.2*k,2.35,10.5-1.2*k],[-.1,2.55,0],33);tstar.material.uniforms.k.value=1;TU.fd.value=.035;TER.scale.y=1;TER.position.set(0,0,0);gl(TS,cam);
 for(let i=0;i<9;i++){const t0=.5+i*.47+.2*hash(i),d=t-t0;if(d>0&&d<.8){const x=150+1650*hash(i*7+2),dx=(hash(i*7+3)-.5)*160,y=lerp(-260,1300,d/.8);P.glow([[x-dx*.3,y-420],[x,y]],1.5,AM,.55,{tail:1})}}
 const a=win(t,.35,4.45,1.1,.45);P.text('Time Dilation',960,430,{size:158,f:'FR',w:400,al:'center',a,ls:lerp(1,5,t/4.5)});P.text('The particles that shouldn’t be here',960,508,{size:40,f:'IN',w:400,al:'center',a:win(t,1.1,4.45,1,.45)*.92,c:[255,214,160]});
}
// hits: times when a muon crosses the hand. (u,v) where in the palm
function hand(t,hits,o={}){
 const{dist=0,up=0,label=null}=o;
 const e=t*.35;HG.position.set(0,.004*Math.sin(e),0);HG.rotation.set(.42+.02*Math.sin(e*.8),0,.015*Math.sin(e*1.1));
 HG.updateMatrixWorld(true);setCam(cam2,[.05-.006*dist,.235-.006*dist,.245-.014*dist],[.0,.018+up*2.6,-.045],30,[0,60]);
 let li=0;for(const h of hits){const d=t-h.t;if(d>-.02&&d<.7)li=Math.max(li,Math.exp(-Math.max(0,d)*6)*2);}
 hp.intensity=li*.05;
 HS.m.material.emissive=new T.Color(.5,.18,.03);HS.m.material.emissiveIntensity=li*.03;
 gl(HS,cam2);
 const cp=V(0,0,0),path=(a,b,n=48)=>{const o=[];for(let i=0;i<=n;i++){const k=(i/n)**2.2;cp.copy(b).lerp(a,k);const q=cp.clone().applyMatrix4(cam2.matrixWorldInverse);if(q.z<-.035){const s=pr(cp,cam2);if(Math.abs(s[0])<6000&&Math.abs(s[1])<6000)o.push(s)}}return o};
 for(const h of hits){const d=t-h.t;if(d<-.3||d>(h.hold||1.1))continue;const w=HG.localToWorld(V(h.u,.004,h.v)),up_=path(V(w.x+(h.dx||.0),w.y+4,w.z-(h.hold?0:.05)),w),dn=path(V(w.x-(h.dx||0)*.03,w.y-.12,w.z+(h.hold?0:.0015)),w,6),m=pr(w,cam2);const pre=h.pre||.16;const seen=w.clone().applyMatrix4(cam2.matrixWorldInverse).z<-.03;
  if(d<0&&d>-pre){const n=up_.length-1,k=1+d/pre;const vis=up_.filter(s=>s[1]>-200),hi=vis.length-1,a=Math.max(0,Math.round(hi*(1-k))),b=Math.min(hi,a+Math.round(hi*.5));const seg=vis.slice(a,b+1).reverse();P.glow(seg,2.8,AM,1,{tail:1});if(seg.length)P.dot(...seg[seg.length-1],8,AM,1)}
  if(d>=0){const f=h.hold?Math.max(.55*(1-ss(6.2,7.6,d)),Math.exp(-d*1.5)):Math.pow(1-d/1.1,1.6);P.glow(up_,2.6,AM,.85*f);if(seen){P.glow(dn,2.2,AM,.3*f);P.dot(m[0],m[1],10+18*(1-Math.exp(-d*9)),AM,f*.85);
   g.save();g.globalCompositeOperation='lighter';g.strokeStyle=rgba(AM,.5*f*Math.max(0,1-d/1.1));g.lineWidth=2;g.beginPath();g.ellipse(m[0],m[1],20+170*d,(20+170*d)*.62,0,0,7);g.stroke();g.restore()}}}
}
const HP=[[.004,.0],[-.014,.016],[.014,-.014],[-.004,-.026],[-.018,-.006],[.012,.02],[.0,.010]];
const mkHits=(ts,o={})=>ts.map((x,i)=>({t:x,u:HP[i%7][0],v:HP[i%7][1],dx:.02+.05*hash(i*3+7)*(i%2?1:-1),...o}));
const H1=mkHits([6.35,7.5,8.25,9.6,10.75,11.35,12.7,14.05,15.6,16.35,17.7,19.1]);
function sHand1(t){hand(t,H1,{dist:lin(4,21,t)*2});
 const a=win(t,a_('h3'),z_('h3',1)+1,.5,.5);P.text('muon',1330,330,{size:84,f:'FR',it:1,a,c:[255,206,140]});P.text('say “MYOO-on”',1334,378,{size:27,a:a*.8});}
function sHand2(t){const t0=a_('b4',1);hand(t,mkHits([t0+.05,t0+.62,t0+1.0,t0+1.75,t0+2.2]),{dist:2-lin(t0-.3,t0+3,t)*.8})}
const ED=[...Array(26).keys()].map(i=>({t:20.3+4.6*hash(i*3+1),a:-.9+1.5*hash(i*3+2),b:hash(i*3)}));
function sEarth(t){const k=lin(20,25,t);const c=cam2;c.near=.01;setCam(c,[.0,.55,lerp(2.5,1.95,ss(0,1,k))],[.0,.72,0],38);ES.earth.rotation.y=-.9+t*.01;ES.U.co.value=t*.0006;gl(ES,c);
 for(const e of ED){const d=t-e.t;if(d<0||d>1)continue;const an=Math.PI/2-e.a;const hit=pr(V(Math.cos(an)*1.004,Math.sin(an)*1.004,.12),c);const from=[hit[0]+(e.a-.2)*620+200*(e.b-.5),hit[1]-900];const u=d/.42;if(u<1){const u0=Math.max(0,u-.35);P.glow([[lerp(from[0],hit[0],u0),lerp(from[1],hit[1],u0)],[lerp(from[0],hit[0],u),lerp(from[1],hit[1],u)]],2,CY,.95,{tail:1})}else{const f=Math.exp(-(d-.42)*7);P.dot(hit[0],hit[1],10*f+3,AM,f);const nx=-Math.cos(an),ny=Math.sin(an);for(let j=0;j<5;j++){const an2=an+(j-2)*.07;const L=(d-.42)*46;P.glow([hit,[hit[0]-Math.cos(an2)*L,hit[1]+Math.sin(an2)*L]],1,AM,f*.7)}}}
 P.text('fast particles from deep space',1180,150,{size:32,a:win(t,a_('b1',1)-.2,25.2,.5,.3),c:[190,232,255]});}
// wide column: 15 km of air above the real mountain
const wide=(t,z=0)=>{setCam(cam,[0,7.4,31-z],[0,7.4,0],33.4);TER.scale.y=1;TER.position.set(0,0,0);TU.fd.value=.02;gl(TS,cam);g.fillStyle='rgba(4,7,20,.30)';g.fillRect(0,0,W,H)};
const wy=km=>pr(V(0,km,0),cam)[1],wx=x=>pr(V(x,0,0),cam)[0];
function ruler(a,x=1700){if(a<.01)return;P.line([[x,wy(0)],[x,wy(15)]],2,CR,.55*a);for(let k=0;k<=15;k++){const m=k%5==0;P.line([[x,wy(k)],[x+(m?22:10),wy(k)]],2,CR,(m?.8:.4)*a);if(m)P.text(k?`${k} km`:'ground',x+34,wy(k)+9,{size:26,a})}}
// toy cascade: tracks {x0,h0,x1,h1,t0,t1,kind}
const TR=[];{let n=0;const r=()=>hash(1000+n++);const add=(x,h,sl,e,k,t)=>{if(n>9000)return;const V0=5.2; // km per second on screen
  if(k==0){const L=(e>8?1.0:.8)+r()*1.6,h1=Math.max(3,h-L);TR.push({x0:x,h0:h,x1:x+sl*(h-h1),h1,t0:t,t1:t+(h-h1)/V0,k:0,e});if(e>1.6&&h1>4){const m=3+Math.floor(r()*3);for(let i=0;i<m;i++){const s=sl+(r()-.5)*.42/Math.sqrt(Math.max(1,e*.16));const y=r();add(x+sl*(h-h1),h1,s,e*(.12+.4*r()),y<.45?0:y<.82?1:2,t+(h-h1)/V0)}}}
  else if(k==1){TR.push({x0:x,h0:h,x1:x+sl*h,h1:0,t0:t,t1:t+h/V0,k:1,e})}
  else{const L=1.4+r()*3.2,h1=Math.max(2,h-L);TR.push({x0:x,h0:h,x1:x+sl*(h-h1),h1,t0:t,t1:t+(h-h1)/V0,k:2,e});if(e>1.2)for(let i=0;i<3;i++)add(x+sl*(h-h1),h1,sl+(r()-.5)*.3,e*.35,2,t+(h-h1)/V0)}};
 for(let i=0;i<5;i++)add(-1.2,15,(r()-.5)*.22,18,i<4?0:1,0);for(let i=0;i<4;i++)add(-1.2,15,(r()-.5)*.35,7,1,0)}
function shower(t,t0,x=0,fade=1){const d=t-t0;const X=v=>wx(v+x),c=[[255,120,150],AM,CY];if(d<0&&d>-.7){const u=1+d/.7;const y=lerp(-200,wy(15),u);P.glow([[X(-1.2)-(wy(15)-y)*.1-0,y-260],[X(-1.2)-(wy(15)-y)*.1+0,y]],3,WH,1,{tail:1})}
 if(d<0)return;P.dot(X(-1.2),wy(15),8+20*Math.exp(-d*3),WH,.9*Math.exp(-d*.9));
 for(const s of TR){if(d<s.t0)continue;const u=lin(s.t0,s.t1,d);const a0=s.k==1?.62:.5*Math.exp(-Math.max(0,d-s.t1)*1.1),w=s.k==1?1.7:1.1;const p=[X(s.x0),wy(s.h0)],e=[X(lerp(s.x0,s.x1,u)),wy(lerp(s.h0,s.h1,u))];P.glow([p,e],w,c[s.k],a0*fade);if(u<1)P.dot(e[0],e[1],s.k==1?3.4:2.2,c[s.k],.9*fade)}}
function sShower(t){const b=a_('b1',1);wide(t);ruler(ss(24.8,25.6,t));shower(t,b+3.35);
 const y=wy(15);P.text('about 15 km up',wx(-1.2)-70,y+10,{size:30,al:'right',a:win(t,b+3.5,32,.4,.4)});P.text('muons',wx(2.6)+30,wy(3.4),{size:44,f:'FR',it:1,c:[255,206,140],a:win(t,b+5.6,32,.5,.4)});}
function sLife(t){night();dust(t,80,.35);const a0=a_('b2'),d0=a_('b2',2)+.35;const x=960,y=470;const D=t-d0;const lab=win(t,a0+.1,d0+.1,.6,.3);
 const f=lin(a_('b2',1)+.3,d0,t);
 if(D<0){const s=1+.06*Math.sin(t*5);P.dot(x,y,58*s,AM,1);P.dot(x,y,24*s,WH,.9);g.save();g.lineWidth=5;g.strokeStyle=rgba(CR,.16*lab);g.beginPath();g.arc(x,y,190,0,7);g.stroke();g.strokeStyle=rgba(AM,.95*lab);g.lineCap='round';g.beginPath();g.arc(x,y,190,-Math.PI/2,-Math.PI/2+f*6.2832);g.stroke();g.restore()}
 else{const u=1-Math.exp(-D*2.2);P.dot(x,y,70+160*u,AM,Math.exp(-D*4));const arc=[];for(let i=0;i<=40;i++){const s=i/40*u;arc.push([x+s*760,y-s*150+s*s*330])}P.glow(arc,3,CY,.9);P.dot(arc[40][0],arc[40][1],11,CY,1);
  for(const[dx,dy]of[[-640,-250],[-560,300]]){P.line([[x,y],[x+dx*u,y+dy*u]],2.4,CR,.5,[4,14]);P.dot(x+dx*u,y+dy*u,5,CR,.7)}
  const l=ss(.25,.7,D);P.text('electron',arc[40][0]+34,arc[40][1]+10,{size:30,a:l,c:[190,232,255]});P.text('two neutrinos',x-900+40*u,y+16,{size:30,a:l*.85})}
 P.text('a muon: like an electron, but 207 times heavier',960,150,{size:32,al:'center',a:win(t,a0+.2,a_('b2',1)+.2,.5,.4)});
 const n=win(t,a_('b2',1)+.2,40,.5,.5);P.text((2.2*f).toFixed(1)+' millionths of a second',960,800,{size:66,f:'FR',al:'center',a:n});P.text('average life of a muon at rest',960,856,{size:29,al:'center',a:n*.8});}
function sColumn(t){wide(t);ruler(1);const t0=a_('b3')+.4,x=wx(-3.2),y0=wy(15);const k=lin(t0,z_('b3')-1.6,t),y1=wy(15-.66*k),dead=ss(z_('b3')-1.6,z_('b3')-1.0,t);
 const fl=1-ss(a_('b4')-.1,a_('b4')+.4,t);P.glow([[x,y0],[x,y1]],2.4,AM,.8*fl);P.dot(x,y1,9+16*win(dead,.0,1,.4,.6),AM,(1-dead*.96)*fl);
 const l=ss(z_('b3')-2.2,z_('b3')-1.7,t)*fl;P.line([[x+26,y0],[x+38,y0],[x+38,wy(14.34)],[x+26,wy(14.34)]],2.5,AM,l);P.text('660 m',x+58,(y0+wy(14.34))/2+15,{size:44,f:'FR',a:l,c:[255,206,140]});
 const k2=ss(a_('b3',1),a_('b3',1)+1.3,t);P.line([[x-40,y0],[x-40,lerp(y0,wy(0),k2)]],2.5,CR,.8*k2*fl);P.line([[x-54,wy(0)],[x-26,wy(0)]],2.5,CR,ss(.9,1,k2)*fl);P.text('15,000 m',x-64,wy(7.6),{size:58,f:'FR',al:'right',a:k2*fl});
 const s0=a_('b4')-.1;if(t>s0){for(let i=0;i<1500;i++){const b=s0+hash(i*3+5)*4.4,d=t-b;if(d<0)continue;const L=-.66*Math.log(1-hash(i*3+6)),v=2.6,z=d*v,X=wx(-11+19.6*hash(i*3+7)),pw=ss(s0,s0+.6,t);if(z<L){P.glow([[X,wy(Math.min(15,15-z+.35))],[X,wy(15-z)]],1.1,AM,.5*pw,{tail:1});P.dot(X,wy(15-z),2.4,AM,.9*pw)}else{const q=(z-L)/v;if(q<.5)P.dot(X,wy(15-L),2+7*q,ST,.65*(1-q/.5)*pw)}}
  const a=ss(a_('b4')+.7,a_('b4')+1.3,t);P.text('fewer than 1 in 1,000,000,000',930,650,{size:70,f:'FR',al:'center',a});P.text('should reach the ground, by ordinary rules',930,706,{size:31,al:'center',a:a*.9})}}
function sFly(t){const k=lin(54.2,66.5,t),an=lerp(-.55,.32,k),r=lerp(9.4,6.6,ss(-.3,1.3,k));setCam(cam,[Math.sin(an)*r,lerp(2.55,2.75,k),Math.cos(an)*r],[0,1.55,0],33);TU.fd.value=.03;gl(TS,cam);
 const s=pr(V(0,1.925,0),cam),a=ss(a_('m1',1)-.1,a_('m1',1)+.6,t)*(1-ss(66,66.4,t));P.line([[s[0],s[1]-8],[s[0],s[1]-92]],2.5,CR,.9*a);P.text('Mount Washington',s[0],s[1]-146,{size:58,f:'FR',al:'center',a});P.text('summit, 1,917 m',s[0],s[1]-106,{size:29,al:'center',a:a*.9});
 const n=win(t,a_('m1')+1.3,a_('m1',1)-.1,.5,.4);P.text('David Frisch  ·  James Smith',120,900,{size:46,f:'FR',a:n});P.text('American Journal of Physics, 1963',122,948,{size:28,a:n*.85});}
// race view
const RV={x0:1130,x1:1690};
const raceCam=(vs=1,oy=0,sh=[-400,0],dim=1)=>{setCam(cam,[0,1.45,16.5],[0,1.20,0],10.9,sh);TU.fd.value=.03;TU.dim.value=dim;TER.scale.y=vs;TER.position.y=oy};
const rY=km=>pr(V(0,km,0),cam)[1];
const N=563,DOT=[...Array(N).keys()].map(i=>{const c=i%31,r=Math.floor(i/31);return{x:(c+.5)/31+(hash(i*3)-.5)*.026,y:r/18+(hash(i*3+1)-.5)*.05,o:hash(i*3+2)}});
const ord=[...Array(N).keys()].sort((a,b)=>hash(a+4000)-hash(b+4000)),rank=[];ord.forEach((v,i)=>rank[v]=i);
const die=(i,tau)=>-tau*Math.log(1-(rank[i]+.5)/N);
const TEFF=-FL/Math.log(408/563);
function pack(f,al,tau,col,o={}){const y0=rY(1.907),y1=rY(0),n0=o.n===undefined?N:o.n;let alive=0;for(let i=0;i<N;i++){if(rank[i]>=n0*1.001&&o.n!==undefined)continue;const d=die(i,tau),lt=f*FL,y=lerp(y0,y1,f),x=lerp(RV.x0,RV.x1,DOT[i].x),yy=y-10-DOT[i].y*128;if(d>lt){alive++;P.dot(x,yy,2.7,col,al*.85);if(f>0&&f<1)P.glow([[x,yy-26],[x,yy]],1.1,col,.3*al,{tail:1})}else{const yd=lerp(y0,y1,d/FL)-10-DOT[i].y*128,q=(lt-d)/.55;if(q<1&&f>0)P.dot(x,yd,3+5*q,col,.55*(1-q)*al)}}return alive}
function detector(x,y,a){if(a<.01)return;g.save();g.globalAlpha*=a;for(let i=0;i<3;i++){const r=g.createLinearGradient(x-70,0,x+70,0);r.addColorStop(0,'#3a4256');r.addColorStop(.4,'#8390aa');r.addColorStop(1,'#2c3346');g.fillStyle=r;g.fillRect(x-70,y-86+i*15,140,13)}const r=g.createLinearGradient(x-34,0,x+34,0);r.addColorStop(0,'#2a6d8c');r.addColorStop(.45,'#a6ecff');r.addColorStop(1,'#24607c');g.fillStyle=r;g.beginPath();g.roundRect(x-34,y-38,68,38,5);g.fill();g.restore();P.dot(x,y-19,14,CY,.4*a)}
function raceBase(t,a=1){const y0=rY(1.907),y1=rY(0);g.save();const r=g.createLinearGradient(0,y1-6,0,H);r.addColorStop(0,'rgba(8,22,44,.96)');r.addColorStop(1,'rgba(4,9,22,1)');g.fillStyle=r;g.fillRect(0,y1,W,H-y1);g.restore();P.line([[0,y1],[W,y1]],2.5,CY,.55);const X=1010;P.line([[X,y0],[X,y1]],2.5,CR,.75*a);P.line([[X-14,y0],[X+14,y0]],2.5,CR,.9*a);P.line([[X-14,y1],[X+14,y1]],2.5,CR,.9*a);
 P.text('mountain lab',X-34,y0+10,{size:28,al:'right',a});P.text('sea-level lab',X-34,y1-14,{size:28,al:'right',a});P.text('1,907 m',X-28,(y0+y1)/2,{size:44,f:'FR',al:'right',a})}
function clockTxt(t,f,a,c=CR){P.panel(1450-300,H-108,540,82,a,20,.5);P.text((f*FL).toFixed(1)+' millionths of a second',1420,H-54,{size:36,al:'center',a,c,w:500})}
function sRace0(t){raceCam();gl(TS,cam);const a=ss(a_('m1',2)-.2,a_('m1',2)+.5,t);raceBase(t,a);}
function sRace(t){raceCam();gl(TS,cam);raceBase(t,1-ss(a_('m7')-.2,a_('m7')+.2,t));const y0=rY(1.907),y1=rY(0);
 const f0=a_('m4')+2.3,f1=z_('m4',1)+.15,g0=z_('m5')-.9,g1=a_('m6')-.05;const m31=a_('m3',1);
 const DX=1790,mv=ss(a_('m5')+.1,a_('m5')+2.3,t);
 const cnt=t<m31?0:N*lin(m31+.1,z_('m3',1)-.2,t);
 detector(DX,lerp(y0,y1,mv)-2,ss(a_('m3'),a_('m3')+.7,t));
 if(t<f0){pack(0,1,TAU,AM,{n:Math.max(cnt,t>a_('m3')+.4?60*lin(a_('m3')+.4,m31,t):0)});const a=ss(m31,m31+.4,t);P.text(fmt(cnt),RV.x0+280,y0-186,{size:80,f:'FR',al:'center',a});P.text('muons per hour',RV.x0+280,y0-152,{size:27,al:'center',a:a*.9});
  P.text('99.5% of light speed',1420,y1+62,{size:36,al:'center',a:win(t,a_('m3')+1.6,a_('m4')+.5,.5,.5)})}
 else if(t<a_('m5')+.8){const f=lin(f0,f1,t),fd=1-ss(a_('m5')+.1,a_('m5')+.7,t),fl=fd*(1-ss(a_('m4',2)+.1,a_('m4',2)+.6,t));for(let k=1;k<=4;k++){const fr=k*TAU*Math.LN2/FL,a=ss(fr,fr+.05,f)*fd,y=lerp(y0,y1,fr);P.line([[RV.x0-30,y],[RV.x1+30,y]],2,CR,.6*a/Math.max(fd,.01)*fl,[6,10]);P.text(['half','a quarter','an eighth','a sixteenth'][k-1]+' left',RV.x0+280,y-10,{size:28,al:'center',a:a*fl,c:[215,226,255]})}
  pack(f,fd,TAU,ST);clockTxt(t,f,fd);const a=ss(a_('m4',2)+.6,a_('m4',2)+1.2,t);
  P.text('about 30 expected',RV.x0+280,y1-176,{size:58,f:'FR',al:'center',a:a*fd,c:[205,220,255]})}
 else{const f=lin(g0,g1,t),n=t<a_('m6')+.25?408*Math.pow(lin(g1-.3,a_('m6')+.25,t),.7):408;const out=1-ss(a_('m7')-.1,a_('m7')+.4,t);
  pack(f,ss(a_('m5')+.8,a_('m5')+1.4,t),TEFF,AM);clockTxt(t,f,ss(g0-.5,g0,t)*out);
  const a=ss(g1-.3,g1,t);P.text(fmt(n),RV.x0+280,y1-262,{size:150,f:'FR',al:'center',a:a,c:[255,214,150]});P.text('counted every hour, on average',RV.x0+280,y1-212,{size:30,al:'center',a:a});
  const e=ss(a_('m6')+1.4,a_('m6')+2,t);P.text('expected without time dilation: about 30',RV.x0+280,y1-172,{size:26,al:'center',a:e,c:[190,206,240]});
  const p=ss(a_('m7')-.1,a_('m7')+.6,t);if(p>0){g.save();g.globalAlpha*=p;P.panel(70,150,850,690,1,30,.80);const u=ss(a_('m7')+.4,z_('m7')-.2,t),u2=u;P.dial(290,430,150,.9*u,CR,1,{});P.dial(700,430,150,.9*u/8.9,AM,1,{});
   P.text('clocks on the ground',290,650,{size:29,al:'center'});P.text((FL*u).toFixed(1),290,238,{size:66,f:'FR',al:'center'});P.text('the falling crowd',700,650,{size:29,al:'center',c:[255,206,140]});P.text((FL*u/8.9).toFixed(1),700,238,{size:66,f:'FR',al:'center',c:[255,206,140]});P.text('millionths of a second',495,708,{size:26,al:'center',a:.75});
   P.text('almost 9 times slower',495,790,{size:52,f:'FR',al:'center',a:ss(a_('m7',2)+1.5,a_('m7',2)+2.2,t),c:[255,214,150]});g.restore()}}
}
const CN=512,crk=[...Array(CN).keys()].sort((a,b)=>hash(a+9000)-hash(b+9000)),crr=[];crk.forEach((v,i)=>crr[v]=i);
function sCrowd(t){night();dust(t,60,.3);const t1=a_('m2',1);
 // three single muons, three different lifetimes
 const sg=win(t,a_('m2')-.1,t1+.1,.4,.35);[[.62,2.35],[.8,1.15],[1,3.2]].forEach(([_,L],i)=>{const x=560+400*i,b=a_('m2')+.1,d=t-b-L;const y=500;if(d<0)P.dot(x,y,36,AM,sg);else P.dot(x,y,36+60*d,AM,sg*Math.exp(-d*5));P.line([[x-90,y+120],[x-90+180*clamp((t-b)/3.6),y+120]],3,d<0?AM:ST,sg*(d<0?.8:0));P.line([[x-90,y+120],[x-90+180*L/3.6,y+120]],3,AM,sg*(d>=0?.5:0));P.text('gone',x-90+180*L/3.6,y+160,{size:26,al:'center',a:sg*ss(0,.2,d)*.8})});
 const a=ss(t1,t1+.6,t);if(a<=0)return;const r0=t1+1.0,sp=1.7,mu=Math.max(0,t-r0)/sp*1.523,m=Math.min(mu,1.523*3.0);let al=0;const cx=560,cy=540;
 for(let i=0;i<CN;i++){const rr=Math.sqrt((i+.5)/CN)*360,th=i*2.39996,x=cx+rr*Math.cos(th),y=cy+rr*Math.sin(th);const L=-TAU*Math.log(1-(crr[i]+.5)/CN),d=m-L;if(d<0){al++;P.dot(x,y,5.2,AM,a)}else if(d<.35)P.dot(x,y,5+22*d,AM,a*(1-d/.35));else P.dot(x,y,2,ST,.22*a)}
 const X=1120,Y=770,ww=640,hh=470,px=u=>X+u/(1.523*3.3)*ww,py=n=>Y-n/CN*hh;P.line([[X,Y-hh-20],[X,Y],[X+ww,Y]],2.5,CR,.55*a);
 const pts=[];for(let u=0;u<=m+.001;u+=.03)pts.push([px(u),py(CN*Math.exp(-u/TAU))]);P.glow(pts,4,AM,a);if(pts.length)P.dot(...pts[pts.length-1],8,AM,a);
 for(let k=1;k<=3;k++){const u=k*1.523,b=ss(u-.02,u+.12,mu)*a;P.line([[px(u),Y],[px(u),py(CN/2**k)]],2,CR,.45*b,[5,9]);P.text(['1.5','3.0','4.6'][k-1],px(u),Y+42,{size:28,al:'center',a:b});P.text(['half left','a quarter','an eighth'][k-1],px(u)+16,py(CN/2**k)-16,{size:28,a:b,c:[255,214,150]})}
 P.text('millionths of a second',X+ww,Y+88,{size:26,al:'right',a:a*.75});P.text('muons still alive',X+18,Y-hh-22,{size:26,a:a*.75});}
// light clock
function lclock(x,y,d,h,u,a=1,o={}){const w=Math.max(6,d*.05),g1=(X,s)=>{const r=g.createLinearGradient(X,0,X+w*s,0);r.addColorStop(0,'#eef6ff');r.addColorStop(1,'#56658c');g.fillStyle=r;g.beginPath();g.roundRect(s>0?X:X-w,y-h/2,w,h,3);g.fill()};g.save();g.globalAlpha*=a;g1(x+d/2,1);g1(x-d/2,-1);g.restore();
 const m=((u%2)+2)%2,s=m<1?m:2-m;const px=x-d/2+4+(d-8)*s;const n=Math.round(u),fl=Math.exp(-Math.abs(u-n)*14);if(n>0||u>.0){const X=n%2?x+d/2:x-d/2;P.dot(X,y,(o.r||10)*1.8*fl,CY,fl*a)}
 if(!o.nt){const s2=Math.max(0,.22);const dir=m<1?1:-1,x2=clamp(px-dir*d*s2,x-d/2,x+d/2);P.glow([[x2,y],[px,y]],(o.r||10)*.3,CY,a,{tail:1})}P.dot(px,y,o.r||10,CY,a);return px}
function sClock1(t){night();dust(t,60,.3);const t1=a_('w1',1),f=a_('w1',3);const z=ss(f-.3,f+1.0,t),fall=Math.max(0,t-f-.1);
 rainUp(t-f,900*ss(0,2,fall),ss(.2,1.2,fall),0,60);const d=lerp(620,210,z),x=lerp(960,1080,z),y=500;const a=ss(t1,t1+.6,t);const u=Math.max(0,t-t1-.7)/lerp(.62,.62,z);
 lclock(x,y,d,lerp(330,130,z),u,a,{r:lerp(15,10,z)});P.text('tick '+Math.floor(u),x,y+lerp(330,130,z)/2+80,{size:40,f:'FR',al:'center',a:a*ss(.8,1,u)*(1-z)});
 P.dot(720,y,26,AM,z);P.text('muon',720,y+100,{size:34,f:'FR',it:1,al:'center',a:z,c:[255,206,140]});P.text('light clock',1080,y+130,{size:30,al:'center',a:z});
 P.text('?',960,560,{size:220,f:'FR',al:'center',a:0});P.text('Why would speed slow down time?',960,540,{size:74,f:'FR',al:'center',a:win(t,a_('w1')-.2,t1+.1,.4,.35)});}
function sRule(t){night();const a0=a_('w2'),a1=a_('w2',1);dust(t,50,.3);const a=ss(a1-.2,a1+.5,t);
 const Y=[400,640],lab=['measured by you','measured by the muon'],c=[CR,AM];for(let i=0;i<2;i++){const k=((t-a0)*.75)%1.25,x=lerp(480,1480,k);P.line([[480,Y[i]],[1480,Y[i]]],2,CR,.22);for(let j=0;j<=10;j++)P.line([[480+j*100,Y[i]-9],[480+j*100,Y[i]+9]],2,CR,.3);if(k<=1){P.glow([[Math.max(480,x-240),Y[i]],[x,Y[i]]],4,CY,1,{tail:1});P.dot(x,Y[i],13,CY,1)}
  P.text(lab[i],430,Y[i]+10,{size:29,al:'right',a:ss(a0+.1,a0+.7,t),c:c[i]});P.text('299,792 km/s',1530,Y[i]+13,{size:38,f:'FR',a})}
 P.text('Light: one speed, for everyone',960,240,{size:66,f:'FR',al:'center',a})}
function sBudget(t){night();dust(t,40,.25);const s0=a_('w3',1),s1=a_('w3',2);const ox=720,oy=210,L=690;const sw=ss(s0+.2,z_('w3',1)-.5,t),be=.9952*sw,ac=Math.sqrt(1-be*be);const a=ss(a_('w3')-.2,a_('w3')+.4,t);
 g.save();g.strokeStyle=rgba(CR,.22*a);g.lineWidth=2;g.setLineDash([6,10]);g.beginPath();g.arc(ox,oy,L,0,Math.PI/2);g.stroke();g.restore();
 const ex=ox+L*ac,ey=oy+L*be;P.line([[ox,oy],[ox,ey]],7,AM,.95*ss(.02,.1,be));const hi=ss(s1,s1+.7,t);P.line([[ox,ey],[ex,ey]],6+6*hi,lerp(0,1,hi)>.5?WH:CY,(.35+.65*hi)*ss(.02,.1,be));
 P.glow([[ox,oy],[ex,ey]],5,CY,a);P.dot(ex,ey,15,CY,a);const an=Math.atan2(be,ac);
 const lx=ox+L*.55*Math.cos(an),ly=oy+L*.55*Math.sin(an);P.text('the light’s full speed',lx+Math.sin(an)*42,ly-Math.cos(an)*42+10*sw,{size:36,a:a,c:[190,232,255]});
 const v=ss(.1,.3,be);P.text('going down, to keep',ox-36,oy+330,{size:32,al:'right',a:v,c:[255,206,140]});P.text('up with the muon',ox-36,oy+372,{size:32,al:'right',a:v,c:[255,206,140]});P.text((be*100).toFixed(be>.985?1:0)+'%',ox-36,oy+280,{size:84,f:'FR',al:'right',a:v,c:[255,214,150]});
 P.text('one tenth',ox+L*.098+50,oy+L+16,{size:84,f:'FR',a:hi});P.text('left for going across',ox+L*.098+54,oy+L+62,{size:32,a:hi*.9});
 P.text('drawn to scale',1860,1040,{size:26,al:'right',a:.6*a})}
function sTicks(t){night();const a0=a_('w4')-.15,dur=2.35;const u=(t-a0)/dur;const d=88,x1=560,x2=1330,top=110,FA=d*10.2;const uu=clamp(u,0,1.0);rainUp(t,0,0);dust(t,40,.25);
 // left clock: at rest on the ground. right clock: falls 10.2 widths per crossing
 lclock(x1,540,d,120,u*10.2,1,{r:9});P.text('clock at rest',x1,700,{size:31,al:'center'});P.text(String(Math.min(10,Math.floor(clamp(u,0,1.01)*10.2))),x1,390,{size:110,f:'FR',al:'center',c:[190,232,255]});P.text('ticks',x1,430,{size:28,al:'center',a:.8});
 const y=top+FA*uu;for(let k=0;k<1;k++)P.glow([[x2-d/2+4,top],[x2-d/2+4+(d-8)*uu,y]],3.2,CY,.9);lclock(x2,y,d,120,uu,1,{r:9,nt:1});P.dot(x2-190,y,16,AM,1);P.text('falling clock',x2+130,520,{size:31});P.text(u>=1?'1':'0',x2+130,390,{size:110,f:'FR',c:[190,232,255]});P.text(u>=1?'tick':'ticks',x2+(u>=1?190:210),390,{size:28,a:.8});{const a=ss(a0-.1,a0+.35,t);P.text('Ten times, at summit speed.',x1,850,{size:32,al:'center',a});P.text('Air slows the muons as they fall,',x1,896,{size:30,al:'center',a:a*.85});P.text('so their average was almost nine.',x1,936,{size:30,al:'center',a:a*.85})}P.text('drawn to scale',1860,1040,{size:26,al:'right',a:.6})}
function sStep(t){night();const s1=a_('w5',1),s2=a_('w5',2);rainUp(t,1000,.8,7,60);const x1=690,x2=1230,y=470,b0=a_('w5')-.3;const w=.16;const bad=ss(s1+.1,s1+.7,t)*(1-ss(s2-.3,s2+.3,t));
 const f=(t-b0)*w;const dv=Math.max(0,Math.min(t,s2-.3)-s1-.1)*.42;const f2=f+dv*(1-ss(s2-.3,s2+.3,t));P.dial(x1,y,190,f%1,CY,1,{hand:1});P.dial(x2,y,190,f2%1,bad>.5?RD:AM,1,{hand:1});P.text('light clock',x1,y+262,{size:34,al:'center',c:[190,232,255]});P.text('the muon’s own clock',x2,y+262,{size:34,al:'center',c:[255,206,140]});
 P.text('=',960,y+30,{size:100,f:'FR',al:'center',a:1-bad});P.text('≠',960,y+30,{size:100,f:'FR',al:'center',a:bad,c:RD});
 P.text('“So I must be the one moving”',960,880,{size:50,f:'FR',it:1,al:'center',a:win(t,s1+4.3,s2-.05,.5,.3),c:[255,190,170]});P.text('No clock can reveal steady motion',960,880,{size:54,f:'FR',al:'center',a:ss(s2,s2+.5,t)})}
// muon's view
function sRide(t){grad([[0,'#0a1230'],[.6,'#2a2c55'],[1,'#7a4a55']]);const s=t-a_('r1');rainUp(t,2600,.9,3,90);dust(t,60,.5,-900,40);const p=ss(a_('r1',1),a_('r1',1)+1,t);const x=lerp(960,760,p),y=500;P.dot(x,y,lerp(30,46,p),AM,1);P.dot(x,y,20,WH,.8);
 const d=ss(a_('r1',2),a_('r1',2)+.6,t);P.dial(1230,y,150,((t-a_('r1',2))*.12)%1,AM,d,{hand:1});P.text('its own clock: perfectly normal',1230,y+215,{size:32,al:'center',a:d});P.text('average life: 2.2 millionths of a second',1230,y+262,{size:30,al:'center',a:win(t,a_('r1',3)+3.2,999,.6),c:[255,206,140]});
 P.text('But wait.',960,300,{size:92,f:'FR',al:'center',a:win(t,a_('r1')-.15,a_('r1',1)+.2,.25,.4)})}
const SQ=1/8.8;
function bracket(x,ya,yb,a,s,c=CR){P.line([[x,ya],[x,yb]],3,c,.9*a);P.line([[x-14,ya],[x+14,ya]],3,c,.9*a);P.line([[x-14,yb],[x+14,yb]],3,c,.9*a);P.text(s,x-34,(ya+yb)/2+18,{size:58,f:'FR',al:'right',a,c})}
function seaFill(){const y=pr(V(0,TER.position.y,0),cam)[1];g.fillStyle='rgba(8,20,42,.97)';g.fillRect(0,y,W,H);P.line([[0,y],[W,y]],2.5,CY,.55);return y}
const RP=()=>{raceCam();return(rY(0)-rY(1))};
function sView(t){const m0=a_('r2',1),sq0=a_('r2',2)+.1,sq1=z_('r2',2)+.3;const k=ss(sq0,sq1,t),vs=lerp(1,SQ,k);
 const go=a_('r3',1)-.7,e=z_('r3',1)+.5,my=300,PX=RP(),h=1.907*vs*PX;const app=ss(m0+.6,sq0+.2,t),gap=lerp(250,70,app),pass=lin(go,e,t);
 let base=my+gap+h-pass*(gap+h);if(t<m0+.3)base=lerp(945,base,ss(m0-1.2,m0+.3,t));
 raceCam(vs,0);const b0=rY(0);raceCam(vs,0,[-400,base-b0]);const mv=ss(m0,m0+1.2,t);gl(TS,cam);const y1=rY(0),y0=rY(1.907*vs/TER.scale.y*1);sea(0,W,y1);rainUp(t,2400,.75*mv,11,70);
 const yt=y1-h;P.dot(1410,my,24,AM,mv);P.dot(1410,my,10,WH,.8*mv);P.text('muon, standing still',1470,my+10,{size:30,a:win(t,m0+.6,sq0+1,.5,.5),c:[255,206,140]});
 for(let i=0;i<5;i++){const x=1200+i*105,ph=(t*1.6+i*.13)%1;P.line([[x-16,y1+90-40*ph],[x,y1+70-40*ph],[x+16,y1+90-40*ph]],4,CY,.8*mv*Math.sin(ph*Math.PI))}
 const m=1907*vs,ba=1-ss(go-.1,go+.4,t),gh=ss(sq0,sq0+.5,t)*ba;const X=1010;P.line([[X-0,yt],[X-0,yt+1.907*PX]],2.5,ST,.8*gh,[7,11]);P.line([[X-14,yt+1.907*PX],[X+14,yt+1.907*PX]],2.5,ST,.8*gh);P.text('1,907 m, measured by us',X-34,yt+560,{size:32,al:'right',a:gh,c:[190,206,240]});
 const gc=k>.99?[255,214,150]:CR;P.line([[X,yt],[X,y1]],5,gc,.95*ba);P.line([[X-16,yt],[X+16,yt]],4,gc,.95*ba);P.line([[X-16,y1],[X+16,y1]],4,gc,.95*ba);
 P.text(k<.01?'1,907 m':k<.995?fmt(m)+' m':'about 220 m',X-34,lerp((yt+y1)/2+20,y1+72,k),{size:64,f:'FR',al:'right',a:ba,c:gc});P.text('measured by the muon',X-34,y1+118,{size:32,al:'right',a:ba*ss(sq1-.2,sq1+.3,t),c:[255,206,140]});
 const c=ss(go-.1,go+.5,t);P.dial(1410,700,120,.72/2.2*pass,AM,c);P.text('0.7 of its average 2.2 used',1410,880,{size:32,al:'center',a:c*ss(.5,.9,pass)});}
function sea(x0,x1,y){g.save();g.beginPath();g.rect(x0,y,x1-x0,H);g.clip();const r=g.createLinearGradient(0,y,0,y+700);r.addColorStop(0,'rgba(12,30,58,1)');r.addColorStop(1,'rgba(4,8,20,1)');g.fillStyle=r;g.fillRect(x0,y,x1-x0,H);g.restore();P.line([[x0,y],[x1,y]],2.5,CY,.6)}
function sSplit(t){const t0=a_('r4')-.1,e=z_('r4',2)-.25,f=lin(t0+.9,e,t),cx=W/2,mx=770;
 raceCam(1,0,[-480,0]);gl(TS,cam,[480,960,0]);const veil=x=>{const r=g.createLinearGradient(0,0,0,230);r.addColorStop(0,'rgba(8,8,24,.9)');r.addColorStop(1,'rgba(8,8,24,0)');g.fillStyle=r;g.fillRect(x,0,960,230)};veil(0);const y0=rY(1.907),y1=rY(0);sea(0,960,y1);
 const my=lerp(y0,y1-14,f);P.glow([[mx,y0],[mx,my]],2.4,AM,.6);P.dot(mx,my,20,AM,1);P.dial(130,y1-120,82,.72/2.2*f,AM,1);
 const h=1.907*RP()*SQ,b=lerp(y0+h,y0+12,f);raceCam(SQ,0,[-480,0]);const b0=rY(0);raceCam(SQ,0,[-480,b-b0]);
 g.save();g.beginPath();g.rect(cx,0,cx,H);g.clip();gl(TS,cam,[480,960,960]);veil(960);sea(960,W,b);rainUp(t,2400,.6,21,60);P.dot(960+mx,y0,20,AM,1);P.dial(960+130,y1-120,82,.72/2.2*f,AM,1);g.restore();
 P.line([[cx,0],[cx,H]],4,CR,.8);const hl=ss(t0+.1,t0+.7,t),h2=ss(a_('r4',1)-.1,a_('r4',1)+.5,t);
 P.text('Seen from the ground',480,84,{size:29,al:'center',a:hl*.85});P.text('time was stretched',480,146,{size:56,f:'FR',al:'center',a:hl});P.text('Seen from the muon',1440,84,{size:29,al:'center',a:h2*.85});P.text('the mountain was squashed',1440,146,{size:56,f:'FR',al:'center',a:h2,c:[255,214,150]});
 const s3=ss(a_('r4',2)+.1,a_('r4',2)+.7,t);P.text('Either way, the muon’s clock has used 0.7 of its 2.2',960,1035,{size:34,al:'center',a:s3});}
function sEvery(t){grad([[0,'#0b1233'],[.5,'#2c2a55'],[.85,'#8a4d55'],[1,'#a55f4d']]);for(let i=0;i<120;i++)P.dot(hash(i)*W,hash(i+500)*560,.7+hash(i+7),WH,.35);
 {const k=1-ss(a_('e1',1)-.5,a_('e1',1)+.3,t),d=t-a_('e1');rainUp(t,1500,.7*k,31,50);P.dot(960,500,40+90*(1-k),AM,k);P.dot(960,500,18,WH,.8*k);P.text('muon',960,640,{size:46,f:'FR',it:1,al:'center',a:k*ss(-.3,.3,d),c:[255,206,140]})}
 P.text('Moving clocks run slow',960,190,{size:78,f:'FR',al:'center',a:ss(a_('e1',1)-.2,a_('e1',1)+.5,t)});
 const b=a_('e1',2)-.35,rows=[['plane',900,'91,000 years',b+.55],['car',100,'7 million years',b],['walking',5,'3 billion years',b+1.05]],Y=[400,620,850];
 const A=ss(a_('e1',1)+.8,a_('e1',1)+1.5,t);
 rows.forEach(([n,v,s,t1],i)=>{const y=Y[i],a=ss(t1-.5,t1,t),x=lerp([240,330,400][i],[760,560,440][i],lin(213,221.5,t));P.line([[130,y+52],[1790,y+52]],2,CR,.25*A);g.save();g.translate(x,y);g.globalAlpha*=A;g.fillStyle='#070b1a';g.strokeStyle='rgba(255,190,130,.75)';g.lineWidth=2.5;
  if(i==0){g.beginPath();g.moveTo(-150,-8);g.quadraticCurveTo(-140,14,-90,14);g.lineTo(110,14);g.quadraticCurveTo(160,10,160,0);g.quadraticCurveTo(140,-20,100,-22);g.lineTo(-105,-22);g.lineTo(-140,-66);g.lineTo(-165,-66);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(25,0);g.lineTo(-55,46);g.lineTo(-80,46);g.lineTo(-30,0);g.closePath();g.fill();g.stroke();for(let k=0;k<11;k++){g.fillStyle='rgba(255,214,150,.9)';g.fillRect(-80+k*16,-13,7,7)}}
  if(i==1){g.beginPath();g.moveTo(-110,40);g.lineTo(-112,8);g.quadraticCurveTo(-90,-2,-68,-4);g.quadraticCurveTo(-40,-36,-10,-36);g.lineTo(20,-36);g.quadraticCurveTo(44,-32,62,-4);g.quadraticCurveTo(106,2,112,18);g.lineTo(112,40);g.closePath();g.fill();g.stroke();for(const w of[-66,68]){g.beginPath();g.arc(w,40,18,0,7);g.fill();g.stroke()}g.fillStyle='rgba(255,214,150,.7)';g.beginPath();g.moveTo(-56,-6);g.quadraticCurveTo(-34,-28,-8,-28);g.lineTo(-8,-6);g.closePath();g.fill();g.beginPath();g.moveTo(0,-6);g.lineTo(0,-28);g.lineTo(18,-28);g.quadraticCurveTo(36,-24,48,-6);g.closePath();g.fill()}
  if(i==2){const p=t*5.2;g.lineCap='round';g.lineJoin='round';const limb=(col,w)=>{g.strokeStyle=col;g.lineWidth=w;for(const s of[0,Math.PI]){const q=Math.sin(p+s)*.5,kn=Math.max(0,Math.cos(p+s))*.7;const kx=Math.sin(q)*36,ky=2+Math.cos(q)*30;g.beginPath();g.moveTo(0,-4);g.lineTo(kx,ky-2);g.lineTo(kx+Math.sin(q-kn)*26,Math.min(50,ky+Math.cos(q-kn)*24));g.stroke();const r=-Math.sin(p+s)*.5;g.beginPath();g.moveTo(0,-46);g.lineTo(Math.sin(r)*24,-24);g.lineTo(Math.sin(r)*24+12,-6);g.stroke()}g.beginPath();g.moveTo(0,-48);g.lineTo(0,-6);g.stroke()};limb('rgba(255,190,130,.85)',17);limb('#070b1a',12);g.beginPath();g.arc(3,-76,14,0,7);g.fillStyle='#070b1a';g.fill();g.strokeStyle='rgba(255,190,130,.85)';g.lineWidth=2.5;g.stroke()}
  g.restore();P.text(s,1790,y+12,{size:62,f:'FR',al:'right',a:a,c:[255,214,150]});P.text(`${n}, ${v} km/h`,900,y+8,{size:30,a})});
 P.text('time for its clock to fall one second behind yours, from speed alone',1790,970,{size:28,al:'right',a:ss(b,b+.8,t)*.9});}
const hitT=()=>z_('e2')+.62;
function sEnd(t){const h=hitT(),e3=a_('e3'),e4=a_('e4');const up=ss(e3+1.4,e4+2.6,t);
 hand(t,[{t:h,u:.012,v:0,dx:.0,pre:.22,hold:9}],{dist:1.2,up:up*.55});
 const d=t-h;if(d>0&&up>0){} const a=ss(e4+2.9,e4+4,t)*(1-ss(DUR-1.1,DUR-.15,t));
 P.text('Moving clocks run slow.',960,470,{size:104,f:'FR',al:'center',a});P.text('Muon counts: D. H. Frisch and J. H. Smith, American Journal of Physics 31, 342 (1963)',960,560,{size:26,al:'center',a:a*.8});P.text('563 ± 10 per hour near the summit   ·   408 ± 9 per hour near sea level, 1,907 m below',960,600,{size:26,al:'center',a:a*.8})}
// ---------- edit ----------
const X=[[0,sTitle],[4.45,sHand1],[z_('h3',1)+1.1,sEarth],[a_('b1',1)+2.35,sShower],[a_('b2')-.35,sLife],[a_('b3')-.35,sColumn],[a_('b4',1)-.2,sHand2],[a_('m1')-.45,sFly],[a_('m1',2)-.35,sRace0],[a_('m2')-.4,sCrowd],[a_('m3')-.45,sRace],[a_('w1')-.5,sClock1],[a_('w2')-.35,sRule],[a_('w3')-.3,sBudget],[a_('w4')-.4,sTicks],[a_('w5')-.35,sStep],[a_('r1')-.4,sRide],[a_('r2')-.45,sView],[a_('r4')-.35,sSplit],[a_('e1')-.5,sEvery],[a_('e2')-.45,sEnd]];
window.SHOTS=X.map(([t,f])=>[f.name,t]);
const gr=document.createElement('canvas');gr.width=gr.height=256;{const c=gr.getContext('2d'),d=c.createImageData(256,256);for(let i=0;i<65536;i++){const v=hash(i+31)*255;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=11}c.putImageData(d,0,0)}
function shot(i,t,al){g.save();g.clearRect(0,0,W,H);TU.dim.value=1;TER.scale.y=1;TER.position.set(0,0,0);X[i][1](t);g.restore();main.globalAlpha=al;main.drawImage(lc,0,0)}
const XF=.4;
window.grab=t=>{t=Math.min(t,DUR-.001);let i=0;while(i+1<X.length&&t>=X[i+1][0])i++;main.setTransform(1,0,0,1,0,0);main.globalAlpha=1;main.fillStyle='#000';main.fillRect(0,0,W*S,H*S);
 const d=t-X[i][0];if(i>0&&d<XF){shot(i-1,t,1);shot(i,t,ss(0,XF,d))}else shot(i,t,1);
 main.globalAlpha=1;const v=main.createRadialGradient(W*S/2,H*S/2,H*S*.45,W*S/2,H*S/2,H*S*1.08);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,6,.5)');main.fillStyle=v;main.fillRect(0,0,W*S,H*S);
 const ox=Math.floor(hash(Math.round(t*30))*256),oy=Math.floor(hash(Math.round(t*30)+5)*256);for(let y=-oy;y<H*S;y+=256)for(let x=-ox;x<W*S;x+=256)main.drawImage(gr,x,y);
 const f=Math.max(1-ss(0,.7,t),ss(DUR-.9,DUR-.05,t));if(f>0){main.fillStyle=`rgba(0,0,0,${f})`;main.fillRect(0,0,W*S,H*S)}
 return cv.toDataURL('image/jpeg',.94)};
window.ready=true;
