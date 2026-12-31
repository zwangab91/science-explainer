const DM=+(new URLSearchParams(location.search).get('dm')??.6);
import * as T from 'three';
import {W,H,U,clamp,ss,sm5,mix,rng,mat,buildings,litMat,col,merge,Cars,lights,sky,sample,at,ribbon,roadMat,ground,Post} from '/lib.js';
const TM=await(await fetch('/timing.json')).json();const Q=Object.fromEntries(TM.cues.map(c=>[c.id,c]));const S=i=>Q[i].s,E=i=>Q[i].e;
await document.fonts.load('600 40px "Inter Display"');
const NC=[.16,.72,1],SC=[1,.56,.14],XC=[1,.16,.36],GOLD=[1,.86,.45];const css=(c,a=1)=>`rgba(${c.map(v=>Math.round(255*Math.pow(v,1/1.6))).join(',')},${a})`;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.append(cv);
const R=new T.WebGLRenderer({canvas:cv,antialias:false,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);R.outputColorSpace=T.LinearSRGBColorSpace;R.toneMapping=T.NoToneMapping;
const ov=document.createElement('canvas');ov.width=W;ov.height=H;const g=ov.getContext('2d');const ot=new T.CanvasTexture(ov);ot.premultiplyAlpha=true;ot.generateMipmaps=false;ot.minFilter=T.LinearFilter;
const post=new Post(R),scene=new T.Scene(),cam=new T.PerspectiveCamera(38,W/H,.1,2000);const SKY=sky();scene.add(SKY);
const D=(a,b,c,d)=>[a,b,c,d];const V=(...a)=>new T.Vector3(...a);
// ================= CITY
const city=new T.Group();scene.add(city);
const pH=[-54,2],pW=[54,-2],pN=[-21,-25],pS=[21,25];
const rHN=sample([pH,[-46,-3],[-37,-12],[-28,-20],pN]);
const rNW=sample([pN,[-10,-34],[8,-42],[28,-40],[44,-26],[51,-12],pW]);
const inv=a=>a.map(p=>[-p[0],-p[1]]).reverse();
const rSW=sample(inv([pH,[-46,-3],[-37,-12],[-28,-20],pN]));
const rHS=sample(inv([pN,[-10,-34],[8,-42],[28,-40],[44,-26],[51,-12],pW]));
const rNS=sample([pN,[-12,-15],[0,0],[12,15],pS]);
const rRiv=sample([[-190,-120],[-120,-95],[-70,-62],[-50,-36],[-37,-12],[-22,0],[0,0],[22,0],[37,12],[50,36],[70,62],[120,95],[190,120]],500);
const segs={HN:rHN,NW:rNW,HS:rHS,SW:rSW,NS:rNS};const riverD=(x,z)=>{let m=1e9;for(let i=0;i<=500;i+=2){const p=rRiv.P[i];m=Math.min(m,(p[0]-x)**2+(p[1]-z)**2)}return Math.sqrt(m)};
for(const k of['HN','SW','NS']){const r=segs[k],c=k=='HN'?[-37,-12]:k=='SW'?[37,12]:[0,0];r.y=r.P.map(p=>.08+1.5*Math.exp(-((p[0]-c[0])**2+(p[1]-c[1])**2)/70))}
for(const k of['NW','HS'])segs[k].y=segs[k].P.map(()=>.1);
city.add(ground(3000,[.016,.026,.036]));
{const r=ribbon(rRiv,9,-.02);const m=new T.Mesh(r,mat(`varying vec3 vW;varying vec2 vU;varying float vD;void main(){vU=uv;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vec4 v=viewMatrix*w;vD=-v.z;gl_Position=projectionMatrix*v;}`,
 `varying vec3 vW;varying vec2 vU;varying float vD;void main(){vec2 p=vW.xz;float a=ns(p*vec2(1.2,2.6)+uTime*vec2(.25,.4)),b=ns(p*vec2(2.7,5.)-uTime*vec2(.5,.2));float w=a*.6+b*.4;
 vec3 V=normalize(cameraPosition-vW);float fr=pow(1.-max(V.y,0.),2.5);vec3 c=mix(vec3(.005,.018,.04),vec3(.03,.075,.16),fr+.2*w);c=mix(c,vec3(.42,.27,.22),uDawn*(fr*.7+.15));c+=vec3(.35,.5,.8)*pow(w,11.)*1.3;
 float ed=min(vU.y,1.-vU.y);c*=smoothstep(0.,.06,ed)*.7+.3;gl_FragColor=vec4(fogit(c,vD),1.);}`,{}, {side:T.DoubleSide}));m.position.y=0.02;city.add(m)}
const RM={};for(const[k,w,l]of[['HN',1.1,1],['SW',1.1,1],['NW',3,3],['HS',3,3],['NS',2,2]]){const m=roadMat(l,w,segs[k].L);RM[k]=m.uniforms;const me=new T.Mesh(ribbon(segs[k],w,k=='NS'?.03:0,l>1?5:0),m);city.add(me)}
{ // bridges: towers+cables
 const mk=(r,cx,cz,wd)=>{const gs=[];let ic=0,bd=1e9;r.P.forEach((p,i)=>{const d=(p[0]-cx)**2+(p[1]-cz)**2;if(d<bd){bd=d;ic=i}});const step=r.L/r.n,o=i=>clamp(Math.round(ic+i/step),0,r.n);const gg=new T.Group();
  const th=5.2,tw=[-4.6,4.6];const cyl=(a,b,rad,c,gl)=>{const d=b.clone().sub(a),q=new T.CylinderGeometry(rad,rad,d.length(),6);q.applyQuaternion(new T.Quaternion().setFromUnitVectors(V(0,1,0),d.clone().normalize()));const m=a.clone().add(b).multiplyScalar(.5);q.translate(m.x,m.y,m.z);gs.push(col(q,c,gl))};
  const P=(s,side,y)=>{const i=o(s),p=r.P[i],n=r.N[i];return V(p[0]-n[1]*side*wd,(y??r.y[i]),p[1]+n[0]*side*wd)};
  for(const side of[-1,1]){for(const s of tw)cyl(P(s,side,-.2),P(s,side,th),.13,[.34,.42,.6],0);
   const cab=s=>{const u=(s-tw[0])/(tw[1]-tw[0]);return s<tw[0]?mix(th,r.y[o(s)]+.1,clamp((tw[0]-s)/7)**.8):s>tw[1]?mix(th,r.y[o(s)]+.1,clamp((s-tw[1])/7)**.8):mix(th,2.3,1-(2*u-1)**2)};
   let pr=null;for(let s=-11.6;s<=11.6;s+=.58){const p=P(s,side,cab(s));if(pr)cyl(pr,p,.035,[.55,.75,1],1.1);if(Math.abs(s)<11)cyl(p,P(s,side,r.y[o(s)]),.012,[.4,.55,.8],.5);pr=p}}
  for(const s of tw)for(const y of[th*.97,th*.62])cyl(P(s,-1,y),P(s,1,y),.1,[.34,.42,.6],0);
  const m=new T.Mesh(merge(gs),litMat());gg.add(m);gg.add(lights(tw.flatMap(s=>[-1,1].flatMap(d=>P(s,d,th+.15).toArray())),.7,[1,.25,.2]));city.add(gg);return gg};
 mk(rHN,-37,-12,.75);mk(rSW,37,12,.75);city.xb=mk(rNS,0,0,1.25)}
const allR=Object.values(segs).flatMap(r=>r.P.filter((_,i)=>i%4==0));const roadD=(x,z)=>{let m=1e9;for(const p of allR)m=Math.min(m,(p[0]-x)**2+(p[1]-z)**2);return Math.sqrt(m)};
{const r=rng(7),B=[],TR=[];const ok=(x,z,m)=>roadD(x,z)>m+1.6&&riverD(x,z)>m+5;
 for(let i=0;i<2600&&B.length<330;i++){const a=r()*6.28,d=Math.sqrt(r())*24,x=70+Math.cos(a)*d*.9,z=-3+Math.sin(a)*d*1.35,w=1.6+r()*2.2,dd=1.6+r()*2.2;if(!ok(x,z,Math.max(w,dd)*.7)||B.some(b=>Math.abs(b.x-x)<(b.w+w)/2+.35&&Math.abs(b.z-z)<(b.d+dd)/2+.35))continue;
  const h=(3+22*Math.exp(-((x-70)**2+(z+3)**2)/150)*(.45+r()*.75))+r()*3;B.push({x,z,w,d:dd,h,warm:r()*.7,seed:r(),cell:.62});if(h>12&&r()>.4)B.push({x,z,w:w*.6,d:dd*.6,h:h*1.16,warm:r()*.6,seed:r(),cell:.62})}
 const nd=B.length;for(let i=0;i<3000&&B.length<nd+190;i++){const a=r()*6.28,d=Math.sqrt(r())*22,x=-72+Math.cos(a)*d,z=3+Math.sin(a)*d*1.3,w=1+r()*.6;if(!ok(x,z,1.2)||B.slice(nd).some(b=>Math.hypot(b.x-x,b.z-z)<2.4))continue;B.push({x,z,w,d:1+r()*.6,h:.8+r()*.7,warm:1,seed:r(),cell:.5})}
 const n2=B.length;for(let i=0;i<3000&&B.length<n2+170;i++){const x=-60+r()*120,z=-62+r()*124,w=1+r()*1.5;if(!ok(x,z,1.6)||r()>.35+.6*Math.exp(-((Math.abs(x)-45)**2)/300)||B.slice(n2).some(b=>Math.hypot(b.x-x,b.z-z)<3))continue;B.push({x,z,w,d:1+r()*1.5,h:.8+r()*r()*4*(x>10?1.4:.7),warm:.5+r()*.5,seed:r(),cell:.55})}
 city.add(buildings(B));
 const tg=merge([[.55,1.1,.75],[.42,1,1.3],[.28,.8,1.8]].map(([a,b,y])=>{const c=new T.ConeGeometry(a,b,7);c.translate(0,y,0);return col(c,[.028,.062,.06])}));const ti=new T.InstancedMesh(tg,litMat(),1900),M=new T.Matrix4();let n=0;
 for(let i=0;i<12000&&n<1900;i++){const x=(r()-.5)*260,z=(r()-.5)*200;const c=Math.sin(x*.09+2)*Math.cos(z*.11)+r()*.8;if(c<.35||!ok(x,z,.6)||(Math.hypot(x-70,(z+3)/1.35)<24)||B.some(b=>Math.hypot(b.x-x,b.z-z)<b.w*.7+.6))continue;const s=.6+r()*.9;M.makeScale(s,s*(.8+r()*.6),s);M.setPosition(x,0,z);ti.setMatrixAt(n++,M)}ti.count=n;ti.frustumCulled=false;city.add(ti);
 const L=[];for(const k of['HN','NW','HS','SW']){const R0=segs[k],w=(k=='NW'||k=='HS')?1.9:.85;for(let s=1.5;s<R0.L;s+=3.6){const p=at(R0,s);for(const d of[-1,1])L.push(p.x-p.dz*d*w,p.y+.6,p.z+p.dx*d*w)}}city.add(lights(L,.42,[1,.62,.28].map(v=>v*.55)));
 const H1=[];for(const b of B)if(b.h>16)H1.push(b.x,b.h+.3,b.z);city.add(lights(H1,.6,[1,.15,.12]))}
const cars=new Cars(900,city,1.25);
// column of light for hero
const beam=new T.Mesh((()=>{const q=new T.CylinderGeometry(.28,.28,16,20,1,true);q.translate(0,8,0);return q})(),mat(`varying vec2 vU;varying vec3 vN,vV;void main(){vU=uv;vN=normalize(normalMatrix*normal);vec4 v=modelViewMatrix*vec4(position,1.);vV=normalize(-v.xyz);gl_Position=projectionMatrix*v;}`,`varying vec2 vU;varying vec3 vN,vV;uniform float uA;void main(){float a=pow(abs(dot(vN,vV)),1.5)*pow(1.-vU.y,1.8);gl_FragColor=vec4(vec3(1.,.8,.35)*a*uA,1.);}`,{uA:{value:0}},{blending:T.AdditiveBlending,transparent:true,depthWrite:false,side:T.DoubleSide}));city.add(beam);
// ---- simulation. minutes->visual seconds
const KT=.125,FL=14,DT=1/60;
const share=t=>{ // {N,S,X}
 if(t<S('c1')-.05)return[.5,.5,0];
 if(t<S('d2')){const k=ss(S('c2')+1.6,S('c3')+2.2,t);return[1-.5*k,.5*k,0]}
 if(t<S('e1')+.6){const x=ss(S('d3')-.3,S('d5')+.8,t)**1.25;return[(1-x)/2,(1-x)/2,x]}
 return[.5,.5,0]};
const frozen=t=>ss(S('c4')+.2,S('c4')+.9,t)*(1-ss(S('c9')-.2,S('c9')+1.2,t));
const minutes=p=>{const a=(p[0]+p[2])*40,b=(p[1]+p[2])*40;return{hn:a,sw:b,N:a+45,S:b+45,X:a+b}};
let sim;const PATH={0:['HN','NW'],1:['HS','SW'],2:['HN','NS','SW']};
function reset(t0){sim={t:t0,c:[],acc:0,err:[0,0,0],id:0,sp:null}}
function step(dt,pfix){const p=pfix||share(sim.t),m=minutes(p),fz=pfix?0:frozen(sim.t);const v={HN:rHN.L/(Math.max(m.hn,9)*KT),SW:rSW.L/(Math.max(m.sw,9)*KT),NW:rNW.L/(45*KT),HS:rHS.L/(45*KT),NS:42};
 if(!sim.sp)sim.sp=v;for(const k in v)sim.sp[k]+= (v[k]-sim.sp[k])*Math.min(1,dt*1.6);const q=dt*(1-fz);
 sim.acc+=q*FL;while(sim.acc>1){sim.acc--;for(let i=0;i<3;i++)sim.err[i]+=p[i];let b=0;for(let i=1;i<3;i++)if(sim.err[i]>sim.err[b])b=i;sim.err[b]--;sim.c.push({r:b,k:0,s:sim.acc/FL*sim.sp[PATH[b][0]],id:sim.id++})}
 for(const c of sim.c){let k=PATH[c.r][c.k];c.s+=sim.sp[k]*q;if(c.s>segs[k].L){const ex=(c.s-segs[k].L)/sim.sp[k];c.k++;k=PATH[c.r][c.k];c.s=k?ex*sim.sp[k]:0}}
 sim.c=sim.c.filter(c=>c.k<PATH[c.r].length);sim.t+=dt}
const CUT=[S('b1')-4,S('c1')-.04];
function simTo(t){if(t<CUT[0])return;for(;;){if(!sim||(sim.t<CUT[1]&&t>=CUT[1])){const t0=t>=CUT[1]?CUT[1]:CUT[0];reset(t0);const p=share(t0+.02);for(let i=0;i<60*16;i++){step(DT,p);sim.t=t0}}
 while(sim.t+DT*.5<t){step(DT)}return}}
const laneOff=(k,c)=>lane0(k,c)*ss(0,6,Math.min(c.s,segs[k].L-c.s));const lane0=(k,c)=>k=='NW'||k=='HS'?((c.id*7)%3-1)*.95:k=='NS'?((c.id%2)-.5)*.95:0;
const CC=[NC,SC,XC];let heroPos=null;const FAR=()=>ss(48,100,cam.position.length());
function drawCars(t){cars.begin();const fz=frozen(t),t7=S('c7');let hero=null;
 if(t>S('c4')-.5&&t<S('c9')+3){let b=1e9;for(const c of sim.c)if(c.r==0&&c.k==0){const d=Math.abs(c.s-rHN.L*.30);if(d<b&&(sim.heroId==null||sim.heroId==c.id)){b=d;hero=c}}if(hero&&fz>.99)sim.heroId=hero.id}
 heroPos=null;
 for(const c of sim.c){const k=PATH[c.r][c.k],R0=segs[k],p=at(R0,c.s),o=laneOff(k,c);let br=1.35,cl=CC[c.r],s=.62;
  if(fz>0){const isH=c===hero;br=mix(1.35,isH?2.4:.5,fz*(1-ss(t7,t7+1,t)*.0));if(isH){cl=GOLD;s=.62+.3*fz;heroPos=p}
   const wv=(t-t7)*34,dd=Math.hypot(p.x+45,p.z+8);if(!isH&&t>t7){const lit=ss(0,3,wv-dd);br=mix(br,1.5,lit);const fl=Math.exp(-(((wv-dd)/5)**2));br+=fl*2.5}}
  cars.add(p.x-p.dz*o,p.y+.06,p.z+p.dx*o,Math.atan2(-p.dz,p.dx),s*(1+.5*FAR()),cl,br*(1+.35*FAR()),4.2,Math.atan(p.sl))}
 // solo driver on shortcut / going back
 const solo=(t0,t1,ks,c)=>{if(t<t0||t>t1)return;const tot=ks.map(k=>segs[k].L),u=(t-t0)/(t1-t0);let s=u*tot.reduce((a,b)=>a+b),i=0;while(i<ks.length-1&&s>tot[i]){s-=tot[i];i++}const p=at(segs[ks[i]],s);heroPos=p;cars.add(p.x,p.y+.1,p.z,Math.atan2(-p.dz,p.dx),.95,c,2.2,3.6,Math.atan(p.sl))};
 solo(S('d2')+.5,E('d2')-.6,['HN','NS','SW'],GOLD);solo(S('d7')+1.6,E('d7')+.2,['HN','NW'],GOLD);
 cars.end();beam.material.uniforms.uA.value=0;if(heroPos){beam.position.set(heroPos.x,heroPos.y,heroPos.z);beam.material.uniforms.uA.value=(t<S('c9')?fz*(1-.7*ss(S('c7'),S('c7')+1,t)):.8)*(cam.position.distanceTo(beam.position)<30?.35:1.1)}}
// ================= MANHATTAN
const man=new T.Group();scene.add(man);man.add(ground(700,[.02,.022,.03]));
const RZ=15,AX=44,MC=new Cars(1500,man,.9);const ROW0={u:null};
{const r=rng(42),B=[];for(let a=-4;a<=4;a++)for(let z=-9;z<=9;z++){const x0=a*AX+3.2,z0=z*RZ+(z==0?3.6:2.2),zz=(z+1)*RZ-(z==-1?3.6:2.2),n=3+(r()*2|0);let x=x0;const wT=AX-6.4;for(let i=0;i<n;i++){const w=wT/n;const h=(7+r()*r()*(z==0||z==-1?22:30))*(1-.2*Math.abs(z)/9);const dd=zz-z0;B.push({x:x+w/2,z:(z0+zz)/2,w:w-.3,d:dd,h,warm:r()*.8,seed:r(),cell:1.15});if(h>26)B.push({x:x+w/2,z:(z0+zz)/2,w:w*.6,d:dd*.6,h:h*1.22,warm:r()*.6,seed:r(),cell:1.15});x+=w}}
 man.add(buildings(B));const L=[];
 for(let z=-8;z<=9;z++){const R0=sample([[-200,z*RZ],[0,z*RZ],[200,z*RZ]],60);const w=z==0?6.4:3.8,m=roadMat(z==0?4:2,w,400);if(z==0)ROW0.u=m.uniforms;man.add(new T.Mesh(ribbon(R0,w),m));for(let x=-198;x<200;x+=9)for(const d of[-1,1])L.push(x,2.2,z*RZ+d*(w/2+.3))}
 for(let a=-4;a<=5;a++){const R0=sample([[a*AX,-160],[a*AX,0],[a*AX,160]],60);const me=new T.Mesh(ribbon(R0,5.4,-.02),roadMat(4,5.4,320));man.add(me)}
 man.add(lights(L,.6,[1,.62,.28].map(v=>v*.6)));
 // people for the street fair
 const pg=merge([col((()=>{const c=new T.CapsuleGeometry(.16,.5,3,8);c.translate(0,.42,0);return c})(),[1,1,1],-1),col((()=>{const c=new T.SphereGeometry(.14,8,6);c.translate(0,.98,0);return c})(),[.75,.55,.42])]);
 const pi=new T.InstancedMesh(pg,litMat(),1100),M=new T.Matrix4(),C=new T.Color();for(let i=0;i<1100;i++){M.makeRotationY(r()*6);M.setPosition((r()-.5)*170,.05,(r()-.5)*5.6);pi.setMatrixAt(i,M);C.setHSL(.25+r()*.25+(r()>.7?.4:0),.6,.45);pi.setColorAt(i,C)}pi.frustumCulled=false;man.add(pi);man.pp=pi;
 const bg=[];for(const x of[-88,88,-44,44,0])for(const s of[-1,1])for(let k=-2;k<=2;k++){const q=new T.BoxGeometry(.25,.9,1.05);q.translate(x+s*3.4,.5,k*1.2);bg.push(col(q,k%2?[1,.25,.08]:[1,.8,.6],1.6))}man.bar=new T.Mesh(merge(bg),litMat());man.add(man.bar)}
function drawMan(t){const J=t>22.49;const cl=J?0:ss(S('a1')+3.0,S('a1')+4.6,t),fl=J?0:ss(S('a3'),S('a3')+1.8,t);MC.begin();const jam=2.2,fast=15;
 // integral of speed
 const tt=S('a3');const adv=J?jam*(t-22):jam*Math.min(t,tt)+(t>tt?(t-tt)*mix(jam,fast,.0)+ (fast-jam)*(()=>{const u=t-tt;return u<1.8?1.8*((u/1.8)**3-(u/1.8)**4/2):u-.9})():0);
 for(let z=-8;z<=9;z++){const main=z==0,ln=main?[-2.4,-.8,.8,2.4]:[-.85,.85];ln.forEach((o,li)=>{const dir=main?(li<2?-1:1):(z%2?1:-1);const gap=main?3.1:3.3,n=main?52:46;
  for(let i=0;i<n;i++){const wob=((i*37+z*11+li*5)%17)/17*1.1;const L=n*gap*1.0;const base=i*gap+wob+li*1.3;const sp=1+fl*.55;let x=((base+adv*dir)%L+L)%L-L/2;if(!main&&fl>0&&(i*7+z)%10<fl*4.5)continue;
   let k=1;if(main){if(cl>.985)continue;x+=dir*cl*cl*210;if(Math.abs(x)>200)continue;}
   const red=fl;const pc=[[.7,.62,.12],[.75,.5,.08],[.35,.38,.45],[.5,.1,.08],[.12,.2,.4],[.6,.6,.62]][(i*5+li*3)%6];const c=main?pc:[mix(1,.25,red),mix(.28,.8,red),mix(.16,.85,red)];MC.add(x*(1),.05,z*RZ+o,dir>0?0:Math.PI,main?2.3*(.3+.7*k):2.1,c,.5*k+.1,2.6)}})}
 MC.end();man.pp.count=J?0:Math.round(1100*ss(S('a1')+4.2,S('a3')+1.5,t));man.pp.visible=man.pp.count>0;man.bar.visible=cl>.55;man.bar.position.y=mix(-1.4,0,sm5((cl-.55)/.45));
 ROW0.u.uHC.value.setRGB(.25,1,.55);ROW0.u.uHi.value=.7*cl*ss(S('a1')+3.6,S('a1')+5,t)}
// ================= SWEDEN
const swe=new T.Group();scene.add(swe);swe.add(ground(900,[.022,.04,.04]));
{const R0=sample([[0,60],[0,0],[0,-300]],300);const m=roadMat(2,9,360);m.uniforms.uDim.value=1.5;swe.add(new T.Mesh(ribbon(R0,9),m));const r=rng(5);
 const tg=merge([0,1,2].map(i=>{const c=new T.ConeGeometry(1.5-i*.38,2.6,14);c.translate(0,1.9+i*1.5,0);return col(c,[.035,.08,.07])}).concat([(()=>{const c=new T.CylinderGeometry(.2,.25,1.4,6);c.translate(0,.5,0);return col(c,[.08,.05,.04])})()]));
 const ti=new T.InstancedMesh(tg,litMat(),900),M=new T.Matrix4();for(let i=0;i<900;i++){const s=1+r()*1.5,x=(r()>.5?1:-1)*(13+r()*r()*110),z=40-r()*330;M.makeScale(s,s*(1+r()*.5),s);M.setPosition(x,0,z);ti.setMatrixAt(i,M)}ti.frustumCulled=false;swe.add(ti);
 const L=[],ps=[];for(let z=40;z>-300;z-=22)for(const d of[-1,1]){L.push(d*5.4,7,z);const c=new T.CylinderGeometry(.07,.1,7,6);c.translate(d*6.6,3.5,z);ps.push(col(c,[.3,.35,.45]));const c2=new T.BoxGeometry(1.4,.1,.12);c2.translate(d*6,7,z);ps.push(col(c2,[.3,.35,.45]))}swe.add(new T.Mesh(merge(ps),litMat()));swe.add(lights(L,1.5,[1,.75,.45]))}
const SCAR=new Cars(120,swe,.55);const SWP=[S('f4')+3.6,S('f4')+5.8],STOP=S('f4')+2.9,GO=S('f4')+6.3;
const sweD=t=>{const v=13;let d=v*Math.min(t,STOP-1)+(t>STOP-1?(()=>{const u=clamp((t-STOP+1)/1.2);return v*1.2*(u-u*u/2)})():0)+(t>GO?(()=>{const u=t-GO;return u<1.5?v*u*u/3:v*(u-.75)})():0);
 const k=sm5((t-SWP[0])/(SWP[1]-SWP[0]));return d+k*3};const SMID=sweD((SWP[0]+SWP[1])/2);
function drawSwe(t){SCAR.begin();const d=sweD(t),k=sm5((t-SWP[0])/(SWP[1]-SWP[0]));const dk=(k>0&&k<1)?Math.sin(k*Math.PI)*.38:0,G=15;
 const cs=[[.75,.12,.1],[.15,.35,.7],[.85,.8,.68],[.12,.5,.42],[.9,.55,.12],[.6,.65,.7]];
 for(let i=0;i<22;i++){const L=22*G;if(t>S('f4')-.02&&i%3)continue;const z1=((i*G-d)%L+L)%L-280,z2=((i*G+7.5+d-2*SMID+40*G)%L+L)%L-280;const x=mix(-2.25,2.25,k);
  SCAR.add(x,.02,z1,Math.PI/2-dk,4.3,cs[i*5%6],.6,2.3);SCAR.add(-x,.02,z2,-Math.PI/2-dk,4.3,cs[(i*7+2)%6],.6,2.3)}SCAR.end()}
// ================= PENALTY
const pen=new T.Group();scene.add(pen);
{const gr=ground(260,[.02,.07,.035]);pen.add(gr);
 const lines=[];const bxl=(w,d,x,z)=>{const q=new T.BoxGeometry(w,.02,d);q.translate(x,.01,z);lines.push(col(q,[.8,.9,.85],.55))};bxl(60,.12,0,-11);bxl(.12,5.5,-9.16,-8.25);bxl(.12,5.5,9.16,-8.25);bxl(18.4,.12,0,-5.5);bxl(.12,16.5,-20,-2.75);bxl(.12,16.5,20,-2.75);
 const cy=(a,b,r,c,gl)=>{const A=V(...a),B=V(...b),d=B.clone().sub(A),q=new T.CylinderGeometry(r,r,d.length(),10);q.applyQuaternion(new T.Quaternion().setFromUnitVectors(V(0,1,0),d.clone().normalize()));const m=A.add(B).multiplyScalar(.5);q.translate(m.x,m.y,m.z);lines.push(col(q,c,gl))};
 const w=3.66,h=2.44,z=-11;cy([-w,0,z],[-w,h,z],.06,[1,1,1],1.3);cy([w,0,z],[w,h,z],.06,[1,1,1],1.3);cy([-w,h,z],[w,h,z],.06,[1,1,1],1.3);
 const nc=[.6,.7,.85];for(let i=0;i<=24;i++){const x=-w+i*w/12;cy([x,0,z-2],[x,h,z-1.2],.008,nc,.35);cy([x,h,z],[x,h,z-1.2],.008,nc,.35)}for(let j=0;j<=8;j++){const y=j*h/8,zz=z-2+.8*j/8;cy([-w,y,zz],[w,y,zz],.008,nc,.35);for(const s of[-w,w])cy([s,y,z],[s,y,zz],.008,nc,.35)}
 pen.add(new T.Mesh(merge(lines),litMat()));
 const r=rng(9),P=[];const PC=[];for(let i=0;i<2600;i++){const a=(r()-.5)*2.2,d=36+r()*22;P.push(Math.sin(a)*d*1.5,2+(d-36)*.55+r()*.8,-Math.cos(a)*d+4)}pen.add(lights(P,.35,[.35,.42,.65].map(v=>v*.55)));const F=[];for(const x of[-34,34,-14,14])for(let i=0;i<4;i++)for(let j=0;j<2;j++)F.push(x+i*1.3,21+j*1.3,-52);pen.add(lights(F,2.2,[.8,.9,1]))}
const cap=(r,l,x,y,z,c,rz=0)=>{const q=new T.CapsuleGeometry(r,l,4,12);if(rz)q.rotateZ(rz);q.translate(x,y,z);return col(q,c)};
const KEC=[1,.62,.12],keeper=new T.Group();keeper.add(new T.Mesh(merge([cap(.21,.42,0,1.15,0,KEC),cap(.09,.62,-.13,.44,0,[.12,.14,.2],-.08),cap(.09,.62,.13,.44,0,[.12,.14,.2],.08),col((()=>{const q=new T.SphereGeometry(.14,18,14);q.translate(0,1.72,0);return q})(),[.8,.58,.44])]),litMat({}, {uAmb:{value:1.1}})));
const arms=[-1,1].map(s=>{const a=new T.Group();a.position.set(s*.24,1.38,0);a.add(new T.Mesh(merge([cap(.07,.5,0,.3,0,KEC),col((()=>{const q=new T.SphereGeometry(.12,12,10);q.translate(0,.68,0);return q})(),[.9,1,1],1.2)]),litMat({}, {uAmb:{value:1.1}})));keeper.add(a);return a});pen.add(keeper);
const ball=new T.Mesh(col(new T.IcosahedronGeometry(.13,3),[1,1,1]),litMat({}, {uAmb:{value:1.5}}));{const p=ball.geometry.attributes.position,c=ball.geometry.attributes.color;const ic=new T.IcosahedronGeometry(1,0).attributes.position;for(let i=0;i<p.count;i++){const v=V(p.getX(i),p.getY(i),p.getZ(i)).normalize();let m=0;for(let j=0;j<ic.count;j++)m=Math.max(m,v.dot(V(ic.getX(j),ic.getY(j),ic.getZ(j)).normalize()));if(m>.94)c.setXYZ(i,.05,.05,.07)}}pen.add(ball);
const trailM=c=>mat(`attribute float u;varying float vX;void main(){vX=u;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,`varying float vX;uniform vec3 uC;uniform float uP,uA,uTail;void main(){float a=smoothstep(uP-uTail,uP,vX)*step(vX,uP);gl_FragColor=vec4(uC*a*uA,1.);}`,{uC:{value:new T.Color(...c)},uP:{value:0},uA:{value:0},uTail:{value:.6}},{blending:T.AdditiveBlending,transparent:true,depthWrite:false});
const shotP=(x,y,u)=>V(x*u,.13+(y-.13)*u+.5*Math.sin(u*Math.PI)*.5,-11.4*u);
const mkTrail=(x,y,c,r=.05)=>{const cu=new T.CatmullRomCurve3(Array.from({length:14},(_,i)=>shotP(x,y,i/13)));const q=new T.TubeGeometry(cu,40,r,6);const n=q.attributes.position.count,u=new Float32Array(n);for(let i=0;i<n;i++)u[i]=q.attributes.uv.getX(i);q.setAttribute('u',new T.BufferAttribute(u,1));const m=new T.Mesh(q,trailM(c));pen.add(m);return m};
const g2=S('g2'),g3=S('g3'),g4=S('g4');
// time, shot x,y, keeper dir
const SH=[[24.95,-2.9,1.1,-1],[g2+.35,-2.9,.9,-1],[g2+1.75,-2.8,1.3,-1],[g2+3.1,-3,.8,-1],[g3+.1,2.9,1.2,-1],[g3+1.35,-2.9,.9,-1],[g3+2.6,-3,1.4,1],[g3+3.75,2.8,.8,1]].map(a=>({t:a[0],x:a[1],y:a[2],k:a[3],goal:Math.sign(a[1])!=a[3]}));
SH.forEach(s=>s.m=mkTrail(s.x,s.y,s.goal?[.25,1,.55]:[1,.3,.3]));
const FAN=[];{const r=rng(3);for(let i=0;i<56;i++){const l=i%2?1:-1;const m=mkTrail(l*(1.1+r()*2.4),.25+r()*1.95,l<0?NC:SC,.018);m.d=r();FAN.push(m)}}
const TALLY=[0,0];
function drawPen(t){let cur=SH[0];for(const s of SH)if(t>=s.t-.35)cur=s;const u=(t-cur.t)/.62;let kd=0,rec=0;const next=SH[SH.indexOf(cur)+1];rec=1-ss(cur.t+.95,cur.t+1.2,t);if(u>-.1)kd=ss(-.05,.8,u)*rec;
 keeper.position.set(cur.k*1.35*kd,.02+Math.sin(clamp(kd)*Math.PI)*.12*0+.28*kd,-10.7);keeper.rotation.z=-cur.k*1.22*kd;keeper.position.x+=(1-kd)*Math.sin(t*3.1)*.12;arms[0].rotation.z=mix(2.3,cur.k*.05+.12,kd);arms[1].rotation.z=mix(-2.3,cur.k*.05-.12,kd);
 let p;if(u<0||t>cur.t+1.2)p=V(0,.13,0);else if(cur.goal){p=shotP(cur.x,cur.y,Math.min(u,1.06));if(u>1.06){p.y=Math.max(.13,p.y-(u-1.06)*2.2)}}else{const ut=.92;p=shotP(cur.x,cur.y,Math.min(u,ut));if(u>ut){const b=u-ut;p.z+=b*3.2;p.x-=b*.5;p.y=Math.max(.13,p.y+b*.8-b*b*2.6)}}
 ball.position.copy(p);ball.rotation.set(-t*9,0,t*2);
 for(const s of SH){const q=(t-s.t)/.62;const U0=s.m.material.uniforms;s.m.visible=q>0&&t<s.t+1.2;U0.uP.value=Math.min(q,s.goal?1:.92);U0.uA.value=1.3*(1-ss(s.t+.7,s.t+1.2,t));U0.uTail.value=.9}
 for(const m of FAN){const s=g4+.2+m.d*3;const q=(t-s)/1.1;m.visible=q>0;m.material.uniforms.uP.value=Math.min(1,q);m.material.uniforms.uTail.value=1.6;m.material.uniforms.uA.value=.75}}
// ================= CAMERA
const K=(t,p,l,f=38)=>({t,p,l,f});
const CAMS=[ // shots; each list keyed
 [K(0,[-60,3.2,.6],[0,4.5,0],46),K(S('a1')+3,[-44,5.5,1.5],[20,3,0],46),K(S('a2')+.2,[-52,34,3],[6,0,0],44),K(S('a4'),[-20,78,22],[4,0,0],42),K(S('a5')+3.6,[0,100,20],[2,0,-1],42)],
 [K(22.5,[58,4.2,-1.2],[20,1.4,0],40),K(24.05,[52,5.6,-1.2],[10,1,0],40)],
 [K(24.0,[0,60,1],[0,0,0],40),K(24.86,[0,60,1],[0,0,0],40)],
 [K(24.86,[1.3,1.25,4.6],[-.4,1.1,-10],40),K(26.35,[.9,1.2,3.6],[-.4,1.1,-10],40)],
 [K(26.35,[-46,26,96],[6,2,-4],36),K(S('b1')+.5,[-22,50,104],[2,0,2],36),K(S('b2')-.3,[-16,70,92],[0,0,5],36),K(S('b2')+.9,[-58,15,18],[-34,0,-13],36),K(S('b2')+2.6,[-38,24,22],[-22,0,-22],38),K(S('b3')-.6,[4,40,30],[18,0,-28],38),K(S('b3')+1.2,[-14,56,84],[-12,0,14],38),K(E('b3'),[34,26,46],[30,0,16],38),K(S('b4')+1,[0,36,14],[16,0,-32],38),K(S('b4')+2.8,[8,32,8],[22,0,-34],38),K(S('b5')+1.2,[-50,9,8],[-37,1,-12],38),K(S('c1')-.05,[-46,7.5,6],[-36,1,-12],38)],
 [K(S('c1')-.05,[-52,10,10],[-33,.5,-14],38),K(S('c2')-.8,[-46,12,12],[-30,.5,-14],38),K(S('c2')+1.4,[-8, 72, 85],[0,0,6],38),K(S('c4'),[0, 79, 85],[0,0,6],38),K(S('c5')-.8,[-51,7.5,9],[-44,.4,-4],36),K(S('c5')+1.6,[-49,8,10],[-43,.4,-4],36),K(S('c6')+.6,[-10, 68, 83],[-2,0,6],38),K(S('c7')-.2,[-4, 70, 88],[0,0,6],38),K(S('c8')+1,[4, 75, 90],[0,0,6],38),K(S('c9')+3.2,[16,54,76],[0,0,6],38),K(E('c9')+.3,[8,50,72],[-2,0,6],38),
  K(S('d1')+1.6,[-26,30,16],[-6,0,-8],38),K(S('d1')+4.6,[24,20,44],[4,0,6],38),K(S('d2')-.2,[-40,36,40],[-24,0,-6],38),K(S('d2')+1.6,[-46,17,16],[-32,0,-15],38),K(S('d2')+3.4,[-16,20,26],[0,0,2],38),K(E('d2'),[20,22,44],[34,0,12],38),K(S('d3')+2.2,[0, 66, 85],[0,0,6],38),K(S('d4')+3.5,[-6, 59, 79],[-2,0,6],38),K(S('d5')-.2,[6, 68, 83],[0,0,6],38),K(S('d5')+2.2,[-50,9,7],[-37,.8,-12.5],38),K(E('d5')+.3,[-47,8,6],[-36,.8,-12.5],38),K(S('d6')+2.4,[8, 70, 88],[0,0,6],38),K(S('d7')+1.4,[0, 72, 85],[0,0,6],38),K(E('d7'),[14, 63, 79],[6,0,6],38),K(S('d8')+3,[20,44,58],[2,0,2],38),K(E('d9'),[26,34,50],[2,0,3],38),K(S('e1')+1.6,[16,30,38],[0,0,1],38),K(S('e2')+1.6,[0, 72, 88],[0,0,6],38),K(S('f1'),[-14, 68, 92],[0,0,6],38)],
 [K(S('f1'),[-4.4,3.0,23],[.6,1.8,-20],42),K(S('f3'),[-5,5,20],[0,1.5,-20],42),K(S('f4'),[0,12,20],[0,0,-16],42),K(S('f4')+3.4,[0,17,14],[0,0,-14],42),K(S('g1')-.2,[3,8,16],[0,1,-24],42)],
 [K(S('g1')-.2,[2.6,.7,3.6],[-.2,1.3,-10],38),K(S('g2')+.2,[.7,1.75,5.2],[0,1.1,-10],38),K(S('g3')+4,[-.5,1.9,5.6],[0,1.1,-10],38),K(S('g4')+3.5,[-4.6,2.7,4.6],[0,1.2,-8],42),K(S('h1')-.15,[-8.2,4.4,2.4],[0,1,-7],44)],
 [K(S('h1')-.15,[-24,14,50],[-6,2,0],38),K(S('h2')+4,[-34,26,70],[2,2,-4],38),K(S('h3')+3,[-44,40,88],[6,2,-6],38),K(S('h5'),[-34,52,92],[4,0,-4],38),K(TM.dur,[-24,74,104],[2,0,-2],38)]];
const WHICH=['man','man','price','pen','city','city','swe','pen','city'];
function camAt(t){let si=0;CAMS.forEach((s,i)=>{if(t>=s[0].t-1e-6)si=i});const s=CAMS[si];let i=0;while(i<s.length-2&&t>s[i+1].t)i++;
 // Hermite with zero-ish overshoot (monotone finite diff)
 const n=s.length,val=(f,i)=>f(s[clamp(i,0,n-1)]);const h=s[i+1].t-s[i].t,u=clamp((t-s[i].t)/h);
 const her=f=>{const sl=j=>j<0||j>=n-1?0:(f(s[j+1])-f(s[j]))/(s[j+1].t-s[j].t);const m=j=>{if(j==0)return sl(0)*.8;if(j==n-1)return sl(n-2)*.5;const a=sl(j-1),b=sl(j);return a*b<=0?0:2*a*b/(a+b)};const a=f(s[i]),b=f(s[i+1]),u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*a+(u3-2*u2+u)*h*m(i)+(-2*u3+3*u2)*b+(u3-u2)*h*m(i+1)};
 cam.position.set(her(k=>k.p[0]),her(k=>k.p[1]),her(k=>k.p[2]));const L=V(her(k=>k.l[0]),her(k=>k.l[1]),her(k=>k.l[2]));const d=cam.position.distanceTo(L)*.0016;cam.position.x+=Math.sin(t*.53)*d;cam.position.y+=Math.sin(t*.71+1)*d;cam.fov=her(k=>k.f);cam.updateProjectionMatrix();cam.lookAt(L);cam.updateMatrixWorld();return si}
// ================= OVERLAY
const F=(w,s)=>g.font=`${w} ${s}px "Inter Display"`;
function txt(s,x,y,size,o={}){const{w=600,a=1,c='#fff',al='center',sp=0,sh=.7}=o;if(a<=.003)return;g.save();g.globalAlpha=1-Math.sqrt(1-Math.min(a,1));F(w,size);g.textAlign=al;g.textBaseline='middle';g.letterSpacing=sp+'px';g.shadowColor=`rgba(0,4,16,${sh})`;g.shadowBlur=size*.45;g.fillStyle=c;const X=x+(al=='center'?sp/2:0);g.fillText(s,X,y);g.fillText(s,X,y);g.restore()}
const win=(t,a,b,f=.4)=>ss(a,a+f,t)*(1-ss(b-f,b,t));
const pj=(x,y,z)=>{const v=V(x,y,z).project(cam);return[(v.x+1)*W/2,(1-v.y)*H/2,v.z]};
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function pill(x,y,head,big,unit,color,a,o={}){if(a<=.003)return;const s=o.s||1;g.save();g.globalAlpha=a;g.translate(x,y+(1-Math.min(a,1))*14);g.scale(s,s);F(600,54);const bw=big?g.measureText(big).width:0;F(500,28);const uw=unit?g.measureText(unit).width+12:0;F(600,23);g.letterSpacing='.5px';const hw=g.measureText(head).width;const w=Math.max(hw,bw+uw)+52,h=big?118:56;g.letterSpacing='0px';
 if(o.pt){g.strokeStyle=css(color,.75);g.lineWidth=2;g.beginPath();g.moveTo(0,h/2);g.lineTo((o.pt[0]-x)/s,(o.pt[1]-y)/s);g.stroke();g.fillStyle=css(color);g.beginPath();g.arc((o.pt[0]-x)/s,(o.pt[1]-y)/s,5,0,7);g.fill()}
 rr(-w/2,-h/2,w,h,16);g.fillStyle='rgba(6,10,24,.80)';g.fill();g.lineWidth=2;g.strokeStyle=css(color,.65);g.stroke();
 g.textBaseline='middle';g.fillStyle=css(color);g.letterSpacing='.5px';F(600,23);g.textAlign='left';g.fillText(head,-w/2+26,big?-h/2+31:1);g.letterSpacing='0px';if(big){F(600,54);g.fillStyle='#fff';g.fillText(big,-w/2+26,21);F(500,28);g.fillStyle='rgba(255,255,255,.75)';g.fillText(unit||'',-w/2+26+bw+12,28)}g.restore()}
const lab=(wp,dx,dy,head,big,unit,c,a,s)=>{const p=pj(...wp);pill(clamp(p[0]+dx,190,W-190),clamp(p[1]+dy,90,H-90),head,big,unit,c,a,{pt:[p[0],p[1]],s})};
const fm=n=>Math.round(n).toLocaleString('en-US');
const nMid=()=>{const p=at(rNW,rNW.L*.42);return[p.x,p.y,p.z]},sMid=()=>{const p=at(rHS,rHS.L*.58);return[p.x,p.y,p.z]};
function caption(s,t,a,b,y=930,size=56,c='#fff'){const k=win(t,a,b,.45);txt(s,W/2,y+(1-k)*10,size,{a:k,c,w:600})}
function overlay(t){g.clearRect(0,0,W,H);const p=share(Math.max(t,0)),m=minutes(p);
 // intro
 {const k=win(t,.35,3.75,.55);txt('Nash equilibrium',W/2,470,150,{a:k,sp:mix(7,0,ss(0,3.5,t))});txt('Why smart choices can get everyone stuck',W/2,592,46,{a:win(t,.9,3.75,.55),w:500})}
 caption('April 22, 1990',t,3.6,5.3,900,50);{const k=win(t,S('a1')+3.6,S('a4')-.2);if(k>0){const q=pj(2,1,0);pill(q[0],q[1]-120,'42nd Street','Closed','',[.3,1,.6],k,{pt:q})}}
 caption('Take away a road.',t,S('a4')+.7,S('a5')-.1,455,84);caption('Traffic gets better?',t,S('a4')+1.7,S('a5')-.1,560,84,css(GOLD));
 caption('Traffic jams',t,22.75,24.03,900,64);caption('Penalty kicks',t,24.9,26.3,900,64);
 {const k=win(t,24.03,24.86,.12);if(k>0){for(const[i,x,nm,c]of[[0,620,'GAS A',NC],[1,1300,'GAS B',SC]]){const n=Math.floor((t-24.03)/.14)+(i?0:1);const pr=3.59-.1*Math.floor((n+(i?1:0))/2)*1.5-(i?.05:0);g.save();g.globalAlpha=k;rr(x-230,250,460,440,28);g.fillStyle='rgba(8,12,26,.95)';g.fill();g.lineWidth=5;g.strokeStyle=css(c);g.shadowColor=css(c);g.shadowBlur=40;g.stroke();g.restore();txt(nm,x,345,56,{a:k,c:css(c)});txt('$'+pr.toFixed(2),x,510,130,{a:k})}txt('Price wars',W/2,900,64,{a:k})}}
 // title
 {const k=win(t,S('a6')+.35,S('b1')+.05,.6);txt('Nash equilibrium',W/2,470,138,{a:k,w:600,sp:mix(6,0,ss(S('a6'),S('b1'),t))});txt('Why smart choices can get everyone stuck',W/2,585,44,{a:win(t,S('a6')+1.2,S('b1')+.05,.6),w:500,c:'rgba(225,232,250,1)'})}
 // setup
 {const k=win(t,S('b1')+1.6,S('b2')+.2);lab([pH[0]-8,1,pH[1]],0,-150,'Home',"4,000",'drivers',GOLD,k);lab([pW[0]+10,14,pW[1]],0,-90,'Downtown',null,null,GOLD,k)}
 lab([-37,2.5,-12],-40,-190,'North route',null,null,NC,win(t,S('b2')+.7,S('b2')+2));{const k=win(t,S('b2')+1.75,S('b2')+3.6);lab([-37,2.5,-12],20,-170,'Narrow bridge',null,null,NC,k)}{const q=at(rNW,rNW.L*.4);lab([q.x,.2,q.z],0,-130,'Highway',null,null,NC,win(t,S('b2')+4,S('b3')+.1))}
 {const q=at(rHS,rHS.L*.55);lab([q.x,.2,q.z],0,-150,'Highway',null,null,SC,win(t,S('b3')+1.5,S('b3')+3.1));lab([37,2.5,12],0,-170,'Narrow bridge',null,null,SC,win(t,S('b3')+2.7,S('b4')+.1))}
 {const q=at(rNW,rNW.L*.42);lab([q.x,.2,q.z],0,-190,'Highway','45','minutes, always',[.75,.85,1],win(t,S('b4')+.8,S('b5')+.1))}
 lab([-37,2.5,-12],150,-230,'Narrow bridge','+1','minute per 100 cars',[.75,.85,1],win(t,S('b5')+1,S('c1')-.1));
 // C
 {const k=win(t,S('c1')+.3,S('c2')-.2);if(k>0){lab([-37,2.5,-12],190,-230,'Bridge: 4,000 cars','40','minutes',NC,win(t,S('c1')+.8,S('c2')-.2));txt('40 bridge + 45 highway = 85 minutes',W/2,945,52,{a:win(t,S('c1')+2.8,S('c2')-.1)})}}
 {const k=win(t,S('c2')+1.2,S('c4')+.5);if(k>0){lab(nMid(),0,-105,`North: ${fm(Math.round(p[0]*40)*100)} drivers`,fm(m.N),'minutes',NC,k);lab(sMid(),0,-125,`South: ${fm(Math.round(p[1]*40)*100)} drivers`,fm(m.S),'minutes',SC,k)}}
 {const k=win(t,S('c5')-.2,S('c6')-.1);if(k>0&&heroPos)lab([heroPos.x,.6,heroPos.z],230,-190,'This driver','65','minutes',GOLD,k)}
 {const k=win(t,S('c6')+.35,S('c7')+.2);if(k>0){lab(nMid(),0,-105,'Stay north','65.00','minutes',NC,k);lab(sMid(),0,-125,'Switch to south','65.01','minutes',SC,k)}}
 {const k=win(t,S('c8')+.2,E('c9')+.4,.5);txt('Nobody can do better',W/2,120,68,{a:k});txt('by changing only their own choice.',W/2,200,68,{a:win(t,S('c8')+1.2,E('c9')+.4,.5)});txt('Nash equilibrium',W/2-10,560,96,{a:win(t,87.9,E('c9')+.4,.5),c:css(GOLD)})}
 // D
 {const k=win(t,S('d1')+4.1,S('d2')+.1);lab([6,1,7.5],150,-210,'New shortcut','0','minutes',XC,k)}
 {const k=win(t,S('d2')+2.6,S('d3')+.3);txt('20 bridge + 0 shortcut + 20 bridge = 40 minutes',W/2,945,52,{a:k})}
 {const k=win(t,S('d3')+.9,S('d5')+.9);if(k>0){const o=(p[0]+p[1])*4000;pill(W/2,110,`Shortcut: ${fm(Math.round(p[2]*40)*100)} drivers`,fm(m.X),'minutes',XC,k);if(o>30){pill(300,110,'North route',fm(m.N),'minutes',NC,k*ss(0,300,o));pill(W-300,110,'South route',fm(m.S),'minutes',SC,k*ss(0,300,o))}}}
 {const k=win(t,S('d5')+2.1,S('d6')+.3);lab([-37,2.5,-12],190,-230,'Shortcut: 4,000 drivers','80','minutes',XC,k)}
 {const k=win(t,S('d6')+.9,S('d7')+.6);pill(W/2-230,130,'Before the shortcut','65','minutes',[.75,.85,1],k);pill(W/2+230,130,'With the shortcut','80','minutes',XC,k)}
 {const k=win(t,S('d7')+1.7,S('d8')+.5);pill(W/2-230,130,'Stay on the shortcut','80','minutes',XC,k);pill(W/2+230,130,'Go back alone','85','minutes',NC,k*ss(S('d7')+2.6,S('d7')+3.2,t))}
 caption('Everybody is smart. Everybody is stuck.',t,S('d8')+1.9,S('d9')+.1,945,60);
 caption('Stable',t,S('d9')+.1,E('d9')+.6,130,84);caption('is not the same as good',t,S('d9')+.6,E('d9')+.6,220,62,css(GOLD));
 {const k=win(t,S('e1')+1.1,S('e2')+.9);lab([0,2,0],170,-200,'Shortcut','Closed','',[.75,.85,1],k)}
 {const k=win(t,S('e2')+1.2,S('e3')+2.5);const v=mix(80,65,ss(S('e2')+1.4,S('e2')+3,t));pill(W/2,130,'Everyone’s drive',fm(v),'minutes',GOLD,k)}
 caption('Braess’s paradox',t,S('e3')+2.4,S('f1')-.15,120,76,css(GOLD));caption('New York, 1990: suggestive, not proof',t,S('e3')+4.6,S('f1')-.15,205,46);
 // Sweden
 caption('Left works.',t,S('f3')+0,S('f3')+4.2,170,72);{const k=win(t,S('f3')+1.1,S('f3')+4.2);txt('Right works.',W/2,260,72,{a:k})}
 {const k=win(t,S('f4')+.1,S('g1')-.3);if(k>0){txt('Sweden, September 3, 1967',W/2,110,56,{a:k});txt('Only essential traffic was allowed on the roads that night',W/2,1000,38,{a:k,w:500,c:'rgba(230,235,250,1)'});const mn=Math.round(mix(50,60,ss(STOP-.4,GO,t)));txt(mn>=60?'5:00 am':`4:${mn} am`,W/2,195,72,{a:k,c:css(GOLD)})}}
 // penalty
 {const k=win(t,S('g2')+.5,S('g3')+.05);txt('Predictable: easy to stop',W/2,120,58,{a:k,c:'#ff9a9a'})}{const k=win(t,S('g3')+.3,S('g4')+.0);txt('Mixed: nothing to exploit',W/2,120,58,{a:k,c:'#9dffc4'})}
 {const k=win(t,S('g4')+.3,S('h1')-.3,.6);txt('John Nash, 1950',W/2,120,76,{a:k});txt('Every finite game has at least one equilibrium, if mixing is allowed',W/2,205,46,{a:win(t,S('g4')+4.3,S('h1')-.3,.6),w:500,c:css(GOLD)})}
 // end
 {const k=win(t,S('h2')+.9,S('h3')+.1,.6);txt('“Given what everyone else is doing,',W/2,130,62,{a:k});txt('I’ll stay put.”',W/2,212,62,{a:win(t,S('h2')+5.0,S('h3')+.1,.5),c:css(GOLD)})}
 {const k=win(t,S('h3')+.2,S('h4')+.1);txt('Not always fair.',W/2-420,150,54,{a:k});txt('Not always good.',W/2,150,54,{a:win(t,S('h3')+1.6,S('h4')+.1)});txt('Just stable.',W/2+400,150,54,{a:win(t,S('h3')+3.1,S('h4')+.1),c:css(GOLD)})}
 {const k=win(t,S('h5')-.05,TM.dur-.6,.6);txt('Change the roads.',W/2,440,120,{a:k});txt('Nash equilibrium',W/2,560,44,{a:win(t,S('h5')+1.3,TM.dur-.6,.6),w:500,c:'rgba(235,238,250,1)'})}
}
// ================= FRAME
function hl(t){const set=(k,c,hi,pr=1,dim=1)=>{const u=RM[k];u.uHC.value.setRGB(...c);u.uHi.value=hi;u.uProg.value=pr;u.uDim.value=dim};
 for(const[k,c]of[['HN',NC],['NW',NC],['HS',SC],['SW',SC]])set(k,c,.12);
 {const k=win(t,S('b2')+.4,S('b3')+.3),u=clamp((t-S('b2')-1)/3.6);if(k>0){set('HN',NC,.9*k,clamp(u*3));set('NW',NC,.9*k,clamp((u-.33)*1.5))}}
 {const k=win(t,S('b3')+.2,S('b4')+.4),u=clamp((t-S('b3')-.6)/2.9);if(k>0){set('HS',SC,.9*k,clamp(u*1.5));set('SW',SC,.9*k,clamp((u-.66)*3))}}
 {const k=win(t,S('c6')+.2,S('c7')+.4);if(k>0){set('HN',NC,.6*k+.12);set('NW',NC,.6*k+.12);set('HS',SC,.7*k+.12,clamp((t-S('c6')-.3)/1.4));set('SW',SC,.7*k+.12,clamp((t-S('c6')-1.4)/.8))}}
 const born=sm5((t-S('d1')-1.6)/3.2),dead=ss(S('e1')+.7,S('e1')+2,t);let vis=t>S('d1')+1.5&&t<S('h1')-1;const u=RM.NS;u.uCut.value=born;set('NS',XC,mix(.55,.0,dead)+win(t,S('d1')+1.5,S('d2'),.5)*.5,1,mix(1,.25,dead));
 if(t>S('h1')-1){vis=true;u.uCut.value=1;const f=ss(S('h5')-.2,S('h5')+1.6,t);set('NS',XC,.0,1,.25);vis=f<.98;u.uCut.value=1-f}
 u.uCut.value=vis?u.uCut.value:0;city.xb.visible=vis&&(u.uCut.value>.45);city.xb.scale.y=t<S('e1')?mix(.02,1,ss(S('d1')+3,S('d1')+4.4,t)):(t>S('h1')?mix(1,.02,ss(S('h5'),S('h5')+1,t)):1);
}
function frame(t){U.time.value=t;const si=camAt(t),w=WHICH[si];man.visible=w=='man';city.visible=w=='city';swe.visible=w=='swe';pen.visible=w=='pen';SKY.position.copy(cam.position);
 const f=post.f.uniforms;U.dawn.value=0;U.fog.value.setRGB(.022,.032,.07);f.dimS.value=1;f.sat.value=1;f.tilt.value=.9;f.bloom.value=.75;f.foc.value=.5;heroPos=null;
 if(w=='man'){U.fogD.value=.0048;U.dawn.value=DM;drawMan(t);f.dimS.value=1-.62*win(t,S('a4')+.4,S('a5')+.3,.6)-.5*(1-ss(3.2,4,t));f.tilt.value=.7}
 if(w=='city'){U.fogD.value=.0055;simTo(t);drawCars(t);hl(t);f.bloom.value=.75+.2*FAR();f.sat.value=1-.42*frozen(t)*(1-ss(S('c7'),S('c7')+1.4,t));f.dimS.value=(1+.38*FAR())*(1-.45*win(t,S('a6')+.2,S('b1')+.3,.7));if(t>S('h1')-1){U.dawn.value=.42*ss(S('h1')-1,S('h4')+2,t);U.fogD.value=mix(.0055,.0038,ss(S('h1')-1,S('h2'),t));f.dimS.value=1.15-.35*ss(S('h5')-.3,S('h5')+.6,t);f.bloom.value=.6;f.tilt.value=.6}}
 if(w=='price'){f.dimS.value=.12;f.tilt.value=0}
 if(w=='swe'){U.fogD.value=.0085;U.dawn.value=.12+.33*ss(S('f4'),S('g1'),t);drawSwe(t);f.tilt.value=.35;f.bloom.value=.6}
 if(w=='pen'){U.fogD.value=.006;drawPen(t);f.tilt.value=0;f.bloom.value=.6}
 let fd=ss(0,.9,t)*(1-ss(TM.dur-.9,TM.dur-.05,t));for(const c of[26.35,S('f1'),S('g1')-.2,S('h1')-.15])fd*=ss(0,.22,Math.abs(t-c));f.fade.value=fd;f.tm.value=(t*7.13)%1;
 overlay(t);ot.needsUpdate=true;post.render(scene,cam,ot)}
window.frame=frame;window.simTo=simTo;window.shot=(t,q=.95)=>{frame(t);return cv.toDataURL('image/jpeg',q)};window.ready=true;
