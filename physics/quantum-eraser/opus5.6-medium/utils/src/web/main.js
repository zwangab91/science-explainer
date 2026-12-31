import {T,V,W,H,S,cv,g,begin,draw,end,clamp,mix,ss,win,hash,Dots} from './eng.js';
import {lab,lamp,det,COL,SCR,G,path,along,bl,dl,bk,YB,pt,lights,Beams} from './lab.js';
import {sea,seaDots,ds,bs,PA,PB} from './sea.js';
const J=await(await fetch('/cues.json')).json(),Q=J.cues,C=k=>Q[k][0],E=k=>Q[k][1],at=(k,f)=>C(k)+(E(k)-C(k))*f;
const X=await(await fetch('/dots.json')).json(),N=X.x.length;
for(const[n,f,w]of[['Fr','fraunces/files/fraunces-latin-500-normal',500],['In','inter/files/inter-latin-500-normal',500],['Inb','inter/files/inter-latin-600-normal',600]]){const F=new FontFace(n,`url(/node_modules/@fontsource/${f}.woff2)`);await F.load();document.fonts.add(F)}
const cam=new T.PerspectiveCamera(35,16/9,.3,1200);
const CC={...COL,dim:new T.Color(.55,.6,.7)},lc=[COL.E1,COL.E2,COL.L,COL.R];
const css={L:'#5ff0b4',R:'#cf94ff',E1:'#ffc75a',E2:'#6db4ff',w:'#f3efe8',d:'#a9b3c4'};
const tmp=new T.Color();
function shot(a,b,u,fov=35){const e=ss(0,1,u);cam.fov=mix(a[6]??fov,b[6]??fov,e);cam.position.set(mix(a[0],b[0],e),mix(a[1],b[1],e),mix(a[2],b[2],e));cam.lookAt(mix(a[3],b[3],e),mix(a[4],b[4],e),mix(a[5],b[5],e));cam.updateMatrixWorld();cam.updateProjectionMatrix()}
const lin=(t,a,b)=>clamp((t-a)/(b-a));
function text(s,x,y,z,o={}){const a=o.a??1;if(a<.004)return;g.save();g.globalAlpha=a;g.font=`${z}px ${o.f||'In'}`;g.textAlign=o.al||'center';g.textBaseline='middle';if(o.ls)g.letterSpacing=o.ls+'px';g.shadowColor='rgba(0,0,0,.95)';g.shadowBlur=(o.sh??16)*S;g.fillStyle=o.c||css.w;g.fillText(s,x,y);g.fillText(s,x,y);g.restore()}
const scr=p=>{const v=p.clone().project(cam);return[(v.x+1)*W/2,(1-v.y)*H/2,v.z<1]};
function tag(s,p,o={}){const q=scr(p);if(q[2])text(s,q[0]+(o.dx||0),q[1]+(o.dy||0),o.z||34,o)}
// ---------- dots on a frame
const UX=1.06;
const pos=(F,u,v,out)=>out.set(F.o.x+F.r.x*u/UX*F.w,F.o.y+v*F.h,F.o.z+F.r.z*u/UX*F.w+.02);
const v0=V(0,0,0),v1=V(0,0,0);
// ---------- void scene
const vd=new T.Scene();vd.background=new T.Color(.004,.005,.009);const dv=new Dots(30000);vd.add(dv.mesh);const bv=new Beams(vd,640);
{const m=new T.ShaderMaterial({vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;void main(){float r=length(p.xz-vec2(0.,2.));gl_FragColor=vec4(vec3(.020,.026,.042)*exp(-r*r/420.)+vec3(.004,.005,.009),1.);}'});const q=new T.PlaneGeometry(300,300);q.rotateX(-Math.PI/2);vd.add(new T.Mesh(q,m))}
const panes=[];for(let i=0;i<4;i++){const m=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({color:new T.Color(.008,.011,.018),transparent:true,opacity:1,side:2}));m.visible=false;vd.add(m);panes.push(m)}
let np=0;function pane(F,a,c=COL.w,k=1){if(a<.01||np>=4)return;const m=panes[np++];m.visible=true;m.material.opacity=.92*a;m.position.copy(F.o);m.position.z-=.05-np*.001;m.scale.set(F.w*2.06,F.h*2.08,1);const x=F.w*1.03,y=F.h*1.04,P=[[-x,-y],[x,-y],[x,y],[-x,y]];for(const s of[1,-1])for(let i=0;i<4;i++){const p=P[i],q=P[(i+1)%4];bv.add(V(F.o.x+p[0],s*(F.o.y+p[1]),F.o.z),V(F.o.x+q[0],s*(F.o.y+q[1]),F.o.z),.045,.045,c,(s>0?.55:.10)*a*k)}}
const fr=(x,y,z,w,h)=>({o:V(x,y,z),r:V(1,0,0),u:V(0,1,0),w,h});
function put(D,p,s,c,a,mir=1){D.add(p.x,p.y,p.z,s,c,a);if(mir&&D===dv&&a>.12){D.add(p.x,-p.y,p.z,s*1.3,c,a*.13)}}
// recap: slit plate + two-source wave sheet
const RC=new T.Group();vd.add(RC);const RZ=7,RP=fr(0,5.2,-9,8.2,4.6),RL=RZ+9,KW=2*Math.PI/(.4286*8.2/1.06*1.4/RL);
const wm=new T.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:T.AdditiveBlending,uniforms:{t:{value:0},a:{value:0},mk:{value:0},fr:{value:0}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`varying vec3 p;uniform float t,a,mk,fr;const float K=${KW.toFixed(4)};float en(float x,float z){float u=x/max(z,.05)*${(RL*1.06/8.2).toFixed(4)}*.8;float q=3.14159*u;float s=abs(q)<.01?1.:sin(q)/q;return max(abs(u)<1.?s:0.,0.);}
 void main(){float z=${RZ.toFixed(1)}-p.z;vec3 c=vec3(0.);float w=t*9.;if(z<0.){c=vec3(1.,.86,.74)*(.5+.5*cos(K*z-w))*exp(-p.x*p.x/3.)*.55;c*=smoothstep(-11.,-6.,z);}
 else{float r1=length(vec2(p.x+.7,z)),r2=length(vec2(p.x-.7,z));float A=en(p.x+.7,z)/pow(r1+.6,.5),B=en(p.x-.7,z)/pow(r2+.6,.5);vec2 q=A*vec2(cos(K*r1-w),sin(K*r1-w)),s=B*vec2(cos(K*r2-w),sin(K*r2-w));vec2 T=q+s;vec3 i=vec3(1.,.86,.74)*(dot(T,T)*.6+T.x*T.x*.9)*1.1;vec3 m=vec3(.16,.95,.62)*(A*A*.6+q.x*q.x*.9)*1.9+vec3(.78,.36,1.)*(B*B*.6+s.x*s.x*.9)*1.9;c=mix(i,m,mk)*smoothstep(fr+.6,fr-.6,z);}
 gl_FragColor=vec4(c*a,1.);}`});
{const q=new T.PlaneGeometry(17,28);q.rotateX(-Math.PI/2);q.translate(0,4.2,RZ-2);const m=new T.Mesh(q,wm);m.renderOrder=5;RC.add(m);
 const s=new T.Shape();s.moveTo(-5,-3.2);s.lineTo(5,-3.2);s.lineTo(5,3.2);s.lineTo(-5,3.2);for(const x of[-.7,.7]){const h=new T.Path();h.moveTo(x-.2,-1.7);h.lineTo(x+.2,-1.7);h.lineTo(x+.2,1.7);h.lineTo(x-.2,1.7);h.closePath();s.holes.push(h)}
 const k=new T.Mesh(new T.ExtrudeGeometry(s,{depth:.25,bevelEnabled:true,bevelSize:.03,bevelThickness:.03,bevelSegments:1}),new T.MeshStandardMaterial({color:'#4a505c',roughness:.32,metalness:.85}));k.position.set(0,4.2,RZ-.12);RC.add(k);const l=new T.PointLight('#ffd9b8',260,40,1.8);l.position.set(-7,12,RZ+9);RC.add(l);const l2=new T.PointLight('#7fa4ff',160,40,1.8);l2.position.set(9,9,RZ-5);RC.add(l2);const l3=new T.PointLight('#c9d8ff',90,40,1.8);l3.position.set(6,8,RZ+10);RC.add(l3)}
const rec=[[],[]];{let i=0;const sinc=u=>Math.abs(u)<1e-6?1:Math.sin(Math.PI*u)/(Math.PI*u);while(rec[0].length<2600||rec[1].length<2600){i++;const u=(hash(i*3)*2-1)*1.0,v=(hash(i*3+7e6)+hash(i*3+9e6)+hash(i*3+5e6)-1.5)*1.15,e=sinc(u)**2;if(Math.abs(v)>.95)continue;const h=hash(i*3+3e6);if(rec[0].length<2600&&h<e*Math.cos(Math.PI*u*7/3)**2)rec[0].push([u,v]);if(rec[1].length<2600&&hash(i*3+4e6)<e)rec[1].push([u,v])}}
// ---------- lab helpers
const mkP=(p,c,k,s=1)=>{dl.add(p.x,p.y,p.z,.62*s,c,1.5*k);dl.add(p.x,p.y,p.z,.22*s,COL.w,3*k);dl.add(p.x,-p.y,p.z,.9*s,c,.16*k)};
function lane(P,c,a,w0=.16,w1=.16){for(let i=1;i<P.length;i++){const f=mix(w0,w1,(i-1)/(P.length-1)),h=mix(w0,w1,i/(P.length-1));bl.add(P[i-1],P[i],f,h,c,a);bl.add(V(P[i-1].x,-P[i-1].y,P[i-1].z),V(P[i].x,-P[i].y,P[i].z),f*1.6,h*1.6,c,a*.12)}}
const PH=COL.ph;
function beams(o){for(const s of[-1,1]){lane(path.pump(s),COL.uv,1.5*(o.pump??0),.2);lane(path.pre(s),COL.uv,1.2*(o.pump??0),.17);{const P=path.sig(s);lane(P.slice(0,2),PH,.5*(o.sig??0));lane(P.slice(1),PH,.6*(o.sig??0),.16,2.4)};const c=o.lr?tmp.copy(PH).lerp(s<0?COL.L:COL.R,s<0?o.lr[0]:o.lr[1]).clone():PH;lane(path.idl(s),c,.55*(o.idl??0)*(o.lr?1+1.6*(s<0?o.lr[0]:o.lr[1]):1));lane(path.det(s),s<0?COL.L:COL.R,.5*(o.det??0));lane(path.mix(s),PH,.5*(o.mix??0))}lane(path.out('E1'),COL.E1,.55*(o.out??0));lane(path.out('E2'),COL.E2,.55*(o.out??0)*(o.o2??1))}
const flash=(t,t0,d=.7)=>t<t0?0:Math.exp(-(t-t0)/d*2.4);
function labBg(t){for(const b of bk)dl.add(b[0],b[1],b[2],b[3],b[4],b[5]*(.75+.25*Math.sin(t*1.7+b[6])))}
function screenDots(fn,s=.115){for(let i=0;i<N;i++){const r=fn(i);if(!r)continue;pos(SCR,X.x[i],X.y[i],v0);dl.add(v0.x,v0.y,v0.z+.05,s*(1+(r[2]||0)*1.6),r[0],r[1]*(1+(r[2]||0)*3))}}
const rate=(i,t0,d,p=.45)=>t0+d*Math.pow((i+1)/N,p); // arrival time of dot i
const WD=[COL.w,.62];
const mixc=(a,b,k)=>new T.Color().copy(a).lerp(b,k);
const OFF={L:0,Rr:0,E1:0,E2:0};let L_;
function render(t){np=0;for(const p of panes)p.visible=false;begin();dl.begin();dv.begin();ds.begin();bl.begin();bv.begin();bs.begin();RC.visible=false;L_={...OFF};let sc=lab,dim=0;
 const T_=[['s0',0],['h3',C('h3')-.45],['h4',C('h4')-.3],['a1',C('a1')-.7],['b1',C('b1')-.6],['c1',C('c1')-.5],['d1',C('d1')-.4],['d2',C('d2')-.35],['g1',C('g1')-.7],['i2',C('i2')-.6],['i4',C('i4')-.2],['z',J.total]];
 let si=0;while(si<T_.length-2&&t>=T_[si+1][1])si++;const id=T_[si][0],t0=T_[si][1],t1=T_[si+1][1],u=lin(t,t0,t1);
 if(id=='s0'){lights.key.intensity=3500;labBg(t);shot([-7.5,7.6,1.6,-4.5,7,-19],[-4.5,7.2,-1.6,-4.5,7.1,-19],lin(t,0,t1+4),38);screenDots(i=>{const a=rate(i,.7,8.9,.36);return t<a?0:[COL.w,.62,flash(t,a,.35)]});
  const a=win(t,.35,4.5,.9,.8);text('The Quantum Eraser',960,520,128,{f:'Fr',a,sh:40});}
 else if(id=='h3'){lights.key.intensity=14000;labBg(t);shot([40,10.5,17,16,4,-3],[37,9.5,14.5,15,4,-3.4],u,37);beams({pump:.5,sig:.3,idl:.5,det:.4,mix:.5,out:.6});screenDots(i=>WD);
  const ks=['E1','Rr','E2','L','E1','L','E2','Rr','E1','E2','L','Rr','E1','E2'];ks.forEach((k,i)=>{L_[k]=Math.max(L_[k],flash(t,C('h3')+.9+i*.33,.45))})}
 else if(id=='h4'){lights.key.intensity=2500;labBg(t);const tl=at('h4',.86);shot([-4.5,7.2,3.2,-4.5,7.1,-19],[-4.5,7.2,-.5,-4.5,7.1,-19],u,36);const back=ss(E('h6')-.2,E('h6')+1,t)*0;
  screenDots(i=>{const k=ss(0,.55,t-tl-hash(i)*1.1),e=X.l[i]==0;return e?[mixc(COL.w,COL.E1,k),.62+.75*k]:[COL.w,mix(.62,.035,k)]});
  tag('the dots picked out by their twins',V(SCR.o.x,1.35,SCR.o.z),{a:win(t,C('h5')+.1,E('h6')+.8,.6,.6),z:32,c:css.E1})}
 else if(id=='a1'){sc=vd;RC.visible=true;const tm=at('a3',.05),te=at('a4',.74);shot([15,19.5,21,0,3.6,-2.6],[10.5,17.5,21.5,0,4,-3.2],u,37);pane(RP,1);
  const mk=ss(tm,tm+.8,t);wm.uniforms.t.value=t*.55;wm.uniforms.fr.value=(t-C('a1')-1.6)*6.5;wm.uniforms.mk.value=mk;wm.uniforms.a.value=.95*ss(C('a1')+.2,C('a1')+1.4,t)*(1-.92*ss(te,te+.7,t));
  const s0=at('a1',.72),s1=at('a2',.86);rec[0].forEach((p,i)=>{const a=s0+(s1-s0)*Math.pow(i/2600,.42);if(t<a)return;pos(RP,p[0],p[1],v0);const f=flash(t,a,.35);put(dv,v0,.12*(1+f*1.5),COL.w,(.8+2*f)*(1-ss(tm+.1,tm+.9,t)))});
  if(t>tm+.6){const q0=tm+.8,q1=at('a3',.95);rec[1].forEach((p,i)=>{const a=q0+(q1-q0)*Math.pow(i/2600,.45);if(t<a)return;pos(RP,p[0],p[1],v0);const f=flash(t,a,.3);put(dv,v0,.12*(1+f*1.5),COL.w,(.62+2*f))})}
  const m2=mk*(1-ss(te,te+.7,t));for(const s of[-1,1])for(let k=-4;k<=4;k++){v0.set(s*.7,4.2+k*.38,RZ+.3);dv.add(v0.x,v0.y,v0.z,1.1,s<0?COL.L:COL.R,.42*m2)}
  tag('left slit',V(-.9,8.0,RZ),{a:m2,c:css.L,z:32,dx:-70});tag('right slit',V(.9,8.0,RZ),{a:m2,c:css.R,z:32,dx:70})}
 else if(id=='b1'){labBg(t);const K=[[C('b1')-.6,[6,31,44,9,2,-3]],[C('b2')-.6,[2,19,30,3,3.5,-3]],[C('b2')+1,[-15.5,8.6,10.5,-9.6,4.1,-.4]],[C('b3')-.6,[-14.2,8.2,10,-8.8,4.1,-1]],[at('b3',.42),[-1,12,14,-4,4.8,-9]],[C('b4')-.3,[1,17,21,3,3.2,-2]],[E('b4')+.2,[4,18,21,4.5,3.2,-1.5]],[C('b5')+.5,[-3.5,8.6,3,-4.5,6.9,-19]],[C('b6')-.9,[-3.8,8.3,1.2,-4.5,6.9,-19]],[C('b6')+.7,[1.2,10.5,8.5,9.5,4,-5.2]],[C('b7')-.2,[1.6,11,8.8,10,4,-6]],[C('b7')+1.4,[-6,23,25,10.5,3,1.2]],[C('b8')-.3,[-5,22.5,25,11.5,3,1.2]],[C('b8')+2.2,[17.5,11.5,19,25.5,3.8,0]],[C('b9')-.4,[19,11,17.5,27,3.8,0]],[C('b9')+1.3,[17,27,38,11.5,3,-4]],[T_[5][1],[16,26.5,38,11.5,3,-4]]];
  let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;shot(K[i][1],K[i+1][1],lin(t,K[i][0],K[i+1][0]),37);
  const in4=at('b4',.60),in5=at('b4',.83),lr=[win(t,in4,C('b5'),.4,.6),win(t,in5,C('b5'),.4,.6)];
  const o={pump:ss(C('b1')-.4,C('b1')+.6,t),sig:.35+.0*t,idl:.45,det:.35,mix:.35,out:.4,lr};
  if(t>C('b2')-.3&&t<C('b3')+6){o.det*=.4;o.mix*=.4;o.out*=.4}
  if(t>C('b7')-.2){o.det=.35+.6*win(t,C('b7'),C('b8'),.5,.5)}if(t>C('b8')-.2){const k=ss(C('b8'),C('b8')+1,t);o.det=.35*(1-.7*k);o.mix=.35+.5*k;o.out=.4+.3*k}
  beams(o);const w=.55*ss(C('b5')-1.5,C('b5')+.5,t);
  screenDots(j=>{const a=rate(j,C('b3')+3.2,E('b5')-C('b3')-3.6,.5);return t<a?0:[COL.w,.62,flash(t,a,.35)]});
  // pair births at the crystal (location undecided: both lanes, equal strength)
  const go=(P,a,d,c,k=1)=>{const q=(t-a)/d;if(q>0&&q<1)mkP(along(P,q),c,k)};
  for(const a of[at('b2',.45),at('b2',.72),at('b2',.93)])for(const s of[-1,1]){go(path.pre(s),a-.7,.7,COL.uv,.7);go(path.sig(s),a,3.6,PH,.6);go(path.idl(s),a,3.2,PH,.6)}
  for(const s of[-1,1]){go(path.sig(s),C('b3')-.1,2.7,PH,.7);go(path.idl(s),at('b3',.45),3.4,PH,.7);go(path.idl(s),in4-.5+(s>0?1.2:0),2.6,s<0?COL.L:COL.R,1)}
  // half mirror: bounce, pass, bounce, pass
  const h0=C('b6')+1.0;[['d'],['m'],['d'],['m']].forEach((q,n)=>{const a=h0+n*1.35;go(path.idl(-1).slice(1),a-.6,.75,PH,1);go(q[0]=='d'?path.det(-1):path.mix(-1),a+.15,1.5,q[0]=='d'?COL.L:PH,1)});
  const c1=at('b7',.60),c2=at('b7',.77);go(path.idl(-1),c1-2.2,1.4,PH,.8);go(path.det(-1),c1-.8,.8,COL.L,1.2);go(path.idl(1),c2-2.2,1.4,PH,.8);go(path.det(1),c2-.8,.8,COL.R,1.2);L_.L=flash(t,c1,2.2);L_.Rr=flash(t,c2,2.2);
  tag('LEFT SLIT',det.L.p,{a:win(t,c1,C('b8')+.4,.25,.5),c:css.L,z:36,dy:-105,f:'Inb'});tag('RIGHT SLIT',det.Rr.p,{a:win(t,c2,C('b8')+.4,.25,.5),c:css.R,z:36,dy:-125,f:'Inb'});
  [[at('b8',.30),'E1'],[at('b8',.62),'E2'],[at('b8',.86),'E1']].forEach(([a,k])=>{for(const s of[-1,1])go(path.mix(s),a-1.5,1.5,PH,.75);go(path.out(k),a,.55,PH,1.2);L_[k]=Math.max(L_[k],flash(t,a+.55,1.4))});
  tag('either slit',V(28,YB,0),{a:win(t,at('b8',.62),C('b9')-.2,.4,.4),z:36,dy:-150,dx:-150,f:'Inb'});
  const r0=C('b9')-.5;for(const s of[-1,1]){go(path.sig(s),r0,.9,PH,.9);go([...path.idl(s),...path.mix(s).slice(1)],r0,2.2,PH,.9)}const f1=flash(t,r0+.9,1);v0.set(SCR.o.x-1.2,7.6,SCR.o.z+.1);if(t>r0+.9){dl.add(v0.x,v0.y,v0.z,.5+1.2*f1,COL.w,2.5)}go(path.out('E2'),r0+2.2,.35,PH,1.2);L_.E2=Math.max(L_.E2,flash(t,r0+2.55,1.4));
  tag('first',V(SCR.o.x,13.6,SCR.o.z),{a:win(t,r0+.9,t1+.5,.2),z:42,dy:-6,f:'Inb'});tag('later',det.E2.p,{a:win(t,r0+2.5,t1+.5,.2),z:38,dy:-75,f:'Inb',c:css.E2});
  text('Kim, Yu, Kulik, Shih and Scully, Physical Review Letters (2000)',960,1000,30,{a:win(t,C('b1')+.4,C('b2')-.2,.6,.5),c:css.d})}
 else if(id=='c1'){sc=vd;const F=fr(0,6,0,10.6,5.2);shot([0,6.6,27,0,5.9,0],[0,6.4,23.5,0,5.7,0],u,33);pane(F,1);const a0=C('c1')+.9,la=at('c1',.45),a2=at('c2',.38),a3=C('c3')-.25,a4=at('c4',.62);
  const f2=ss(a2,a2+.8,t),f3=ss(a3,a3+.6,t),fo=ss(C('c4')-.3,C('c4')+.4,t),f4=ss(a4,a4+1,t);
  for(let i=0;i<N;i++){const a=rate(i,t0+.1,at('c1',.42)-t0,.5);if(t<a)continue;pos(F,X.x[i],X.y[i],v0);const l=X.l[i],k=ss(0,.3,t-la-hash(i+9)*(E('c1')-la+.6)),f=flash(t,a,.25);
   const on=[f4,0,f2*(1-f3),f3*(1-fo)][l],any=Math.max(f2,f3);let al=mix(.62,.035,any);al=mix(al,1.35,on);put(dv,v0,.125*(1+f),mixc(COL.w,lc[l],k),al+f)}
  text('twin said: left',960,975,36,{a:win(t,a2,a3+.3,.4,.3),c:css.L});text('twin said: right',960,975,36,{a:win(t,a3+.3,C('c4')+.2,.3,.3),c:css.R});text('twin was erased',960,975,36,{a:win(t,a4+.2,t1-.1,.5,.3),c:css.E1})}
 else if(id=='d1'){labBg(t);shot([45,17,19,29.5,3.6,1.6],[44,15.5,17,30.5,3.6,1.6],u,36);const k=at('d1',.44);beams({mix:.8,out:.8,o2:.15+.85*ss(k,k+.6,t),det:.1,idl:.4,sig:.2,pump:.5});screenDots(i=>WD);
  const go=(P,a,d,c,q=1)=>{const x=(t-a)/d;if(x>0&&x<1)mkP(along(P,x),c,q)};[[C('d1')+1.2,'E1'],[k,'E2'],[k+1.5,'E1'],[k+2.6,'E2'],[k+3.6,'E2'],[k+4.6,'E1']].forEach(([a,n])=>{for(const s of[-1,1])go(path.mix(s),a-1.2,1.2,PH,.8);go(path.out(n),a,.5,PH,1.2);L_[n]=Math.max(L_[n],flash(t,a+.5,1.1))});
  tag('exit 1',det.E1.p,{a:ss(C('d1')+.8,C('d1')+1.3,t),c:css.E1,z:38,dy:-10,dx:-130,f:'Inb'});tag('exit 2',det.E2.p,{a:ss(k,k+.5,t),c:css.E2,z:38,dy:-90,f:'Inb'})}
 else if(id=='d2'){sc=vd;
  if(t<C('e1')-.5){const m0=C('d3')+.3,me=ss(m0,m0+2.6,t),wh=ss(C('d4')-.3,C('d4')+.9,t),sp=ss(at('d4',.5),at('d4',.78),t)*.999,y=mix(mix(3.15,0,me),3.15,sp);shot([0,7.2,27,0,6.4,0],[0,7,25,0,6.3,0],lin(t,t0,C('e1')),34);const h=mix(mix(2.75,4.6,me),2.75,sp),A=fr(0,6.4+y,0,10,h),B=fr(0,6.4-y,.02,10,h);const pc=mix(1,0,wh);pane(B,1);pane(A,Math.min(1,(y/3.15)**3));const cw=wh*(1-sp);
   for(let i=0;i<N;i++){const l=X.l[i];if(l>1)continue;const q=l?B:A;const ap=l?ss(at('d2',.02),at('d2',.25),t-hash(i)*.6):1;pos(q,X.x[i],X.y[i],v0);v0.z+=.03;put(dv,v0,.125,mixc(lc[l],COL.w,cw),mix(1.25,.72,Math.max(me*(1-sp),cw))*ap)}
   const gl=win(t,at('d2',.55),m0+.2,.7,.5);for(const q of[-3,-1,1,3]){const x=q*.2143/UX*10;bv.add(V(x,3.0,.1),V(x,9.9,.1),.05,.05,COL.w,.5*gl)}
   const tg=(1-ss(m0,m0+.5,t))+ss(.7,1,sp);tag('exit 1',V(-10.9,6.4+y,0),{a:tg*(1-0),c:css.E1,z:36,dx:-55});tag('exit 2',V(-10.9,6.4-y,0),{a:tg*ss(C('d2'),C('d2')+1,t),c:css.E2,z:36,dx:-55})}
  else if(t<C('e3')-.5){shot([0,6.6,28,0,5.8,0],[0,6.4,26,0,5.7,0],lin(t,C('e1')-.5,C('e3')),34);const A=fr(-6.6,6.2,0,6,3.9),B=fr(6.6,6.2,0,6,3.9);pane(A,1);pane(B,1);const a0=at('e1',.32),d=at('e2',.55)-a0;for(let i=0;i<N;i++){const a=a0+d*Math.pow((i>>1)/(N/2),.5);if(t<a)continue;const f=flash(t,a,.3);pos(i&1?B:A,X.x[i],X.y[i],v0);put(dv,v0,.105*(1+f*1.4),COL.w,.75+2*f)}
   tag('every twin erased',V(-6.6,1.15,0),{a:ss(a0-.4,a0+.2,t),z:36,c:css.w});tag('no twin erased',V(6.6,1.15,0),{a:ss(a0-.4,a0+.2,t),z:36,c:css.w});text('same blur',960,130,54,{f:'Fr',a:win(t,at('e2',.72),C('e3')-.4,.5,.4)})}
  else if(t<C('f1')-.5){shot([0,6.6,27,0,5.8,0],[0,6.4,25.5,0,5.8,0],lin(t,C('e3')-.5,C('f1')),34);const m=ss(at('e3',.66),at('e3',.93),t),A=fr(mix(-6.6,0,m),6.2,0,mix(6,8.6,m),mix(3.9,4.8,m)),B=fr(mix(6.6,0,m),6.2,.05,mix(6,8.6,m),mix(3.9,4.8,m));pane(A,1);pane(B,1-m);
   const kk=ss(.8,1,m);let n=0;for(let i=0;i<N;i++){if(X.l[i]>1)continue;const l=X.l[i];pos(A,X.x[i],X.y[i],v0);v0.z+=.08;put(dv,v0,.12,mixc(COL.w,lc[l],kk),mix(.7,l?.07:1.4,kk));
    if(n<1500){const cx=n%50,cy=Math.floor(n/50);v0.set(B.o.x+(cx-24.5)/25*B.w*.94,B.o.y+(14.5-cy)/15*B.h*.92,.1);put(dv,v0,.13,lc[l],.95*(1-ss(.55,.95,m)))}n++}
   tag('the dots',V(A.o.x,1.15,0),{a:1-ss(0,.3,m),z:36});tag('the list of exits',V(B.o.x,1.15,0),{a:1-ss(0,.3,m),z:36})}
  else{const F=fr(-3.2,6.2,0,8.6,4.8),P1=V(9.0,8.6,2),P2=V(9.0,3.8,2);shot([1.2,6.8,27,.9,5.9,0],[1.2,6.6,25.5,.9,5.9,0],lin(t,C('f1')-.5,C('g1')),34);pane(F,1);const ba=ss(C('f1')-.3,C('f1')+1,t)*(1-.55*ss(C('f3')-.6,C('f3')+.6,t));
   const sinc=u=>Math.abs(u)<1e-6?1:Math.sin(Math.PI*u)/(Math.PI*u);for(let k=-100;k<=100;k++){const uu=k/100,e=sinc(uu)**2,c=Math.cos(Math.PI*uu*7/3)**2,x=F.o.x+uu/UX*F.w;{bv.add(V(x,1.7,.03),V(x,10.7,.03),.34,.34,COL.E1,.075*e*c*ba);bv.add(V(x,1.7,.03),V(x,10.7,.03),.34,.34,COL.E2,.095*e*(1-c)*ba)}}
   const D3=[[at('f1',.42),0,.12,0,at('f2',.22)],[at('f2',.52),.2143,-.2,1,at('f2',.66)],[at('f2',.80),.1071,.35,2,at('f2',.93)]];let g1=0,g2=0,cur=-1;
   D3.forEach((q,n)=>{if(t<q[0])return;cur=n;pos(F,q[1],q[2],v0);const f=flash(t,q[0],.6),old=n<2&&t>D3[n+1][0]?.5:1;put(dv,v0,.42+.9*f,COL.w,(1.8+3*f)*old);const e=n==2?0:n,d=e?P2:P1;const k=(t-q[4])/.8;if(k>0&&k<1){v1.copy(v0).lerp(d,ss(0,1,k));v1.z+=Math.sin(k*Math.PI)*2;put(dv,v1,.75,PH,1.6);put(dv,v1,.25,COL.w,3)}const fl=flash(t,q[4]+.8,1);if(e)g2=Math.max(g2,fl);else g1=Math.max(g1,fl)});
   const ff=C('f3')-.5;if(t>ff){let m=0;for(let i=0;i<N&&m<900;i++){if(Math.abs(X.x[i])>1)continue;m++;const a=ff+4.6*Math.pow(m/900,.75);if(t<a)break;const e=X.e[i],f=flash(t,a,.3);pos(F,X.x[i],X.y[i],v0);const k=(t-a-.15)/.7,kk=ss(.8,1.1,k);put(dv,v0,.13*(1+f),mixc(COL.w,e?COL.E2:COL.E1,kk),1.1+2*f);if(k>0&&k<1&&m%2==0){v1.copy(v0).lerp(e?P2:P1,k*k*(3-2*k));v1.z+=Math.sin(k*Math.PI)*2;put(dv,v1,.2,e?COL.E2:COL.E1,1.3,0)}if(e)g2=Math.max(g2,.6*flash(t,a+.85,.5));else g1=Math.max(g1,.6*flash(t,a+.85,.5))}}
   for(const[p,c,q]of[[P1,COL.E1,g1],[P2,COL.E2,g2]]){for(let k=0;k<40;k++){const h=k/40*6.283;v1.set(p.x+Math.cos(h)*.95,p.y+Math.sin(h)*.95,p.z);put(dv,v1,.16,c,.7+2*q)}put(dv,p,1.6,c,1.5*q);put(dv,p,.6,COL.w,1.6*q)}
   const pr=[[100,0],[0,100],[50,50]][cur],pa=win(t,D3[0][0]+.3,ff+.2,.4,.5);tag('exit 1',P1,{c:css.E1,z:36,dx:85,a:ba>0?1:0,al:'left',dy:pr?-22*pa:0,});tag('exit 2',P2,{c:css.E2,z:36,dx:85,al:'left',dy:pr?-22*pa:0});if(pr){tag(pr[0]+'%',P1,{z:40,dx:85,dy:26,al:'left',a:pa,f:'Inb'});tag(pr[1]+'%',P2,{z:40,dx:85,dy:26,al:'left',a:pa,f:'Inb'})}}}
 else if(id=='g1'){sc=sea;const A=PA,B=PB,d=B.clone().sub(A).normalize(),n=V(-d.z,0,d.x);const pl=(s,o,y,s2,o2,y2)=>[A.x+d.x*s+n.x*o,y,A.z+d.z*s+n.z*o,A.x+d.x*s2+n.x*o2,y2,A.z+d.z*s2+n.z*o2];
  const K=[[t0,pl(-34,-20,17,40,6,1)],[at('g1',.55),pl(-25,-12,13,60,4,3)],[E('g1')+.5,pl(-12,-15,13.5,95,2,2.5)],[C('g2')+1.5,pl(70,30,15,131,0,5)],[C('g3')-.3,pl(77,29,14.5,133,0,5)],[at('g3',.38),pl(40,150,50,70,-8,0)],[at('g3',.60),pl(50,148,49,71,-8,0)],[C('i1')-.3,pl(78,144,46,73,-8,0)],[t1,pl(84,156,52,73,-8,-2)]];
  let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;shot(K[i][1],K[i+1][1],lin(t,K[i][0],K[i+1][0]),40);
  seaDots(cam,t);const k0=at('g1',.62),ex=ss(k0,k0+3,t),q=A.clone().lerp(B,ex);bs.add(A,q,.32,.32,PH,1.0*ss(k0-.2,k0,t));const gl=(p,s,c,a)=>{const D=cam.position.distanceTo(p);ds.add(p.x,p.y,p.z,s*D*.02,c,a);ds.add(p.x,p.y,p.z,s*D*.007,COL.w,a*2)};
  const hit=C('g2')-.6,ch=at('g2',.12),pul=t>C('i1')?.5+.5*Math.sin((t-C('i1'))*2.2):0;gl(A,1+1.6*flash(t,hit,1)+.5*pul,PH,1);if(ex>.98)gl(B,1+1.6*flash(t,ch+2.6,1)+.5*pul,PH,1);else if(ex>0&&t>k0)gl(q,1,PH,1);
  tag('La Palma',A,{dy:-62,z:36,a:win(t,at('g1',.42),t1-.3,.5,.4)});tag('Tenerife',B,{dy:-62,z:36,a:win(t,at('g1',.9),t1-.3,.5,.4)});tag('144 km',A.clone().lerp(B,.13),{dy:-30,dx:70,z:32,c:css.d,a:win(t,at('g1',.76),C('g2')+.6,.5,.4)});
  const sw=at('g3',.86),k=ss(sw-.35,sw+.35,t);const la=win(t,hit,C('i1')+.5,.4,.5),lb=win(t,ch+2.6,C('i1')+.5,.4,.5);const lab1=(p,a1,a2,a)=>{tag('measured '+a1,p,{dy:46,z:32,c:css.E1,a:a*(1-k)**2});tag('measured '+a2,p,{dy:46,z:32,c:css.E1,a:a*k*k})};lab1(A,'first','second',la);lab1(B,'second','first',lb);
  const cr=win(t,ch,ch+2.6,.3,.3);if(cr>0){const e=t<ch+2.2?Math.floor(t*9)%2:1;tag(e?'erase':"don't erase",B,{dy:46,z:36,f:'Inb',a:cr,c:e?css.E1:css.L})}
  text('seen by someone flying from La Palma to Tenerife at nearly light speed',960,985,32,{a:win(t,at('g3',.62),C('i1')-.1,.6,.4),c:css.d});
  text('Ma et al., PNAS (2013)',960,1000,28,{a:win(t,C('g1')+.8,at('g1',.6),.6,.5),c:css.d})}
 else if(id=='i2'){sc=vd;shot([0,6.8,28,0,6.1,0],[0,6.6,26.5,0,6.1,0],u,34);const F=fr(0,6.3,0,10,5),M=[fr(-6,3.7,0,5.2,2.35),fr(6,3.7,0,5.2,2.35),fr(-6,9,0,5.2,2.35),fr(6,9,0,5.2,2.35)],k1=at('i2',.62),k2=E('i2')-.3,m=ss(k2,k2+1.4,t);pane(F,1-ss(0,.5,m));if(m>.45){np=0;for(let i=0;i<4;i++)pane(M[i],ss(.45,1,m),lc[i])}
  for(let i=0;i<N;i++){const l=X.l[i],h=hash(i+3),c=ss(0,.4,t-k1-h*.8),e=ss(k2+h*.5,k2+.9+h*.5,t);pos(F,X.x[i],X.y[i],v0);pos(M[l],X.x[i],X.y[i],v1);v0.lerp(v1,e);v0.z+=Math.sin(e*Math.PI)*2.5;put(dv,v0,mix(.12,.09,e),mixc(COL.w,lc[l],c),mix(.62,l<2?1.3:.95,e))}
  tag('left',V(-6,11.75,0),{a:m,c:css.L,z:32,dy:-6});tag('right',V(6,11.75,0),{a:m,c:css.R,z:32,dy:-6});tag('erased, exit 1',V(-6,.75,0),{a:m,c:css.E1,z:32});tag('erased, exit 2',V(6,.75,0),{a:m,c:css.E2,z:32})}
 else{lights.key.intensity=15000;labBg(t);shot([-4.5,7.2,2,-4.5,7.1,-19],[4,15,30,0,5,-10],lin(t,t0,t1),36);screenDots(i=>WD);beams({pump:.3,sig:.2,idl:.3,det:.25,mix:.3,out:.3})}
 if(id!='s0'&&id!='h4'&&id!='i4'&&id!='h3')lights.key.intensity=14000;
 for(const k in L_)lamp(k,L_[k]);dl.end();dv.end();ds.end();bl.end();bv.end();bs.end();cam.near=sc==sea?1:.3;
 // short dips between scenes
 let fade=ss(0,.8,t)*(1-ss(J.total-1.6,J.total-.2,t));for(let i=1;i<T_.length-1;i++)fade*=1-Math.max(0,1-Math.abs(t-T_[i][1])/.16);for(const k of['e1','e3','f1'])fade*=1-Math.max(0,1-Math.abs(t-C(k)+.5)/.16);
 draw(sc,cam);end(t,{fade,dim})}
window.shot=(t,q=.95)=>{render(t);return cv.toDataURL('image/jpeg',q)};window.ready=true;
