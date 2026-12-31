import{W,H,BEN,ADA,INK,DIM,cl,lerp,P,E,PE,out,win,rng,mk,rgba,txt,line,dot,ring,flame,candle,dial,bust}from'./lib.js';
import*as D from'./three3d.js';const T=D.T;
// The final cut joins two renders: most shots use the timings in cues_v2.json (page opened with ?t=v2),
// the section from "So what broke the tie?" to the glued maps uses cues.json. See BUILD.md.
const V2=new URLSearchParams(location.search).get('t')=='v2';
const Q=await(await fetch(V2?'cues_v2.json':'cues.json')).json(),L={},Q0=await(await fetch('cues_old.json')).json(),KN=[[0,0]];Q0.lines.forEach(l=>{const n=Q.lines.find(q=>q.id==l.id);if(l.id=='g3')KN.push([l.t-.36,Q.lines.find(q=>q.id=='g2').e+.24],[l.t-.355,n.t-.355]);KN.push([l.t,n.t],[l.e,n.e])});KN.push([Q0.dur,Q.dur]);const O=t=>{for(let i=1;i<KN.length;i++)if(t<=KN[i][0]){const[a,b]=KN[i-1],[c,d]=KN[i];return b+(d-b)*(t-a)/(c-a)}return t+Q.dur-Q0.dur};window.KN=KN;if(V2)for(const id of['x1','x2','x3','x4'])Q.lines.push({id,t:1e9,e:1e9,s:[1e9,1e9,1e9,1e9]});Q.lines.forEach(l=>L[l.id]=l);
const s=(id,n=0)=>L[id].s[n],e=id=>L[id].e,END=Q.dur+4;
await Promise.all(['400 40px Fr','300 40px Fr','300 40px FrI','400 40px Inter','600 40px Inter'].map(f=>document.fonts.load(f)));
const F=document.getElementById('F').getContext('2d'),[gc,g]=mk(W,H),[tc,x]=mk(W,H),[bc,b]=mk(W/4,H/4),[b2,bb]=mk(W/8,H/8);
const V=(a,b,c)=>new T.Vector3(a,b,c),cam=new T.PerspectiveCamera(35,W/H,.05,1000);
const look=(px,py,pz,tx,ty,tz,f=35,roll=0)=>{cam.fov=f;cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.position.set(px,py,pz);cam.lookAt(tx,ty,tz);cam.updateProjectionMatrix();cam.updateMatrixWorld()};
const proj=(a,b,c)=>{const v=V(a,b,c).project(cam);return[(v.x+1)*W/2,(1-v.y)*H/2]};
const gl=sc=>{D.R.render(sc,cam);F.drawImage(D.R.domElement,0,0)};
// prebaked 2-D backdrop, vignette, grain
const[bd,bx]=mk(2300,1300);{const r=rng(5);const G=bx.createRadialGradient(1150,560,60,1150,650,1300);G.addColorStop(0,'#101d3a');G.addColorStop(.5,'#091024');G.addColorStop(1,'#03050c');bx.fillStyle=G;bx.fillRect(0,0,2300,1300);for(let i=0;i<14;i++){const X=r()*2300,Y=r()*1300,q=200+r()*420,N=bx.createRadialGradient(X,Y,0,X,Y,q);N.addColorStop(0,r()<.4?'rgba(150,80,60,.07)':'rgba(60,90,170,.09)');N.addColorStop(1,'rgba(0,0,0,0)');bx.fillStyle=N;bx.fillRect(X-q,Y-q,2*q,2*q)}for(let i=0;i<900;i++){const q=.4+r()**7*2;bx.fillStyle=`rgba(${r()<.3?'255,215,180':'205,222,255'},${.12+r()*.55})`;bx.beginPath();bx.arc(r()*2300,r()*1300,q,0,7);bx.fill()}}
const back=(t,k=1)=>{F.drawImage(bd,-150-60*Math.sin(t*.02),-90-30*Math.cos(t*.025));if(k<1){F.fillStyle=`rgba(3,5,12,${1-k})`;F.fillRect(0,0,W,H)}};
const[vc,vx]=mk(W,H);{const G=vx.createRadialGradient(W/2,H/2,520,W/2,H/2,1180);G.addColorStop(0,'rgba(0,0,0,0)');G.addColorStop(1,'rgba(0,0,0,.62)');vx.fillStyle=G;vx.fillRect(0,0,W,H)}
const gr=[...Array(6)].map((_,k)=>{const[c,q]=mk(480,270),r=rng(k+50),d=q.createImageData(480,270);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=11}q.putImageData(d,0,0);return c});
const ev=[];const add=(t,k,v=1)=>ev.push([t,k,v]);window.events=()=>({ev,dur:END,cuts:SC.map(q=>q[0])});

// ================= candles
const K=D.cakeScene();const c10=i=>s('h2')+.75+i*.19,c6=i=>s('h3')+.15+i*.13;for(let i=0;i<10;i++)add(c10(i),'candle',i);for(let i=0;i<6;i++)add(c6(i),'candle',i);
function cakes(t){const I0=PE(t,.0,1.0)*.62;const b=K.ben.set(i=>P(t,c10(i),c10(i)+.3),t),a=K.ada.set(i=>P(t,c6(i),c6(i)+.3),t);const bl=(o)=>((t+o)%3.7)<.13?1:0;K.pb.set(Math.max(I0,.3+b*.55),bl(0));K.pa.set(Math.max(I0,.3+a*.55),bl(1.6));
 const k=E(P(t,0,17.5));look(lerp(-.45,.2,k),lerp(2.1,1.8,k),lerp(7.3,6.5,k),0,1.0,0,35);K.amb.intensity=(1.5-.8*PE(t,3.9,5.6))*PE(t,-.3,.6);K.amb.fr.intensity=5*PE(t,-.3,.6);gl(K.s);
 const p=proj(-1.62,.3,0),q=proj(1.62,.3,0),y=1022;
 const n=Math.floor(cl((t-c10(0))/.19+1,0,10)),m=Math.floor(cl((t-c6(0))/.13+1,0,6));
 const o=1-PE(t,s('h5')-.4,s('h5')+.1);
 txt(x,'BEN',p[0],y-52,{size:26,sp:9,color:BEN,w:600,a:PE(t,2.2,2.9)*o});txt(x,'ADA',q[0],y-52,{size:26,sp:9,color:ADA,w:600,a:PE(t,2.2,2.9)*o});
 if(n)txt(x,n+(n>1?' birthdays':' birthday'),p[0],y+4,{size:46,font:'Fr',a:o});if(m)txt(x,m+(m>1?' birthdays':' birthday'),q[0],y+4,{size:46,font:'Fr',a:o})}
// ================= title
const sp=D.space(),ea=D.earth(1),sh=D.ship(),st=D.star(1);sp.add(ea,sh,st);
const reset=()=>{ea.visible=sh.visible=true;st.visible=false;ea.scale.setScalar(1);ea.position.set(0,0,0);sh.rotation.set(0,0,0);sh.scale.setScalar(1);sp.backgroundRotation.set(0,1.2,.5)};
function title(t){reset();const u=t-17.3;ea.spin(2.2+u*.012,u*.0008);ea.position.set(0,-1.28,0);const k=P(t,17.3,20.7);sh.scale.setScalar(.12);sh.position.set(lerp(-.9,1.5,k**1.25),lerp(-.1,.62,k),lerp(.6,-.4,k));sh.rotation.z=.3;sh.rotation.y=.35;sh.rotation.x=.4;sh.fire(1,t);look(0,.12,3.1,0,.12,0,38,-.04);gl(sp);
 const a=win(t,17.7,20.6,.6);txt(x,'The Twin Paradox',960,330,{size:118,font:'Fr',w:300,a,sp:lerp(0,5,k)})}add(17.4,'whoosh',1);
// ================= the trip
const T0=s('t2')+.1,T1=s('t3')+2.6; // journey on screen
const trip=t=>P(t,T0,T1);const pos=u=>u<.5?u*2:2-2*u;
function tripS(t){reset();st.visible=true;const X=5.4;const k=PE(t,20.3,23.4);ea.spin(3.6+t*.02,t*.001);ea.position.set(-X,.2,0);ea.scale.setScalar(.95);st.position.set(X+.2,.3,-.5);st.scale.setScalar(.72);st.tick(t);
 look(lerp(-4.4,0,k),lerp(.5,.75,k),lerp(5,15.6,k),lerp(-4.4,0,k),lerp(.3,-.15,k),0,35);
 const u=trip(t),q=pos(u);sh.scale.setScalar(.42);sh.position.set(lerp(-X+1.75,X-1.7,q),.25,.4);sh.rotation.y=Math.PI*(PE(u,.47,.5)-PE(u,.92,.95));sh.fire(Math.max(1-P(u,.05,.08),win(u,.49,.56,.02),u>.955?1-P(u,.985,1):0)*(u>0?1:0),t);gl(sp);
 const A=proj(-X+1.1,.25,.4),B=proj(X-1.1,.25,.4),a=PE(t,22.4,23.2);
 g.save();g.setLineDash([3,15]);line(g,[[A[0],A[1]+92],[lerp(A[0],B[0],a),A[1]+92]],INK,3,.55*a);g.restore();txt(x,'4 light-years',960,A[1]+148,{size:38,font:'Fr',a});
 txt(x,'EARTH',proj(-X,0,0)[0],250,{size:22,sp:7,w:600,color:BEN,a});txt(x,'STAR',proj(X,0,0)[0],250,{size:22,sp:7,w:600,color:ADA,a});
 txt(x,'80% of light speed',proj(sh.position.x,0,0)[0],proj(0,1,0)[1],{size:26,color:ADA,a:win(t,T0+.3,T0+3.4,.4)});
 txt(x,'Idealized: steady 80% of light speed, near-instant turn. Not to scale.',960,1040,{size:24,color:DIM,a:PE(t,T0,T0+.6)});const c=PE(t,T0-.4,T0+.3);if(c>0){const y=905;txt(x,'YEARS ON EARTH',640,y-104,{size:22,sp:6,w:600,color:BEN,a:c});txt(x,'YEARS ON THE SHIP',1280,y-104,{size:22,sp:6,w:600,color:ADA,a:c});
  const f=v=>v.toFixed(1);txt(x,u>=1?'10':f(10*u),640,y+16,{size:112,font:'Fr',w:300,a:c});txt(x,u>=1?'6':f(6*u),1280,y+16,{size:112,font:'Fr',w:300,a:c})}
 if(u>=1){const z=P(t,T1,T1+1);ring(g,640,870,80+z*150,BEN,3,(1-z)*.6);ring(g,1280,870,80+z*150,ADA,3,(1-z)*.6)}}
add(T0,'whoosh',.7);add((T0+T1)/2,'turn',.7);add(T1,'chime',.8);
// ================= light clock
const mirror=(X,y,w,up,a=1)=>{g.save();g.globalAlpha*=a;const G=g.createLinearGradient(0,y,0,y+(up?-26:26));G.addColorStop(0,'#f2f7ff');G.addColorStop(.25,'#8fa4c4');G.addColorStop(1,'#2a3850');g.fillStyle=G;g.beginPath();g.roundRect(X-w/2,up?y-26:y,w,26,6);g.fill();g.restore()};
const zig=v=>{const q=((v%2)+2)%2;return q<1?q:2-q};
const hullP=(X,y,k,a,lc=1)=>{g.save();g.globalAlpha*=a;g.translate(X,y);g.scale(k*lc,k);g.beginPath();g.moveTo(330,0);g.bezierCurveTo(250,-120,120,-190,-60,-190);g.lineTo(-220,-170);g.lineTo(-300,-250);g.lineTo(-330,-250);g.lineTo(-290,-120);g.lineTo(-290,120);g.lineTo(-330,250);g.lineTo(-300,250);g.lineTo(-220,170);g.lineTo(-60,190);g.bezierCurveTo(120,190,250,120,330,0);g.closePath();const G=g.createLinearGradient(0,-190,0,190);G.addColorStop(0,'rgba(255,173,85,.20)');G.addColorStop(.5,'rgba(255,173,85,.05)');G.addColorStop(1,'rgba(255,173,85,.16)');g.fillStyle=G;g.fill();g.lineWidth=4/k;g.strokeStyle=ADA;g.stroke();g.restore()};
const c0=s('c1',1),TK=.8;for(let i=1;c0+i*TK<s('c2')-.1;i++)add(c0+i*TK,'tick',i%2);
const RA=s('c2',1)+.15,HH=250,HL=HH-24,ZX=400,vL=HL/.62; // px/s of light
function clock(t){back(t);const a=t<s('c2')?1:0;
 if(t<s('c2')+.3){const o=1-PE(t,s('c2')-.35,s('c2')+.25),y0=290,y1=800,k=PE(t,s('c1')-.2,s('c1')+1);g.save();g.globalAlpha=o;mirror(960,y0,300*k,1);mirror(960,y1,300*k,0);const v=Math.max(0,(t-c0)/TK),z=zig(v);
  if(t>c0-.1){const y=lerp(y1-14,y0+14,z);for(let i=1;i<14;i++){const w=(v-i*.018);if(w>0)dot(g,960,lerp(y1-14,y0+14,zig(w)),13*(1-i/14),'#ffe9b0',.35*(1-i/14),2)}dot(g,960,y,15,'#fff0c4',PE(t,c0-.1,c0+.2),6);const fr=v%1,n=Math.floor(v);if(n>0)ring(g,960,n%2?y0+14:y1-14,20+fr*170,'#ffe3a0',3,(1-fr)*.7);txt(x,'tick',960+230,n%2?y0+24:y1+4,{size:52,font:'FrI',a:n>0?(1-fr)*o:0})}
  g.restore();txt(x,'mirror',960-230,y0+2,{size:28,color:DIM,a:o*win(t,s('c1',1),c0+4,.4)});txt(x,'mirror',960-230,y1+18,{size:28,color:DIM,a:o*win(t,s('c1',1),c0+4,.4)});txt(x,'light',960+90,560,{size:28,color:'#ffe3a0',a:o*win(t,c0+.1,c0+1.4,.3)})}
 const y1=690,y0=y1-HH; // fly-by
 const A=PE(t,s('c2')-.1,s('c2')+.6)*(1-PE(t,s('c3')-.3,s('c3')+.3));
 if(A>0){g.save();g.globalAlpha=A;const T5=HL/.6/vL,u=Math.max(0,(t-RA)/T5),ue=Math.min(u,4.4),step=HL*4/3,X=ZX+ue*step,sx=1,lc=lerp(1,.6,PE(t,RA-.45,RA));
  const still=t<RA,vb=still?(t-s('c2'))/.62:ue;hullP(X,(y0+y1)/2,1.05,1,lc);mirror(X,y0,120*lc,1);mirror(X,y1,120*lc,0);
  if(!still){const pts=[];for(let i=0;i<=Math.floor(ue);i++)pts.push([ZX+i*step*sx,i%2?y0+12:y1-12]);pts.push([X,lerp(y1-12,y0+12,zig(ue))]);line(g,pts,'#ffe3a0',5,.8);if(u<5&&ue%1<.3&&ue>1)ring(g,ZX+Math.floor(ue)*step*sx,Math.floor(ue)%2?y0+12:y1-12,14+ue%1*260,'#ffe3a0',3,.8*(1-ue%1/.3))}
  dot(g,X,lerp(y1-12,y0+12,zig(vb)),14,'#fff0c4',1,6);g.restore();txt(x,'as measured from Earth',960,250,{size:34,font:'Fr',color:BEN,a:A*PE(t,s('c2')+1.6,s('c2')+2.2)});
  if(!still){txt(x,'aboard:  straight up',430,930,{size:34,color:DIM,a:A*PE(t,s('c2',1)+2,s('c2',1)+2.6)});txt(x,'from Earth:  on a slant, so farther',1210,930,{size:34,color:'#ffe3a0',a:A*PE(t,s('c2',1)+2.4,s('c2',1)+3)});txt(x,'the moving ship also measures shorter: 60% of its length',960,1010,{size:26,color:DIM,a:A*PE(t,RA+.2,RA+.8)})}}
 // race
 const Rr=PE(t,s('c3')-.1,s('c3')+.5)*(1-PE(t,s('c4')-.25,s('c4')+.25));
 if(Rr>0){g.save();g.globalAlpha=Rr;const yb=790,yt=yb-420,h=420,Ls=h/.6,X1=520,X2=1090,dx=h*4/3,v=h/1.15,per=3,z=(t-s('c3')-.25);const lp=Math.max(0,z)%per,d=lp*v;
  mirror(X1,yt,190,1);mirror(X1,yb,190,0);line(g,[[X1,yb],[X1,yt]],BEN,3,.35);line(g,[[X2,yb],[X2+dx,yt]],ADA,3,.35);mirror(X2,yb,114,0,.5);const f=cl(d/Ls);mirror(X2+dx*f,yt,114,1);mirror(X2+dx*f,yb,114,0,.9);
  const d1=Math.min(d,h),d2=Math.min(d,Ls);line(g,[[X1,yb],[X1,yb-d1]],BEN,7);line(g,[[X2,yb],[X2+dx*d2/Ls,yb-h*d2/Ls]],ADA,7);dot(g,X1,yb-d1,15,'#e9f3ff',1,5);dot(g,X2+dx*d2/Ls,yb-h*d2/Ls,15,'#fff0d4',1,5);
  if(d>h){const q=(d-h)/v;ring(g,X1,yt,20+q*200,BEN,4,cl(1-q));txt(x,'tick',X1+160,yt+14,{size:48,font:'FrI',color:BEN,a:Rr*cl(3-lp)*1.2})}if(d>Ls){const q=(d-Ls)/v;ring(g,X2+dx,yt,20+q*200,ADA,4,cl(1-q));txt(x,'tick',X2+dx+150,yt+14,{size:48,font:'FrI',color:ADA,a:Rr*cl(3-lp)*1.2})}
  g.restore();txt(x,"Ben's clock",X1,yb+92,{size:34,color:BEN,a:Rr});txt(x,"Ada's clock, measured from Earth",X2+dx/2,yb+92,{size:34,color:ADA,a:Rr});txt(x,'same speed of light',960,240,{size:46,font:'Fr',a:Rr*PE(t,s('c3',1),s('c3',1)+.6)})}
 // 3-4-5
 const Z=PE(t,s('c4'),s('c4')+.5);if(Z>0){const q=142,X=560,Y=790,A1=PE(t,s('c4')+.1,s('c4')+1.1),A2=PE(t,s('c4')+2.7,s('c4')+3.4);g.save();g.globalAlpha=Z;g.fillStyle='rgba(255,227,160,.06)';g.beginPath();g.moveTo(X,Y);g.lineTo(X+4*q,Y);g.lineTo(X+4*q,Y-3*q);g.fill();line(g,[[X,Y],[X+4*q,Y]],DIM,3,.6);line(g,[[X,Y],[X+4*q*A1,Y-3*q*A1]],BEN,9);line(g,[[X+4*q,Y],[X+4*q,Y-3*q*A2]],ADA,9);for(let i=0;i<=5;i++)if(A1*5>=i)dot(g,X+.8*q*i,Y-.6*q*i,9,BEN,1,3);for(let i=0;i<=3;i++)if(A2*3>=i-.01&&A2>0)dot(g,X+4*q,Y-q*i,9,ADA,1,3);g.restore();
  txt(x,'5 years for Ben',X+2*q-60,Y-1.5*q-60,{size:50,font:'Fr',color:BEN,align:'right',a:Z*PE(t,s('c4')+1,s('c4')+1.6)});txt(x,'3 years for Ada',X+4*q+44,Y-1.4*q,{size:50,font:'Fr',color:ADA,align:'left',a:A2});txt(x,'distance Ada covers, measured from Earth: 4 light-years',X+2*q,Y+62,{size:28,color:DIM,a:Z*PE(t,s('c4')+1.2,s('c4')+1.8)})}}
add(RA,'whoosh',.8);{const T5=HL/.6/vL;for(let i=1;i<=4;i++)add(RA+i*T5,'tick',i%2)}{const z=s('c3')+.25;for(let i=0;z+i*3<s('c4')-1;i++){add(z+i*3+1.15,'tick',1);if(z+i*3+1.92<s('c4')-.3)add(z+i*3+1.92,'tick',0)}}add(s('c4')+1.1,'chime',.4);add(s('c4')+3.4,'chime',.5);
// ================= relativity of motion
const P2=O(70.05);
function rel(t){reset();const u=t-O(66.8);ea.spin(4.1+u*.015,u*.001);
 if(t<P2){const d=1.7+u*.5;sh.position.set(d,.15,.9);sh.scale.setScalar(.36);sh.rotation.y=.12;sh.fire(0,t);look(.95,.35,5.6,.95,.05,0,36);gl(sp);const q=proj(0,-1.15,0),r=proj(d,.15,.9);txt(x,'standing still?',q[0],q[1]+60,{size:36,font:'Fr',color:BEN,a:win(t,O(67.6),P2+.2,.4)});txt(x,'moving?',r[0],r[1]+100,{size:36,font:'Fr',color:ADA,a:win(t,O(67.9),P2+.2,.4)})}
 else{const w=t-P2,d=2.9+w*w*.35+w*1.25;ea.position.set(.25,.05,-d);sh.visible=false;look(0,0,0,0,0,-1,46,.02*Math.sin(t*.7));gl(sp);
  // porthole
  const X=960+4*Math.sin(t*1.3),Y=520+3*Math.cos(t*1.7),R=405;g.save();g.beginPath();g.rect(0,0,W,H);g.moveTo(X+R,Y);g.arc(X,Y,R,0,2*Math.PI,true);g.closePath();const G=g.createRadialGradient(X,Y,R,X,Y,1150);G.addColorStop(0,'#4a3626');G.addColorStop(.12,'#2a2019');G.addColorStop(1,'#0b0807');g.fillStyle=G;g.fill();for(const[r,w,c]of[[R+34,64,'#6d5a49'],[R+62,6,'#2a1d13'],[R+6,8,'#d8a56a'],[R+30,3,'#a98d70']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.arc(X,Y,r,0,7);g.stroke()}for(let i=0;i<12;i++){const a=i*Math.PI/6+.26,bx=X+Math.cos(a)*(R+36),by=Y+Math.sin(a)*(R+36);g.fillStyle='#2b1f16';g.beginPath();g.arc(bx,by,13,0,7);g.fill();g.fillStyle='#b99a78';g.beginPath();g.arc(bx-1.5,by-2,10,0,7);g.fill()}
  g.lineWidth=10;g.strokeStyle='rgba(190,215,255,.12)';g.beginPath();g.arc(X,Y,R-34,3.6,4.6);g.stroke();g.restore();bust(g,'ada',330,880,860,{look:1.4,smile:.7,blink:(t%3.1)<.12?1:0});
  txt(x,'Illustration: real Earthlight would be red-shifted and far dimmer.',1290,1045,{size:22,color:DIM,a:PE(t,P2+.6,P2+1.2)});txt(x,'“I’m standing still.”',1480,900,{size:40,font:'FrI',color:ADA,a:PE(t,s('p2')+1,s('p2')+1.6)});txt(x,'“The Earth is leaving.”',1480,962,{size:40,font:'FrI',color:BEN,a:PE(t,s('p2')+3,s('p2')+3.6)})}}
add(P2-.1,'whoosh',.6);
// ================= both right, then the tie
function both(t){back(t,.8);const m=PE(t,s('p4')-.2,s('p4')+1.6),b1=PE(t,s('p3')-.1,s('p3')+.5),a1=PE(t,s('p3',1)-.1,s('p3',1)+.5),u=t-O(75.2);const xb=lerp(430,700,m),xa=lerp(1490,1220,m);
 bust(g,'ben',xb,820,760,{look:1,blink:(t%3.3)<.12?1:0,smile:lerp(.8,.25,m)});bust(g,'ada',xa,820,760,{look:-1,blink:((t+1.5)%3.6)<.12?1:0,smile:lerp(.8,.25,m)});
 const o=1-PE(t,s('p4')-.3,s('p4')+.3);g.save();g.globalAlpha=o;
 for(const[k,X,col,c2,n,who]of[[b1,430,BEN,ADA,'Ada’s','ben'],[a1,1490,ADA,BEN,'Ben’s','ada']]){if(k<=0)continue;const d=X<960?1:-1,cx=X+d*235,cy=310;g.save();g.globalAlpha*=k;for(const[f,r]of[[.0,8],[.33,13],[.66,19]]){g.fillStyle=rgba(col,.22);g.beginPath();g.arc(lerp(X+d*120,cx-d*110,f),lerp(500,410,f),r,0,7);g.fill()}dial(g,cx,cy,120,u*.252,c2);dial(g,X-d*150,330,70,u*.42,col);g.restore();txt(x,n+' clock runs at 60%',cx,cy-150,{size:36,font:'Fr',color:c2,a:k*o});txt(x,'my clock',X-d*150,440,{size:24,color:DIM,a:k*o})}g.restore();
 txt(x,'both right',960,640,{size:62,font:'Fr',a:PE(t,s('p3',2)+1.5,s('p3',2)+2)*o});
 const z=PE(t,s('p4')+1.6,s('p4')+2.3);txt(x,'younger?',xb,300,{size:52,font:'FrI',color:BEN,a:z});txt(x,'younger?',xa,300,{size:52,font:'FrI',color:ADA,a:z});const y=PE(t,s('p4',1)-.1,s('p4',1)+.4);txt(x,'What breaks the tie?',960,150,{size:64,font:'Fr',a:y})}
// ================= flashes
const FL=[s('f1',2)+1.35,s('f1',2)+2.45];FL.forEach(q=>add(q,'flash',1));
function flash(t){back(t);const u=t-O(88.3),yy=560,xb=350,xa=1570;for(const f of FL){const w=t-f;if(w<0)continue;for(const[X,c,d]of[[xb,BEN,1],[xa,ADA,-1]]){for(let i=0;i<3;i++)ring(g,X,yy-60,Math.max(0,w-i*.09)*620,c,7-i*2,cl(1-w/1.9)*(1-i*.3));const r=w*620;if(r<1100)dot(g,X+d*r,yy-60,13,c,cl(1.9-w),6)}}
 bust(g,'ben',xb,850,560,{look:1,blink:(t%3)<.1?1:0});bust(g,'ada',xa,850,560,{look:-1,blink:((t+1)%3.2)<.1?1:0});
 for(const[X,c,k]of[[xb,BEN,0],[xa,ADA,3]]){const n=FL.filter(f=>t>f).length;for(let i=0;i<2;i++)candle(g,X-34+i*68,yy-80,76,c,P(t,FL[i]-.12,FL[i]+.12),i+k,t)}
 txt(x,'Don’t argue. Count.',960,300,{size:78,font:'Fr',w:300,a:win(t,s('f1')+.3,s('f1',2)+.8,.5)});txt(x,'one birthday  =  one flash',960,960,{size:46,font:'Fr',a:PE(t,s('f1',2)+1.3,s('f1',2)+1.9)})}
// ================= the map
const M={x:800,y:985,u:80};const mp=(X,Tt)=>[M.x+X*M.u,M.y-Tt*M.u];const ax=T=>T<5?.8*T:8-.8*T;
const bF=[...Array(10)].map((_,i)=>{const te=i+1;let tr=te<=1?te/.2:(te+8)/1.8;return{te,xe:0,tr,xr:ax(tr)}}); // Ben's flashes: x=t-te meets Ada
const aF=[...Array(6)].map((_,i)=>{const te=(i+1)*5/3,xe=ax(te);return{te,xe,tr:te+xe,xr:0}});
function grid(a){g.save();g.globalAlpha*=a;for(let i=0;i<=10;i++)line(g,[mp(0,i),mp(4.4,i)],'#5a7099',1,.28);for(let i=0;i<=4;i++)line(g,[mp(i,0),mp(i,10.3)],'#5a7099',1,.28);line(g,[mp(0,0),mp(4.7,0)],DIM,2.5,.8);line(g,[mp(0,0),mp(0,10.5)],DIM,2.5,.5);g.restore()}
function axes(a,b){txt(x,'distance  →',M.x+175,M.y+48,{size:26,color:DIM,a});x.save();x.translate(M.x-36,M.y-400);x.rotate(-Math.PI/2);txt(x,'time (years on Earth)  →',0,0,{size:26,color:DIM,a:b});x.restore()}
const pathB=(k,al=1,w=6)=>line(g,[mp(0,0),mp(0,10*k)],BEN,w,al);
const pathA=(k,al=1,w=6)=>{const q=10*k,p=[mp(0,0)];if(q>5)p.push(mp(4,5));p.push(mp(ax(q),q));line(g,p,ADA,w,al)};
function flashes(fs,now,col,a=1){if(a<=0)return;for(const f of fs){if(now<f.te)continue;const k=cl((now-f.te)/(f.tr-f.te)),p=mp(f.xe,f.te),q=mp(lerp(f.xe,f.xr,k),lerp(f.te,f.tr,k));line(g,[p,q],col,2.5,.65*a);if(k<1)dot(g,q[0],q[1],8,col,a,5);else{const r=now-f.tr;if(r<.8)ring(g,...mp(f.xr,f.tr),8+r*60,col,4,(1-r/.8)*a);dot(g,...mp(f.xr,f.tr),6,col,a,3)}}}
function tally(X,who,col,n,tot,a,t,label){if(a<=0)return;g.save();g.globalAlpha=a;bust(g,who,X,380,430,{look:who=='ben'?1:-1,blink:((t+X)%3.4)<.11?1:0});g.restore();txt(x,label,X,668,{size:27,color:DIM,a});
 for(let i=0;i<tot;i++){const r=tot>6?5:3,cx=X+((i%r)-(r-1)/2)*62,cy=800+Math.floor(i/r)*116,k=cl(n-i);g.save();g.globalAlpha=a*(k>0?1:.16);candle(g,cx,cy,56,col,k,i+X,t);g.restore()}}
// piecewise "now" for the two passes
const seg=(t,k)=>{for(let i=0;i<k.length-1;i++)if(t<k[i+1][0])return lerp(k[i][1],k[i+1][1],cl((t-k[i][0])/(k[i+1][0]-k[i][0])));return k[k.length-1][1]};
const kB=[[s('m3')+.4,0],[s('m3',1)+2.6,5],[s('m4',1)+.2,5],[e('m4')-.2,10]],kA=[[s('m3',2)-.3,0],[s('m3',3)-.1,5],[s('m5',1)-.2,5],[s('m5',2)+3.0,9],[s('m5',3)+.35,9],[e('m5')+.1,10]];
const nB=t=>seg(t,kB),nA=t=>seg(t,kA);
const inv=(f,k,v)=>{let a=k[0][0],b=k[k.length-1][0];for(let i=0;i<40;i++){const m=(a+b)/2;f(m)<v-1e-9?a=m:b=m}return b};
bF.forEach((f,i)=>add(inv(nB,kB,f.tr),'ding',i));aF.forEach((f,i)=>add(inv(nA,kA,f.tr),'dong',i));add(s('m4')+.6,'turn',.7);
const got=(fs,n)=>fs.filter(f=>n>=f.tr-1e-6).length;
function map(t){back(t,.85);const a=PE(t,s('m1')-.2,s('m1')+.7),pB=PE(t,s('m2')+.4,s('m2')+2.3),pA=PE(t,s('m2',1),s('m2',1)+1.9);grid(a);axes(PE(t,s('m1',1),s('m1',1)+.5),PE(t,s('m1',2)-.1,s('m1',2)+.4));
 const inB=t<s('m3',2)-.35||(t>=s('m4')-.2&&t<s('m5')-.1),end=PE(t,s('m6')-.3,s('m6')+.4);const viewB=t<s('m3')?0:lerp(0,1,1),n1=nB(t),n2=nA(t);
 pathB(pB);pathA(pA);if(pB>0&&t<s('m3')){dot(g,...mp(0,10*pB),12,BEN,1,4);if(pA>0)dot(g,...mp(ax(10*pA),10*pA),12,ADA,1,4)}
 const vb=t<s('m3')?0:Math.max(end,t<s('m3',2)?1:1-PE(t,s('m3',2)-.4,s('m3',2)),t>s('m4')?PE(t,s('m4')-.2,s('m4')+.3)*(1-PE(t,s('m5')-.1,s('m5')+.4)):0),va=t<s('m3',2)-.3?0:Math.max(end,t<s('m4')?PE(t,s('m3',2)-.3,s('m3',2)+.1)*(1-PE(t,s('m4')-.2,s('m4')+.2)):0,PE(t,s('m5')-.1,s('m5')+.4));
 flashes(bF,n1,BEN,vb*(1-end*.35));flashes(aF,n2,ADA,va*(1-end*.35));
 if(t>s('m3')&&t<s('m6')){const n=vb>va?n1:n2;line(g,[mp(-.15,n),mp(4.6,n)],INK,1.5,.35);dot(g,...mp(0,n),11,BEN,1,4);dot(g,...mp(ax(n),n),11,ADA,1,4);const yy=mp(0,n)[1],fl=v=>Math.floor(v+.02);txt(x,'Ben: year '+fl(n),M.x+4.75*M.u,yy-8,{size:28,align:'left',color:BEN});txt(x,'Ada: year '+fl(n*.6),M.x+4.75*M.u,yy+34,{size:28,align:'left',color:ADA})}
 const q=PE(t,s('m1')+.6,s('m1')+1.4),pp=t>=s('m4')?0:1;
 tally(330,'ben',ADA,got(aF,n2)*1,6,q,t,'flashes from Ada');tally(1590,'ada',BEN,got(bF,n1)*1,10,q,t,'flashes from Ben');
 // captions
 const cap=(str,A,B,c=INK)=>txt(x,str,960,110,{size:46,font:'Fr',color:c,a:win(t,A,B,.35)});
 cap('A slow clock, and light that has to chase: 1 flash in 3 years',s('m3')+1.2,s('m3',2)-.15);cap('Flying apart: flashes arrive slowly, for both',s('m3',2),s('m4')-.1);cap('Ada turns, and meets 3 flashes a year',s('m4')+.1,s('m5')-.1,ADA);cap('Ben has to wait for the news',s('m5')+.1,s('m5',3)-.2,BEN);cap('Then three birthdays land in one year',s('m5',3)-.15,s('m6')+.1,BEN);
 const tr=win(t,s('m4'),s('m4')+2.2,.3);ring(g,...mp(4,5),18+30*P(t,s('m4'),s('m4')+1.4),ADA,5,tr*(1-P(t,s('m4'),s('m4')+1.6)));
 // six-year colour braces on "three years / one flash"
 if(end>0){const z=PE(t,s('m6',1),s('m6',1)+.5),w=PE(t,s('m6',2),s('m6',2)+.5);txt(x,'10',1590,1045,{size:104,font:'Fr',w:300,color:BEN,a:z});txt(x,'6',330,1045,{size:104,font:'Fr',w:300,color:ADA,a:w});cap('They compare notes. They agree.',s('m6',3)-.1,O(144.4))}}
add(s('m6',1)+.2,'chime',.7);add(s('m6',2)+.2,'chime',.6);
// ================= the turn is felt (force meters beside the map)
const TT=s('g1',2)+1.15;add(TT,'thud',1);
const kT=[[s('g1')-.4,3.1],[TT,5],[s('g2')-.2,6.8]];
const jolt=w=>w<0?0:Math.exp(-w*1.5)*Math.min(1,w/.07)*(1+.1*Math.sin(w*34)*Math.exp(-w*4));
function meter(X,who,col,name,t,F,a){g.save();const m0=O(143.5),mv=PE(t,m0+.4,m0+1.1);g.globalAlpha=a;bust(g,who,X,lerp(380,330,mv),lerp(430,370,mv),{look:who=='ben'?1:-1,blink:((t+X)%3.4)<.11?1:0,smile:1-F(t)*1.1});a*=PE(t,m0+.35,m0+.9);g.globalAlpha=a;const y=650,w=190;g.fillStyle='rgba(150,185,240,.07)';g.strokeStyle=rgba(col,.85);g.lineWidth=4;g.beginPath();g.roundRect(X-w,y-38,2*w,76,38);g.fill();g.stroke();line(g,[[X,y-24],[X,y+24]],DIM,2,.6);
 const d=F(t),bx=X+d*(w-42);for(const sd of[-1,1]){const p=[];for(let i=0;i<=26;i++){const q=i/26;p.push([lerp(X+sd*(w-6),bx+sd*26,q),y+(i%2?9:-9)*(q>.04&&q<.96)])}line(g,p,DIM,2.5,.7)}dot(g,bx,y,25,col,1,2.2);
 const Y=850,h=78;line(g,[[X-w,Y],[X+w,Y]],DIM,1.5,.35);const p=[];for(let i=0;i<=190;i++){const q=i/190;p.push([X-w+2*w*q,Y-h*F(t-(1-q)*6.5)])}line(g,p,col,5);dot(g,X+w,Y-h*d,8,col,1,3);g.restore();
 txt(x,'force meter',X,742,{size:26,color:DIM,a});txt(x,name,X,935,{size:40,font:'Fr',color:col,a:a*PE(t,who=='ada'?TT+.1:s('g1',4)-.1,who=='ada'?TT+.5:s('g1',4)+.4)})}
function turn(t){back(t,.85);const a=1,n=seg(t,kT);grid(.8);axes(.7,.7);pathB(1,.45);pathA(1,.45);line(g,[mp(0,0),mp(0,n)],BEN,7);line(g,n>5?[mp(0,0),mp(4,5),mp(ax(n),n)]:[mp(0,0),mp(ax(n),n)],ADA,7);dot(g,...mp(0,n),13,BEN,1,4);dot(g,...mp(ax(n),n),13,ADA,1,4);const w=t-TT;if(w>0)for(let i=0;i<2;i++)ring(g,...mp(4,5),14+(w*(130-i*45)),ADA,5,cl(1-w/1.3));
 meter(330,'ben',BEN,'no change',t,()=>0,a);meter(1590,'ada',ADA,'a jolt at the turn',t,q=>jolt(q-TT),a);txt(x,'The turn',960,100,{size:58,font:'Fr',color:ADA,a:PE(t,s('g1',1)-.05,s('g1',1)+.35)})}
// ================= bend
function bend(t){back(t,.85);grid(.8);axes(.8,.8);const c=s('g2',1),k=PE(t,c-.1,c+.7),w=t-c;pathB(1,1,7);pathA(1,1,7+2*k);if(k>0){ring(g,...mp(4,5),22+5*Math.sin(t*5),ADA,4,.9*k);if(w>0)ring(g,...mp(4,5),14+w*120,ADA,4,cl(1-w/1.2))}txt(x,'her clock: fine',1500,470,{size:46,font:'Fr',a:PE(t,s('g2')+.7,s('g2')+1.2)});txt(x,'her path: a corner',1500,560,{size:46,font:'Fr',color:ADA,a:k})}
add(s('g2',1)+.3,'whoosh',.4);

// ================= the same trip on other maps (Lorentz boosts of the same events)
const VA=.8,etaA=Math.atanh(VA);
function boost(v){const gm=1/Math.sqrt(1-v*v),ev=(T,X)=>[gm*(X-v*T),gm*(T-v*X)],xs=[ev(0,0),ev(5,4),ev(10,0)].map(q=>q[0]),mid=(Math.min(...xs)+Math.max(...xs))/2,u=80/gm,S=(T,X)=>{const q=ev(T,X);return[960+(q[0]-mid)*u,985-q[1]*u]};return{S,u,mid}}
window.auditBoost=v=>{const gm=1/Math.sqrt(1-v*v),ev=(T,X)=>[gm*(T-v*X),gm*(X-v*T)],I=(a,b)=>Math.sqrt((b[0]-a[0])**2-(b[1]-a[1])**2),s0=ev(0,0),c=ev(5,4),r=ev(10,0);return{ada:I(s0,c)+I(c,r),ben:I(s0,r),light:Math.max(...bF.map(f=>{const a=ev(f.te,0),b=ev(f.tr,f.xr);return Math.abs(Math.abs(b[1]-a[1])-(b[0]-a[0]))}))}};
function others(t){back(t,.85);const o1=PE(t,s('x1')-.1,s('x1')+.5)*(1-PE(t,s('x2')-.35,s('x2')+.1)),z=PE(t,s('x4')-.35,s('x4')+.2),mm=PE(t,s('x2')-.2,s('x2')+.4)*(1-PE(t,s('x4')-.45,s('x4')-.05));
 // the proposed picture, and what it hides
 const G=o1>0?o1:z;if(G>0){const split=o1>0?0:PE(t,s('x4',1)-.1,s('x4',1)+1),u=118,X=1040,Y=952,gp=split*70,st=(T,x0,h)=>[X+x0*u,Y-T*u-(h?gp:0)];g.save();g.globalAlpha=G;
  line(g,[st(0,0),st(3,0)],ADA,7);line(g,[st(3,0,1),st(6,0,1)],ADA,7);line(g,[st(0,0),st(3,-2.4)],BEN,7);line(g,[st(3,-2.4,1),st(6,0,1)],BEN,7);
  if(z>0){const q=PE(t,s('x4')+2.2,s('x4')+3);for(const h of[0,1]){g.save();g.globalAlpha=q*G;g.setLineDash([10,10]);line(g,[st(3,-3.1,h),st(3,.6,h)],INK,2.5,.75);g.restore()}
   for(let i=1;i<=6;i++)dot(g,...st(i,0,i>3||(i==3&&0)),9,ADA,1,3);dot(g,...st(1/.6,-.8/.6),10,BEN,1,3);dot(g,...st(6-1/.6,-.8/.6,1),10,BEN,1,3);dot(g,...st(6,0,1),10,BEN,1,3)}
  g.restore();
  if(o1>0){txt(x,'Ada straight, Ben bent?',960,110,{size:52,font:'Fr',a:o1});txt(x,'Ada',X+44,Y-3*u,{size:40,font:'Fr',color:ADA,align:'left',a:o1});txt(x,'Ben',X-2.4*u-44,Y-3*u+12,{size:40,font:'Fr',color:BEN,align:'right',a:o1})}
  else{const q=PE(t,s('x4')+2.2,s('x4')+3),r=split;txt(x,'Two different maps, glued at the turn',960,110,{size:50,font:'Fr',a:z*(1-r)});txt(x,'The seam skips 6.4 years of Ben’s life',960,110,{size:50,font:'Fr',color:BEN,a:r});
   txt(x,'map from the trip home',X+110,Y-4.5*u-gp,{size:30,color:DIM,align:'left',a:q});txt(x,'map from the trip out',X+110,Y-1.5*u,{size:30,color:DIM,align:'left',a:q});
   txt(x,'Ben is 8.2 years in',X-3.2*u,st(3,0,1)[1]-14,{size:32,color:BEN,align:'right',a:r});txt(x,'Ben is 1.8 years in',X-3.2*u,st(3,0)[1]+38,{size:32,color:BEN,align:'right',a:r})}}
 if(mm>0){const h=etaA*(PE(t,s('x2',1)+.2,s('x2',1)+3.1)-2*PE(t,s('x3')+.1,s('x3')+2.7)),v=Math.tanh(h),{S,u}=boost(v);g.save();g.globalAlpha=mm;
  for(let i=-20;i<=20;i++){const q=960+i*u;if(q>560&&q<1360)line(g,[[q,985],[q,150]],'#5a7099',1,.2)}for(let i=0;985-i*u>=150;i++)line(g,[[560,985-i*u],[1360,985-i*u]],'#5a7099',1,.2);
  const fl=PE(t,s('x3',2)-.1,s('x3',2)+.6);for(const f of bF)line(g,[S(f.te,0),S(f.tr,f.xr)],BEN,2,.12+.4*fl);for(const f of aF)line(g,[S(f.te,f.xe),S(f.tr,0)],ADA,2,.12+.4*fl);
  line(g,[S(0,0),S(10,0)],BEN,7);line(g,[S(0,0),S(5,4),S(10,0)],ADA,7);for(let i=1;i<=10;i++)dot(g,...S(i,0),8,BEN,1,3);for(let i=1;i<=6;i++){const T=i*5/3;dot(g,...S(T,ax(T)),8,ADA,1,3)}
  const cn=Math.max(win(t,s('x2',2)-.1,s('x3')+.1,.4),PE(t,s('x3',1)-.1,s('x3',1)+.4)),C=S(5,4);ring(g,...C,22+5*Math.sin(t*5),ADA,4,cn);g.restore();
  txt(x,'corner',C[0]+34,C[1]+(v>0?-14:12),{size:36,font:'Fr',color:ADA,align:'left',a:cn*mm});const B=S(5,0);txt(x,'straight',B[0]-40,B[1]+(v>0?26:-6),{size:40,font:'Fr',color:BEN,align:'right',a:mm*Math.max(win(t,s('x2',3)-.1,s('x3')+.1,.4),PE(t,s('x3',1)+.2,s('x3',1)+.7))});
  const k1=PE(t,s('x2',1),s('x2',1)+.6)*(1-PE(t,s('x3')-.1,s('x3')+.4)),k2=PE(t,s('x3')+.4,s('x3')+1);txt(x,'Map moving with Ada on the way out',960,100,{size:48,font:'Fr',color:ADA,a:k1*mm});txt(x,'Map moving with Ada on the way home',960,100,{size:48,font:'Fr',color:ADA,a:k2*mm});
  const sp=Math.round(Math.abs(v)*100);txt(x,sp<1?'map at rest with Earth':'map speed: '+sp+'% of light speed',960,1050,{size:26,color:DIM,a:mm});
  const c=PE(t,s('x2')-.1,s('x2')+.5)*mm;tally(280,'ben',ADA,6,6,c,t,'flashes from Ada');tally(1645,'ada',BEN,10,10,c,t,'flashes from Ben');const c2=PE(t,s('x3',2)+.9,s('x3',2)+1.4)*mm;txt(x,'10',1645,1045,{size:104,font:'Fr',w:300,color:BEN,a:c2});txt(x,'6',280,1045,{size:104,font:'Fr',w:300,color:ADA,a:c2})}}
add(s('x2',1)+.4,'whoosh',.5);add(s('x3')+.3,'whoosh',.5);add(s('x3',2)+1.6,'chime',.5);add(s('x4',1)+.1,'thud',1);
// ================= roads
const RD=(()=>{const A=[330,650],B=[1590,650],n=240,a=[],b=[];for(let i=0;i<=n;i++){const u=i/n;a.push([lerp(A[0],B[0],u),650+10*Math.sin(u*6.28)]);b.push([lerp(A[0],B[0],u)+90*Math.sin(u*12.566)*Math.sin(u*3.14),650-430*Math.max(0,Math.sin(u*Math.PI))**1.1+34*Math.sin(u*15.7)*Math.sin(u*3.14)])}const len=p=>{const c=[0];for(let i=1;i<p.length;i++)c.push(c[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));return c};return{A,B,a,b,la:len(a),lb:len(b)}})();
const[rc,rx]=mk(W,H);{const r=rng(21),G=rx.createLinearGradient(0,0,0,H);G.addColorStop(0,'#0c1a22');G.addColorStop(1,'#0a1218');rx.fillStyle=G;rx.fillRect(0,0,W,H);for(let k=0;k<17;k++){rx.strokeStyle='rgba(90,140,130,.13)';rx.lineWidth=1.5;const cx=300+r()*1400,cy=120+r()*850,b=r()*6;for(let q=1;q<6;q++){rx.beginPath();for(let a=0;a<=64;a++){const A=a/64*6.283,R=q*(26+k)*(1+.22*Math.sin(A*2+b)+.12*Math.sin(A*3+b*2));rx[a?'lineTo':'moveTo'](cx+R*1.5*Math.cos(A),cy+R*Math.sin(A))}rx.closePath();rx.stroke()}}for(const c of[RD.A,RD.B])for(let i=0;i<190;i++){const a=r()*6.28,R=r()**1.7*105;rx.fillStyle=`rgba(255,${195+r()*50|0},${120+r()*80|0},${.3+r()*.7})`;rx.fillRect(c[0]+Math.cos(a)*R*1.2,c[1]+Math.sin(a)*R,2+r()*3,2+r()*3)}}
const at=(p,l,k)=>{const d=k*l[l.length-1];let i=1;while(i<l.length-1&&l[i]<d)i++;const f=(d-l[i-1])/(l[i]-l[i-1]);return[lerp(p[i-1][0],p[i][0],f),lerp(p[i-1][1],p[i][1],f),i]};
function odo(v,X,y,c,a){if(a<=0)return;const d=String(Math.floor(v)).padStart(3,'0');for(let i=0;i<3;i++){g.save();g.globalAlpha=a;g.fillStyle='#0a0d14';g.strokeStyle=c;g.lineWidth=3;g.beginPath();g.roundRect(X-108+i*74,y-62,66,88,8);g.fill();g.stroke();g.restore();txt(x,d[i],X-75+i*74,y+8,{size:62,font:'JetBrains Mono',a})}txt(x,'miles',X+136,y+6,{size:32,color:DIM,align:'left',a})}
function road(t){F.drawImage(rc,0,0);const k=PE(t,s('g3')+.1,s('g3')+1.6),d=P(t,s('g3',1)-.2,s('g3',1)+2.6);const r=(p,l,c,z)=>{const n=Math.max(2,Math.floor(p.length*z)),q=p.slice(0,n);line(g,q,'#2c3642',26);line(g,q,c,4,.55);const e=E(d),a=at(p,l,e);if(d>0)line(g,p.slice(0,a[2]).concat([a]),c,7);dot(g,a[0],a[1],13,c,k,6)};r(RD.a,RD.la,BEN,k);r(RD.b,RD.lb,ADA,k);
 const e2=E(d),R=RD.lb.at(-1)/RD.la.at(-1),a=PE(t,s('g3')+1.4,s('g3')+2);odo(60*e2,900,790,BEN,a);odo(60*R*e2,900,400,ADA,a);txt(x,'Same start. Same finish. Different distance.',960,990,{size:46,font:'Fr',a:PE(t,s('g3',2)-.1,s('g3',2)+.5)})}
add(s('g3',1)-.1,'whoosh',.35);
// ================= odometer for time
const bA=i=>s('g4',1)+.35+i*.27,bB=i=>s('g4',1)+.35+i*.27;for(let i=0;i<10;i++)add(bA(i),'tick',i%2);
function odoT(t){back(t,.85);grid(.8);axes(.8,.8);const z=s('g5',2),dt=t>z-.1;let bx=4; if(dt){const u=t-z;bx=u<.9?4*(1-E(u/.9)):seg(u,[[.9,0],[3.9,4.9]].map(q=>q));bx=u<.9?bx:4.9*E(cl((u-.9)/2.6))}
 const be=bx/5,tau=10*Math.sqrt(1-be*be);pathB(1,1,t>s('g5',1)&&t<z?10:6);
 if(dt)for(let i=1;i<=8;i++){const q=i*.6;if(q<bx)line(g,[mp(0,0),mp(q,5),mp(0,10)],ADA,1.5,.22)}
 line(g,[mp(0,0),mp(bx,5),mp(0,10)],ADA,6);
 const nb=Math.floor(cl((t-bB(0))/.27+1,0,10)),na=cl((t-bA(0))/.27+1,0,dt?99:6);for(let i=1;i<=10;i++)if(nb>=i)dot(g,...mp(0,i),10,BEN,1,3);
 for(let i=1;i<=Math.floor(tau+1e-6);i++){if(na<i)continue;const T=10*i/tau;dot(g,...mp(T<5?bx*T/5:bx*(10-T)/5,T),10,ADA,1,3)}
 const v=dt?tau.toFixed(1):String(Math.min(6,Math.floor(na))),a=PE(t,s('g4',1)-.1,s('g4',1)+.4);
 txt(x,'BEN’S CLOCK',430,400,{size:24,sp:6,w:600,color:BEN,a});txt(x,String(nb),430,540,{size:150,font:'Fr',w:300,a});txt(x,'years',430,600,{size:34,color:DIM,a});
 txt(x,'ADA’S CLOCK',1500,400,{size:24,sp:6,w:600,color:ADA,a});txt(x,v=='10.0'?'10':v,1500,540,{size:150,font:'Fr',w:300,a});txt(x,'years',1500,600,{size:34,color:DIM,a});
 txt(x,'A clock is an odometer for time',960,110,{size:52,font:'Fr',a:PE(t,s('g4')-.2,s('g4')+.4)*(1-PE(t,s('g5')-.1,s('g5')+.3))});txt(x,'Straight path, most time',960,110,{size:52,font:'Fr',color:BEN,a:win(t,s('g5',1)+.1,z+.1,.35)});txt(x,'Bigger detour, less time',960,110,{size:52,font:'Fr',color:ADA,a:PE(t,z+.1,z+.5)})}
// ================= airliner
const pl=D.plane();const trailG=new T.BufferGeometry();
function fly(t){reset();if(!pl.parent)sp.add(pl);pl.visible=true;const u=t-O(174.9);ea.spin(3.3+u*.035,u*.002);sh.visible=false;const a=-1.45+u*.165,R=1.13,til=.32;const po=A=>V(R*Math.sin(A),R*Math.cos(A)*Math.sin(til),R*Math.cos(A)*Math.cos(til));const p=po(a),n=po(a+.02);pl.position.copy(p);pl.up.copy(p.clone().normalize());const m=new T.Matrix4(),X=n.clone().sub(p).normalize(),Y=p.clone().normalize(),Z=X.clone().cross(Y).normalize();Y.copy(Z.clone().cross(X));m.makeBasis(X,Y,Z);pl.quaternion.setFromRotationMatrix(m);pl.scale.setScalar(.1);
 look(-.2,.62,4.3,.98,0,0,34);gl(sp);let pr=[];for(let i=0;i<130;i++){const A=a-.03-i*.022,q=po(A);if(q.dot(cam.position)<1.0){break}pr.push(proj(q.x,q.y,q.z))}for(let i=0;i<pr.length-1;i++)line(g,[pr[i],pr[i+1]],'#ffe3b0',4,.75*(1-i/130));
 const b=PE(t,s('r1',1),s('r1',1)+.6),c=PE(t,s('r1',2)-.2,s('r1',2)+.5);txt(x,'1971',1136,250,{size:110,font:'Fr',w:300,align:'left',a:b});txt(x,'Hafele and Keating’s flying clocks',1140,304,{size:30,color:DIM,align:'left',a:b});
 const y=450;txt(x,'MEASURED',1460,y,{size:20,sp:4,w:600,color:DIM,a:c});txt(x,'PREDICTED',1735,y,{size:20,sp:4,w:600,color:DIM,a:c});[['Eastward','lost 59 ± 10','lost 40 ± 23',.6],['Westward','gained 273 ± 7','gained 275 ± 21',1.6]].forEach((r,i)=>{const k=PE(t,s('r1',2)+r[3],s('r1',2)+r[3]+.5);txt(x,r[0],1140,y+74+i*78,{size:32,align:'left',a:k});txt(x,r[1],1460,y+74+i*78,{size:29,font:'Fr',color:ADA,a:k});txt(x,r[2],1735,y+74+i*78,{size:29,font:'Fr',color:BEN,a:k})});
 const nz=PE(t,s('r1',2)+1.2,s('r1',2)+1.8);txt(x,'billionths of a second, against the clocks that stayed',1140,y+232,{size:22,color:DIM,align:'left',a:nz});txt(x,'speed and gravity combined',1140,y+268,{size:22,color:DIM,align:'left',a:PE(t,e('r1')-2.4,e('r1')-1.9)});pl.visible=false}
// ================= muon ring
const rg=D.ringScene();const lifeR=(()=>{const r=rng(77);return[...Array(70)].map(()=>[-Math.log(1-r()*.97),r(),r()])})();
function muon(t){const u=t-O(188.6),sim=Math.max(0,t-s('r2')-.6)*.2; // sim in ring lifetimes
 rg.mu.forEach((m,i)=>{const[l,p,q]=lifeR[i],a=p*6.283-t*3.1,al=sim<l?1:cl(1-(sim-l)*9);m.visible=al>0;m.position.set(Math.cos(a)*rg.R0+(q-.5)*.1,(q-.5)*.12,Math.sin(a)*rg.R0);m.material.opacity=al;m.scale.setScalar(.3+(1-al)*.7*(al>0))});
 const A=.5+u*.05;look(Math.sin(A)*7.4,2.5,Math.cos(A)*7.4,0,-.8,0,43);gl(rg.s);
 txt(x,'CERN muon storage ring, 1970s',960,110,{size:38,font:'Fr',a:PE(t,s('r2')+.2,s('r2')+.9)});txt(x,'schematic, slowed down enormously',960,158,{size:24,color:DIM,a:PE(t,s('r2')+.2,s('r2')+.9)});const a=PE(t,s('r2',1)-.6,s('r2',1)),k=PE(t,s('r2',1),s('r2',1)+1.9),X=480,w=940;if(a>0){x.save();x.globalAlpha=a*.6;x.fillStyle='#03050b';x.beginPath();x.roundRect(170,800,1580,200,18);x.fill();x.restore();for(const[y,c,f,n,v]of[[862,DIM,1/29.3,'at rest','2.2 millionths of a second'],[942,ADA,1,'in the ring','64 millionths of a second']]){txt(x,n,X-28,y+11,{size:32,align:'right',a});const L=Math.min(w*f,w*k);x.save();x.globalAlpha=a;x.fillStyle=c;x.fillRect(X,y-14,L,28);x.restore();txt(x,v,X+(f<1?w*f+20:w+20),y+10,{size:f<1?28:0.01,align:'left',a:a*P(k,0,.2)});if(f==1){txt(x,v,X+w-20,y+10,{size:26,align:'right',color:'#2a1604',w:600,a:PE(t,s('r2',1)+1.6,s('r2',1)+2.1)})}}}}
// ================= everyone's own clock
const pp=(()=>{const r=rng(31),o=[];for(let j=0;j<4;j++)for(let i=0;i<7;i++){o.push({x:150+i*270+(j%2)*70+(r()-.5)*50,y:200+j*225+(r()-.5)*40,v:.12+r()*.5,p:r(),d:r()*1.6,c:r()<.5?BEN:ADA,r:38+r()*26})}return o})();
function own(t){back(t,.9);const c=PE(t,s('e1',1)-.1,s('e1',1)+.5),k=PE(t,s('e1',2)-.3,s('e1',2)+.3);const big=1-k;if(big>0){g.save();g.globalAlpha=big;dial(g,960,520,250,(t-O(199))*.12,INK,PE(t,O(198.9),O(199.8)));const q=PE(t,s('e1',1)+.7,s('e1',1)+1.4);line(g,[[700,780],[lerp(700,1220,q),lerp(780,260,q)]],'#ff6b5a',14,q>0?1:0);g.restore();txt(x,'one clock for everything',960,890,{size:46,font:'Fr',a:win(t,O(199.5),s('e1',2)-.2,.4)})}
 if(k>0)pp.forEach(o=>{const z=PE(t,s('e1',2)-.3+o.d*.35,s('e1',2)+.3+o.d*.35);dial(g,o.x,o.y+8*Math.sin(t*.8+o.p*9),o.r*z,o.p+(t-O(204))*o.v,o.c,z)});txt(x,'everyone carries their own',960,1010,{size:52,font:'Fr',a:PE(t,s('e1',2)+.3,s('e1',2)+.9)})}
function rec(t){back(t,.85);const a=PE(t,s('e2')+.1,s('e2')+1.6),q=PE(t,s('e2',1),s('e2',1)+1.8);grid(.35);pathB(a,1,9);if(a<1)dot(g,...mp(0,10*a),13,BEN,1,5);if(q>0){pathA(q,1,9);if(q<1)dot(g,...mp(ax(10*q),10*q),13,ADA,1,5)}for(let i=1;i<=10;i++)if(a*10>=i)dot(g,...mp(0,i),8,BEN,1,3);for(let i=1;i<=6;i++){const T=i*5/3;if(q*10>=T-.01)dot(g,...mp(ax(T),T),8,ADA,1,3)}
 txt(x,'straight through time',M.x-60,560,{size:46,font:'Fr',color:BEN,align:'right',a});txt(x,'a detour through space',M.x+4*M.u+60,600,{size:46,font:'Fr',color:ADA,align:'left',a:q})}
// ================= reunion
const Z0=s('e2',2)-.15,BL=e('e3')+1.0;add(BL,'blow',1);
function reunion(t){const v=i=>1-P(t,BL+.05+(i%5)*.09,BL+.3+(i%5)*.09);const b=K.ben.set(v,t),a=K.ada.set(v,t);const k=PE(t,s('e3')-.9,s('e3')+.9);K.pb.position.x=lerp(-1.62,-1.02,k);K.pa.position.x=lerp(1.62,1.02,k);K.amb.intensity=.7*b;K.amb.fr.intensity=5*b;K.pb.set(.03+b*.8,(t%3.2)<.12||t>BL-.1?1:0);K.pa.set(.03+a*.8,((t+1.4)%3.4)<.12||t>BL-.1?1:0);const u=E(P(t,Z0,BL+1));look(lerp(.6,0,u),lerp(1.75,1.6,u),lerp(7.4,6.2,u),0,1.08,0,35);gl(K.s);K.pb.position.x=-1.62;K.pa.position.x=1.62;
 const o=1-PE(t,s('e3')-.8,s('e3')-.3);const p=proj(-1.62,0,1.6)[0],q=proj(1.62,0,1.6)[0];txt(x,'10 years',p,990,{size:64,font:'Fr',color:BEN,a:PE(t,s('e2',4)-.1,s('e2',4)+.4)*o});txt(x,'6 years',q,990,{size:64,font:'Fr',color:ADA,a:PE(t,s('e2',5)-.1,s('e2',5)+.4)*o});
 // smoke
 if(t>BL+.2)for(const[c,n]of[[-1.62,10],[1.62,6]])for(let i=0;i<n;i+=1){const an=(i+.5)/n*6.283+Math.PI/2,r=n>6?.64:.56,P0=proj(c+Math.cos(an)*r,1.1,Math.sin(an)*r),w=t-BL-.2;line(g,[...Array(14)].map((_,j)=>[P0[0]+Math.sin(j*.5+w*2+i)*j*1.3,P0[1]-j*11*cl(w*1.2)]),'#c9ced8',4,.13*cl(1-(w-1)/1.6))}
 const dk=PE(t,BL+.7,BL+2.2);F.fillStyle=`rgba(2,2,5,${dk})`;F.fillRect(0,0,W,H);txt(x,'Your path. Your time.',960,560,{size:84,font:'Fr',w:300,a:PE(t,BL+2,BL+2.9)*(1-PE(t,END-1.1,END-.1)),sp:1});txt(x,'Einstein 1905   ·   Hafele & Keating 1972   ·   Bailey et al. 1977',960,1000,{size:24,color:DIM,a:PE(t,BL+2.4,BL+3.2)*(1-PE(t,END-1.1,END-.1))})}

const SC=[[O(0),cakes,.3],[O(17.35),title,.3],[O(20.5),tripS,.3],[O(38.5),clock,.35],[O(66.75),rel,.35],[P2,rel,.12],[O(75.22),both,.25],[O(88.3),flash,.3],[O(94.95),map,.3],[O(143.5),turn,.25],[O(149.3),bend,.2],[s('x1')-.3,others,.25],[s('g3')-.35,road,.3],[O(161.1),odoT,.3],[O(174.9),fly,.35],[O(188.6),muon,.3],[O(198.8),own,.35],[O(205.78),rec,.25],[Z0,reunion,.35]];
// play order: title card first, then the birthday hook
const order=t=>V2?t:t<94/30?t+521/30:t<615/30?t-94/30:t;// scenes that share the same map dissolve into each other instead of dipping to black
const XF=new Set([turn,bend,others]),XD=.5,[xc,xx]=mk(W,H);
window.draw=t=>{t=order(t)+1e-6;let i=SC.length-1;while(SC[i][0]>t)i--;const k=XF.has(SC[i][1])?cl((t-SC[i][0])/XD):1;if(k<1){paint(i-1,t);xx.globalCompositeOperation='copy';xx.drawImage(F.canvas,0,0)}paint(i,t);if(k<1){F.globalAlpha=1-E(k);F.drawImage(xc,0,0);F.globalAlpha=1}
 let d=0;const h=SC[i][2];if(!XF.has(SC[i][1]))d=Math.max(d,1-(t-SC[i][0])/h);if(SC[i+1]){if(!XF.has(SC[i+1][1]))d=Math.max(d,1-(SC[i+1][0]-t)/SC[i+1][2])}else d=Math.max(d,1-(END-t)/.6);if(d>0){F.fillStyle=`rgba(0,0,0,${E(cl(d))})`;F.fillRect(0,0,W,H)}};
const paint=(i,t)=>{F.globalAlpha=1;F.globalCompositeOperation='source-over';F.fillStyle='#000';F.fillRect(0,0,W,H);for(const c of[g,x]){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.clearRect(0,0,W,H)}
 SC[i][1](t);F.drawImage(gc,0,0);
 b.globalCompositeOperation='copy';b.filter='brightness(.66) contrast(2.4)';b.drawImage(F.canvas,0,0,W/4,H/4);b.filter='none';bb.globalCompositeOperation='copy';bb.filter='blur(3px)';bb.drawImage(bc,0,0,W/8,H/8);bb.filter='blur(12px)';bb.globalCompositeOperation='lighter';bb.globalAlpha=.6;bb.drawImage(bc,0,0,W/8,H/8);bb.globalAlpha=1;bb.filter='none';
 F.globalCompositeOperation='lighter';F.globalAlpha=.42;F.imageSmoothingQuality='high';F.drawImage(b2,0,0,W,H);F.globalAlpha=1;F.globalCompositeOperation='source-over';F.drawImage(vc,0,0);F.drawImage(tc,0,0);
 F.globalCompositeOperation='overlay';F.imageSmoothingEnabled=false;const n=Math.round(t*30);F.drawImage(gr[n%6],-((n*7)%40),-((n*13)%40),W+40,H+40);F.imageSmoothingEnabled=true;F.globalCompositeOperation='source-over';
};
window.ready=true;
window.audit={ben:bF.map(f=>[f.te,f.tr,.6*f.tr,f.xr]),ada:aF.map(f=>[f.te,f.xe,f.tr])};
