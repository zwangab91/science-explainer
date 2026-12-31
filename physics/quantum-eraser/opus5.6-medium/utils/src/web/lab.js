import {T,V,env,Dots,hash,mix,clamp,ss,R} from './eng.js';
export const lab=new T.Scene();lab.background=new T.Color(.0035,.0045,.008);lab.environment=env;lab.environmentIntensity=.55;lab.fog=new T.FogExp2(new T.Color(.004,.005,.009),.0085);
const std=(c,r,m,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
const blk=std('#0e1014',.42,.55),steel=std('#b9bec6',.24,1),dark=std('#1c2027',.35,.8),brass=std('#c79a4a',.3,1);
const add=(g,m,x,y,z,o={})=>{const k=new T.Mesh(g,m);k.position.set(x,y,z);k.castShadow=!o.ns;k.receiveShadow=true;(o.p||lab).add(k);return k};
export const YB=4.2; // beam height
// table top with threaded holes
{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,256,256);
 for(let i=0;i<2;i++)for(let j=0;j<2;j++){const x=64+i*128,y=64+j*128;let q=g.createRadialGradient(x,y,8,x,y,17);q.addColorStop(0,'#000');q.addColorStop(.7,'#111');q.addColorStop(.8,'#fff');q.addColorStop(1,'#fff');g.fillStyle=q;g.beginPath();g.arc(x,y,17,0,7);g.fill()}
 const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(26,18);t.anisotropy=8;t.colorSpace=T.NoColorSpace;
 const m=std('#272c36',.55,.35,{map:t,envMapIntensity:.22});const top=add(new T.BoxGeometry(104,1.2,72,26,1,18),m,10,-.6,-2);top.castShadow=false}
const key=new T.SpotLight('#ffe9cf',5200,140,.62,.7,1.9);key.position.set(-14,46,22);key.target.position.set(8,0,-4);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.camera.near=20;key.shadow.camera.far=90;key.shadow.bias=-.0006;key.shadow.radius=4;lab.add(key,key.target);
const rim=new T.DirectionalLight('#6f95ff',.10);rim.position.set(30,18,-40);lab.add(rim);lab.add(new T.HemisphereLight('#a9c0ff','#2a2018',.55));export const lights={key,rim};
const cyl=(r,h,s=24)=>new T.CylinderGeometry(r,r,h,s);
export function post(x,z,h=YB-1.3){add(cyl(.75,.35),dark,x,.18,z);add(cyl(.36,1.7),dark,x,.95,z);add(cyl(.2,h),steel,x,h/2,z);add(cyl(.13,.5,12),brass,x+.5,1.4,z).rotation.z=Math.PI/2}
// ring mount, axis along dir (xz)
function ring(x,z,ax,az,r=1.15){post(x,z);const a=Math.atan2(ax,az),o=new T.Group();o.position.set(x,YB,z);o.rotation.y=a;lab.add(o);
 const s=new T.Shape();s.absarc(0,0,r+.32,0,Math.PI*2);const h=new T.Path();h.absarc(0,0,r,0,Math.PI*2);s.holes.push(h);const k=new T.Mesh(new T.ExtrudeGeometry(s,{depth:.36,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:2,curveSegments:36}),blk);k.position.z=-.18;k.castShadow=true;o.add(k);
 for(const q of[-1,1]){const b=new T.Mesh(cyl(.13,.6,12),brass);b.rotation.x=Math.PI/2;b.position.set(q*(r+.15),r*.75*q,-.45);o.add(b)}return o}
const glass=(c,o,k=.6)=>new T.MeshStandardMaterial({color:c,roughness:.04,metalness:.1,transparent:true,opacity:o,envMapIntensity:.55*k,side:2,depthWrite:false});
function mirror(P,I,O,half){ // P position, I incoming from point, O outgoing to point
 const a=V(P[0]-I[0],0,P[1]-I[1]).normalize(),b=V(O[0]-P[0],0,O[1]-P[1]).normalize(),n=b.clone().sub(a).normalize();
 const o=ring(P[0],P[1],n.x,n.z,1.3),d=new T.Mesh(cyl(1.3,half?.1:.3,48),half?glass('#9fc4ff',.22):std('#e8eef8',.03,1));d.rotation.x=Math.PI/2;o.add(d);d.renderOrder=3;return o}
// geometry of the light paths (x,z)
export const G={cr:[-9,0],pr:[-4.5,0],sc:[-4.5,-19],ws:[1.5,0],A:[9,-5.2],B:[9,5.2],MA:[17.5,-10.4],MB:[17.5,10.4],BS:[28,0],L:[13.2,-15.2],Rr:[13.2,15.2],E1:[34.8,6.74],E2:[34.8,-6.74]};
// laser
{const b=add(new T.BoxGeometry(13,3.4,4.2),std('#20262f',.32,.65),-29,YB,0);add(new T.BoxGeometry(13.1,.25,4.3),std('#3b4a66',.3,.8),-29,YB+1,0);for(const z of[-1.4,1.4])for(const x of[-34,-24])add(cyl(.3,2.6),steel,x,1.25,z);add(cyl(.55,1),steel,-22.2,YB,0).rotation.z=Math.PI/2}
// slits: plate normal along x
export const SL=.7;{post(-14.5,0);const s=new T.Shape();s.moveTo(-2.6,-2.1);s.lineTo(2.6,-2.1);s.lineTo(2.6,2.1);s.lineTo(-2.6,2.1);for(const z of[-SL,SL]){const h=new T.Path();h.moveTo(z-.17,-1.2);h.lineTo(z+.17,-1.2);h.lineTo(z+.17,1.2);h.lineTo(z-.17,1.2);h.closePath();s.holes.push(h)}
 const k=add(new T.ExtrudeGeometry(s,{depth:.16,bevelEnabled:false}),std('#3a3f49',.3,.9),-14.5,YB,0);k.rotation.y=Math.PI/2}
// crystal and prism
{post(-9,0,YB-1.35);add(new T.BoxGeometry(1.8,.25,4),blk,-9,YB-1.3,0);const m=glass('#4f7f9c',.24,1);const c=add(new T.BoxGeometry(1.1,2.3,3.3),m,-9,YB,0,{ns:1});c.renderOrder=3;const e=new T.LineSegments(new T.EdgesGeometry(c.geometry),new T.LineBasicMaterial({color:new T.Color(.45,.7,1).multiplyScalar(.7),transparent:true,opacity:.7}));e.position.copy(c.position);lab.add(e);
 post(-4.5,0,YB-1.6);const p=add(new T.BoxGeometry(3,3,3),glass('#5a6478',.16,1),-4.5,YB,0,{ns:1});p.renderOrder=3;const e2=new T.LineSegments(new T.EdgesGeometry(p.geometry),new T.LineBasicMaterial({color:new T.Color(.5,.6,.8).multiplyScalar(.5)}));e2.position.copy(p.position);lab.add(e2);add(new T.BoxGeometry(3.4,.25,3.4),blk,-4.5,YB-1.68,0);
 post(1.5,0,YB-1.3);const w=add(new T.CylinderGeometry(1.7,1.7,2.2,3),glass('#5a6478',.2,1),1.5,YB,0,{ns:1});w.rotation.y=-Math.PI/2;w.renderOrder=3;const e3=new T.LineSegments(new T.EdgesGeometry(w.geometry),e2.material);e3.position.copy(w.position);e3.rotation.copy(w.rotation);lab.add(e3);add(cyl(1.5,.2),blk,1.5,YB-1.26,0)}
mirror(G.A,G.ws,G.L,1);mirror(G.B,G.ws,G.Rr,1);mirror(G.MA,G.A,G.BS,0);mirror(G.MB,G.B,G.BS,0);
{const o=ring(G.BS[0],G.BS[1],0,1,1.5),d=new T.Mesh(cyl(1.5,.1,48),glass('#9fc4ff',.32));d.rotation.x=Math.PI/2;d.renderOrder=3;o.add(d)}
// detectors
export const COL={L:new T.Color(.16,.95,.62),R:new T.Color(.78,.36,1),E1:new T.Color(1,.58,.13),E2:new T.Color(.17,.52,1),w:new T.Color(1,.93,.84),ph:new T.Color(1,.80,.70),uv:new T.Color(.42,.22,1)};
export const det={};for(const[n,p,q,c]of[['L',G.L,G.A,COL.L],['Rr',G.Rr,G.B,COL.R],['E1',G.E1,G.BS,COL.E1],['E2',G.E2,G.BS,COL.E2]]){const o=new T.Group(),a=Math.atan2(q[0]-p[0],q[1]-p[1]);post(p[0],p[1],YB-1);o.position.set(p[0],YB,p[1]);o.rotation.y=a;lab.add(o);
 const mk=(g,m,z,rx=1)=>{const k=new T.Mesh(g,m);if(rx)k.rotation.x=Math.PI/2;k.position.z=z;k.castShadow=true;o.add(k);return k};mk(new T.BoxGeometry(2.6,2.6,3.2),blk,-1.6,0);mk(cyl(1,1.2,36),dark,.5);mk(cyl(.72,1.24,36),std('#05060a',.1,.4),.5);const lm=new T.MeshBasicMaterial({color:0});const rg=mk(new T.TorusGeometry(1.02,.13,12,48),lm,1.1,0);const lb=mk(new T.BoxGeometry(2.64,.16,2.4),lm,-1.6,0);lb.position.y=.7;det[n]={m:lm,c,p:V(p[0],YB,p[1])}}
export function lamp(n,k){det[n].m.color.copy(det[n].c).multiplyScalar(.10+2.6*k)}
// screen
export const SCR={o:V(G.sc[0],7.2,G.sc[1]),r:V(1,0,0),u:V(0,1,0),w:8.2,h:4.6};
{const f=std('#23272f',.3,.8),g=std('#0a0d13',.22,.1);add(new T.BoxGeometry(17.4,10.2,.3),g,SCR.o.x,7.2,SCR.o.z-.2);for(const s of[-1,1]){add(new T.BoxGeometry(17.9,.35,.7),f,SCR.o.x,7.2+s*5.2,SCR.o.z-.1);add(new T.BoxGeometry(.35,10.7,.7),f,SCR.o.x+s*8.85,7.2,SCR.o.z-.1);add(cyl(.3,3),steel,SCR.o.x+s*7,1.3,SCR.o.z-.2);add(cyl(1,.4),dark,SCR.o.x+s*7,.2,SCR.o.z-.2)}}
// background: racks with small lights
{const m=std('#0a0c11',.6,.4);for(let i=0;i<9;i++){const x=-58+i*15.5,z=-52-6*hash(i+4),h=16+10*hash(i);add(new T.BoxGeometry(12,h,6),m,x,h/2-9,z,{ns:1})}}
key.shadow.needsUpdate=true;
export const bk=[];for(let i=0;i<90;i++){const k=Math.floor(hash(i)*9),x=-58+k*15.5+(hash(i+200)-.5)*10,z=-52-6*hash(k+4)+3.4;bk.push([x,-6+hash(i+400)*20,z,.35+.5*hash(i+7),[COL.E2,COL.E1,COL.L,COL.w][Math.floor(hash(i+90)*4)],.10+.35*hash(i+31)**2,hash(i+77)*9])}
export const dl=new Dots(26000);lab.add(dl.mesh);
// beams: additive ribbons
export class Beams{constructor(sc,N=220){this.N=N;const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([0,-1,0,1,-1,0,1,1,0,0,1,0],3));g.setIndex([0,1,2,0,2,3]);const mk=(n,s)=>{const a=new T.InstancedBufferAttribute(new Float32Array(N*s),s);a.setUsage(T.DynamicDrawUsage);g.setAttribute(n,a);return a};this.a=mk('a',4);this.b=mk('b',4);this.c=mk('cc',4);
 const m=new T.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:T.AdditiveBlending,vertexShader:`attribute vec4 a,b,cc;varying vec2 v;varying vec4 c;void main(){vec4 p=modelViewMatrix*vec4(a.xyz,1.),q=modelViewMatrix*vec4(b.xyz,1.);vec4 m=mix(p,q,position.x);float w=mix(a.w,b.w,position.x);vec3 s=normalize(cross(q.xyz-p.xyz,m.xyz));m.xyz+=s*position.y*w;v=position.xy;c=cc;c.rgb*=min(a.w,b.w)/w;gl_Position=projectionMatrix*m;}`,fragmentShader:`varying vec2 v;varying vec4 c;void main(){float r=v.y*v.y;gl_FragColor=vec4(c.rgb*c.a*(exp(-r*5.)*.35+exp(-r*60.))*(1.-r),1.);}`});
 this.mesh=new T.Mesh(g,m);this.mesh.frustumCulled=false;this.mesh.renderOrder=8;sc.add(this.mesh);this.g=g;this.k=0}
 begin(){this.k=0}add(p,q,w0,w1,c,a){if(a<.002||this.k>=this.N)return;const k=this.k++;this.a.setXYZW(k,p.x,p.y,p.z,w0);this.b.setXYZW(k,q.x,q.y,q.z,w1);this.c.setXYZW(k,c.r,c.g,c.b,a)}end(){this.g.instanceCount=this.k;this.a.needsUpdate=this.b.needsUpdate=this.c.needsUpdate=true}}
export const bl=new Beams(lab);
export const pt=(p,y=YB)=>V(p[0],y,p[1]);
// polylines for each lane, s=-1 left(-z), +1 right
const off=(p,s)=>V(p[0],YB,p[1]+s*SL);
export const path={pump:s=>[off([-22,0],0),off([-14.5,0],s)],pre:s=>[off([-14.5,0],s),off(G.cr,s)],
 sig:s=>[off(G.cr,s),off([G.pr[0]+s*SL,0],s),V(SCR.o.x+0*s,YB,SCR.o.z)],
 idl:s=>[off(G.cr,s),off(G.ws,s),pt(s<0?G.A:G.B)],
 det:s=>[pt(s<0?G.A:G.B),pt(s<0?G.L:G.Rr)],
 mix:s=>[pt(s<0?G.A:G.B),pt(s<0?G.MA:G.MB),pt(G.BS)],out:n=>[pt(G.BS),pt(G[n])]};
export function along(P,k){let L=[],t=0;for(let i=1;i<P.length;i++){const d=P[i].distanceTo(P[i-1]);L.push(d);t+=d}let s=clamp(k)*t;for(let i=0;i<L.length;i++){if(s<=L[i]||i==L.length-1)return P[i].clone().lerp(P[i+1],clamp(s/L[i]));s-=L[i]}}
