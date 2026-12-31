import * as T from 'three';import {V,ss,lin,lerp,clamp,cam,look,rng,noise} from './util.js';import {env,sprite,pill} from './kit.js';import {packet} from './s_pack.js';
let S,C,A,balls=[],pr,pb,fl,heat,halo;const H=1.0;const EDGE=2.36,XR=2.2,D=2.4,R=.16;
const prof=x=>EDGE*ss(XR-.55,XR+.05,x);
export async function init(api){A=api;S=new T.Scene();S.background=new T.Color(.004,.005,.01);S.environment=env(api.R,.9,true);S.environmentIntensity=.55;C=cam(34);
 const nx=300,nz=30,g=new T.PlaneGeometry(1,1,nx,nz);const P=g.attributes.position,X0=-5.5,X1=8;for(let i=0;i<P.count;i++){const x=lerp(X0,X1,P.getX(i)+.5),z=lerp(D,-D*1.6,P.getY(i)+.5);const xl=-x-2.2;P.setXYZ(i,x,Math.max(prof(x),EDGE*ss(2.55-.6+.0,2.55+.0,xl+1.2+.0)),z)}g.computeVertexNormals();
 const mat=new T.MeshStandardMaterial({color:0x8f97a8,metalness:.8,roughness:.5,side:T.DoubleSide});const m=new T.Mesh(g,mat);m.receiveShadow=true;S.add(m);
 // cut face at the front
 const sh=new T.Shape();sh.moveTo(X0,-1.2);const yy=x=>Math.max(prof(x),EDGE*ss(1.95,2.55,-x-1.0));for(let i=0;i<=nx;i++){const x=lerp(X0,X1,i/nx);sh.lineTo(x,yy(x))}sh.lineTo(X1,-1.2);const cf=new T.Mesh(new T.ShapeGeometry(sh),new T.MeshStandardMaterial({color:0x1b2230,metalness:.3,roughness:.6}));cf.position.z=D;S.add(cf);
 const lp=[];for(let i=0;i<=nx;i++){const x=lerp(X0,X1,i/nx);lp.push(V(x,yy(x)+.005,D))}const ln=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(lp),600,.012,6),new T.MeshBasicMaterial({color:new T.Color(.55,.75,1.2)}));S.add(ln);
 const k=new T.SpotLight(0xffffff,90,0,.7,.8,1.6);k.position.set(1,8,5);k.target.position.set(0,0,0);k.castShadow=true;k.shadow.mapSize.set(1024,1024);S.add(k,k.target);const f=new T.SpotLight(0x6f92ff,9,0,.8,.9,1.6);f.position.set(6,5,-6);f.target.position.set(0,0,0);S.add(f,f.target);
 const r=rng(9);const em=new T.MeshStandardMaterial({color:0xffc24a,emissive:0xffa820,emissiveIntensity:.75,roughness:.3});
 const pos=[[1.02,.9],[-.35,1.0]];for(let i=0;i<400&&pos.length<34;i++){const x=-1.75+r()*3.0,z=-2.9+r()*4.6;if(pos.every(p=>Math.hypot(p[0]-x,p[1]-z)>.42))pos.push([x,z])}
 pos.forEach((p,i)=>{const b=new T.Mesh(new T.SphereGeometry(R,36,24),em.clone());b.castShadow=true;S.add(b);balls.push({m:b,x:p[0],z:p[1],ph:r()*6.28,f:.6+r()})});
 pr=packet(700,1.6,.13,.8);pb=packet(450,1.6,.13,.8);S.add(pr,pb);fl=sprite(0xffffff,1);S.add(fl);halo=sprite(0xff5a2a,1);S.add(halo)}
const G=3.4;// on-screen gravity for the hops (height = energy; units are electronvolts)
const tr=h=>Math.sqrt(2*h/G);
function pose(t,hot={}){balls.forEach((b,i)=>{const w=.05*(1+(hot.j||0)*3*Math.exp(-Math.hypot(b.x-1.0,b.z-.9)*1.3));b.m.position.set(b.x+w*Math.sin(t*1.7*b.f+b.ph),R,b.z+w*Math.cos(t*1.3*b.f+b.ph*2));b.m.material.emissiveIntensity=.75+(hot.j||0)*1.6*Math.exp(-Math.hypot(b.x-1.0,b.z-.9)*1.1);b.m.material.color.set(0xffc24a);b.m.visible=true});pr.visible=pb.visible=fl.visible=halo.visible=false;fl.material.color.setRGB(0,0,0)}
// packet arrives at time th on ball at (x,z), from upper left/front
const DIR=V(.62,-1,-.25).normalize();
function arrive(p,t,th,to){const s=th-t;if(s<0||s>2.2)return;p.visible=true;p.position.copy(to).addScaledVector(DIR,-s*3.2-.55);p.quaternion.setFromUnitVectors(V(0,1,0),DIR);p.op(ss(0,.12,s)*(1-ss(1.6,2.1,s)))}
function flash(t,th,to,c){const s=t-th;if(s<0||s>.5)return;fl.visible=true;fl.position.copy(to);fl.material.color.setRGB(...c).multiplyScalar(1.6*(1-s/.5)**2);const z=.8+2*s;fl.scale.set(z,z,1)}
const RC=[1,.2,.12],BC=[.25,.45,1];
function red(b,t,th){ // hop to 1.77, bumping the wall, and back
 const h=1.77,T1=tr(h),s=t-th;const x0=b.x;if(s<0)return;const q=s/T1;if(q<=2){const y=h*(1-(q-1)**2);const xw=XR-.36;const x=q<1?lerp(x0,xw,q):lerp(xw,x0,(q-1));b.m.position.set(x,R+y,b.z)}else{const e=s-2*T1;b.m.position.set(x0-.25*Math.exp(-e*2)*Math.sin(e*8)*0,R+.25*Math.exp(-3*e)*Math.abs(Math.sin(e*7)),b.z)}}
function blue(b,t,th){const h=2.76,T1=tr(h),s=t-th;if(s<0)return;const td=T1+Math.sqrt(2*(h-EDGE)/G);const vx=(XR+.35-b.x)/td*1.0;const x1=XR+.35;if(s<td)b.m.position.set(lerp(b.x,x1,s/td),R+h-(G/2)*(s-T1)**2,b.z);else b.m.position.set(x1+vx*1.0*(s-td),R+EDGE,b.z);b.m.material.emissiveIntensity=1.3}
export function shots(L,api){const T=i=>L[i].t0,Z=i=>L[i].t1;const b0=balls[0],b1=balls[1];const hit=b=>V(b.x,R+.1,b.z);
 const pj=(x,y,z)=>{const v=V(x,y,z).project(C);return[(v.x+1)*960,(1-v.y)*540]};
 const lev=(e,c,s,a)=>{if(a<=0)return;const g=api.g,p=pj(-1.15,e+R,.9),q=pj(XR+.35,e+R,.9);g.save();g.globalAlpha=a*.9;g.strokeStyle=c;g.lineWidth=4;g.setLineDash([14,12]);g.beginPath();g.moveTo(...p);g.lineTo(...q);g.stroke();g.restore();api.text(s,p[0]-22,p[1],{s:36,al:'right',a,c})};
 const th1=T(17)+1.0,th2=T(18)+.75;const ms=[];{const r=rng(12);for(let i=0;i<9;i++)ms.push({t:T(19)+.2+i*.42,x:-1.6+r()*2.7,z:-2.4+r()*3.6})}
 const th3=T(20)+3.0;
 return[{t:T(16)-.5,n:'pit',fi:.5,f:(t,u,d)=>{const q=ss(0,d,u);look(C,V(lerp(-.4,.5,q),lerp(5.4,3.7,q),lerp(10.6,9.0,q)),V(.5,lerp(1.1,1.25,q),0));pose(t);api.FX.bloom=.3;api.draw(S,C);api.over(()=>{const a=ss(T(16)+1.2,T(16)+1.7,t);const p=pj(-.35,0,2.12);api.text('Inside the metal',p[0],p[1],{s:40,a});const e=pj(5,1.6,D);api.text('Free',e[0],e[1],{s:40,a:ss(T(16)+4.6,T(16)+5.1,t)});const x=pj(XR+.3,EDGE+.45,D);api.text('The edge',x[0],x[1]-10,{s:40,a:ss(T(16)+6,T(16)+6.5,t)})})}},
 {t:T(17)-.3,n:'red-hop',f:(t,u,d)=>{const q=u/d;look(C,V(lerp(-.2,.1,q),2.9,lerp(8.0,7.6,q)),V(.55,1.4,0));pose(t);arrive(pr,t,th1,hit(b0));red(b0,t,th1);flash(t,th1,hit(b0),RC);api.FX.bloom=.32;api.draw(S,C);const a=ss(.1,.5,u);api.over(()=>{lev(2.36,'#ffffff','Needed: 2.36',a);lev(1.77,'#ff6257','Red gives: 1.77',ss(th1,th1+.4,t))})}},
 {t:T(18)-.4,n:'blue-hop',f:(t,u,d)=>{const q=ss(0,d,u);look(C,V(lerp(.1,1.6,q),lerp(2.9,3.4,q),lerp(7.6,8.2,q)),V(lerp(.55,1.5,q),lerp(1.4,1.7,q),0));pose(t);arrive(pb,t,th2,hit(b0));blue(b0,t,th2);flash(t,th2,hit(b0),BC);api.FX.bloom=.32;api.draw(S,C);api.over(()=>{lev(2.36,'#ffffff','Needed: 2.36',1);lev(2.76,'#6f9dff','Blue gives: 2.76',ss(th2,th2+.4,t));const p=b0.m.position,[x,y]=pj(p.x,p.y+.5,p.z);api.text('0.40 left over',x,y-10,{s:42,c:'#ffdc80',a:ss(T(18)+3.6,T(18)+4.1,t)*(1-ss(d-.5,d-.1,u))})})}},
 {t:T(19)-.3,n:'miss',f:(t,u,d)=>{const q=u/d;look(C,V(lerp(-.8,-.3,q),lerp(4.3,4.0,q),lerp(8.6,8.2,q)),V(.4,1.0,0));pose(t);let k=0;
   // packets that go in without freeing anything (absorbed as heat)
   const near=ms.filter(m=>m.t>t).slice(0,1);near.forEach(m=>arrive(pb,t,m.t,V(m.x,0,m.z)));const la=ms.filter(m=>m.t<=t).pop();if(la)flash(t,la.t,V(la.x,.05,la.z),BC);api.FX.bloom=.3;api.draw(S,C)}},
 {t:T(20)-.35,n:'saveup',fo:.4,f:(t,u,d)=>{const q=ss(0,d,u);look(C,V(lerp(-.6,-.1,q),lerp(2.4,2.8,q),lerp(6.8,7.3,q)),V(.35,1.15,0));const T1=tr(1.77),g0=th3+2*T1,j=Math.exp(-Math.max(0,t-g0)*.55)*ss(g0-.02,g0+.12,t);pose(t,{j});arrive(pr,t,th3,hit(b0));red(b0,t,th3);flash(t,th3,hit(b0),RC);const th4=Z(20)+.1;arrive(pr,t,th4,hit(b0));if(t>g0){halo.visible=true;halo.position.set(b0.x,.12,b0.z);halo.material.color.setRGB(.9,.22,.06).multiplyScalar(.7*j);const s=1.2+3.5*(1-Math.exp(-(t-g0)));halo.scale.set(s,s*.4,1)}
   api.FX.bloom=.32;api.draw(S,C);api.over(()=>{const a=ss(g0+.1,g0+.6,t);pill(api,'Extra energy lost in a few millionths of a billionth of a second',905,a);pill(api,'Next hit, even in strong light: a quarter of a second or more',985,ss(Z(20)-2.4,Z(20)-1.9,t))})}}]}
