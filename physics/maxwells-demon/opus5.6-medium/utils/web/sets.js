import * as T from 'three';import {RoundedBoxGeometry as RB} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {clamp,ss,lerp,rng,V,canvasTex,mesh,std,envFrom,glow,noise,fbm,tube,retube} from './util.js';
export let M={},ENV;const box=(w,h,d,r=.05)=>new RB(w,h,d,3,r),cyl=(r,h,n=40,r2=r)=>new T.CylinderGeometry(r2,r,h,n);
const phys=o=>new T.MeshPhysicalMaterial(o);
function wood(w,h,base,dark,rings=1,seed=0){return canvasTex(w,h,g=>{const d=g.createImageData(w,h);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const x=i/w*6,y=j/h*3*rings;const wv=fbm(x*.55+seed,y*1.3+seed,3)*2.2,gr=.5+.5*Math.sin((y*5+wv*6)*2.4),fi=noise(x*9,y*95+seed)*.6+noise(x*30,y*220)*.4;const t=clamp(.55*gr+.45*fi);for(let c=0;c<3;c++)d.data[(j*w+i)*4+c]=lerp(dark[c],base[c],t);d.data[(j*w+i)*4+3]=255}g.putImageData(d,0,0)})}
export async function initSets(R){
 ENV=envFrom(R,(s,b)=>{b([1,.86,.68],9,-7,8,7,6,.3,6);b([.62,.78,1],4,10,3,5,.3,9,6);b([1,.92,.8],2.2,0,2,14,16,6,.3);b([.5,.42,.35],.5,0,0,-14,40,24,.3);b([.32,.22,.15],.6,0,-9,0,40,.5,40);b([.2,.2,.2],.6,0,14,0,40,.3,40)},.04);
 const w1=wood(1024,512,[132,78,42],[66,34,18],1,3),w2=wood(1024,512,[92,52,30],[42,22,12],2,9),br=canvasTex(512,512,(g,w,h)=>{g.fillStyle='#999';g.fillRect(0,0,w,h);const r=rng(5);for(let i=0;i<5200;i++){const v=110+r()*80|0;g.strokeStyle=`rgba(${v},${v},${v},.28)`;g.lineWidth=.6+r();const y=r()*h,x=r()*w,l=40+r()*240;g.beginPath();g.moveTo(x,y);g.lineTo(x+l,y+(r()-.5)*2);g.stroke()}});br.colorSpace=T.NoColorSpace;for(const t of[w1,w2,br])t.wrapS=t.wrapT=T.RepeatWrapping;
 const paper=canvasTex(1024,512,(g,w,h)=>{const d=g.createImageData(w,h);for(let i=0;i<w*h;i++){const x=i%w,y=i/w|0,n=fbm(x/90,y/90,4)*16+noise(x/2,y/2)*7;d.data.set([238-n,229-n,208-n*1.1,255],i*4)}g.putImageData(d,0,0)});
 M.wood=phys({map:w1,roughness:.45,clearcoat:.35,clearcoatRoughness:.3,color:0xffffff});const tw=w2.clone();tw.repeat.set(3,2);M.table=phys({map:tw,roughness:.62,clearcoat:.12,clearcoatRoughness:.4});
 M.paper=std(0xffffff,.95,0,{map:paper});M.brass=std(0xe0aa55,.34,1,{roughnessMap:br});M.brassP=std(0xf2bf66,.18,1);M.brassT=std(0xb98a44,.55,.85);M.steel=std(0xb4bcc4,.28,1);M.dark=std(0x1b1d22,.5,.6);M.iron=std(0x2c2f36,.42,.8);
 M.glass=phys({color:0xffffff,roughness:.04,metalness:0,transparent:true,opacity:.10,envMapIntensity:1.6,depthWrite:false});M.glassT=phys({color:0xeaf4ff,roughness:.05,transparent:true,opacity:.22,envMapIntensity:2,depthWrite:false});
 M.demon=phys({color:0x4a2238,roughness:.62,sheen:1,sheenColor:new T.Color(0xff7a50),sheenRoughness:.45});M.demonD=phys({color:0x1d1019,roughness:.35,clearcoat:.5,clearcoatRoughness:.3});M.felt=std(0x1f4a44,.95);
 M.marble=phys({color:0xffffff,roughness:.16,clearcoat:1,clearcoatRoughness:.05,envMapIntensity:1.1});
 for(const n of['head','horn','torso']){const b=await(await fetch('/'+n+'.bin')).arrayBuffer(),d=new DataView(b),nv=d.getUint32(0,true),nt=d.getUint32(4,true),g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(b,8,nv*3),3));g.setIndex(new T.BufferAttribute(new Uint32Array(b,8+nv*24,nt*3),1));g.computeVertexNormals();GEO[n]=g;
  // make sure faces point outward
  const p=g.attributes.position,q=g.attributes.normal;let s=0;for(let i=0;i<p.count;i+=37)s+=p.getX(i)*q.getX(i)+(p.getZ(i))*q.getZ(i);if(s<0){const ix=g.index.array;for(let i=0;i<ix.length;i+=3){const t=ix[i];ix[i]=ix[i+1];ix[i+1]=t}g.computeVertexNormals()}}
 return M}
const GEO={};export const TY=-4.9;
export function room(){const s=new T.Scene();s.environment=ENV;s.environmentIntensity=.55;
 const wall=canvasTex(1024,512,(g,w,h)=>{g.fillStyle='#2c5a54';g.fillRect(0,0,w,h);g.strokeStyle='rgba(120,170,150,.13)';g.lineWidth=3;for(let i=0;i<17;i++)for(let j=0;j<9;j++){const x=i*64+(j%2)*32,y=j*64;g.beginPath();g.moveTo(x,y-30);g.bezierCurveTo(x+28,y-8,x+20,y+22,x,y+30);g.bezierCurveTo(x-20,y+22,x-28,y-8,x,y-30);g.stroke();g.beginPath();g.arc(x,y+4,7,0,7);g.stroke()}});wall.wrapS=wall.wrapT=T.RepeatWrapping;wall.repeat.set(2.4,2);
 mesh(s,new T.PlaneGeometry(90,40),std(0xffffff,.95,0,{map:wall}),0,10,-15,{cs:false});
 mesh(s,new T.BoxGeometry(70,.6,26),M.table,0,TY-.3,1,{cs:false});
 // books and a lamp, out of focus at the back
 const r=rng(12),bk=new T.Group();let x=-21;const C=[0x5a1f1c,0x233a5e,0x6b4a22,0x1f4a36,0x3a2440,0x7a6a4a,0x274b52];while(x<-12){const w=.5+r()*.7,h=4.2+r()*2.4;mesh(bk,box(w,h,3.2,.06),std(C[r()*7|0],.6),x+w/2,TY+h/2,-9,{r:[0,0,(r()-.5)*.02]});mesh(bk,box(w*1.01,.12,3.22,.02),M.brass,x+w/2,TY+h*.8,-9);x+=w+.03}
 x=13;while(x<20){const w=.5+r()*.7,h=4+r()*2.2;mesh(bk,box(w,h,3.2,.06),std(C[r()*7|0],.6),x+w/2,TY+h/2,-9.5);mesh(bk,box(w*1.01,.1,3.22,.02),M.brass,x+w/2,TY+h*.2,-9.5);x+=w+.03}s.add(bk);
 const L=new T.Group();mesh(L,cyl(1.3,.3,48,1.1),M.brass,0,.15,0);mesh(L,cyl(.13,6,24),M.brass,0,3.2,0);const sh=mesh(L,cyl(2.1,2,64,1.35),new T.MeshStandardMaterial({color:0x2c6a50,emissive:0x5fae78,emissiveIntensity:.8,roughness:.5,side:2}),0,7,0,{cs:false});mesh(L,cyl(1.9,.06,48),glow(0xffd59a,3.2),0,6.05,0,{cs:false});L.position.set(-12,TY,-8.4);s.add(L);
 const pl=new T.PointLight(0xffc27a,420,0,2);pl.position.set(-12,1.2,-7);s.add(pl);
 const key=new T.SpotLight(0xffe2bd,2600,0,.55,.8,2);key.position.set(-10,17,19);key.target.position.set(0,-1,0);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0004;key.shadow.normalBias=.03;key.shadow.radius=5;key.shadow.camera.near=8;key.shadow.camera.far=60;s.add(key,key.target);
 const fill=new T.DirectionalLight(0x9cc4ff,.55);fill.position.set(12,8,10);s.add(fill);const rim=new T.SpotLight(0xffb27a,900,0,.6,.9,2);rim.position.set(9,13,-11);rim.target.position.set(0,3,0);s.add(rim,rim.target);
 s.key=key;s.fill=fill;s.lamp=L;s.books=bk;return s}
// ---------- the demon ----------
const ik=(a,b,l1,l2,pole)=>{const d=b.clone().sub(a),L=Math.min(d.length(),(l1+l2)*.999),n=d.clone().normalize(),x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-x*x)),p=pole.clone().addScaledVector(n,-pole.dot(n)).normalize();return[a.clone().addScaledVector(n,x).addScaledVector(p,h),a.clone().addScaledVector(n,L)]};
const limb=(par,r0,r1,mat)=>{const m=new T.Mesh(new T.BufferGeometry(),mat);m.castShadow=m.receiveShadow=true;par.add(m);m.set=pts=>{const c=new T.CatmullRomCurve3(pts,false,'centripetal'),N=22,K=12,P=c.getPoints(N),pos=[],ix=[];let up=V(.13,.2,1).normalize();for(let i=0;i<=N;i++){const t=P[Math.min(N,i+1)].clone().sub(P[Math.max(0,i-1)]).normalize(),u=up.clone().addScaledVector(t,-up.dot(t)).normalize(),w=t.clone().cross(u),s=i/N,r=(typeof r0=='function')?r0(s):lerp(r0,r1,s);up=u;for(let k=0;k<K;k++){const a=k/K*6.2832,q=P[i].clone().addScaledVector(u,Math.cos(a)*r).addScaledVector(w,Math.sin(a)*r);pos.push(q.x,q.y,q.z);if(i<N){const A=i*K+k,B=i*K+(k+1)%K;ix.push(A,B,A+K,B,B+K,A+K)}}}m.geometry.dispose();const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(ix);g.computeVertexNormals();m.geometry=g};return m};
export function demon(scale=1.35){const G=new T.Group(),B=new T.Group(),H=new T.Group();G.add(B);G.scale.setScalar(scale);
 mesh(B,GEO.torso,M.demon);H.position.set(0,1.62,.04);B.add(H);mesh(H,GEO.head,M.demon);mesh(H,GEO.horn,M.demonD);
 const eyes=[],lids=[];const eyeM=new T.MeshStandardMaterial({color:0xffc55a,emissive:0xffa62a,emissiveIntensity:1.15,roughness:.15}),pupM=new T.MeshBasicMaterial({color:0x140806});
 for(const s of[-1,1]){const e=new T.Group();e.position.set(s*.225,.035,.385);H.add(e);const b=mesh(e,new T.SphereGeometry(.150,32,24),eyeM,0,0,0,{cs:false});const p=new T.Group();e.add(p);mesh(p,new T.SphereGeometry(.072,24,16),pupM,0,0,.098,{cs:false,s:[.75,1.1,.75]});mesh(p,new T.SphereGeometry(.02,12,10),glow(0xffffff,1.5),-.03,.045,.158,{cs:false});eyes.push(p);
  const l=mesh(e,new T.SphereGeometry(.163,32,16,0,6.2832,0,1.5708),M.demon,0,0,0,{cs:false});lids.push(l);
  mesh(H,new T.TorusGeometry(.205,.018,12,48),M.brassP,s*.235,.03,.565,{r:[0,s*.16,0]});tube([V(s*.44,.05,.53),V(s*.56,.08,.2),V(s*.6,.06,-.05)],.013,M.brassP,16).name='t';H.add(tube([V(s*.435,.05,.535),V(s*.575,.08,.25),V(s*.61,.06,-.03)],.013,M.brassP,16))}
 H.add(tube([V(-.05,.05,.60),V(0,.085,.62),V(.05,.05,.60)],.015,M.brassP,12));
 const arm=[limb(B,.10,.068,M.demon),limb(B,.10,.068,M.demon)],leg=[limb(B,.155,.085,M.demon),limb(B,.155,.085,M.demon)],tail=limb(B,s=>.075*(1-s)+.028,0,M.demon),tip=mesh(B,new T.ConeGeometry(.13,.26,24),M.demonD),hand=[],foot=[];
 for(let i=0;i<2;i++){const h=new T.Group();mesh(h,new T.SphereGeometry(.105,20,16),M.demon,0,0,0,{s:[1,.8,1.1]});for(let k=0;k<3;k++)mesh(h,new T.CapsuleGeometry(.034,.09,6,10),M.demon,(k-1)*.062,-.015,.11,{r:[1.75,0,0]});B.add(h);hand.push(h);const f=mesh(B,new T.SphereGeometry(.14,20,16),M.demon,0,0,0,{s:[.8,.55,1.45]});foot.push(f)}
 // p: hands [V,V] in body space, yaw, pitch, roll of head, gaze [x,y], lid 0 open..1 shut, t for idle motion
 G.pose=(p,t)=>{const br=Math.sin(t*1.7)*.012;B.scale.set(1,1+br,1);B.rotation.set(p.lean||0,p.turn||0,p.tilt||0);H.rotation.set((p.pitch||0)+Math.sin(t*.9)*.02,(p.yaw||0)+Math.sin(t*.53)*.03,(p.roll||0)+Math.sin(t*.7)*.025);
  const bl=(t*.23+.13*Math.sin(t*.31))%1,blink=bl>.965?1:0,lid=Math.max(p.lid??.12,blink);eyes.forEach(e=>e.rotation.set(clamp(-(p.gaze?.[1]||0),-.5,.5),clamp(p.gaze?.[0]||0,-.6,.6),0));lids.forEach(l=>l.rotation.x=lerp(-.85,1.25,lid));
  for(let i=0;i<2;i++){const s=i?1:-1,a=V(s*.33,.95,.02),h=(p.hands?.[i])||V(s*.42,.22,.42);const[k,e]=ik(a,h,.46,.46,V(s*.9,-.5,-.35));arm[i].set([a,a.clone().lerp(k,.6),k,k.clone().lerp(e,.5),e]);hand[i].position.copy(e);hand[i].rotation.set(p.grip?.[i]??.5,0,s*.1);
   const w=Math.sin(t*1.1+i*1.9)*.07*(p.kick??1),kn=V(s*.38,.12,.72),ft=V(s*.40,-.52,.66+w);leg[i].set([V(s*.32,.2,.3),kn.clone().add(V(0,.05,-.12)),kn,kn.clone().lerp(ft,.4).add(V(0,0,.03)),ft]);foot[i].position.copy(ft).add(V(0,-.05,.09))}
  const T1=[];for(let k=0;k<=6;k++){const u=k/6;T1.push(V(.95*Math.pow(u,1.2)+Math.sin(t*1.1-u*2.5)*.10*u,.07+.55*u*u*u+Math.sin(t*.8-u*3)*.05*u-.12*Math.sin(u*3.1),-.5-.35*Math.sin(u*2.4)))}tail.set(T1);const d=T1[6].clone().sub(T1[5]).normalize();tip.position.copy(T1[6]).addScaledVector(d,.10);tip.quaternion.setFromUnitVectors(V(0,1,0),d)};
 G.toBody=v=>{B.updateWorldMatrix(true,false);return B.worldToLocal(v.clone())};G.head=H;G.pose({},0);return G}
// ---------- marbles ----------
const c1=new T.Color(0x1763e8),c2=new T.Color(0x9a52b4),c3=new T.Color(0xf4481a),cc=new T.Color();
export const heat=(v,o=cc)=>{const t=clamp((v-3.1)/2.6);return t<.5?o.copy(c1).lerp(c2,ss(0,1,t*2)):o.copy(c2).lerp(c3,ss(0,1,t*2-1))};
export function marbles(n,r=.19){const m=new T.InstancedMesh(new T.SphereGeometry(r,28,20),M.marble,n);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;const X=new T.Matrix4();for(let i=0;i<n;i++)m.setColorAt(i,cc.set(0xffffff));m.at=(i,x,y,z,v)=>{X.makeTranslation(x,y,z);m.setMatrixAt(i,X);m.setColorAt(i,heat(v))};m.done=()=>{m.instanceMatrix.needsUpdate=true;m.instanceColor.needsUpdate=true};return m}
// ---------- thermometer: liquid height from degrees C ----------
export function thermo(){const g=new T.Group(),H=7;mesh(g,box(1.15,H+1.6,.3,.12),M.wood,0,0,0);mesh(g,box(.85,H+1.2,.1,.05),M.paper,0,0,.16);const lm=new T.MeshPhysicalMaterial({color:0xd8261c,roughness:.2,clearcoat:1,emissive:0x5a0a06,emissiveIntensity:.9});
 const y=c=>-H/2+.6+(clamp(c,-120,160)+120)/280*(H-.7);for(let c=-120;c<=160;c+=20)mesh(g,new T.BoxGeometry(c%40==0?.24:.14,.028,.02),M.dark,.24,y(c),.215,{cs:false});
 const L=mesh(g,cyl(.13,1,20),lm,-.08,0,.3),b=mesh(g,new T.SphereGeometry(.21,28,20),lm,-.08,-H/2+.1,.32);mesh(g,new T.SphereGeometry(.27,28,20),M.glassT,-.08,-H/2+.1,.32,{cs:false});for(const s of[-1,1])mesh(g,cyl(.08,.08,20),M.brassP,0,s*(H/2+.55),.18,{r:[1.57,0,0]});
 g.set=c=>{const t=y(c),b0=-H/2+.1;L.scale.y=t-b0;L.position.y=(t+b0)/2;lm.color.setRGB(...(c>20?[.86,.12,.07]:[lerp(.86,.08,clamp((20-c)/90)),lerp(.12,.32,clamp((20-c)/90)),lerp(.07,.85,clamp((20-c)/90))]))};g.top=c=>y(c);g.set(20);return g}
// ---------- the box of air ----------
export function airBox(){const g=new T.Group(),W=16,H=8,f=.5,D=1.7;
 mesh(g,box(W+2*f,f,D,.08),M.wood,0,H/2+f/2,0);mesh(g,box(W+2*f,f,D,.08),M.wood,0,-H/2-f/2,0);for(const s of[-1,1]){mesh(g,box(f,H,D,.08),M.wood,s*(W/2+f/2),0,0);for(const u of[-1,1]){mesh(g,box(.95,.95,.06,.03),M.brass,s*(W/2+.03),u*(H/2+.03),D/2+.02);mesh(g,cyl(.09,.06,20),M.brassP,s*(W/2+.03),u*(H/2+.03),D/2+.07,{r:[1.57,0,0]})}mesh(g,box(1.4,.4,2.1,.08),M.wood,s*6,-H/2-f-.2+.02,0)}
 mesh(g,new T.PlaneGeometry(W,H),M.paper,0,0,-.62,{cs:false});
 const h=1.15,ph=H/2-h;for(const s of[-1,1]){mesh(g,box(.24,ph,1.25,.03),M.brass,0,s*(h+ph/2),0);mesh(g,box(.34,.1,1.3,.03),M.brassP,0,s*(h+.02),0)}
 const door=mesh(g,box(.13,2*h,1.0,.03),M.steel,0,0,0);g.door=door;g.setDoor=k=>{door.position.y=k*(2*h-.06);door.position.z=-.0};
 const fl=new T.Group();fl.position.set(.12,h-.02,0);g.add(fl);mesh(fl,box(.09,2*h-.06,1.0,.03),M.brassP,0,-h+.01,0);mesh(fl,cyl(.09,1.1,20),M.steel,0,0,0,{r:[1.57,0,0]});g.flap=fl;fl.visible=false;g.setFlap=a=>{fl.rotation.z=a};
 mesh(g,new T.PlaneGeometry(W,H),M.glass,0,0,.72,{cs:false,rs:false});
 // lever on the lid
 const lv=new T.Group();lv.position.set(.35,H/2+f+.55,.35);g.add(lv);mesh(g,box(.5,.6,.5,.05),M.brass,.35,H/2+f+.3,.35);const bar=new T.Group();lv.add(bar);mesh(bar,cyl(.055,1.5,20),M.brassP,-.6,0,0,{r:[0,0,1.57]});mesh(bar,new T.SphereGeometry(.14,24,18),M.demonD,-1.4,0,0);mesh(lv,cyl(.17,.4,28),M.steel,0,0,0,{r:[1.57,0,0]});g.setLever=k=>{bar.rotation.z=lerp(.28,-.5,k)};g.knob=()=>{g.updateWorldMatrix(true,true);return bar.localToWorld(V(-1.4,0,0))};g.lever=[lv];
 const m=marbles(80);g.add(m);g.m=m;g.T1=thermo();g.T1.position.set(-9.7,-.05,.3);g.T2=thermo();g.T2.position.set(9.7,-.05,.3);g.add(g.T1,g.T2);
 for(const s of[-1,1])mesh(g,box(1.5,.3,1.2,.08),M.wood,s*9.7,-4.5-.25,.3);
 return g}
// ---------- one-molecule engine; interior x -4..4, y -1.5..1.5 ----------
export const EY=-2.75;
export function engine(){const g=new T.Group(),W=8,H=3,f=.35,D=2;g.position.y=EY;
 mesh(g,box(W+2*f,f,D+.3,.07),M.wood,0,-H/2-f/2,0);mesh(g,box(W+2*f,f,D+.3,.07),M.wood,0,H/2+f/2,0);for(const s of[-1,1]){mesh(g,box(f,H,D+.3,.07),M.brass,s*(W/2+f/2),0,0);mesh(g,cyl(.24,.25,32),M.brassP,s*(W/2+f+.08),0,0,{r:[0,0,1.57]});mesh(g,box(1.2,.32,2.6,.07),M.wood,s*3.4,-H/2-f-.12,0)}
 mesh(g,new T.PlaneGeometry(W,H),M.paper,0,0,-.95,{cs:false});mesh(g,new T.PlaneGeometry(W,H),M.glass,0,0,.98,{cs:false,rs:false});
 const wall=mesh(g,box(.14,H-.04,1.8,.03),M.steel,0,0,0);g.setWall=k=>{wall.visible=k>.01;wall.position.y=lerp(-3.2,0,k)};mesh(g,box(.5,.06,1.85,.02),M.brassP,0,-H/2+.0,0);
 const P=[-1,1].map(s=>{const p=new T.Group();mesh(p,box(.26,H-.06,1.8,.05),M.brass,s*.13,0,0);mesh(p,cyl(.085,4.7,24),M.steel,s*2.5,0,0,{r:[0,0,1.57]});mesh(p,cyl(.07,H/2+.95,20),M.brassP,s*4.85,H/4+.4,0);mesh(p,new T.SphereGeometry(.14,20,16),M.brassP,s*4.85,H/2+.9,0);g.add(p);return p});g.piston=(i,x)=>{P[i].position.x=x};
 // gantry, pulleys, strings, weight
 const top=8.1;for(const s of[-1,1]){mesh(g,cyl(.11,top-1.7,24),M.brass,s*3.1,(top+1.7)/2,-.75);const w=mesh(g,new T.TorusGeometry(.26,.07,14,40),M.brassP,s*4.35,2.4,0);mesh(g,cyl(.05,.5,12),M.steel,s*4.35,2.4,0,{r:[1.57,0,0]});mesh(g,cyl(.05,.6,12),M.brass,s*4.35,2.05,0)}
 mesh(g,box(6.6,.3,.5,.08),M.brass,0,top,-.75);const wh=[-1,1].map(s=>{const w=new T.Group();w.position.set(s*.32,top-.45,0);mesh(w,new T.TorusGeometry(.3,.075,14,40),M.brassP);for(let k=0;k<3;k++)mesh(w,box(.55,.05,.06,.02),M.brassP,0,0,0,{r:[0,0,k*1.047]});mesh(g,box(.08,.6,.9,.02),M.brass,s*.32,top-.35,-.35);g.add(w);return w});
 const sm=std(0xd8c49a,.8);const S=[0,1].map(()=>{const a=mesh(g,cyl(.028,1,8),sm),b=mesh(g,cyl(.028,1,8),sm),c=mesh(g,cyl(.028,1,8),sm);return[a,b,c]});const seg=(m,a,b)=>{const d=b.clone().sub(a);m.position.copy(a).addScaledVector(d,.5);m.scale.y=d.length();m.quaternion.setFromUnitVectors(V(0,1,0),d.normalize())};
 const wt=new T.Group();g.add(wt);mesh(wt,cyl(.62,.95,56,.56),M.brassP,0,-.75,0);mesh(wt,cyl(.2,.2,30),M.brass,0,-.2,0);mesh(wt,new T.TorusGeometry(.14,.04,12,30),M.steel,0,0,0);
 const y0=3.55,dy=.43;for(let k=0;k<=8;k++)mesh(g,new T.BoxGeometry(k%4==0?.9:.6,.045,.06),M.brassP,1.75,y0-1.22+k*dy,-.6);mesh(g,box(1.15,8*dy+.7,.12,.05),M.wood,1.75,y0-1.22+4*dy,-.7);const mk=mesh(g,new T.ConeGeometry(.13,.34,20),glow(0xffb04a,1.4),1.05,0,-.45,{r:[0,0,-1.57],cs:false});
 g.weight=(n,px)=>{const y=y0+n*dy;wt.position.set(0,y,0);mk.position.y=y-1.22;[0,1].forEach(i=>{const s=i?1:-1,post=V(px[i]+s*4.85,2.4,0);seg(S[i][0],post,V(s*4.35,2.66,0));seg(S[i][1],V(s*4.15,2.56,0),V(s*.6,top-.36,0));seg(S[i][2],V(s*.03,top-.4,0),V(0,y+.12,0));wh[i].rotation.z=-s*n*1.4})};
 g.ball=new T.Mesh(new T.SphereGeometry(.32,40,28),phys({color:0xf4681a,roughness:.14,clearcoat:1,emissive:0xf4481a,emissiveIntensity:.15}));g.ball.castShadow=true;g.add(g.ball);
 g.warm=[];for(const[x,y,w,h]of[[0,-1.46,8,.08],[0,1.46,8,.08],[-3.96,0,.08,3],[3.96,0,.08,3]]){const q=mesh(g,new T.BoxGeometry(w,h,1.8),new T.MeshBasicMaterial({color:0xff7a2a,transparent:true,opacity:0,depthWrite:false,blending:T.AdditiveBlending}),x,y,0,{cs:false,rs:false});g.warm.push(q)}g.setWarm=k=>g.warm.forEach(q=>q.material.opacity=k);
 return g}
// ---------- tray of eight notes ----------
export function tray(n=8,cw=1.8){const g=new T.Group(),W=n*(cw+.14)+.14,D=1.15;mesh(g,box(W+.3,.22,D+.3,.07),M.wood,0,.11,0);mesh(g,box(W+.05,.05,D,.02),M.felt,0,.235,0,{cs:false});for(const s of[-1,1])mesh(g,box(W+.3,.42,.13,.04),M.wood,0,.36,s*(D/2+.08));
 g.c=[];const ballM=()=>phys({color:0xf2ead8,roughness:.15,clearcoat:1});for(let i=0;i<=n;i++)mesh(g,box(.13,.44,D,.03),M.brassT,-W/2+.07+i*(cw+.14),.44,0);
 for(let i=0;i<n;i++){const c=new T.Group();c.position.set(-W/2+.14+cw/2+i*(cw+.14),.26,0);g.add(c);const d=mesh(c,box(.06,.3,D-.06,.02),M.steel,0,.15,0),b=mesh(c,new T.SphereGeometry(.27,32,24),ballM(),0,.27,0),p=new T.Group();mesh(p,box(.09,.5,D-.1,.02),M.brassP,.045,.27,0);mesh(p,cyl(.035,.7,14),M.brassP,.05,.8,0);mesh(p,new T.SphereGeometry(.09,16,12),M.demonD,.05,1.15,0);c.add(p);const l=mesh(c,new T.SphereGeometry(.055,18,14),new T.MeshStandardMaterial({color:0x2a1a10,emissive:0xffa030,emissiveIntensity:0,roughness:.3}),0,.40,D/2+.02,{cs:false});g.c.push({d,b,p,l,cw})}
 // side -1..1 marble, gate 1 up/0 down, push null or plunger position (-1..1)*, lit
 g.set=(i,x,gate,push,lit,z=0)=>{const c=g.c[i];c.b.position.set(x,.27,z);c.d.position.y=lerp(-.22,.15,gate);c.p.visible=push!=null;if(push!=null)c.p.position.x=push;c.l.material.emissiveIntensity=lit*3.2;c.b.material.color.setRGB(...(lit>.5?[.95,.55,.15]:[.85,.82,.74]))};
 return g}
export {box,cyl,phys,limb};
