import {T,ss,lin,clamp,lerp,win,V,hash,rng,gauss,ctex,pixtex,fbm,Streaks,Dots} from './kit.js';
import {kit,K,css,path} from './mk.js';
import {part2} from './film2.js';
export async function build(A,L,dur,only){
 const {FX}=A,want=n=>!only.length||only.some(o=>n.startsWith(o));
 const S=[];const shot=(n,t,f,o={})=>S.push({n,t,f,...o});
 const t0=i=>L[i].t0,t1=i=>L[i].t1;
 const newS=(N=3000,M=2000)=>{const s=new T.Scene(),st=new Streaks(N),d=new Dots(M);s.add(st.mesh,d.mesh);return{s,st,d,b(){st.begin();d.begin()},e(){st.end();d.end()}}};
 const cam=(f=40,n=.05,fa=400)=>new T.PerspectiveCamera(f,16/9,n,fa);
 const look=(c,x,y,z,a,b,d)=>{c.position.set(x,y,z);c.lookAt(a,b,d)};
 const Q=kit(A);const {env,std,spot,sh,mesh,box,cyl,mat,magnet,Atoms,farrow,plate,wood,floor}=Q;
 const ld=new T.TextureLoader();const tex=async f=>{const t=await ld.loadAsync('/d/'+f);t.colorSpace=T.NoColorSpace;return t};
 const PT={off:await tex('plate_off.png'),cl:await tex('plate_cl.png'),q:await tex('plate_q.png')};
 const lines=await(await fetch('/d/lines.json')).json();
 const label=(c,txt,x,y,z,a,o={})=>{const p=A.proj(c,x,y,z);if(p[2]<1)A.text(txt,p[0],p[1],{s:36,a,...o})};
 const studio=(s,k=1)=>{const l=[spot(-5,7,6,0xffe0bd,420*k,0,0,0,.6),spot(5,5,-6,0x8fb4ff,140*k,0,0,0,.6,false),spot(4,3,7,0xcfdcff,90*k,0,0,0,.6,false)];s.add(...l,new T.AmbientLight(0x4a5670,.5*k));return l};
 // a unit vector with tilt cos=c, turning about the vertical like a top
 const top=(c,ph)=>{const s=Math.sqrt(Math.max(0,1-c*c));return[s*Math.cos(ph),c,s*Math.sin(ph)]};
 // ---------- the electron: a point of light and its built-in twist ----------
 const swirl=(w,t,k,o={})=>{const N=o.n??900,x=o.x??0,y=o.y??0,R=o.r??1,sp=o.sp??1,tilt=o.tilt??.38;const ct=Math.cos(tilt),st=Math.sin(tilt);
  w.d.add(x,y,0,R*1.7,K.up,.3);w.d.add(x,y,0,R*.42,K.wh,2.4);
  if(k>.01)for(let i=0;i<N;i++){const u=hash(i*5+1),th=Math.acos(1-2*hash(i*5+2)),r=R*(.35+1.55*Math.pow(u,1.6))*(.55+.45*Math.sin(th));const om=sp*(1.5/(.4+r/R)),a=hash(i*5+3)*6.283+t*om,ln=.22+.4*hash(i*5+4);
   const P=q=>{const X=r*Math.sin(th)*Math.cos(q),Z=r*Math.sin(th)*Math.sin(q),Y=r*Math.cos(th)*.5;return[x+X*ct-Y*st,y+X*st+Y*ct,Z]};const f=clamp(k*1.6-hash(i*5+6)*.6);w.st.add(...P(a-ln*Math.min(1.5,om)),...P(a),i%9==0?K.wh:i%3==0?K.dn:K.up,1.5*f*(.35+.65*(1-u)),.0085*R*(1+hash(i)),0)}};
 if(want('hook')||want('end')){const w=newS(1400,900),c=cam(36);const at=new Atoms(1,{glow:1.2});at.addTo(w.s);w.s.add(new T.AmbientLight(0xffffff,.4));
  const dust=(t,a)=>{for(let i=0;i<150;i++)w.d.add((hash(i)-.5)*20,(hash(i+500)-.5)*11+Math.sin(t*.1+i)*.2,-7+hash(i+900)*10,.02+.03*hash(i+3),K.ag,.14*hash(i+77)*a)};
  shot('hookA',0,(t,a,d)=>{w.b();at.begin();at.end();const off=t0(1)+.95;const k=ss(1.0,3,t)*(1-ss(off,off+1.5,t));const z=lerp(9,5.6,ss(0,d+1,t));look(c,Math.sin(t*.09)*z,1.5,Math.cos(t*.09)*z,0,0,0);swirl(w,t,k);dust(t,1);w.e();FX.bloom=.8;FX.exp=1.15*ss(0,1.2,t);
   FX.over=()=>{A.text('an electron',960,820,{s:40,a:win(t,2.2,6.8),c:css.up});A.note('A symbol, not a photograph: an electron has no visible surface',win(t,2.6,7.5))};return[w.s,c]},{fi:.6,fo:.25});
  const e=()=>t0(27);
  shot('endA',t0(27)-.35,(t,a,d)=>{w.b();at.begin();const q=t0(27);const z=lerp(5.2,6.2,ss(0,d,a));look(c,Math.sin(a*.07-.2)*z,.5,Math.cos(a*.07-.2)*z,0,0,0);swirl(w,t,ss(q+2.6,q+4.2,t));at.end();dust(t,1);w.e();FX.bloom=.8;FX.exp=1.15;FX.over=()=>A.text('A twist that is built in',960,900,{s:58,w:600,f:'Fr',a:win(t,q+3.1,t1(27)+.4)});return[w.s,c]},{fi:.4,fo:.3});
 }
 // ---------- beam that splits: macro ----------
 // pencil or ribbon beam as streaks. sf(i) returns end state (+1,-1 or anything between)
 const beam=(w,t,o)=>{const{x0,x1,xa,xb,A:am,n=160,v=2.2,sf,w:wd=.03,h=.03,al=1,col,wz=.008,tail=.22,cz=0,dir='y'}=o;const sp=(x1-x0)/n;for(let i=0;i<n;i++){const ph=(t*v+i*sp+hash(i)*sp)/(x1-x0);const f=ph-Math.floor(ph),id=i+n*Math.floor(ph),x=x0+f*(x1-x0);const s=sf(id),z=(hash(id*3+5)-.5)*wd,y=(hash(id*3+6)-.5)*h;const b=x-tail<x0?x0:x-tail;const p=path(x,xa,xb,am*s),q=path(b,xa,xb,am*s);const C=typeof col=='function'?col(s,x):col;const fa=al*Math.min(1,f*12);if(dir=='y')w.st.add(b,y+q,z+cz,x,y+p,z+cz,C,fa,wz,0);else w.st.add(b,y,z+q+cz,x,y,z+p+cz,C,fa,wz,0)}};
 const two=i=>hash(i*11+4)<.5?1:-1;
 const mixc=(()=>{const c=[...Array(4)].map(()=>new T.Color());let k=0;return(s,x,xa,xb)=>c[k=(k+1)%4].copy(K.ag).lerp(s>0?K.up:K.dn,ss(xa,xb,x))})();
 if(want('hookB')){const w=newS(1200,400),s=w.s,c=cam(33);studio(s,.8);s.add(floor(-3.4));const m=magnet(2.4);s.add(m);const p=plate(2,2);p.position.set(4.6,0,0);s.add(p);const p0=t0(2);
  shot('hookB',p0-.35,(t,a,d)=>{w.b();const k=ss(0,d,a);look(c,lerp(6.6,7.6,k),lerp(.5,1.5,k),lerp(3.3,5.9,k),lerp(2.0,1.2,k),0,0);const go=ss(p0+1.3,p0+2.2,t);beam(w,t,{x0:-7,x1:4.6,xa:-1.2,xb:1.2,A:.19*go,n:420,v:3,sf:two,col:(s,x)=>mixc(s*1,x*go-(1-go)*9,-1,1.4),al:1.2});const e=path(4.6,-1.2,1.2,.19*go);p.spot(0,0,e,.09,1.5*ss(0,1,a),K.up);p.spot(1,0,-e,.09,1.5*ss(0,1,a),K.dn);w.d.add(4.55,e,0,.5,K.up,.6);w.d.add(4.55,-e,0,.5,K.dn,.6);w.e();FX.foc=c.position.distanceTo(V(3.4,0,0));FX.ap=.006;FX.bloom=.6;const ti=t1(2)+.35;FX.exp=lerp(1.15,.42,ss(ti-.3,ti+.6,t));
   FX.over=()=>{A.text('Quantum Spin',960,470,{s:170,w:600,f:'Fr',a:ss(ti,ti+.9,t),ls:-2});A.text('The Stern–Gerlach experiment',960,615,{s:50,w:400,a:ss(ti+.5,ti+1.3,t),c:'#dfe8ff'})};return[s,c]},{fi:.35,fo:.45})}
 // ---------- Frankfurt, 1922 ----------
 if(want('lab')||want('sort')){const w=newS(1500,900),s=w.s,c=cam(32,.08,80);
  const tb=mesh(new T.PlaneGeometry(20,9,60,30),std(0xffffff,.42,0,{map:wood,envMapIntensity:.45}),0,-1.85,0);tb.rotation.x=-Math.PI/2;s.add(tb);
  const back=mesh(new T.PlaneGeometry(40,16),std(0x1b1f22,.9),0,4,-6);s.add(back);
  const mg=magnet(3.4);mg.scale.setScalar(.45);mg.position.set(.9,0,0);s.add(mg);
  // oven
  const ov=new T.Group();const o1=cyl(.5,1.0,mat.cer);o1.rotation.z=Math.PI/2;ov.add(o1);const hot=new T.MeshBasicMaterial({color:new T.Color(3,.9,.16)});for(let i=0;i<8;i++){const q=new T.Mesh(new T.TorusGeometry(.515,.017,10,60),hot);q.rotation.y=Math.PI/2;q.position.x=-.4+i*.115;ov.add(q)}
  const fr=mesh(new T.TorusGeometry(.27,.23,24,60),mat.cer,.5,0,0);fr.rotation.y=Math.PI/2;fr.scale.z=.35;ov.add(fr);const hol=new T.Mesh(new T.CircleGeometry(.1,32),new T.MeshBasicMaterial({color:new T.Color(4,1.7,.45)}));hol.rotation.y=Math.PI/2;hol.position.x=.56;ov.add(hol);ov.add(cyl(.06,1.4,mat.brass,0,-1.15,0),cyl(.36,.08,mat.brass,0,-1.8,0));ov.position.set(-3.6,0,0);s.add(ov);const ol=new T.PointLight(0xff8a30,3,5,2);ol.position.set(-2.8,.1,.3);s.add(ol);
  // slits
  const slit=x=>{const g=new T.Group();const sp=new T.Shape();sp.absarc(0,0,.42,0,Math.PI*2);const h=new T.Path();h.moveTo(-.17,-.016);h.lineTo(.17,-.016);h.lineTo(.17,.016);h.lineTo(-.17,.016);h.closePath();sp.holes.push(h);const e=sh(new T.Mesh(new T.ExtrudeGeometry(sp,{depth:.03,bevelEnabled:false,curveSegments:48}),mat.brass));e.rotation.y=Math.PI/2;g.add(e);const r=mesh(new T.TorusGeometry(.42,.04,14,64),mat.brass);r.rotation.y=Math.PI/2;g.add(r,cyl(.045,1.4,mat.brass,0,-1.13,0),cyl(.26,.08,mat.brass,0,-1.8,0));g.position.x=x;s.add(g)};slit(-2.15);slit(-1.05);
  const p=plate(1.1,1.1);p.position.set(3.6,0,0);p.add(cyl(.045,1.25,mat.brass,0,-1.2,0),cyl(.26,.08,mat.brass,0,-1.8,0));s.add(p);p.u.use.value=1;p.u.tx.value=PT.cl;
  const ls=[spot(-4,7,5,0xffdcb0,360,0,0,0,.6),spot(6,5,-3,0x9db8ff,160,0,0,0,.7,false)];s.add(...ls,new T.AmbientLight(0x665a50,.7));
  const at=new Atoms(90,{glow:.35});at.addTo(s);
  const ribbon=(t,al,am=0,sf=()=>0,col=K.ag)=>{beam(w,t,{x0:-3.0,x1:3.58,xa:.13,xb:1.67,A:am,n:300,v:2.4,sf,w:.28,h:.02,col,al,wz:.006});
   for(let i=0;i<70;i++){const f=(t*1.1+hash(i))%1,id=i+70*Math.floor(t*1.1+hash(i));const y=(hash(id*3)-.5)*.75*f,z=(hash(id*3+1)-.5)*.75*f;w.st.add(-3.0+.85*f-.06,y*.93,z*.93,-3.0+.85*f,y,z,K.ag,.5*al,.006,0)}};
  const e=t0(3);
  shot('labA',e-.4,(t,a,d)=>{w.b();at.begin();at.end();const k=ss(-1,d+1,a);look(c,lerp(-6.2,-1.2,k),lerp(2.4,1.7,k),lerp(7.0,7.6,k),lerp(-1.6,-.45,k),-.15,0);ribbon(t,.9*ss(e+5.4,e+6.4,t));const g=.4+.6*ss(e+3,e+5.2,t);hot.color.setRGB(3*g,.9*g*g,.16*g*g);hol.material.color.setRGB(4*g,1.7*g*g,.45*g*g);ol.intensity=3*g;p.u.n.value=0;w.e();FX.foc=7.6;FX.ap=.006;FX.exp=1.45;FX.over=()=>{A.text('Frankfurt, 1921',150,930,{s:48,w:600,f:'Fr',al:'left',a:win(t,e+.2,e+4),c:'#ffe9c4'});label(c,'oven',-3.25,.95,0,win(t,e+3.6,e+6.6),{c:'#ffc48a'});A.note('Apparatus simplified, and drawn much larger than life',win(t,e+4.4,e+8))};return[s,c]},{fi:.5,fo:.2});
  shot('labB',e+7.75,(t,a,d)=>{w.b();const k=ss(-.4,d+.4,a);look(c,lerp(-.4,-.1,k),lerp(.75,.55,k),lerp(2.3,1.9,k),lerp(-2.1,-1.5,k),0,0);ribbon(t,1.1);at.begin();at.end();ol.intensity=1.2;w.e();FX.foc=lerp(2.7,2.3,k);FX.ap=.011;FX.exp=1.25;FX.bloom=.3;FX.over=()=>{label(c,'slits',-1.62,.62,0,win(t,e+8.3,e+11.6),{c:'#ffe2a8'})};return[s,c]},{fo:.2});
  shot('labC',t0(4)-.25,(t,a,d)=>{w.b();const q=t0(4),k=ss(.2,d-.3,a);look(c,lerp(-.7,5.2,k),lerp(.55,.8,k),lerp(2.8,3.3,k),lerp(.8,3.0,k),0,0);ribbon(t,1.1);at.begin();at.end();p.u.tx.value=PT.off;p.u.R.value.set(0,0,.56,.31);p.u.n.value=.5*ss(q+1.8,q+4,t);w.e();FX.foc=3;FX.ap=.008;FX.exp=1.4;FX.over=()=>{label(c,'magnet',.9,.72,0,win(t,q+.5,q+1.9),{c:'#dbe6f5'});label(c,'glass plate',3.6,.78,0,win(t,q+2.5,q+4.2),{c:'#dff2ff'})};return[s,c]},{fo:.3});
  // atoms pointing every way, sorted into a smear
  const f=t0(8),g=t0(9);
  const fly=(t,classic)=>{at.begin();const n=26,v=1.15,x0=-3.0,x1=3.55;for(let i=0;i<n;i++){const ph=(t*v+(i+.4*hash(i))*(x1-x0)/n)/(x1-x0),u=ph-Math.floor(ph),id=i+n*Math.floor(ph),x=x0+u*(x1-x0);const cs=hash(id*7+2)*2-1;const D=top(cs,id*2.1+t*3.2*(hash(id)*.3+.85));const z=(hash(id*3+5)-.5)*.22;at.add(x,path(x,.13,1.67,.13*cs),z,.036*Math.min(1,u*20),...D,colc(cs))}at.end()};
  const cc=new T.Color();const colc=cs=>cc.copy(K.wh).lerp(cs>0?K.up:K.dn,Math.abs(cs)*.9);
  shot('sortA',f-.4,(t,a,d)=>{w.b();const k=ss(-.3,d+.5,a);look(c,lerp(-1.0,-1.6,k),lerp(.8,.5,k),lerp(2.6,1.55,k),lerp(.8,-1.35,ss(.8,d-1.2,a)),0,0);fly(t);p.u.n.value=0;w.e();FX.foc=lerp(2.9,1.6,k);FX.ap=.008;FX.mx=2.2;FX.exp=1.45;FX.over=()=>A.note('Atoms enlarged and slowed. Each keeps its tilt and wobbles like a top, about 3 billion turns a second.',win(t,f+2.2,t1(8)+.1));return[s,c]},{fi:.3,fo:.2});
  shot('sortB',g-.25,(t,a,d)=>{w.b();const k=ss(0,d,a);look(c,lerp(1.9,2.35,k),lerp(.75,.5,k),lerp(2.5,1.75,k),lerp(2.6,3.5,k),0,0);fly(t+20);ribbon(t,.35,.13,i=>hash(i*7+2)*2-1,(s)=>cc.copy(K.ag));p.u.tx.value=PT.cl;p.u.R.value.set(0,.0,.95,.95*.56*1.9);p.u.n.value=3.0*Math.pow(lin(.2,d-.3,a),1.6);w.e();FX.foc=lerp(2.7,2.1,k);FX.mx=2.2;FX.ap=.006;FX.exp=1.4;FX.over=()=>{A.text('what you would expect: a smear',960,930,{s:50,w:600,f:'Fr',a:win(t,g+1.2,g+4),c:'#dff0ff'})};return[s,c]},{fo:.35});
 }
 // ---------- the shape of the magnet, end on, with the computed field ----------
 const Lm=2.4;
 const fieldLines=(Lx,flat)=>{const g=new T.Group(),m=new T.MeshBasicMaterial({color:new T.Color(.25,.75,1.5),transparent:true,opacity:0,depthWrite:false});const list=flat?[...Array(13)].map((_,i)=>[[(i-6)*.4,1.5],[(i-6)*.4,0],[(i-6)*.4,-1.5]]):lines;for(const l of list){if(l.length<3)continue;const cv=new T.CatmullRomCurve3(l.map(p=>V(0,p[1]*.3,p[0]*.3)));const me=new T.Mesh(new T.TubeGeometry(cv,60,.0085,8),m);me.position.x=Lx/2+.03;g.add(me)}g.m=m;return g};
 if(want('mag')||want('force')){const w=newS(600,500),s=w.s,c=cam(34);const ls=studio(s,1);s.add(floor(-3.6));
  const m=magnet(Lm),mf=magnet(Lm,{flat:1});s.add(m,mf);const fl=fieldLines(Lm),ff=fieldLines(Lm,1);s.add(fl,ff);const at=new Atoms(30,{glow:.7});at.addTo(s);const Fu=farrow(0xffffff),Fd=farrow(0xffffff),Fn=farrow(0x8dff9e);s.add(Fu,Fd,Fn);s.add(spot(6,1.5,3,0xffffff,130,0,0,0,.5,false));
  const q=t0(5);
  shot('mag',q-.4,(t,a,d)=>{w.b();at.begin();at.end();m.visible=true;mf.visible=ff.visible=false;for(const x of[Fu,Fd,Fn])x.visible=false;const k=ss(-.5,4.6,a),k2=ss(q+4.2,d+q,t);look(c,lerp(8.6,lerp(6.4,4.6,k2),k),lerp(2.6,lerp(.5,.15,k2),k),lerp(5.8,lerp(2.0,.7,k2),k),0,lerp(0,-.02,k),0);fl.m.opacity=.95*ss(q+4.1,q+5.3,t);w.e();FX.foc=c.position.length()-1.0;FX.ap=.004*(1-k2);FX.bloom=.45;FX.exp=1.1;
   FX.over=()=>{label(c,'ridge',Lm/2,.62,0,win(t,q+1.9,q+4.3),{c:'#fff',s:50,w:600,f:'Fr'});label(c,'groove',Lm/2,-1.25,0,win(t,q+3.2,q+5.0),{c:'#fff',s:50,w:600,f:'Fr'});for(const[tx,y,z,T1]of[['strong field',.2,.03,q+5.5],['weak field',-.72,.1,q+6.0]]){const o=ss(T1,T1+.5,t);if(o<.01)continue;const p=A.proj(c,Lm/2+.04,y,z),G=A.g;G.save();G.globalAlpha=o*(1-ss(d-.3,d,a));G.strokeStyle='#ffffff';G.lineWidth=2.5;G.beginPath();G.moveTo(430,p[1]);G.lineTo(p[0],p[1]);G.stroke();G.fillStyle='#fff';G.beginPath();G.arc(p[0],p[1],7,0,7);G.fill();G.restore();A.text(tx,410,p[1],{s:46,w:600,f:'Fr',al:'right',a:o})}A.note('Magnetic field calculated for this shape. Closer lines mean a stronger field.',win(t,q+4.4,t1(5)+.4))};return[s,c]},{fi:.35,fo:.3});
  // line 6: an atom in an even field
  const f=t0(6),h=t0(7);
  shot('forceA',f-.35,(t,a,d)=>{w.b();m.visible=fl.visible=false;mf.visible=ff.visible=true;Fn.visible=false;const ap=ss(f+2.6,f+4.2,t);look(c,lerp(3.0,3.9,ap),.12,lerp(.5,.7,ap),Lm/2,0,0);ff.m.opacity=.5*ss(f+2.9,f+3.9,t);at.begin();const D=top(.8,t*2.2);at.add(Lm/2+.12,0,0,.1,...D,K.up);at.end();const op=ss(f+4.2,f+4.7,t);const tp=[.12+Lm/2+D[0]*.2,D[1]*.2,D[2]*.2];Fu.set(tp[0],tp[1]+.03,tp[2],.26,op);Fd.set(2*(.12+Lm/2)-tp[0],-tp[1]-.0,-tp[2],-.26,ss(f+5.6,f+6.1,t));w.e();FX.foc=c.position.x-Lm/2;FX.ap=.004*(1-ap);FX.bloom=.4;FX.exp=1.15;
   FX.over=()=>{label(c,'a silver atom',Lm/2,-.3,0,win(t,f+.5,f+2.7),{s:42});A.text('even field: the pulls cancel',960,960,{s:50,w:600,f:'Fr',a:ss(f+5.8,f+6.4,t)})};return[s,c]},{fi:.3,fo:.25});
  shot('forceB',h-.25,(t,a,d)=>{w.b();m.visible=fl.visible=true;mf.visible=ff.visible=false;const k=ss(0,3,a);look(c,lerp(3.9,3.6,k),.1,.7,Lm/2,0,0);fl.m.opacity=.8;const D=top(.8,t*2.2);const net=ss(h+2.0,h+2.7,t);const y=.0+.02*net;at.begin();at.add(Lm/2+.12,y-.05,0,.08,...D,K.up);at.end();const tp=[Lm/2+.12+D[0]*.16,y-.05+D[1]*.16,D[2]*.16];const op=ss(h+.2,h+.7,t);Fu.set(tp[0],tp[1]+.03,tp[2],.13+.10*ss(h+.5,h+1.4,t),op);Fd.set(2*(Lm/2+.12)-tp[0],2*(y-.05)-tp[1],-tp[2],-.10,op);Fn.visible=false;w.e();FX.foc=c.position.x-Lm/2;FX.bloom=.4;FX.exp=1.15;FX.over=()=>A.text('uneven field: one end wins',960,960,{s:50,w:600,f:'Fr',a:ss(h+1.1,h+1.6,t)});return[s,c]},{fo:.12});
 }
 if(want('forceC')){const w=newS(900,300),s=w.s,c=cam(30);const l=studio(s,1);s.add(floor(-3.6));const m=magnet(2.6);s.add(m);s.add(spot(6,3,5,0xffe8cc,90,0,0,0,.6,false));const at=new Atoms(12,{glow:.8});at.addTo(s);const h=t0(7);
  const R=[[h+2.95,1,K.up],[h+5.15,-1,K.dn],[h+7.35,0,new T.Color(.5,.55,.65)]];const xs=(t,s0)=>-3.4+(t-s0)*3.1;
  shot('forceC',h+2.55,(t,a,d)=>{w.b();const k=ss(0,d,a);look(c,lerp(4.0,4.4,k),lerp(.75,.65,k),lerp(5.0,4.8,k),lerp(.75,.95,k),0,0);at.begin();for(const[s0,cs,col]of R){const x=xs(t,s0);if(x<-3.4)continue;const X=Math.min(x,9);for(let i=0;i<60;i++){const xa=-3.4+(X+3.4)*i/60,xb=-3.4+(X+3.4)*(i+1)/60;w.st.add(xa,path(xa,-1.3,1.3,.17*cs),0,xb,path(xb,-1.3,1.3,.17*cs),0,col,.55,.012,1)}const D=cs?[0,cs,0]:top(0,t*6);if(x<9)at.add(x,path(x,-1.3,1.3,.17*cs),0,.10,...D,col)}at.end();w.e();FX.foc=6;FX.bloom=.5;FX.exp=1.25;
   FX.over=()=>{const lab=(txt,s0,y,c0)=>A.text(txt,1790,y,{s:46,a:ss(s0+1.7,s0+2.1,t),c:c0,al:'right',w:600,f:'Fr'});lab('points up',R[0][0],300,css.up);lab('points down',R[1][0],880,css.dn);lab('sideways',R[2][0],535,'#fff')};return[s,c]},{fi:.12,fo:.35})}
 await part2({A,Q,FX,want,shot,t0,t1,L,newS,cam,look,label,studio,top,beam,two,mixc,swirl,PT,S,dur});
 S.sort((a,b)=>a.t-b.t);return S}
