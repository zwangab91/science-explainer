import * as T from 'three';import {V,ss,lin,lerp,clamp,cam,look,rng,canvasTex} from './util.js';import {env,glassMat,beamMat,sprite,dots,ECOL,table,bar} from './kit.js';import {condSampler,yieldAt,rgb,hf,PHI} from './phys.js';
let api_hideM=false,M,S,C,A,ap,pl,spot,beam,lens,lglow,wash,E,needle,glass,mL,patch;const PX=-1.35,PY=1.5,CX=1.45;
export async function init(api){A=api;S=new T.Scene();S.background=new T.Color(.0035,.0045,.008);S.environment=env(api.R,.8);S.environmentIntensity=.42;C=cam(32);
 S.add(await table());const brass=new T.MeshStandardMaterial({color:0xc8964a,metalness:1,roughness:.26}),dark=new T.MeshStandardMaterial({color:0x15161a,metalness:.6,roughness:.4}),wood=new T.MeshStandardMaterial({color:0x3a1f12,roughness:.35});
 const add=(g,m,x,y,z,p=S)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=true;o.receiveShadow=true;p.add(o);return o};
 // glass tube
 const pr=[];for(let i=0;i<=14;i++){const a=i/14*Math.PI/2;pr.push(new T.Vector2(.92*Math.sin(a)+.001,-2.05-.55*Math.cos(a)+.0))}for(let i=0;i<=14;i++){const a=Math.PI/2-i/14*Math.PI/2;pr.push(new T.Vector2(.92*Math.sin(a)+.001,2.05+.55*Math.cos(a)))}
 glass=new T.Mesh(new T.LatheGeometry(pr,96),glassMat(0x9fb4d8,.36,2.8));glass.rotation.z=-Math.PI/2;glass.position.set(0,PY,0);glass.renderOrder=5;S.add(glass);
 for(const s of[-1,1]){add(new T.BoxGeometry(.34,.62,1.5),wood,s*1.75,.31,0);const r=add(new T.TorusGeometry(.95,.055,14,60),brass,s*1.75,PY,0);r.rotation.y=Math.PI/2;const c=add(new T.CylinderGeometry(.2,.26,.34,40),brass,s*2.72,PY,0);c.rotation.z=Math.PI/2}
 // sodium plate, facing +x and a little up/front toward the lamp
 pl=new T.Group();pl.position.set(PX,PY,0);S.add(pl);const na=new T.MeshStandardMaterial({color:0xd9d4cc,metalness:.75,roughness:.45,side:T.DoubleSide});const d=add(new T.CylinderGeometry(.62,.62,.07,96),na,0,0,0,pl);d.rotation.z=Math.PI/2;const rm=add(new T.TorusGeometry(.63,.03,12,80),brass,0,0,0,pl);rm.rotation.y=Math.PI/2;
 const rod=(x0,x1)=>{const o=add(new T.CylinderGeometry(.035,.035,Math.abs(x1-x0),16),brass,(x0+x1)/2,PY,0);o.rotation.z=Math.PI/2};rod(-2.65,PX);rod(CX,2.65);
 const col=add(new T.TorusGeometry(.56,.035,12,80),brass,CX,PY,0);col.rotation.y=Math.PI/2;for(let i=-3;i<=3;i++){const h=2*Math.sqrt(.56*.56-(i*.15)**2);const a=add(new T.CylinderGeometry(.009,.009,h,8),brass,CX,PY,i*.15);const b=add(new T.CylinderGeometry(.009,.009,h,8),brass,CX,PY+i*.15,0);b.rotation.x=Math.PI/2}
 patch=sprite(0xffffff,1);patch.position.set(PX+.08,PY,0);patch.scale.set(2,2,1);S.add(patch);
 // lamp up right behind
 const lp=V(1.9,4.35,1.1),aim=V(PX+.04,PY,0),dir=aim.clone().sub(lp).normalize();const L=new T.Group();L.position.copy(lp);L.quaternion.setFromUnitVectors(V(0,1,0),dir);S.add(L);
 add(new T.CylinderGeometry(.34,.42,1.15,48),dark,0,-.62,0,L);add(new T.CylinderGeometry(.45,.45,.14,48),brass,0,-.03,0,L);lens=add(new T.CylinderGeometry(.36,.36,.05,48),new T.MeshBasicMaterial({color:0}),0,.05,0,L);lens.castShadow=false;
 lglow=sprite(0xffffff,1);lglow.position.set(0,.1,0);L.add(lglow);const st=add(new T.CylinderGeometry(.05,.05,5.6,16),dark,2.55,2.4,1.55-.9);add(new T.CylinderGeometry(.5,.6,.1,40),dark,2.55,.05,.65);
 const D=lp.distanceTo(aim);beam=new T.Mesh(new T.CylinderGeometry(.58,.36,D-.1,64,1,true),beamMat());beam.position.y=D/2+.05;beam.renderOrder=4;L.add(beam);beam.material.uniforms.k.value=0;
 // UV v runs up from lens(y small) => dim with distance handled in shader
 spot=new T.SpotLight(0xffffff,0,0,.2,.45,1.2);spot.position.copy(lp);spot.target.position.copy(aim);spot.castShadow=true;spot.shadow.mapSize.set(1024,1024);spot.shadow.bias=-.0005;S.add(spot,spot.target);
 wash=new T.PointLight(0xffffff,0,12,1.6);wash.position.set(PX+1,PY+.2,.9);S.add(wash);
 const key=new T.SpotLight(0xffd9b0,95,0,.6,.9,1.6);key.position.set(-5,6,5);key.target.position.set(0,.8,0);S.add(key,key.target);const rim=new T.SpotLight(0x6f92ff,70,0,.6,.9,1.6);rim.position.set(4,5,-7);rim.target.position.set(0,1,0);S.add(rim,rim.target);
 // meter
 M=new T.Group();M.position.set(.05,.0,1.95);M.rotation.y=.0;S.add(M);add(new T.BoxGeometry(1.5,.95,.5),wood,0,.475,0,M);const face=canvasTex(1024,640,(g,w,h)=>{g.fillStyle='#efe6cf';g.fillRect(0,0,w,h);g.strokeStyle='#222';g.fillStyle='#222';g.lineWidth=5;g.beginPath();g.arc(512,560,400,Math.PI*1.2,Math.PI*1.8);g.stroke();for(let i=0;i<=20;i++){const a=Math.PI*(1.2+.6*i/20),l=i%5?26:52;g.beginPath();g.moveTo(512+400*Math.cos(a),560+400*Math.sin(a));g.lineTo(512+(400-l)*Math.cos(a),560+(400-l)*Math.sin(a));g.stroke()}g.font='600 50px Inter';g.textAlign='center';g.fillText('CURRENT',512,520);g.font='600 58px Inter';g.fillText('0',512+455*Math.cos(Math.PI*1.2),560+455*Math.sin(Math.PI*1.2)+10)});
 const fm=new T.Mesh(new T.PlaneGeometry(1.28,.8),new T.MeshStandardMaterial({map:face,roughness:.6,emissive:0xffffff,emissiveMap:face,emissiveIntensity:.10}));fm.position.set(0,.48,.256);M.add(fm);needle=new T.Group();needle.position.set(0,.48-.4+.1,.27);M.add(needle);const nd=new T.Mesh(new T.BoxGeometry(.012,.5,.006),new T.MeshBasicMaterial({color:0x8a1010}));nd.position.y=.25;needle.add(nd);
 const fr=new T.Mesh(new T.PlaneGeometry(1.28,.8),glassMat(0xffffff,.12,2));fr.position.set(0,.48,.29);M.add(fr);
 const wire=(p,c)=>{const o=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(p),90,.028,10),new T.MeshStandardMaterial({color:c,roughness:.5}));o.castShadow=true;S.add(o)};
 wire([V(-2.88,PY,0),V(-3.25,1.35,.1),V(-3.3,.35,.5),V(-2.5,.03,1.3),V(-1.6,.03,1.9),V(-.95,.1,2),V(-.72,.25,1.95)],0x7a1512);wire([V(2.88,PY,0),V(3.2,1.3,.1),V(3.2,.35,.6),V(2.4,.03,1.4),V(1.6,.03,1.95),V(1,.1,2),V(.8,.25,1.95)],0x14233f);
 E=dots(9000,.066,api.H);E.renderOrder=6;S.add(E)}
const VS=1.75/Math.sqrt(hf(450)-PHI); // on-screen speed per sqrt(eV): same scale in every shot
const PEAK=yieldAt(450);
// Emission history: events drawn from physics for given light programme lam(t), b(t)
function hist(seed,lam,b,t0,t1,gain){gain*=.75;const r=rng(seed),s=condSampler(seed+7),ev=[];let acc=r();const dt=1/240;for(let t=t0;t<t1;t+=dt){const l=lam(t),B=b(t);if(B<=0||hf(l)<PHI-.002)continue;acc+=B*yieldAt(l)/PEAK*gain*dt;while(acc>1){acc-=1;acc+= (r()-.5)*.6;const q=s(l);const a=r()*6.2832,R=.52*Math.sqrt(r()),v=VS*Math.sqrt(q.K),st=Math.sqrt(1-q.ct*q.ct);ev.push({t:t+r()*dt,y:R*Math.cos(a),z:R*Math.sin(a),vx:v*q.ct,vy:v*st*Math.cos(q.ph),vz:v*st*Math.sin(q.ph),K:q.K,l})}}return ev}
function state(t,l,b,ev,rate){const c=rgb(l),k=b;const col=new T.Color(c[0],c[1],c[2]);
 spot.color.copy(col);spot.intensity=150*k;wash.color.copy(col);wash.intensity=2.6*k;beam.material.uniforms.c.value.copy(col);beam.material.uniforms.k.value=.34*Math.pow(k,.55)*(l<500?1.5:1);lens.material.color.copy(col).multiplyScalar(.02+7*Math.pow(k,.6)).addScalar(.35*k);lglow.material.color.copy(col).multiplyScalar(.9*Math.pow(k,.6));const s=1.5+1.7*Math.pow(k,.5);lglow.scale.set(s,s,1);patch.material.color.copy(col).multiplyScalar(.30*Math.pow(k,.7));glass.material.uniforms.tint.value.copy(col).multiplyScalar(.5*Math.pow(k,.7));
 A.FX.bloom=.26;E.begin();let n=0;for(const e of ev){const a=t-e.t;if(a<0||a>9)continue;const tr=Math.hypot(e.vx,e.vy,e.vz);for(let g=0;g<7;g++){const x=a-g*.022;if(x<0)break;const X=PX+.05+e.vx*x,Y=e.y+e.vy*x,Z=e.z+e.vz*x;const rad=Math.hypot(Y,Z);if(rad>.86||X>2.2)continue;if(X>CX&&Math.hypot(e.y+e.vy*(CX-PX)/e.vx,e.z+e.vz*(CX-PX)/e.vx)<.56)continue;const f=1-ss(.7,.86,rad);E.put(X,PY+Y,Z,ECOL,(g?.16*(1-g/7):.85)*f,g?.8-.07*g:1);n++}}E.end();
 M.visible=!api_hideM;api_hideM=false;needle.rotation.z=.94-1.88*clamp(rate)+(rate>.01?.02*Math.sin(t*23)*Math.sin(t*7):0)}
const meas=(ev,t,W=1.2)=>ev.filter(e=>e.t<t&&e.t>t-W).length/W;
export function shots(L,api){const T=i=>L[i].t0,Z=i=>L[i].t1;
 // --- hook
 const r1=T(0)+2.6,up=T(1)+.2,off=T(2)-.35,bl=T(2)+1.7;
 const lam1=t=>t<off+.5?700:450,b1=t=>t<off+.45?ss(r1,r1+.5,t)*(.1+.9*ss(up,up+2.0,t))*1.25*(1-ss(off,off+.4,t)):.11*ss(bl,bl+.25,t);
 const h1=hist(3,lam1,b1,0,T(5),1050);
 // --- controls
 const c0=T(8),bu0=T(8)+3.6,bu1=T(9)+2.2;const lp=[[0,450],[T(10)+2.0,450],[Z(10)-.2,385],[T(11)+.3,385],[T(11)+4.9,527],[T(11)+5.6,532],[T(12)-.2,532],[T(12)+.8,532],[T(12)+2.2,450],[T(12)+3.0,420],[T(12)+3.7,450],[999,450]];
 const pw=(q,t)=>{let i=0;while(i<q.length-2&&t>q[i+1][0])i++;return lerp(q[i][1],q[i+1][1],(x=>x*x*(3-2*x))(lin(q[i][0],q[i+1][0],t)))};
 const lam2=t=>pw(lp,t),bp=[[0,.12],[bu0,.12],[bu1,1],[T(10)-.2,1],[T(10)+1,.42],[T(11)+5.6,.42],[Z(11)-1.0,1],[T(12)+.3,1],[T(12)+1.4,.42],[Z(12)-2.2,.42],[Z(12)-1.0,1],[999,1]],b2=t=>pw(bp,t)*ss(c0-.6,c0-.2,t);
 const h2=hist(11,lam2,b2,c0-.6,T(13),520);
 const mx=(ev,t)=>{const a=ev.filter(e=>e.t<t&&e.t>t-1).map(e=>e.K).sort((x,y)=>x-y);return a.length<4?0:a[Math.floor(a.length*.97)]};
 const ui=(t,a)=>{const l=lam2(t);bar(api,150,965,470,'Brightness',b2(t),a,{c:'#ffffff'});bar(api,725,965,470,'Color',(l-720)/(375-720),a,{spec:[720,375]});
  const n=meas(h2,t,.8)/465,k=hf(l)>PHI+.004?Math.max(0,hf(l)-PHI):0;bar(api,1300,900,470,'How many electrons',n,a,{c:'#ffdc80',nk:1,val:n<.001?'none':''});bar(api,1300,1012,470,'Top speed',Math.sqrt(k/.95),a,{c:'#ff9d5c',nk:1,val:k?'':'—'})};
 const cap=(s,a)=>{if(a>0)api.text(s,960,92,{s:54,a})};
 // --- end
 const e0=T(28)+3.2;const x3=T(28)+1.9,lam3=t=>t<x3?700:450,b3=t=>t<x3?1.2*(1-ss(x3-.3,x3,t)):.12*ss(x3,x3+.25,t);const lam4=t=>450,b4=t=>.13;const h4=hist(22,lam4,b4,Z(28)-1.5,T(29)+9.5,900);const h3=hist(21,lam3,b3,T(28)-2,T(28)+6,900);
 return [
 {t:0,n:'lab-wide',fi:1.0,f:(t,u,d)=>{const q=ss(0,d,t);look(C,V(lerp(1.4,-.2,q),lerp(2.7,2.3,q),lerp(11.2,9.6,q)),V(.0,lerp(2.35,2.25,q),0));state(t,lam1(t),b1(t),h1,0);api.draw(S,C);
   api.over(()=>{api.text('Sodium metal',640,900,{s:40,a:ss(1.2,1.7,t)*(1-ss(4.2,4.7,t))});})}},
 {t:T(1)-.1,n:'lab-red',f:(t,u,d)=>{const q=u/d;look(C,V(lerp(1.5,1.1,q),lerp(2.0,1.95,q),lerp(6.8,6.3,q)),V(-.3,1.3,0));state(t,700,b1(t),h1,0);api.draw(S,C);api.over(()=>{api.text('Current: zero',1290,945,{s:46,a:ss(up+1.8,up+2.3,t)})})}},
 {t:T(2)-.1,n:'lab-blue',f:(t,u,d)=>{const q=ss(0,d,u);look(C,V(lerp(1.1,.5,q),lerp(1.95,1.8,q),lerp(5.2,4.7,q)),V(lerp(-.45,-.1,q),1.55,0));state(t,lam1(t),b1(t),h1,meas(h1,t)/130);api.draw(S,C);api.over(()=>api.text('Electrons (enlarged and slowed down)',960,985,{s:40,a:ss(bl+1.2,bl+1.7,t)*(1-ss(T(3)-.5,T(3)-.1,t))}))}},
 {t:T(3)-.1,n:'lab-q',f:(t,u,d)=>{const q=u/d;look(C,V(lerp(-.3,-.6,q),lerp(2.2,2.3,q),lerp(7.2,7.8,q)),V(0,1.6,0));state(t,450,b1(t),h1,meas(h1,t)/130);api.draw(S,C)}},
 {t:T(4)-.1,n:'title',fo:.6,f:(t,u,d)=>{look(C,V(2.6-.05*u,1.62,2.3),V(-1.6,1.52,-.1));state(t,450,b1(t),h1,.4);api.FX.exp=lerp(1,.6,ss(0,.7,u));api.draw(S,C);const o=ss(.15,.9,u)*(1-ss(d-.7,d-.1,u));api.over(()=>{api.text('The Photoelectric Effect',960,520,{s:134,w:700,a:o,ls:-1})})}},
 {t:T(8)-.5,n:'ctl',fi:.4,f:(t,u,d)=>{const q=u/d;look(C,V(lerp(.7,.35,q),1.95,lerp(6.3,5.8,q)),V(.05,1.02,0));api_hideM=true;state(t,lam2(t),b2(t),h2,meas(h2,t,.8)/465);api.draw(S,C);api.over(()=>{ui(t,ss(.3,.8,u))})}},
 {t:T(10)-.3,n:'ctl2',fo:.4,f:(t,u,d)=>{const q=u/d;look(C,V(lerp(-.2,.3,q),1.95,lerp(5.8,6.1,q)),V(.05,1.02,0));api_hideM=true;state(t,lam2(t),b2(t),h2,meas(h2,t,.8)/465);api.draw(S,C);api.over(()=>{ui(t,1);cap('Bluer light also frees electrons more easily',ss(Z(10)-1.2,Z(10)-.7,t)*(1-ss(T(11)+1.2,T(11)+1.7,t)));cap('Color sets whether, and how fast',ss(T(12)+.2,T(12)+.7,t)*(1-ss(T(12)+3.2,T(12)+3.5,t)));cap('Brightness sets how many',ss(T(12)+3.6,T(12)+4,t))})}},
 {t:T(28)-.45,n:'end-a',fi:.4,f:(t,u,d)=>{const q=u/d;look(C,V(lerp(1.0,.6,q),1.9,lerp(5.6,5.1,q)),V(-.3,1.5,0));state(t,lam3(t),b3(t),h3,meas(h3,t,.6)/110);api.draw(S,C)}},
 {t:Z(28)+.25,n:'end-lab',fo:2.2,f:(t,u,d)=>{const q=ss(0,d,u);look(C,V(lerp(.6,-.8,q),lerp(1.8,2.6,q),lerp(4.9,8.6,q)),V(lerp(-.2,0,q),lerp(1.55,1.75,q),0));state(t,450,b4(t),h4,meas(h4,t)/110);api.draw(S,C);
   api.over(()=>{api.text('Not more light. A bigger packet.',960,120,{s:58,a:ss(Z(29)-.6,Z(29),t)*(1-ss(d-1.6,d-.8,u))})})}}]}
