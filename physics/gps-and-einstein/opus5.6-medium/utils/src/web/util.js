import {T,ss,lin,lerp,clamp,win,V,hash,rng,ctex,pixtex,fbm,noise,Streaks,Dots} from './kit.js';
export * from './kit.js';
const ld=new T.TextureLoader();const tx=(f,s=1)=>ld.loadAsync('/tex/'+f).then(t=>{t.colorSpace=s?T.SRGBColorSpace:T.NoColorSpace;t.anisotropy=8;t.wrapS=T.RepeatWrapping;return t});
export const [day,night,water,cloud,sky,ny]=await Promise.all([tx('earth-blue-marble.jpg'),tx('earth-night.jpg'),tx('earth-water.png',0),tx('clouds.png',0),tx('night-sky.png'),tx('ny.jpg')]);
const J=async f=>await(await fetch('/'+f)).json();export const alm=await J('alm.json'),wan=await J('wander.json');
export const NYKM=115.798;
// ---- real GPS orbits (almanac), Earth radius = 1
const GM=3.986004418e14,We=7.2921151467e-5,Rm=6378137,TOA=405504,c0=299792458;
export const col=h=>new T.Color(h);export const BL=col('#3f9dff'),GO=col('#ffb445'),RD=col('#ff5a45'),GR=col('#59f0a0'),WH=col('#ffffff');
export function sat(k,t,fixed=true){const [id,e,inc,Od,sA,O0,w,M0]=alm[k],a=sA*sA,n=Math.sqrt(GM/a**3),M=M0+n*t;let E=M;for(let i=0;i<8;i++)E-=(E-e*Math.sin(E)-M)/(1-e*Math.cos(E));
 const nu=Math.atan2(Math.sqrt(1-e*e)*Math.sin(E),Math.cos(E)-e),r=a*(1-e*Math.cos(E))/Rm,u=nu+w,Om=O0+(Od-(fixed?We:0))*t-We*TOA,x=r*Math.cos(u),y=r*Math.sin(u);
 const X=x*Math.cos(Om)-y*Math.cos(inc)*Math.sin(Om),Y=x*Math.sin(Om)+y*Math.cos(inc)*Math.cos(Om),Z=y*Math.sin(inc);
 return{p:V(X,Z,-Y),wob:-2*Math.sqrt(GM*a)/c0**2*e*Math.sin(E)*1e9,e}}   // three.js axes; wob = ns ahead
export const NS=alm.length;
export function geo(lat,lon,r=1){const a=lat*Math.PI/180,o=lon*Math.PI/180;return V(Math.cos(a)*Math.cos(o),Math.sin(a),-Math.cos(a)*Math.sin(o)).multiplyScalar(r)}
export const NYC=geo(40.758,-73.9855),UP=NYC.clone(),EAST=V(0,1,0).cross(UP).normalize(),NORTH=UP.clone().cross(EAST);
export function look(k,t=0){const s=sat(k,t).p,d=s.clone().sub(NYC),R=d.length();d.divideScalar(R);const el=Math.asin(d.dot(UP)),e=d.dot(EAST),n=d.dot(NORTH),h=Math.hypot(e,n);return{k,el,u:[e/h,n/h],R,az:Math.atan2(e,n),gam:Math.acos(s.clone().normalize().dot(UP)),s}}
export const VIS=[...Array(NS).keys()].map(k=>look(k)).filter(o=>o.el>.35&&o.el<1.15);
export const F4=(()=>{let best=null,bs=-1;const n=VIS.length;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)for(let d=c+1;d<n;d++){const s=[a,b,c,d].map(i=>VIS[i].az).sort((x,y)=>x-y);const g=Math.min(s[1]-s[0],s[2]-s[1],s[3]-s[2],s[0]+6.283-s[3]);if(g>bs){bs=g;best=[a,b,c,d]}}return best.map(i=>VIS[i])})();
export const F4C=[GO,col('#ff6fae'),col('#6fe3d0'),col('#b79bff')];
// ---- look
export function earth(sun=V(1,.3,.5)){const g=new T.Group(),s0=sun.clone().normalize();
 const m=new T.ShaderMaterial({uniforms:{d:{value:day},n:{value:night},w:{value:water},c:{value:cloud},s:{value:s0},ng:{value:1.},cl:{value:1.}},
 vertexShader:`varying vec2 u;varying vec3 N,P;void main(){u=uv;N=normalize(mat3(modelMatrix)*normal);vec4 q=modelMatrix*vec4(position,1.);P=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}`,
 fragmentShader:`uniform sampler2D d,n,w,c;uniform vec3 s;uniform float ng,cl;varying vec2 u;varying vec3 N,P;void main(){vec3 V=normalize(cameraPosition-P),n0=normalize(N);float l=dot(n0,s),D=smoothstep(-.1,.5,l);float k=texture2D(c,u).r*cl,sh=texture2D(c,u+vec2(.003,.002)).r*cl;
 vec3 a=texture2D(d,u).rgb*1.5*(1.-.5*sh);a+=vec3(1.,.8,.55)*pow(max(dot(n0,normalize(V+s)),0.),70.)*texture2D(w,u).r*(1.-k)*.8;a=mix(a,vec3(.75),k*.85);
 vec3 q=texture2D(n,u).rgb;vec3 e=pow(q,vec3(1.1))*vec3(4.6,2.8,1.3)*ng*(1.-.5*k)+vec3(.006,.012,.026)+texture2D(d,u).rgb*vec3(.05,.08,.13)+vec3(.02,.03,.05)*k*.5;
 float f=pow(1.-max(dot(n0,V),0.),3.5);vec3 o=a*D*.8+e*(1.-smoothstep(-.18,.1,l));o+=vec3(.16,.42,1.)*f*(.10+1.0*D);o+=vec3(1.,.35,.1)*.07*exp(-l*l*70.);gl_FragColor=vec4(o,1.);}`});
 g.add(new T.Mesh(new T.SphereGeometry(1,128,96),m));
 g.add(new T.Mesh(new T.SphereGeometry(1.07,96,64),new T.ShaderMaterial({side:T.BackSide,transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{s:{value:s0}},vertexShader:`varying vec3 N,P;void main(){N=normalize(mat3(modelMatrix)*normal);vec4 q=modelMatrix*vec4(position,1.);P=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}`,fragmentShader:`uniform vec3 s;varying vec3 N,P;void main(){vec3 V=normalize(cameraPosition-P);float k=max(-dot(normalize(N),V),0.);float i=pow(k/.36,3.)*(.10+smoothstep(-.3,.5,dot(normalize(N),s)));gl_FragColor=vec4(vec3(.18,.45,1.)*min(i,1.2)*.8,1.);}`})));
 g.m=m;return g}
let ENV=null;
export function env(api){if(ENV)return ENV;const s=new T.Scene();s.background=new T.Color(.006,.009,.018);const bx=(c,i,p,q)=>{const m=new T.Mesh(new T.BoxGeometry(...q),new T.MeshBasicMaterial({color:col(c).multiplyScalar(i)}));m.position.set(...p);s.add(m)};bx('#ffe2b8',14,[8,6,4],[1,5,5]);bx('#6fa8ff',3.5,[-8,1,-3],[1,9,6]);bx('#ffffff',5,[0,9,-2],[8,.5,2]);bx('#1d3f7a',1.6,[0,-9,0],[18,.5,18]);bx('#ffd0a0',4,[3,2,-9],[2,4,.5]);return ENV=api.pm.fromScene(s,.02).texture}
export function space(api,sunDir=V(1,.3,.5)){const s=new T.Scene();s.background=sky;s.backgroundIntensity=.55;s.environment=env(api);s.environmentIntensity=.7;const d=new T.DirectionalLight('#fff0dc',3.2);d.position.copy(sunDir).multiplyScalar(50);s.add(d);
 const r=rng(3),D=new Dots(1800);D.begin();for(let i=0;i<1800;i++){const u=r()*2-1,a=r()*6.283,q=Math.sqrt(1-u*u),w=r();D.add(q*Math.cos(a)*380,u*380,q*Math.sin(a)*380,1.1+r()*1.3,new T.Color(w>.6?1:.7,.85,w<.7?1:.65),.25+r()**6*2.4)}D.end();s.add(D.mesh);s.dl=d;return s}
const foil=pixtex(512,512,(x,y)=>{const a=fbm(x*14,y*14,5),b=fbm(x*14+.05,y*14,5),c=fbm(x*14,y*14+.05,5);return[128+(a-b)*2600,128+(a-c)*2600,215]},false);
const cells=ctex(512,512,(g,w)=>{g.fillStyle='#0a1430';g.fillRect(0,0,w,w);for(let i=0;i<8;i++)for(let j=0;j<8;j++){g.fillStyle=`rgb(${10+hash(i*9+j)*14},${24+hash(i+j*7)*16},${74+hash(i*3+j*5)*36})`;g.fillRect(i*64+3,j*64+3,58,58);g.fillStyle='rgba(170,190,220,.35)';g.fillRect(i*64+20,j*64+3,2,58);g.fillRect(i*64+42,j*64+3,2,58)}});
// GPS-type satellite: earth-facing side = -y, wings along x. size ~ 1 body
export function satellite(){const g=new T.Group(),S=(c,m,r,o={})=>new T.MeshStandardMaterial({color:c,metalness:m,roughness:r,...o});
 const F=S('#e0a63c',1,.28,{normalMap:foil,normalScale:new T.Vector2(1.1,1.1)}),W=S('#c9ced6',.9,.35,{normalMap:foil,normalScale:new T.Vector2(.6,.6)}),D=S('#22262e',.5,.5),ME=S('#aab2bf',1,.25);
 const add=(ge,m,x,y,z,rx=0,ry=0,rz=0,p=g)=>{const q=new T.Mesh(ge,m);q.position.set(x,y,z);q.rotation.set(rx,ry,rz);p.add(q);return q};
 add(new T.BoxGeometry(1,1.25,1),F,0,0,0);add(new T.BoxGeometry(1.06,.05,1.06),ME,0,.64,0);add(new T.BoxGeometry(1.08,.07,1.08),W,0,-.65,0);add(new T.BoxGeometry(.72,.8,.03),W,0,.05,.51);add(new T.BoxGeometry(.72,.8,.03),W,0,.05,-.51);
 for(const x of[-.53,.53])for(const z of[-.53,.53])add(new T.CylinderGeometry(.02,.02,1.3,8),ME,x,0,z);
 const hx=(x,z,r,l)=>{add(new T.CylinderGeometry(r,r*.75,l,20),S('#e9e4d8',.05,.55),x,-.68-l/2,z);add(new T.CylinderGeometry(r*1.25,r*1.25,.02,20),ME,x,-.69,z)};for(let i=0;i<8;i++)hx(.36*Math.cos(i*.785+.39),.36*Math.sin(i*.785+.39),.055,.42);for(let i=0;i<4;i++)hx(.15*Math.cos(i*1.571),.15*Math.sin(i*1.571),.055,.42);
 add(new T.CylinderGeometry(.03,.03,.5,10),ME,.42,.88,.3);add(new T.SphereGeometry(.05,12,10),W,.42,1.15,.3);add(new T.CylinderGeometry(.17,.09,.14,24,1,true),S('#777f8c',1,.3,{side:T.DoubleSide}),0,.74,0);
 const P=S('#ffffff',.35,.22,{map:cells.clone(),envMapIntensity:1.2});P.map.repeat.set(1.2,1);P.map.needsUpdate=true;g.w=[];
 for(const k of[-1,1]){const w=new T.Group();g.add(w);add(new T.CylinderGeometry(.03,.03,.7,8),ME,k*.82,0,0,0,0,Math.PI/2,w);for(let i=0;i<3;i++){const x=k*(1.75+i*1.23);add(new T.BoxGeometry(1.18,1.45,.035),P,x,0,0,0,0,0,w);add(new T.BoxGeometry(1.2,1.47,.02),D,x,0,-.015,0,0,0,w)}w.rotation.x=-.5;g.w.push(w)}
 return g}
export function toEarth(g,p,vel){const up=p.clone().normalize(),x=vel?vel.clone().normalize().cross(up).normalize():V(0,1,0).cross(up).normalize(),z=x.clone().cross(up);g.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,up,z))}
// clock face
export function dial(c='#ffb445'){const g=new T.Group();const f=ctex(512,512,(x,w)=>{x.translate(256,256);let q=x.createRadialGradient(0,-60,20,0,0,250);q.addColorStop(0,'#1b2740');q.addColorStop(1,'#0a101e');x.fillStyle=q;x.beginPath();x.arc(0,0,250,0,7);x.fill();for(let i=0;i<60;i++){x.save();x.rotate(i*Math.PI/30);x.fillStyle=i%5?'rgba(220,230,255,.45)':'#fff';x.fillRect(i%5?-2:-5,-228,i%5?4:10,i%5?16:40);x.restore()}});
 g.add(new T.Mesh(new T.CircleGeometry(1,64),new T.MeshBasicMaterial({map:f,color:col('#ffffff').multiplyScalar(.9)})));
 const r=new T.Mesh(new T.TorusGeometry(1.02,.06,16,72),new T.MeshStandardMaterial({color:c,metalness:1,roughness:.25,emissive:c,emissiveIntensity:.25}));g.add(r);
 const h=(l,w,cc,z)=>{const s=new T.Shape();s.moveTo(-w,-.14);s.lineTo(w,-.14);s.lineTo(w*.45,l);s.lineTo(-w*.45,l);const m=new T.Mesh(new T.ShapeGeometry(s),new T.MeshBasicMaterial({color:cc}));m.position.z=z;g.add(m);return m};
 g.hh=h(.5,.045,col('#ffffff'),.02);g.s=h(.82,.03,col(c).multiplyScalar(1.6),.03);const p=new T.Mesh(new T.CircleGeometry(.06,20),new T.MeshBasicMaterial({color:'#fff'}));p.position.z=.04;g.add(p);
 g.set=a=>{g.s.rotation.z=-a;g.hh.rotation.z=-a/12-.9};return g}
// polyline as glow, constant pixel width
export function pl(S,pts,c,al,px,cam,H=1080){const f=2*Math.tan(cam.fov*Math.PI/360)/H;const A=typeof al=='function'?al:()=>al;for(let i=0;i+1<pts.length;i++){const a=pts[i],b=pts[i+1],w=px*f*cam.position.distanceTo(a);S.add(a.x,a.y,a.z,b.x,b.y,b.z,c,A(i/(pts.length-1)),w)}}
export function blueDot(s=1){const m=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{c:{value:col('#1f7dff')},a:{value:1},h:{value:1},t:{value:0}},vertexShader:'varying vec2 u;void main(){u=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform vec3 c;uniform float a,h,t;varying vec2 u;void main(){float r=length(u),w=fwidth(r);float dot_=1.-smoothstep(.26-w,.26+w,r),ring=(1.-smoothstep(.36-w,.36+w,r));float p=fract(t*.5),q=(1.-smoothstep(.02,.05,abs(r-.36-p*.6)))*(1.-p)*.5;float hl=(1.-smoothstep(.36,1.,r))*.42*h;vec3 o=mix(vec3(.95),c*1.25,dot_);float al=max(ring,hl+q*h);o=mix(c*1.1,o,ring);gl_FragColor=vec4(o,al*a);}`}));m.scale.setScalar(s);m.renderOrder=8;return m}
export const per=(fov,n=.05,f=900)=>new T.PerspectiveCamera(fov,16/9,n,f);
export function aim(c,p,q,roll=0){c.position.set(...(p.isVector3?p.toArray():p));c.up.set(Math.sin(roll),Math.cos(roll),0);c.lookAt(q.isVector3?q:V(...q));c.updateProjectionMatrix();c.updateMatrixWorld();return c}
export const mix3=(a,b,t)=>a.map((x,i)=>lerp(x,b[i],t));
// 2D overlay bits
export function rr(g,x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
export function pill(api,s,x,y,o={}){const g=api.g,a=o.a??1;if(a<.01)return;g.save();g.globalAlpha=a;g.font=`500 ${o.s||34}px In`;const w=g.measureText(s).width+56;g.fillStyle='rgba(6,12,26,.72)';rr(g,x-w/2,y-(o.s||34)*.95,w,(o.s||34)*1.9,(o.s||34)*.95);g.fill();g.strokeStyle=o.c||'rgba(255,255,255,.3)';g.lineWidth=2;g.stroke();g.restore();api.text(s,x,y+1,{s:o.s||34,a,c:o.tc||'#fff',sh:0})}
export function line2(g,x0,y0,x1,y1,c,w,a=1,dash){g.save();g.globalAlpha*=a;g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';if(dash)g.setLineDash(dash);g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke();g.restore()}
