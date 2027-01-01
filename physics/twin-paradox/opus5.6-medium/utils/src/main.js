import{W,H,BEN,ADA,INK,DIM,cl,lerp,P,E,PE,out,win,rng,mk,rgba,txt,line,dot,ring,flame,candle,dial,bust}from'./lib.js';
import*as D from'./three3d.js';const T=D.T;
const Q=await(await fetch('cues.json')).json(),L={},Q0=await(await fetch('cues_old.json')).json(),KN=[[0,0]];Q0.lines.forEach(l=>{const n=Q.lines.find(q=>q.id==l.id);if(!n)return;if(l.id=='g3')KN.push([l.t-.36,Q.lines.find(q=>q.id=='g2').e+.24],[l.t-.355,n.t-.355]);KN.push([l.t,n.t],[l.e,n.e])});KN.push([Q0.dur,Q.dur]);const O=t=>{for(let i=1;i<KN.length;i++)if(t<=KN[i][0]){const[a,b]=KN[i-1],[c,d]=KN[i];return b+(d-b)*(t-a)/(c-a)}return t+Q.dur-Q0.dur};window.KN=KN;Q.lines.forEach(l=>L[l.id]=l);
const s=(id,n=0)=>L[id]?L[id].s[n]:1e9,e=id=>L[id].e,k_=n=>{if(!(n in Q.marks))throw Error('no mark '+n);return Q.marks[n]},END=Q.dur+3;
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
const ev=[];const add=(t,k,v=1)=>ev.push([t,k,v]);window.events=()=>({ev,dur:END,cut:[CA,CB],cuts:SC.map(q=>q[0])});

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
// The title and the trip's opening were timed by hand on the first cut (17.35 and 20.5 s); SH moves them to the current narration.
const SH=O(17.35)-17.35,CA=Math.ceil(O(17.35)*30),CB=Math.ceil(O(20.5)*30);
const sp=D.space(),ea=D.earth(1),sh=D.ship(),st=D.star(1);sp.add(ea,sh,st);
const reset=()=>{ea.visible=sh.visible=true;st.visible=false;ea.scale.setScalar(1);ea.position.set(0,0,0);sh.rotation.set(0,0,0);sh.scale.setScalar(1);sp.backgroundRotation.set(0,1.2,.5)};
function title(t){t-=SH;reset();const u=t-17.3;ea.spin(2.2+u*.012,u*.0008);ea.position.set(0,-1.28,0);const k=P(t,17.3,20.7);sh.scale.setScalar(.12);sh.position.set(lerp(-.9,1.5,k**1.25),lerp(-.1,.62,k),lerp(.6,-.4,k));sh.rotation.z=.3;sh.rotation.y=.35;sh.rotation.x=.4;sh.fire(1,t);look(0,.12,3.1,0,.12,0,38,-.04);gl(sp);
 const a=win(t,17.7,20.6,.6);txt(x,'The Twin Paradox',960,330,{size:118,font:'Fr',w:300,a,sp:lerp(0,5,k)})}add(17.4+SH,'whoosh',1);
// ================= the trip
const T0=s('t2')+.1,T1=s('t3')+2.6; // journey on screen
const trip=t=>P(t,T0,T1);const pos=u=>u<.5?u*2:2-2*u;
function tripS(t){reset();st.visible=true;const X=5.4;const k=PE(t,20.3+SH,23.4+SH);ea.spin(3.6+t*.02,t*.001);ea.position.set(-X,.2,0);ea.scale.setScalar(.95);st.position.set(X+.2,.3,-.5);st.scale.setScalar(.72);st.tick(t);
 look(lerp(-4.4,0,k),lerp(.5,.75,k),lerp(5,15.6,k),lerp(-4.4,0,k),lerp(.3,-.15,k),0,35);
 const u=trip(t),q=pos(u);sh.scale.setScalar(.42);sh.position.set(lerp(-X+1.75,X-1.7,q),.25,.4);sh.rotation.y=Math.PI*(PE(u,.47,.5)-PE(u,.92,.95));sh.fire(Math.max(1-P(u,.05,.08),win(u,.49,.56,.02),u>.955?1-P(u,.985,1):0)*(u>0?1:0),t);gl(sp);
 const A=proj(-X+1.1,.25,.4),B=proj(X-1.1,.25,.4),a=PE(t,22.4+SH,23.2+SH);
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
  if(!still){txt(x,'aboard:  straight up',430,930,{size:34,color:DIM,a:A*PE(t,s('c2',1)+2,s('c2',1)+2.6)});txt(x,'from Earth:  on a slant, so farther',1210,930,{size:34,color:'#ffe3a0',a:A*PE(t,s('c2',1)+2.4,s('c2',1)+3)});txt(x,'the moving ship also measures shorter',960,1010,{size:26,color:DIM,a:A*PE(t,RA+.2,RA+.8)})}}
 // race
 const Rr=PE(t,s('c3')-.1,s('c3')+.5)*(1-PE(t,s('c4')-.25,s('c4')+.25));
 if(Rr>0){g.save();g.globalAlpha=Rr;const yb=790,yt=yb-420,h=420,Ls=h/.6,X1=520,X2=1090,dx=h*4/3,v=h/1.15,per=3,z=(t-s('c3')-.25);const lp=Math.max(0,z)%per,d=lp*v;
  mirror(X1,yt,190,1);mirror(X1,yb,190,0);line(g,[[X1,yb],[X1,yt]],BEN,3,.35);line(g,[[X2,yb],[X2+dx,yt]],ADA,3,.35);mirror(X2,yb,114,0,.5);const f=cl(d/Ls);mirror(X2+dx*f,yt,114,1);mirror(X2+dx*f,yb,114,0,.9);
  const d1=h*zig(d/h),d2=Math.min(d,Ls),fd=cl(Math.min((per-lp)/.22,lp/.12));g.globalAlpha=Rr*fd;line(g,[[X1,yb],[X1,yb-Math.min(d,h)]],BEN,7,d>h?.45:1);line(g,[[X2,yb],[X2+dx*d2/Ls,yb-h*d2/Ls]],ADA,7);dot(g,X1,yb-d1,15,'#e9f3ff',1,5);dot(g,X2+dx*d2/Ls,yb-h*d2/Ls,15,'#fff0d4',1,5);
  if(d>2*h){const q=(d-2*h)/v;ring(g,X1,yb,20+q*200,BEN,4,cl(1-q))}if(d>h){const q=(d-h)/v;ring(g,X1,yt,20+q*200,BEN,4,cl(1-q));txt(x,'tick',X1+160,yt+14,{size:48,font:'FrI',color:BEN,a:Rr*cl(3-lp)*1.2})}if(d>Ls){const q=(d-Ls)/v;ring(g,X2+dx,yt,20+q*200,ADA,4,cl(1-q));txt(x,'tick',X2+dx+150,yt+14,{size:48,font:'FrI',color:ADA,a:Rr*cl(3-lp)*1.2})}
  g.restore();txt(x,"Ben's clock",X1,yb+92,{size:34,color:BEN,a:Rr});txt(x,"Ada's clock, measured from Earth",X2+dx/2,yb+92,{size:34,color:ADA,a:Rr});txt(x,'same speed of light',960,240,{size:46,font:'Fr',a:Rr*PE(t,s('c3',1),s('c3',1)+.6)})}
 // 3-4-5: the same flash on her ship (straight up) and for Ben (on a slant), then the working
 const Z=PE(t,s('c4'),s('c4')+.5);if(Z>0){const q=118,X=560,Y=780,B=X+4*q,C=250,H3=3*q,m=k_,LT='#ffe3a0',ly='light-years';
  // the trip out
  {const x0=400,x1=968,yy=570,o=Z*(1-PE(t,m('c_tall')-.3,m('c_tall')+.4)),go=P(t,s('c4')+.8,m('c_5')+3.4),w=PE(t,s('c4')+.1,s('c4')+.7);if(o>0){line(g,[[x0,yy],[lerp(x0,x1,w),yy]],DIM,3,.7*o);dot(g,x0,yy,16,BEN,o,3);dot(g,x1,yy,16,'#ffd27a',o*w,4);if(go>0)line(g,[[x0,yy],[lerp(x0,x1,go),yy]],ADA,7,o);dot(g,lerp(x0,x1,go),yy,11,ADA,o,4);txt(x,'Earth',x0,yy+60,{size:30,color:BEN,a:o});txt(x,'the star',x1,yy+60,{size:30,color:'#ffd27a',a:o*w});txt(x,'4 light-years',(x0+x1)/2,yy-50,{size:40,font:'Fr',a:o*w})}}
  // her ship: the clock grows tall, the flash goes straight up
  const G=PE(t,m('c_tall')+.9,m('c_tall')+3.6),A0=PE(t,m('c_tall')-.1,m('c_tall')+.6),hc=lerp(46,H3,G),U1=P(t,m('c_own')+2.5,m('c_own')+4.7),U2=P(t,m('c_a')+1.6,m('c_a')+4.6),again=PE(t,m('c_a')-.1,m('c_a')+.5),up=t<m('c_a')?U1:U2;
  if(A0>0){mirror(C,Y-hc,130,1,A0);mirror(C,Y,130,0,A0);txt(x,'On her ship',C,300,{size:40,font:'Fr',color:ADA,a:PE(t,m('c_own')-.1,m('c_own')+.5)});txt(x,'the clock stands still',C,344,{size:26,color:DIM,a:PE(t,m('c_own')+.3,m('c_own')+.9)});
   line(g,[[C,Y],[C,Y-H3]],ADA,4,.3*(U1>=1?1:0)*A0);if(up>0){line(g,[[C,Y],[C,Y-H3*up]],t<m('c_a')?LT:ADA,9,1);dot(g,C,Y-H3*up,14,'#fff0c4',1,6)}
   else if(A0>0)dot(g,C,Y,12,'#fff0c4',A0*PE(t,m('c_own')-.3,m('c_own')+.3),5);
   if(t>=m('c_a'))for(let i=1;i<=3;i++)if(U2*3>=i-.01){dot(g,C,Y-q*i,9,ADA,1,3);txt(x,String(i),C+36,Y-q*i+(i==3?34:12),{size:30,font:'Fr',color:ADA,align:'left',a:1})}
   txt(x,'how long?',C+32,Y-H3/2+12,{size:30,color:DIM,align:'left',a:PE(t,m('c_own')+4.4,m('c_own')+4.9)*(1-PE(t,m('c_l2')-.3,m('c_l2')+.3))});
   txt(x,'3 years',C,Y+78,{size:46,font:'Fr',color:ADA,a:PE(t,m('c_a2')+2.9,m('c_a2')+3.5)})}
  // for Ben: the ship carries the mirrors along, so the same flash slants
  const R=PE(t,m('c_l')-.1,m('c_l')+.6),f=E(P(t,m('c_l')+1.2,m('c_l')+4.8)),lit=PE(t,m('c_t1')-.1,m('c_t1')+.4),A2=PE(t,m('c_3')+.2,m('c_3')+1.3);
  if(R>0){const Xm=X+4*q*f,thin=.6;txt(x,'For Ben',X+2*q,300,{size:40,font:'Fr',color:BEN,a:R});txt(x,'the clock moves with the ship',X+2*q,344,{size:26,color:DIM,a:R*PE(t,m('c_l')+.3,m('c_l')+.9)});
   mirror(X,Y-H3,130*thin,1,R*.3);mirror(X,Y,130*thin,0,R*.3);mirror(Xm,Y-H3,130*thin,1,R);mirror(Xm,Y,130*thin,0,R);
   g.save();g.fillStyle=`rgba(255,227,160,${.08*A2})`;g.beginPath();g.moveTo(X,Y);g.lineTo(B,Y);g.lineTo(B,Y-H3);g.fill();g.restore();
   if(f>0){line(g,[[X,Y],[Xm,Y]],INK,6,.75);line(g,[[X,Y],[Xm,Y-H3*f]],LT,9,1);if(f<1)dot(g,Xm,Y-H3*f,14,'#fff0c4',1,6)}
   const c5=P(t,m('c_l2')+.2,m('c_l2')+2.8);for(let i=0;i<=5;i++)if(c5*5>=i-.01&&c5>0)dot(g,X+.8*q*i,Y-.6*q*i,8+4*lit*(1-PE(t,m('c_t2')-.2,m('c_t2')+.3)),LT,1,3);
   txt(x,'light goes 5',X+2*q-46,Y-1.5*q-34,{size:42,font:'Fr',color:LT,align:'right',a:PE(t,m('c_l2')+1.6,m('c_l2')+2.2)*(1-lit)});txt(x,'light goes 5',X+2*q-46,Y-1.5*q-66,{size:42,font:'Fr',color:LT,align:'right',a:lit});txt(x,'= 5 years for Ben',X+2*q-58,Y-1.5*q-24,{size:27,color:BEN,align:'right',a:lit});
   txt(x,'ship goes 4',X+2*q,Y+78,{size:42,font:'Fr',a:PE(t,m('c_s')+.2,m('c_s')+.8)});
   // same height
   const h=PE(t,m('c_h')-.1,m('c_h')+1.2),hf=.55*(1-PE(t,m('c_3')-.2,m('c_3')+.5));if(h>0&&hf>0){g.save();g.setLineDash([10,12]);line(g,[[C+70,Y-H3-13],[lerp(C+70,B-45,h),Y-H3-13]],INK,3,hf);line(g,[[C+70,Y+13],[lerp(C+70,B-45,h),Y+13]],INK,3,hf);g.restore();txt(x,'same height',(C+X)/2+10,Y-H3-36,{size:30,font:'FrI',a:hf*1.8*PE(t,m('c_h')+1.2,m('c_h')+1.8)})}
   if(A2>0){line(g,[[B,Y],[B,Y-H3*A2]],ADA,9,1);const a=22;line(g,[[B-a,Y],[B-a,Y-a],[B,Y-a]],INK,3,.8*PE(t,m('c_3')+3.2,m('c_3')+3.8))}
   const n3=PE(t,m('c_3b')-.1,m('c_3b')+.5),l3=PE(t,m('c_t2')-.1,m('c_t2')+.4);for(let i=0;i<=3;i++)dot(g,B,Y-q*i,9+4*l3*(1-PE(t,m('c_60')-.3,m('c_60')+.2)),ADA,n3,3);txt(x,'clock',B+26,Y-1.5*q-8,{size:34,font:'Fr',color:ADA,align:'left',a:n3*(1-l3)});txt(x,'3 tall',B+26,Y-1.5*q+34,{size:34,font:'Fr',color:ADA,align:'left',a:n3*(1-l3)});
   txt(x,'light goes 3',B+22,Y-1.5*q-8,{size:34,font:'Fr',color:ADA,align:'left',a:l3});txt(x,'= 3 years',B+22,Y-1.5*q+30,{size:25,color:ADA,align:'left',a:l3})}
  // the working
  const KX=1310,K=(str,y,c,a,z=44)=>txt(x,str,KX,y,{size:z,font:'Fr',color:c,align:'left',a:a*Z}),N=(str,y,a)=>txt(x,str,KX,y,{size:26,color:DIM,align:'left',a:a*Z});
  const k1=PE(t,m('c_5')+2.4,m('c_5')+3),k3=PE(t,m('c_sq')+1.9,m('c_sq')+2.5),k4=PE(t,m('c_a2')+2.9,m('c_a2')+3.5),k5=PE(t,m('c_60')-.1,m('c_60')+.4),h1=PE(t,m('c_home')-.1,m('c_home')+.4);
  K('4 ÷ 0.8 = 5 years',300,BEN,k1);N("Ben's time, while the ship",340,k1);N('goes 4 light-years',375,k1);
  K('√(5² − 4²) = 3 light-years',456,INK,k3);N("the height of Ada's clock",496,k3);
  K('3 years',582,ADA,k4);N('for her light to go 3 light-years',622,k4);
  K('3 ÷ 5 = 60%',716,INK,k5,66);
  N('and the way home, the same again:',784,h1);K('Ben  5 + 5 = 10',836,BEN,PE(t,m('c_ten')-.1,m('c_ten')+.4));K('Ada  3 + 3 = 6',890,ADA,PE(t,m('c_six')-.1,m('c_six')+.4));
  // small print
  const sm=(a,p,o)=>p.forEach((q,i)=>txt(x,q,960,968+i*40,{size:25,color:DIM,a:a*Z*o}));
  sm(1,['An imaginary giant clock; every length is in light-years. A real clock is small and ticks many times:','each tick makes a small triangle of this same shape, and they all add up to this one.'],PE(t,m('c_tall')+1,m('c_tall')+1.6)*(1-PE(t,m('c_h')-.3,m('c_h')+.2)));
  sm(1,['Why not across? Let two equal upright poles fly past each other. If motion shortened them,','each would have to be shorter than the other as they pass. That is impossible.'],PE(t,m('c_h')+2.4,m('c_h')+3)*(1-PE(t,m('c_sq')-.1,m('c_sq')+.5)));
  sm(1,["Ada's heartbeat and every clock aboard keep step with this one.","If they didn't, she could tell that she was moving."],PE(t,m('c_a2')+2.9,m('c_a2')+3.5)*(1-PE(t,m('c_home')-.1,m('c_home')+.5)))}}
add(RA,'whoosh',.8);{const T5=HL/.6/vL;for(let i=1;i<=4;i++)add(RA+i*T5,'tick',i%2)}{const z=s('c3')+.25;for(let i=0;z+i*3<s('c4')-1;i++){add(z+i*3+1.15,'tick',1);if(z+i*3+1.92<s('c4')-.3)add(z+i*3+1.92,'tick',0);if(z+i*3+2.3<s('c4')-.3)add(z+i*3+2.3,'tick',1)}}add(k_('c_5')+2.5,'chime',.4);add(k_('c_own')+4.7,'tick',1);add(k_('c_l')+1.2,'whoosh',.6);add(k_('c_l')+4.6,'tick',1);add(k_('c_3b')+.1,'chime',.5);add(k_('c_a')+4.6,'tick',1);add(k_('c_a2')+3,'chime',.5);add(k_('c_60')+.1,'chime',.6);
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
 bust(g,'ben',xb,820,760,{age:10*m,look:1,blink:(t%3.3)<.12?1:0,smile:lerp(.8,.25,m)});bust(g,'ada',xa,820,760,{age:6*m,look:-1,blink:((t+1.5)%3.6)<.12?1:0,smile:lerp(.8,.25,m)});
 const o=1-PE(t,s('p4')-.3,s('p4')+.3);g.save();g.globalAlpha=o;
 for(const[k,X,col,c2,n,who]of[[b1,430,BEN,ADA,'Ada’s','ben'],[a1,1490,ADA,BEN,'Ben’s','ada']]){if(k<=0)continue;const d=X<960?1:-1,cx=X+d*235,cy=310;g.save();g.globalAlpha*=k;for(const[f,r]of[[.0,8],[.33,13],[.66,19]]){g.fillStyle=rgba(col,.22);g.beginPath();g.arc(lerp(X+d*120,cx-d*110,f),lerp(500,410,f),r,0,7);g.fill()}dial(g,cx,cy,120,u*.252,c2);dial(g,X-d*150,330,70,u*.42,col);g.restore();txt(x,n+' clock runs at 60%',cx,cy-150,{size:36,font:'Fr',color:c2,a:k*o});txt(x,'my clock',X-d*150,440,{size:24,color:DIM,a:k*o})}g.restore();
 txt(x,'worked out, after allowing for the light’s travel time',960,60,{size:26,color:DIM,a:b1*o});txt(x,'both right',960,640,{size:62,font:'Fr',a:PE(t,s('p3',2)+1.5,s('p3',2)+2)*o});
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
// what a twin sees in a telescope: the other's face when the light now arriving left
const seenAda=T=>T<=9?T/3:3+3*(T-9),seenBen=T=>T<=5?.2*T:1.8*T-8;   // T = year on Ben's map at which the light arrives
function scope(X,Y,r,who,age,a,t){if(a<=0)return;g.save();g.globalAlpha=a;g.fillStyle='#070c1a';g.beginPath();g.arc(X,Y,r,0,7);g.fill();g.save();g.beginPath();g.arc(X,Y,r,0,7);g.clip();bust(g,who,X,Y+r*.16,r*2.5,{age,look:0,blink:((t+X)%3.9)<.11?1:0});const G=g.createRadialGradient(X,Y,r*.55,X,Y,r);G.addColorStop(0,'rgba(5,9,20,0)');G.addColorStop(1,'rgba(5,9,20,.75)');g.fillStyle=G;g.fillRect(X-r,Y-r,2*r,2*r);g.restore();ring(g,X,Y,r,INK,r*.045);ring(g,X,Y,r*1.09,DIM,2,.6);g.restore()}
function lens(X,who,age,a,t){scope(X,300,92,who,age,a,t);const B=who=='ben';txt(x,(B?'Ada':'Ben')+' sees',X,172,{size:26,color:DIM,a});txt(x,(B?'Ben ':'Ada ')+yrs(age),X,446,{size:34,font:'Fr',color:B?BEN:ADA,a})}
function tally(X,who,col,n,tot,a,t,label,age=0,act=1){if(a<=0)return;g.save();g.globalAlpha=a;bust(g,who,X,380,430,{age,look:who=='ben'?1:-1,blink:((t+X)%3.4)<.11?1:0});g.restore();txt(x,label,X,668,{size:27,color:DIM,a:a*lerp(.35,1,act)});
 for(let i=0;i<tot;i++){const r=tot>6?5:3,cx=X+((i%r)-(r-1)/2)*62,cy=800+Math.floor(i/r)*116,k=cl(n-i);g.save();g.globalAlpha=a*(k>0?1:.16)*lerp(.3,1,act);candle(g,cx,cy,56,col,k,i+X,t);g.restore()}}
// piecewise "now" for the two passes
const seg=(t,k)=>{for(let i=0;i<k.length-1;i++)if(t<k[i+1][0])return lerp(k[i][1],k[i+1][1],cl((t-k[i][0])/(k[i+1][0]-k[i][0])));return k[k.length-1][1]};
const kB=[[s('m3')+.4,0],[s('m3',2)+.6,5],[s('m4',1)+.2,5],[e('m4')-.2,10]],kA=[[s('m3',4)+2.2,0],[s('m3',6)-.1,5],[s('m5',1)-.2,5],[s('m5',2)+3.0,9],[s('m5',3)+.35,9],[e('m5')+.1,10]];
const nB=t=>seg(t,kB),nA=t=>seg(t,kA);
const inv=(f,k,v)=>{let a=k[0][0],b=k[k.length-1][0];for(let i=0;i<40;i++){const m=(a+b)/2;f(m)<v-1e-9?a=m:b=m}return b};
bF.forEach((f,i)=>add(inv(nB,kB,f.tr),'ding',i));aF.forEach((f,i)=>add(inv(nA,kA,f.tr),'dong',i));add(s('m4')+.6,'turn',.7);
const got=(fs,n)=>fs.filter(f=>n>=f.tr-1e-6).length;
function map(t){back(t,.85);const a=PE(t,s('m1')-.2,s('m1')+.7),pB=PE(t,s('m2')+.4,s('m2')+2.3),pA=PE(t,s('m2',1),s('m2',1)+1.9);grid(a);axes(PE(t,s('m1',1),s('m1',1)+.5),PE(t,s('m1',2)-.1,s('m1',2)+.4));
 const inB=t<s('m3',4)-.35||(t>=s('m4')-.2&&t<s('m5')-.1),end=PE(t,s('m6')-.3,s('m6')+.4);const n1=nB(t),n2=nA(t),r1=s('m3',4),r2=s('m5'),nr=t>=r1-.3&&t<r1+1.9?lerp(5,0,E(P(t,r1-.1,r1+1.8))):t>=r2-.1&&t<r2+1.9?lerp(10,5,E(P(t,r2,r2+1.8))):-1;
 pathB(pB);pathA(pA);if(pB>0&&t<s('m3')){dot(g,...mp(0,10*pB),12,BEN,1,4);if(pA>0)dot(g,...mp(ax(10*pA),10*pA),12,ADA,1,4)}
 const vb=t<s('m3')?0:Math.max(end,t<s('m3',4)?1:1-PE(t,s('m3',4)-.4,s('m3',4)),t>s('m4')?PE(t,s('m4')-.2,s('m4')+.3)*(1-PE(t,s('m5')-.1,s('m5')+.4)):0),va=t<s('m3',4)-.3?0:Math.max(end,t<s('m4')?PE(t,s('m3',4)-.3,s('m3',4)+.1)*(1-PE(t,s('m4')-.2,s('m4')+.2)):0,PE(t,s('m5')-.1,s('m5')+.4));
 flashes(bF,n1,BEN,vb*(1-end*.35));flashes(aF,n2,ADA,va*(1-end*.35));
 if(t>s('m3')&&t<s('m6')){const n=nr>=0?nr:vb>va?n1:n2;line(g,[mp(-.15,n),mp(4.6,n)],INK,1.5,.35);dot(g,...mp(0,n),11,BEN,1,4);dot(g,...mp(ax(n),n),11,ADA,1,4);const yy=mp(0,n)[1],fl=v=>Math.floor(v+.02);txt(x,'Ben: year '+yrs(n),M.x+4.75*M.u,yy-34,{size:28,align:'left',color:BEN});txt(x,'Ada: year '+yrs(n*.6),M.x+4.75*M.u,yy+8,{size:28,align:'left',color:ADA});txt(x,'same moment,',M.x+4.75*M.u,yy+44,{size:22,align:'left',color:DIM});txt(x,'on Ben’s map',M.x+4.75*M.u,yy+72,{size:22,align:'left',color:DIM})}
 const q=PE(t,s('m1')+.6,s('m1')+1.4),pp=t>=s('m4')?0:1;
 const nn=nr>=0?nr:vb+va>0?(vb*n1+va*n2)/(vb+va):0,lz=PE(t,s('m3')-.2,s('m3')+.4);
 tally(330,'ben',ADA,got(aF,n2)*1,6,q,t,'flashes from Ada',nn,Math.max(end,Math.min(1,va),1-lz));tally(1590,'ada',BEN,got(bF,n1)*1,10,q,t,'flashes from Ben',.6*nn,Math.max(end,Math.min(1,vb),1-lz));
 lens(112,'ada',seenAda(n2),lz*Math.min(1,va),t);lens(1808,'ben',seenBen(n1),lz*Math.min(1,vb),t); // each telescope shows while its owner's flashes are being counted
 txt(x,'Faces age a little faster than real ones.',1590,1056,{size:24,color:DIM,a:win(t,s('m3')+.2,s('m5'),.4)});
 // captions
 const cap=(str,A,B,c=INK)=>txt(x,str,960,110,{size:46,font:'Fr',color:c,a:win(t,A,B,.35)});
 cap('Map 1: Ben’s. On it, he stands still.',s('m1')+.4,s('m3')+1.1,BEN);cap('Ben’s first flash catches her in year 5. Her clock says 3.',s('m3')+1.2,s('m3',4)-.15);cap('The same years again, from Ben’s side',s('m3',4)-.1,s('m3',5)-.1,BEN);cap('Flying apart: flashes arrive slowly, for both',s('m3',5),s('m4')-.1);cap('Ada turns, and meets 3 flashes a year',s('m4')+.1,s('m5')-.1,ADA);cap('Back to the turn, from Ben’s side',s('m5')-.05,s('m5',1)-.1,BEN);cap('Ben has to wait for the news',s('m5',1),s('m5',3)-.2,BEN);cap('Then three birthdays land in one year',s('m5',3)-.15,s('m6')+.1,BEN);
 const tr=win(t,s('m4'),s('m4')+2.2,.3);ring(g,...mp(4,5),18+30*P(t,s('m4'),s('m4')+1.4),ADA,5,tr*(1-P(t,s('m4'),s('m4')+1.6)));
 // six-year colour braces on "three years / one flash"
 if(end>0){const z=PE(t,s('m6',1),s('m6',1)+.5),w=PE(t,s('m6',2),s('m6',2)+.5);txt(x,'10',1590,1045,{size:104,font:'Fr',w:300,color:BEN,a:z});txt(x,'6',330,1045,{size:104,font:'Fr',w:300,color:ADA,a:w});cap('They compare notes. They agree.',s('m6',3)-.1,O(144.4))}}
add(s('m6',1)+.2,'chime',.7);add(s('m6',2)+.2,'chime',.6);
// ================= the turn is felt (force meters beside the map)
const TT=s('g1',2)+1.15;add(TT,'thud',1);
const kT=[[s('g1')-.4,3.1],[TT,5],[s('g2')-.2,6.8]];
const jolt=w=>w<0?0:Math.exp(-w*1.5)*Math.min(1,w/.07)*(1+.1*Math.sin(w*34)*Math.exp(-w*4));
function meter(X,who,col,name,t,F,a){g.save();const m0=O(143.5),mv=PE(t,m0+.4,m0+1.1);g.globalAlpha=a;bust(g,who,X,lerp(380,330,mv),lerp(430,370,mv),{age:Math.min(10,seg(t,kT))*(who=='ben'?1:.6),look:who=='ben'?1:-1,blink:((t+X)%3.4)<.11?1:0,smile:1-F(t)*1.1});a*=PE(t,m0+.35,m0+.9);g.globalAlpha=a;const y=650,w=190;g.fillStyle='rgba(150,185,240,.07)';g.strokeStyle=rgba(col,.85);g.lineWidth=4;g.beginPath();g.roundRect(X-w,y-38,2*w,76,38);g.fill();g.stroke();line(g,[[X,y-24],[X,y+24]],DIM,2,.6);
 const d=F(t),bx=X+d*(w-42);for(const sd of[-1,1]){const p=[];for(let i=0;i<=26;i++){const q=i/26;p.push([lerp(X+sd*(w-6),bx+sd*26,q),y+(i%2?9:-9)*(q>.04&&q<.96)])}line(g,p,DIM,2.5,.7)}dot(g,bx,y,25,col,1,2.2);
 const Y=850,h=78;line(g,[[X-w,Y],[X+w,Y]],DIM,1.5,.35);const p=[];for(let i=0;i<=190;i++){const q=i/190;p.push([X-w+2*w*q,Y-h*F(t-(1-q)*6.5)])}line(g,p,col,5);dot(g,X+w,Y-h*d,8,col,1,3);g.restore();
 txt(x,'force meter',X,742,{size:26,color:DIM,a});txt(x,name,X,935,{size:40,font:'Fr',color:col,a:a*PE(t,who=='ada'?TT+.1:s('g1',3)-.1,who=='ada'?TT+.5:s('g1',3)+.4)})}
function turn(t){back(t,.85);const a=1,n=seg(t,kT);grid(.8);axes(.7,.7);pathB(1,.45);pathA(1,.45);line(g,[mp(0,0),mp(0,n)],BEN,7);line(g,n>5?[mp(0,0),mp(4,5),mp(ax(n),n)]:[mp(0,0),mp(ax(n),n)],ADA,7);dot(g,...mp(0,n),13,BEN,1,4);dot(g,...mp(ax(n),n),13,ADA,1,4);const w=t-TT;if(w>0)for(let i=0;i<2;i++)ring(g,...mp(4,5),14+(w*(130-i*45)),ADA,5,cl(1-w/1.3));
 meter(330,'ben',BEN,'no change',t,()=>0,a);meter(1590,'ada',ADA,'a jolt at the turn',t,q=>jolt(q-TT),a);txt(x,'The turn',960,100,{size:58,font:'Fr',color:ADA,a:PE(t,s('g1',1)-.05,s('g1',1)+.35)})}
// ================= bend
function bend(t){back(t,.85);grid(.8);axes(.8,.8);const c=s('g2',1),k=PE(t,c-.1,c+.7),w=t-c;pathB(1,1,7);pathA(1,1,7+2*k);if(k>0){ring(g,...mp(4,5),22+5*Math.sin(t*5),ADA,4,.9*k);if(w>0)ring(g,...mp(4,5),14+w*120,ADA,4,cl(1-w/1.2))}txt(x,'her clock: fine',1500,470,{size:46,font:'Fr',a:PE(t,s('g2')+.7,s('g2')+1.2)});txt(x,'her path: a corner',1500,560,{size:46,font:'Fr',color:ADA,a:k})}
add(s('g2',1)+.3,'whoosh',.4);

// ================= the same trip on other maps (Lorentz boosts of the same events)
const VA=.8,etaA=Math.atanh(VA);
function boost(v){const gm=1/Math.sqrt(1-v*v),ev=(T,X)=>[gm*(X-v*T),gm*(T-v*X)],xs=[ev(0,0),ev(5,4),ev(10,0)].map(q=>q[0]),mid=(Math.min(...xs)+Math.max(...xs))/2,u=80/gm,S=(T,X)=>{const q=ev(T,X);return[960+(q[0]-mid)*u,985-q[1]*u]};return{S,u,mid}}
window.auditBoost=v=>{const gm=1/Math.sqrt(1-v*v),ev=(T,X)=>[gm*(T-v*X),gm*(X-v*T)],I=(a,b)=>Math.sqrt((b[0]-a[0])**2-(b[1]-a[1])**2),s0=ev(0,0),c=ev(5,4),r=ev(10,0);return{ada:I(s0,c)+I(c,r),ben:I(s0,r),light:Math.max(...bF.map(f=>{const a=ev(f.te,0),b=ev(f.tr,f.xr);return Math.abs(Math.abs(b[1]-a[1])-(b[0]-a[0]))}))}};
// Map 2: the frame of Ada's outbound ship, which keeps coasting after she turns
const G8=5/3,TM=3+41/3,hC=t=>etaA*PE(t,s('x2')+.5,s('x2')+2.5);
const kC=[[k_('a_move')+.4,0],[k_('a_short')-.2,1],[k_('a_3y')+.4,1],[k_('a_3y')+3.2,3],[k_('b_ghost')+.3,3],[k_('b_chase')+.6,4.6],[k_('b_137'),6.5],[k_('b_a')+1.2,TM]];
const adaC=q=>q<=3?[q*G8,.8*q*G8]:[5+5*(q-3)/(41/3),4-4*(q-3)/(41/3)],ageC=q=>q<=3?q:3+3*(q-3)/(41/3);
const dash=(p,c,w,a)=>{if(a<=0)return;g.save();g.setLineDash([14,12]);line(g,p,c,w,a);g.restore()};
const yrs=v=>(Math.round(v*10+1e-6)/10).toFixed(1).replace(/\.0$/,'');
function ageBox(X,who,col,v,a,t,L=[]){if(a<=0)return;g.save();g.globalAlpha=a;bust(g,who,X,350,390,{age:v,look:who=='ben'?1:-1,blink:((t+X)%3.4)<.11?1:0});g.restore();txt(x,yrs(v),X,722,{size:120,font:'Fr',w:300,color:col,a});txt(x,'years for '+(who=='ben'?'Ben':'Ada'),X,772,{size:28,color:DIM,a});L.forEach(([s0,k],i)=>txt(x,s0,X,846+i*52,{size:34,font:'Fr',color:col,a:a*k}))}
const S3=L.x3.text.findIndex(q=>q.startsWith('So now she'));
function coast(t){back(t,.85);const v=Math.tanh(hC(t)),{S,u}=boost(v),q=seg(t,kC),pl=PE(t,k_('a_move')-.3,k_('a_move')+.3),bx=PE(t,k_('a_move')-.5,k_('a_move')+.1),X3=k_('b_turn');
 g.save();for(let i=-20;i<=20;i++){const X=960+i*u;if(X>560&&X<1400)line(g,[[X,985],[X,150]],'#5a7099',1,.2)}for(let i=0;985-i*u>=150;i++)line(g,[[560,985-i*u],[1400,985-i*u]],'#5a7099',1,.2);g.restore();
 const A0=1-.72*pl;line(g,[S(0,0),S(10,0)],BEN,7,A0);line(g,[S(0,0),S(5,4),S(10,0)],ADA,7,A0);
 for(let i=1;i<=10;i++)dot(g,...S(i,0),8,BEN,pl?(q*.6>=i-.01?1:A0):1,3);for(let i=1;i<=6;i++)dot(g,...S(i*G8,ax(i*G8)),8,ADA,pl?(ageC(q)>=i-.01?1:A0):1,3);
 // the second ship, which never turns
 const gh=PE(t,k_('b_ghost')-.1,k_('b_ghost')+.5);
 if(pl>0){const E1=adaC(q),B1=[q*.6,0];line(g,[S(0,0),S(...B1)],BEN,8,pl);line(g,q>3?[S(0,0),S(5,4),S(...E1)]:[S(0,0),S(...E1)],ADA,8,pl);
  if(q>3){const Z=S(q*G8,.8*q*G8);dash([S(5,4),Z],ADA,5,.8*gh);g.save();g.globalAlpha=gh;g.fillStyle=ADA;g.beginPath();g.moveTo(Z[0],Z[1]-22);g.lineTo(Z[0]+13,Z[1]+12);g.lineTo(Z[0]-13,Z[1]+12);g.fill();g.restore();['a second','ship that','never turns'].forEach((s0,i)=>txt(x,s0,Z[0]+26,640+i*36,{size:28,font:'Fr',color:ADA,align:'left',a:gh}))}
  const a=S(...E1),b=S(...B1);if(q>.05)line(g,[[b[0],b[1]],[a[0],a[1]]],INK,2,.55*pl);dot(g,...b,13,BEN,pl,4);dot(g,...a,13,ADA,pl,4);
  txt(x,'the same moment, on this map',b[0]-34,b[1]+10,{size:28,color:INK,align:'right',a:win(t,k_('a_3y')+3,X3-.05,.35)})}
 const w=t-X3-.35;if(w>0)for(let i=0;i<2;i++)ring(g,...S(5,4),14+w*(110-i*40),ADA,5,cl(1-w/1.3));
 const sp=PE(t,k_('b_976')+.4,k_('b_976')+1),bs=PE(t,k_('a_move')+.9,k_('a_move')+1.5),Bm=S(5,0),Am=S(7.5,2);txt(x,'Ben: 80% of light speed',Bm[0]-34,Bm[1]+20,{size:32,font:'Fr',color:BEN,align:'right',a:bs});txt(x,'Ada: 97.6%',Am[0]+34,Am[1]-6,{size:32,font:'Fr',color:ADA,align:'left',a:sp});
 const T=(str,A,B,c)=>txt(x,str,960,100,{size:48,font:'Fr',color:c,a:win(t,A,B,.35)});T('Map 1: Ben’s. On it, he stands still.',s('x1')+.1,s('x2')+.3,BEN);T('Map 2: coasts along with Ada’s ship',s('x2')+.35,k_('b_not')+.05,ADA);T('Ada turns. Map 2 keeps coasting.',k_('b_not')+.05,s('n1')+2,ADA);
 const n=PE(t,k_('b_137')-.2,k_('b_137')+.4);
const k=PE(t,k_('a_18')-.1,k_('a_18')+.4),k3y=PE(t,k_('a_3y')+2.4,k_('a_3y')+3),kb=PE(t,k_('b_b')-.1,k_('b_b')+.4),ka=PE(t,k_('b_a')-.1,k_('b_a')+.4);
 ageBox(250,'ben',BEN,q*.6,bx,t,[['3 × 0.6 = 1.8',k],['13.7 × 0.6 = +8.2',kb],['1.8 + 8.2 = 10',PE(t,k_('b_sb')-.1,k_('b_sb')+.4)]]);ageBox(1665,'ada',ADA,ageC(q),bx,t,[['2.4 ÷ 0.8 = 3',k3y],['13.7 × 0.22 = +3',ka],['3 + 3 = 6',PE(t,k_('b_sa')-.1,k_('b_sa')+.4)]]);
 // the star comes to her: it starts 4 x 0.6 = 2.4 light-years away and arrives in her year 3
 const sa=win(t,k_('a_move')+.2,k_('b_ghost'),.4),at2=(X,T)=>S(G8*(T+.8*X),G8*(X+.8*T)),stX=2.4-.8*Math.min(q,3);if(sa>0){const p=at2(stX,Math.min(q,3)),p0=at2(2.4,0),o=at2(0,0);line(g,[p0,p],'#ffd27a',3,.55*sa);dot(g,...p,12,'#ffd27a',sa,5);txt(x,'the star',Math.max(p0[0],p[0]+40)+18,p[1]-10,{size:26,color:'#ffd27a',align:'left',a:sa*(1-PE(t,k_('a_3y')+2,k_('a_3y')+2.8))});
  const bk=win(t,k_('a_short')+1.8,k_('a_ben'),.4);line(g,[[o[0],o[1]+16],[o[0],o[1]+28],[p0[0],p0[1]+28],[p0[0],p0[1]+16]],'#ffd27a',3,bk);txt(x,'4 × 0.6 = 2.4 light-years',p0[0]+24,p0[1]+30,{size:30,font:'Fr',color:'#ffd27a',align:'left',a:bk})}
 const fr=win(t,k_('a_fair')+.2,k_('a_seen')-.1,.4),sn=win(t,k_('a_seen'),X3-.1,.4);txt(x,'On Ben’s map: her 3 is his 5.      On Ada’s map: her 3 is his 1.8.      Same rule, both ways: 60%.',960,1050,{size:30,color:INK,a:fr});txt(x,'Worked out, not seen. So far she has seen only his first birthday.',960,1050,{size:30,color:INK,a:sn});
 txt(x,'time on this map  ↑      map speed: '+Math.round(v*100)+'% of light speed',960,1050,{size:26,color:DIM,a:PE(t,s('x2')+.3,s('x2')+.9)*(1-n)*(1-fr)*(1-sn)*(1-win(t,k_('a_short')+1.8,k_('a_ben'),.4))*(1-win(t,k_('b_add')+.1,k_('b_137')+1,.4))});
 txt(x,'Ben’s head start 2.4  ÷  (her speed 0.9756 − his 0.8)  =  13.7 years',960,1050,{size:30,color:INK,a:n});
 // her speed on this map, and her clock rate from the same triangle as before
 const v0=win(t,k_('b_add')+.2,k_('b_gap')-.1,.4),v1=PE(t,k_('b_not2')-.1,k_('b_not2')+.4),v2=PE(t,k_('b_976')-.1,k_('b_976')+.4),tz=win(t,k_('b_tri')+.1,s('n1')-.6,.5);
 txt(x,'Ben 0.8,  and she adds another 0.8:  not 1.6',1190,205,{size:30,color:DIM,a:v0*PE(t,k_('b_add')+1.6,k_('b_add')+2.2)*(1-v2)});txt(x,'near light speed, speeds don’t simply add',1190,255,{size:30,color:INK,a:v0*v1*(1-v2)});
 txt(x,'(0.8 + 0.8)  ÷  (1 + 0.8 × 0.8)  =  0.9756',1190,210,{size:38,font:'Fr',color:ADA,a:v0*v2});txt(x,'the rule for adding speeds: 97.6%',1190,258,{size:26,color:DIM,a:v0*v2});txt(x,'Ben’s head start when she turned: 3 years × 0.8 = 2.4 light-years',960,1050,{size:30,color:INK,a:win(t,k_('b_gap'),k_('b_137')-.3,.4)});
 if(tz>0){const X=455,Y=880,q=370,k1=PE(t,k_('b_tri')+.2,k_('b_tri')+1.2),k2=PE(t,k_('b_tri')+1,k_('b_tri')+1.8),k3=PE(t,s('x3',S3+1)-.1,s('x3',S3+1)+.6),bx=X+q*.9756,h=q*.2195;line(g,[[X,Y],[lerp(X,bx,k1),lerp(Y,Y-h,k1)]],'#ffe3a0',6,tz*k1);line(g,[[X,Y],[lerp(X,bx,k2),Y]],INK,5,.75*tz*k2);line(g,[[bx,Y],[bx,Y-h*k3]],ADA,7,tz*k3);
  txt(x,'light 1',X+q*.42,Y-h*.42-22,{size:26,color:'#ffe3a0',a:tz*k1});txt(x,'Ada 0.9756',X+q*.5,Y+34,{size:26,color:INK,a:tz*k2});txt(x,'√(1² − 0.9756²) = 0.22',X+q*.5,Y+78,{size:32,font:'Fr',color:ADA,a:tz*k3})}}
add(s('x2')+.7,'whoosh',.5);for(const v of[1,2,3])add(v==1?kC[1][0]:lerp(kC[2][0],kC[3][0],(v-1)/2),'tick',v%2);add(k_('b_turn')+.4,'turn',.7);add(k_('b_a')+1.2,'chime',.6);

// Map 3: always with Ada. Two maps, joined at the turn. Left: what her "now" does on Ben's map
// Why "now" differs: one flash starts two clocks, on Ben's map and on the map that moves with Ada (outbound).
// On hers the clocks are 4 x 0.6 = 2.4 light-years apart, move left at 0.8c and tick at 0.6. Light from the middle reaches
// the star's clock at 1.2/1.8 and Ben's at 1.2/0.2 = 6 years; by then the star's clock shows 0.6 x (6 - 2/3) = 3.2.
// Ada stands where she and Ben part. The star's clock reaches her at 9, three of her years later, reading 0.6 x (9 - 2/3) = 5; Ben's then reads 0.6 x 3 = 1.8.
const N1=1.2/1.8,kN=[[k_('o_in')-1.2,0],[k_('o_in')+1.6,N1],[k_('o_out')+.6,1.6],[k_('o_32')+1.6,6],[k_('q_run')+.5,6],[k_('q_arr')+2.4,9]];
// the same flash once more, slowly: two races, and the head start they give the star's clock
function why(t,a){const o=a*win(t,k_('o_why')-.1,k_('o_rule')+.1,.5);if(o<=0)return;const C='#ffe9a0',X0=1190;
 txt(x,'half of 2.4 light-years: 1.2 each way',X0-20,226,{size:28,color:DIM,align:'left',a:o*PE(t,k_('o_why')+1.4,k_('o_why')+2)});
 const mini=(X,Y,c,v,al)=>dial(g,X,Y,34,v/12,c,al);
 const row=(Y,mk_,D,u,sg,col,str,str2)=>{const al=o*PE(t,k_(mk_)-.2,k_(mk_)+.3);if(al<=0)return;const T=D*P(t,k_(mk_)+.6,k_(mk_)+4.2),x0=sg>0?X0:X0+(6+.12)*u,hit=T>=D-1e-6;
  // sg>0: light goes right, the star's clock comes left to meet it. sg<0: light goes left, Ben's clock flees left.
  const lx=x0+sg*T*u,cx=x0+sg*1.2*u-.8*T*u;line(g,[[x0,Y],[lx,Y]],C,6,.55*al);dot(g,x0,Y,6,C,al,2);mini(cx,Y,col,0,al);dot(g,lx,Y,11,C,al,5);if(!hit){line(g,[[cx+24,Y+52],[cx-24,Y+52]],INK,3.5,.8*al);line(g,[[cx-12,Y+42],[cx-24,Y+52],[cx-12,Y+62]],INK,3.5,.8*al)}
  txt(x,sg>0?'the star’s clock':'Ben’s clock',Math.max(cx,X0+44),Y-50,{size:24,color:col,a:al});const e=PE(t,k_(mk_)+4.2,k_(mk_)+4.8);if(hit)ring(g,cx,Y,40+4*Math.sin(t*5),col,3,al);txt(x,str,X0-20,Y+104,{size:26,color:INK,align:'left',a:al});txt(x,str2,X0-20,Y+152,{size:38,font:'Fr',color:col,align:'left',a:al*e})};
 row(330,'o_w1',N1,400,1,INK,'gap closes by 1 + 0.8 = 1.8 light-years a year','1.2 ÷ 1.8 = 0.67 years');
 row(580,'o_w2',6,98,-1,BEN,'gap closes by 1 − 0.8 = 0.2 light-years a year','1.2 ÷ 0.2 = 6 years');
 ['The flash is 6 years early here, 2 on Ben’s map.','Both are right: each map keeps its own time.'].forEach((q,i)=>txt(x,q,X0-20,772+i*31,{size:24,color:C,align:'left',a:o*PE(t,k_('o_w2')+4.7,k_('o_w2')+5.2)}));
 txt(x,'head start:  6 − 0.67 = 5.33 years',X0-20,862,{size:38,font:'Fr',align:'left',a:o*PE(t,k_('o_w3')-.1,k_('o_w3')+.4)});txt(x,'5.33 × 0.6 = 3.2',X0-20,938,{size:60,font:'Fr',align:'left',a:o*PE(t,k_('o_w4')+1,k_('o_w4')+1.5)});
 txt(x,'The two races use different scales.',1850,1050,{size:22,color:DIM,align:'right',a:o*PE(t,k_('o_w2'),k_('o_w2')+.5)})}
function nowS(t){back(t,.85);const Y=430,r=108,f1=k_('n_same')-.2,F1=k_('n_zero')+3.4-f1,sw=PE(t,k_('o_map')-.3,k_('o_map')+.4),a1=PE(t,k_('n_back')-.2,k_('n_back')+.4),a2=1-PE(t,k_('n_back')-.5,k_('n_back')-.1);
 const ck=(X,c,v,nm,a)=>{if(a<=0)return;dial(g,X,Y,r,v/12,c,a);txt(x,yrs(v),X,Y+r+70,{size:58,font:'Fr',color:c,a});txt(x,nm,X,Y-r-24,{size:30,color:c,a})};
 const pulse=(X0,X1,a)=>{if(a<=0)return;const d=Math.sign(X1-X0)*Math.min(90,Math.abs(X1-X0));line(g,[[X1-d,Y],[X1,Y]],'#fff3c8',9,.6*a);dot(g,X1,Y,13,'#ffe9a0',a,5)};
 const eq=(str,sub,X,y,a,c=INK)=>{txt(x,str,X,y,{size:54,font:'Fr',color:c,a});txt(x,sub,X,y+46,{size:27,color:DIM,a})};
 txt(x,'Map 3: always with Ada',960,470,{size:72,font:'Fr',color:ADA,a:a2*PE(t,s('n1')+.2,s('n1')+.8)});txt(x,'A new map means a new “now”.',960,570,{size:44,font:'Fr',a:a2*PE(t,s('n1',2)-.1,s('n1',2)+.5)});
 if(sw<1&&a1>0){const a=a1*(1-sw),A=420,B=1500,k=cl((t-f1)/F1),v=5*P(t,k_('n_zero')+3.6,k_('n_five')+2.6),b2=PE(t,k_('n_clock')+.3,k_('n_clock')+.9),d4=PE(t,k_('n_four')+1.2,k_('n_four')+1.8),dl=PE(t,k_('n_far'),k_('n_far')+.6);
  txt(x,'Ben’s map: both clocks stand still',960,120,{size:48,font:'Fr',color:BEN,a});line(g,[[A+r,Y],[B-r,Y]],DIM,2,.35*a*b2);ck(A,BEN,v,'Ben’s clock',a);ck(B,INK,v,'the star’s clock',a*b2);
  line(g,[[A,Y+240],[lerp(A,B,dl),Y+240]],DIM,3,.8*a*dl);for(const X of[A,B])line(g,[[X,Y+226],[X,Y+254]],DIM,3,.8*a*(X==A?dl:PE(dl,.9,1)));
  eq('4 light-years','the trip we chose at the start, measured on Ben’s map',960,Y+316,a*d4*(1-PE(t,k_('n_flash')-.2,k_('n_flash')+.3)));
  // the clocks start as she leaves, and both read 5 when she reaches the star
  const ov=win(t,k_('n_zero')-.2,1e9,.4),rn=win(t,f1-.2,k_('n_zero')-.3,.4);txt(x,'2 light-years each way, so the flash goes off 2 years before Ada leaves',960,Y+330,{size:30,color:DIM,a:a*rn});
  if(ov>0){const gx=lerp(A,B,v/5);dot(g,gx,Y+240,13,ADA,a*ov,5);txt(x,v>0?'Ada '+yrs(.6*v):'Ada leaves',gx,Y+296,{size:32,font:'Fr',color:ADA,a:a*ov});
   txt(x,v>=5-1e-6?'She arrives: both clocks say 5':v>0?'':'Both start at 0, just as Ada leaves',960,980,{size:42,font:'Fr',a:a*ov})}
  if(t<f1)ring(g,960,Y,16+3*Math.sin(t*6),'#ffe9a0',3,.8*a*PE(t,k_('n_flash')+.6,k_('n_flash')+1.2));else if(k<1){pulse(960,960-540*k,a);pulse(960,960+540*k,a)}
  txt(x,'Same distance each way: they start together.',960,980,{size:42,font:'Fr',a:a*win(t,k_('n_same')+.2,k_('n_zero')-.2,.4)})}
 if(sw>0){const a=sw,q=seg(t,kN),u=165,M=1554,A=M-1.2*u-.8*q*u,B=A+2.4*u,XA=M-6*u,on=PE(q,5.8,6),n=Math.max(0,q-6),c9=PE(t,k_('q_ag')-.2,k_('q_ag')+.4),bv=.6*n;
  txt(x,'Ada’s outbound map (the same as Map 2)',960,90,{size:46,font:'Fr',color:ADA,a});txt(x,'She stands still. Both clocks move left at 80% of light speed.',960,140,{size:28,color:DIM,a});line(g,[[A+r,Y],[B-r,Y]],DIM,2,.35*a);
  dash([[XA,240],[XA,770]],ADA,2.5,.45*a);
  if(q<=0)ring(g,M,Y,16,'#ffe9a0',3,.8*a);
  ck(A,BEN,bv,'Ben’s clock',a);ck(B,INK,.6*Math.max(0,q-N1),'the star’s clock',a);
  if(q>0&&q<6)pulse(M,M-q*u,a);if(q>0&&q<N1)pulse(M,M+q*u,a); // a clock starts when the light reaches its centre
  if(q<9)for(const X of[A,B])arrow(X,Y+r+112,a);
  txt(x,'starts early',B,Y+r+160,{size:30,color:INK,a:a*PE(t,k_('o_in')+1.7,k_('o_in')+2.2)*(1-PE(t,k_('o_32')+1.1,k_('o_32')+1.6))});txt(x,'starts late, as they part',A+130,Y+r+160,{size:30,color:BEN,a:a*PE(t,k_('o_32')+1.7,k_('o_32')+2.2)*(1-PE(t,k_('o_rule')-.3,k_('o_rule')+.2))});
  g.save();g.globalAlpha=a*(.3+.7*on);bust(g,'ada',XA,860,220,{age:n,look:q>8?.6:-1,blink:(t%3.4)<.11?1:0});g.restore();txt(x,'Ada '+yrs(n),XA,1022,{size:40,font:'Fr',color:ADA,a:a*on});txt(x,'Ada’s place on this map',XA,1016,{size:26,color:DIM,a:a*(1-on)});
  why(t,a);
  const w1=win(t,k_('o_eq')-.2,k_('q_18')-.1,.4),X=1330;txt(x,'0.8 × 4 = 3.2 years',X,830,{size:54,font:'Fr',a:a*w1});txt(x,'her speed × the distance on Ben’s map: always the same answer',X,876,{size:27,color:DIM,a:a*win(t,k_('o_rule')+1.2,k_('q_18')-.1,.4)});
  const w2=win(t,k_('q_18'),k_('q_far')+.2,.4);eq('3.2 + 3 × 0.6 = 5','the star’s clock, right beside Ada',X,830,a*w2);txt(x,'Same place, same moment: every map agrees on this 5.',X,950,{size:32,font:'Fr',color:INK,a:a*c9*w2});
  ring(g,B,Y,r+16+4*Math.sin(t*5),ADA,5,a*c9*(1-PE(t,k_('q_far')-.2,k_('q_far')+.3)));ring(g,A,Y,r+16+4*Math.sin(t*5),BEN,5,a*PE(t,k_('q_far'),k_('q_far')+.5));
  eq('5 − 3.2 = 1.8','Ben’s clock “now”, on her outbound map',X,830,a*PE(t,k_('q_b')-.1,k_('q_b')+.4),BEN)}}
const arrow=(X,y,a)=>{line(g,[[X+46,y],[X-46,y]],DIM,4,a);line(g,[[X-28,y-14],[X-46,y],[X-28,y+14]],DIM,4,a)};
add(k_('n_same')-.2,'flash',.5);for(const i of[0,1])add(k_('n_zero')+3.4,'tick',i);add(k_('n_five')+2.6,'chime',.5);add(k_('n_four')+1.4,'chime',.4);add(kN[0][0],'flash',.5);add(kN[1][0],'tick',1);add(kN[3][0],'tick',0);for(const z of['o_w1','o_w2']){add(k_(z)+.6,'whoosh',.3);add(k_(z)+4.2,'tick',0)}add(k_('o_w4')+1,'chime',.5);add(k_('o_eq')+.1,'chime',.4);add(k_('q_5')+.2,'chime',.5);add(k_('q_b')+.2,'chime',.5);
const kS=[[k_('y_line')-.2,0],[k_('y_18')+1.6,3]];
function stay(t){back(t,.85);const n=seg(t,kS),f=PE(t,k_('y_flip')-.1,k_('y_flip')+1.3),out_=n<3||t<k_('y_flip')-.1,home=false,
  ben=home?8.2+.6*(n-3):n<3?.6*n:lerp(1.8,8.2,f),TA=n<=3&&!home?n*G8:5+(n-3)*G8,XA=ax(TA),a0=PE(t,s('x4')-.2,s('x4')+.4);
 // left panel
 const LX=250,LY=930,u=70,L=(T,X)=>[LX+X*u,LY-T*u];
 line(g,[L(0,0),L(10,0)],BEN,5,.4);line(g,[L(0,0),L(5,4),L(10,0)],ADA,5,.4);line(g,[L(0,0),L(TA,XA)].toSpliced(1,0,...(TA>5?[L(5,4)]:[])),ADA,7);
 // years her "now" has covered: coasting (solid) and skipped at the turn (pale)
 line(g,[L(0,0),L(Math.min(ben,1.8),0)],BEN,9);if(f>0)line(g,[L(1.8,0),L(Math.min(ben,8.2),0)],'#ffffff',9,.55);if(home)line(g,[L(8.2,0),L(ben,0)],BEN,9);
 for(let i=1;i<=10;i++)dot(g,...L(i,0),7,BEN,ben>=i-.01?1:.5,3);for(let i=1;i<=6;i++)dot(g,...L(i*G8,ax(i*G8)),7,ADA,n>=i-.01?1:.5,3);
 const NA=L(TA,XA),NB=L(ben,0),pu=1+.8*win(t,k_('y_now'),k_('y_now')+1.6,.4)*Math.abs(Math.sin((t-k_('y_now'))*5));line(g,[NB,NA],INK,3.5*pu,.9);dot(g,...NB,13,BEN,1,4);dot(g,...NA,13,ADA,1,4);
 txt(x,'Ben '+yrs(ben),LX-34,NB[1]+12,{size:38,font:'Fr',color:BEN,align:'right',a:a0});txt(x,'Ada '+yrs(n),Math.max(NA[0]+30,LX+100),NA[1]+14,{size:38,font:'Fr',color:ADA,align:'left',a:a0});
 txt(x,'white line, slanted: Ada’s “now”',LX+140,992,{size:28,color:INK,a:PE(t,k_('y_line')-.1,k_('y_line')+.5)});txt(x,'drawn on Ben’s map',LX+140,118,{size:28,color:DIM,a:a0});
 // right panel
 const RX=1080,uu=106,gp=60*PE(t,k_('y_flip')-.1,k_('y_flip')+.7),R=(T,X,h)=>[RX+X*uu,LY-T*uu-(h?gp:0)],up=PE(t,k_('y_flip')-.1,k_('y_flip')+.7);
 txt(x,'white line, level here: the same “now”',RX-60,992,{size:28,color:INK,a:PE(t,k_('y_line')-.1,k_('y_line')+.5)});txt(x,'Ada’s own map',RX-90,172,{size:28,color:DIM,a:a0});
 const n1=Math.min(n,3),n2=home?n:3;line(g,[R(0,0),R(n1,0)],ADA,7);line(g,[R(0,0),R(n1,-.8*n1)],BEN,7);
 if(up>0){line(g,[R(3,0,1),R(6,0,1)],ADA,5,.35*up);line(g,[R(3,-2.4,1),R(6,0,1)],BEN,5,.35*up);line(g,[R(3,0,1),R(n2,0,1)],ADA,7,up);line(g,[R(3,-2.4,1),R(n2,-.8*(6-n2),1)],BEN,7,up);for(const h of[0,1])dash([R(3,-2.7,h),R(3,.35,h)],INK,2.5,.75*up);
  txt(x,'outbound map',RX+34,R(1.4,0)[1],{size:26,color:DIM,align:'left',a:up});txt(x,'homebound map',RX+34,R(4.5,0,1)[1],{size:26,color:DIM,align:'left',a:up});txt(x,'8.2',R(3,-2.4,1)[0]-24,R(3,0,1)[1]-12,{size:34,font:'Fr',color:BEN,align:'right',a:up*PE(t,k_('y_flip')+.9,k_('y_flip')+1.3)});txt(x,'1.8',R(3,-2.4)[0]-24,R(3,0)[1]+38,{size:34,font:'Fr',color:BEN,align:'right',a:up})}
 for(let i=1;i<=6;i++)if(n>=i-.01)dot(g,...R(i,0,i>3),8,ADA,1,3);if(n1>=G8)dot(g,...R(G8,-.8*G8),9,BEN,1,3);for(const T of[6-G8,6])if(home&&n>=T-.01)dot(g,...R(T,-.8*(6-T),1),9,BEN,1,3);
 const top=home||f>.5,pn=top?n2:n1;dot(g,...R(pn,0,top),13,ADA,1,4);dot(g,...R(pn,-.8*(top?6-pn:pn),top),13,BEN,1,4);line(g,[R(pn,0,top),R(pn,-.8*(top?6-pn:pn),top)],INK,3.5*pu,.7);
 // working
 const K=(str,sub,y,c,z)=>{txt(x,str,1440,y,{size:44,font:'Fr',color:c,align:'left',a:z});txt(x,sub,1440,y+40,{size:26,color:DIM,align:'left',a:z})},at=(id,i,o=0)=>PE(t,s(id,i)+o,s(id,i)+o+.5);
 K('0.8 × 4 = 3.2','the gap between the clocks',215,INK,PE(t,k_('y_18')+1.7,k_('y_18')+2.2));K('5 − 3.2 = 1.8','Ben, just before the turn',340,BEN,PE(t,k_('y_18')+2.4,k_('y_18')+2.9));K('5 + 3.2 = 8.2','Ben, just after the turn: +6.4',465,BEN,PE(t,k_('y_82')-.1,k_('y_82')+.4));
 // why the gap flips: on her homebound map both clocks move right, so Ben's is the one that meets the flash
 {const o=PE(t,k_('y_flip')+.2,k_('y_flip')+.7)*(1-PE(t,k_('y_noth')-.3,k_('y_noth')+.2));if(o>0){const Y=650,X=1560,u=90,T=N1*P(t,k_('y_flip')+1,k_('y_flip')+4),bx=X+(.8*T-1.2)*u,sx=X+(.8*T+1.2)*u,C='#ffe9a0';
  for(const[cx,c,nm]of[[bx,BEN,'Ben’s'],[sx,INK,'the star’s']]){dial(g,cx,Y,32,0,c,o);txt(x,nm,cx,Y-46,{size:24,color:c,a:o});line(g,[[cx-24,Y+50],[cx+24,Y+50]],INK,3.5,.8*o);line(g,[[cx+12,Y+40],[cx+24,Y+50],[cx+12,Y+60]],INK,3.5,.8*o)}
  line(g,[[X-T*u,Y],[X+T*u,Y]],C,5,.5*o);dot(g,X-T*u,Y,9,C,o,4);dot(g,X+T*u,Y,9,C,o,4);if(T>=N1-1e-6)ring(g,bx,Y,38+4*Math.sin(t*5),BEN,3,o);
  [['On her homebound map,',745,24,DIM],['both clocks move right.',777,24,DIM],['Now Ben’s clock runs into',828,28,INK],['the flash, so his starts',866,28,INK],['early, by the same 3.2.',904,28,INK]].forEach(([q,y,z,c])=>txt(x,q,1440,y,{size:z,color:c,align:'left',a:o}))}}
 // how far her "now" is off from Ben's year 5
 const o0=PE(t,k_('y_18')+1.4,k_('y_18')+1.9),o1=PE(t,k_('y_18')+1.6,k_('y_18')+2.2),o2=PE(t,k_('y_flip')+1.1,k_('y_flip')+1.6),o3=1,br=(A,B,lab,a)=>{const X=LX-24,p=L(A,0)[1],q=L(B,0)[1];line(g,[[X+10,p],[X,p],[X,q],[X+10,q]],INK,3,.85*a);txt(x,lab,X-16,(p+q)/2+12,{size:34,font:'Fr',color:INK,align:'right',a})};
 const pt=(T,X)=>L(T,X),ga=PE(t,k_('y_jump')-.2,k_('y_jump')+.4)*o3;if(ga>0){g.save();g.globalAlpha=.17*ga;g.fillStyle=INK;g.beginPath();g.moveTo(...pt(5,4));g.lineTo(...pt(1.8,0));g.lineTo(...pt(8.2,0));g.fill();g.restore();txt(x,'6.4 years',L(5,1.45)[0],L(5,0)[1]+42,{size:34,font:'Fr',a:ga})}
 dash([L(0,4),L(10,4)],INK,2,.3*a0*o3);txt(x,'the star',L(0,4)[0]+16,L(1,0)[1],{size:26,color:DIM,align:'left',a:a0*o3});line(g,[L(10.5,0),L(10.5,4)],DIM,2.5,.8*a0*o3);txt(x,'4 light-years',L(0,2)[0],L(10.68,0)[1],{size:26,color:DIM,a:a0*o3});
 txt(x,'star’s clock: 5',L(5,4)[0]+30,L(5,0)[1]+58,{size:28,color:INK,align:'left',a:o0*(1-up)});dash([L(5,0),L(5,4)],BEN,3,.8*o1*o3);txt(x,'year 5',L(5,1.7)[0],L(5,0)[1]-14,{size:26,color:BEN,a:o1*o3});br(5,1.8,'3.2',o1*o3);br(8.2,5,'3.2',o2*o3);
 txt(x,'Map 3: always with Ada',960,100,{size:48,font:'Fr',color:ADA,a:a0*(1-PE(t,k_('y_noth')-.5,k_('y_noth')-.1))});txt(x,'Ben didn’t jump 6.4 years. Her “now” did.',1130,100,{size:48,font:'Fr',a:PE(t,k_('y_noth')-.1,k_('y_noth')+.4)});
 txt(x,'Worked out, not seen: in her telescope, Ben is still at 1.',960,1056,{size:26,color:DIM,a:win(t,k_('y_18')+2,k_('y_jump')+1.4,.4)});txt(x,'Instant turn. A gentler one would sweep through those years gradually.',960,1056,{size:26,color:DIM,a:PE(t,k_('y_jump')+1.4,k_('y_jump')+1.9)})}
add(k_('y_flip')-.05,'whoosh',.9);add(k_('y_flip')+1.2,'thud',.6);
// The same trip, seen twice: Ben on Ada's map ("now"), and Ben in her telescope (old light). n = Ada's own years.
const kV=[[k_('w_go')-.2,0],[k_('w_turn')+1.2,3],[k_('z_go')+.6,3],[k_('z_sum')-.4,6]],tJ=k_('w_still')+1.2;
function views(t){back(t,.85);const V0=t<s('v2')?s('v1'):s('v3'),n=seg(t,kV),J=PE(t,tJ,tJ+.35),mapB=n<=3?.6*n+6.4*J:8.2+.6*(n-3),see=n<=3?n/3:1+3*(n-3),a=PE(t,V0-.2,V0+.3),A=480,B=1440,c=960,Y=400;
 txt(x,'On her map, right now',A,120,{size:46,font:'Fr',color:BEN,a});txt(x,'In her telescope',B,120,{size:46,font:'Fr',color:INK,a});txt(x,'left Ben in year 1, reaches the star in year 5',B,884,{size:28,color:INK,a:win(t,k_('w_one')+.2,k_('w_still')+1,.4)});
 g.save();g.globalAlpha=a;bust(g,'ben',A,Y,470,{age:mapB,look:1,blink:(t%3.4)<.11?1:0});g.restore();scope(B,Y,225,'ben',see,a,t);
 for(const[X,v,q]of[[A,mapB,J>0&&J<1],[B,see,0]]){txt(x,yrs(v),X,770,{size:130,font:'Fr',w:300,color:q?INK:BEN,a});txt(x,'years for Ben',X,820,{size:28,color:DIM,a})}
 const w=t-tJ;if(w>0&&w<1.2)ring(g,A,Y,200+w*150,INK,5,.8*(1-w/1.2));
 const h=PE(t,tJ+.3,tJ+.8)*(1-PE(t,k_('z_go')+.3,k_('z_go')+.8));txt(x,'jumps 1.8 → 8.2',A,880,{size:38,font:'Fr',color:INK,a:h});txt(x,'no jump: still 1',B,880,{size:38,font:'Fr',color:INK,a:h});
 const z=PE(t,k_('z_sum')-.1,k_('z_sum')+.4);txt(x,'1.8 + 6.4 + 1.8 = 10',A,880,{size:42,font:'Fr',color:BEN,a:z});txt(x,'1 + 0 + 9 = 10',B,880,{size:42,font:'Fr',color:BEN,a:z});txt(x,'out  ·  turn  ·  home',A,922,{size:26,color:DIM,a:z});txt(x,'out  ·  turn  ·  home',B,922,{size:26,color:DIM,a:z});
 // Ada's own clock
 g.save();g.globalAlpha=a;bust(g,'ada',c,470,250,{age:n,look:-1,blink:((t+1)%3.7)<.11?1:0});g.restore();txt(x,'Ada '+yrs(n),c,650,{size:46,font:'Fr',color:ADA,a});
 const P0=q=>[lerp(560,1360,q/6),1006];line(g,[P0(0),P0(6)],ADA,4,.3*a);line(g,[P0(0),P0(n)],ADA,7,a);for(let i=0;i<=6;i++)dot(g,...P0(i),6,ADA,(n>=i-.01?1:.4)*a,3);dot(g,...P0(n),12,ADA,a,4);txt(x,'turn',P0(3)[0],1048,{size:26,color:INK,a});txt(x,'goodbye',P0(0)[0],1048,{size:26,color:DIM,a});txt(x,'reunion',P0(6)[0],1048,{size:26,color:DIM,a});txt(x,'Real light would also change color.',1440,966,{size:24,color:DIM,a})}
add(tJ,'whoosh',.8);add(tJ+.3,'thud',.5);for(let i=2;i<=10;i++)add(lerp(kV[2][0],kV[3][0],(i-1)/9),'tick',i%2);add(k_('z_ten'),'chime',.7);
// How long the light was on its way, on each of her two maps. d = 2.4/1.8 = 4/3 and 2.4/0.2 = 12 years; Ada stays put, light moves at 1, Ben at 0.8.
function lightTrip(t){back(t,.85);const XA=1500,a=PE(t,s('v2')-.1,s('v2')+.5),Lb='#ffe9a0';txt(x,'One picture of Ben, two maps',960,96,{size:50,font:'Fr',a});
 g.save();g.globalAlpha=a;bust(g,'ada',1690,540,300,{age:3,look:-1,blink:(t%3.4)<.11?1:0});g.restore();txt(x,'Ada 3, at the turn',1690,740,{size:32,font:'Fr',color:ADA,a});dash([[XA,170],[XA,960]],ADA,2.5,.5*a);
 const row=(Y,nm,u,d,sg,ka,k0,k1,q1,q2,str1,str2,str3)=>{const o=a*PE(t,ka-.3,ka+.3);const T=d*P(t,k0,k1),b0=d,bn=d+sg*.8*T,X=v=>XA-v*u,z=PE(t,k_('r_24')+.2,k_('r_24')+.8);txt(x,nm,80,Y-150,{size:36,font:'Fr',color:ADA,align:'left',a:o});if(o<=0)return;
  line(g,[[X(Math.max(d,2.4)),Y+70],[XA,Y+70]],DIM,2,.35*o);const live=t>=k0-.6,bx=live?bn:2.4,ag=live?1+.6*T:sg>0?1.8:8.2;
  if(live){dot(g,X(b0),Y+70,7,Lb,o,3);txt(x,'light leaves',X(b0),Y+108,{size:24,color:DIM,a:o*(sg<0?1:1-PE(t,k1-.3,k1))});if(T>0)line(g,[[X(b0),Y],[X(b0-T),Y]],Lb,6,.55*o);dot(g,X(b0-T),Y,14,Lb,o,5);
   if(T>=0){g.save();g.globalAlpha=o;bust(g,'ben',X(bx),Y,150,{age:ag,look:1});g.restore();txt(x,'Ben '+yrs(ag),X(bx),Y-88,{size:32,font:'Fr',color:BEN,a:o})}
   txt(x,'light on its way: '+(T>=d-1e-6&&sg>0?'1.33':yrs(T))+' years',XA-24,Y-150,{size:30,color:Lb,align:'right',a:o})}
  const e2=PE(t,q1-.1,q1+.4),e3=PE(t,q2-.1,q2+.4),g2=PE(t,k0+1.2,k0+1.8);txt(x,str1,80,Y+170,{size:30,color:INK,align:'left',a:o*g2});txt(x,str2,80,Y+222,{size:40,font:'Fr',color:Lb,align:'left',a:o*e2});txt(x,str3,820,Y+222,{size:40,font:'Fr',color:BEN,align:'left',a:o*e3});
  if(live&&T>=d-1e-6){const h=o*PE(t,k1,k1+.5);line(g,[[X(2.4),Y+82],[X(2.4),Y+94],[XA,Y+94],[XA,Y+82]],INK,2.5,h*.8);txt(x,'2.4 light-years',(X(2.4)+XA)/2,Y+128,{size:26,color:INK,a:h})}};
 // the question first: one picture, two answers
 {const q0=win(t,s('v2')+.2,k_('r_24')-.15,.4),w=PE(t,k_('r_ask')-.1,k_('r_ask')+.5);if(q0>0){scope(300,500,150,'ben',1,q0,t);txt(x,'the picture she sees: Ben 1',300,730,{size:32,font:'Fr',a:q0});
  [[300,1.8,'on her outbound map',s('v2')+1.6],[720,8.2,'on her homebound map',s('v2')+3]].forEach(([Y,v,nm,t0])=>{const o=q0*PE(t,t0,t0+.6);if(o<=0)return;const p=[490,500+(Y-500)*.28],q=[790,Y];line(g,[p,q],Lb,4,.7*o);dot(g,...q,8,Lb,o,3);g.save();g.globalAlpha=o;bust(g,'ben',940,Y,220,{age:v,look:-1});g.restore();txt(x,'Ben '+v,1070,Y-4,{size:54,font:'Fr',color:BEN,align:'left',a:o});txt(x,nm,1070,Y+40,{size:26,color:DIM,align:'left',a:o});});txt(x,'It depends: how long was the light on its way?',760,920,{size:40,font:'Fr',color:Lb,a:q0*w})}}
 const m0=win(t,k_('r_24')-.1,k_('r_o')-.2,.4);txt(x,'At the turn, on both of her maps:',800,400,{size:36,color:INK,a:m0});txt(x,'4 × 0.6 = 2.4 light-years',800,480,{size:64,font:'Fr',a:m0});txt(x,'from Ada to Ben',800,532,{size:30,color:DIM,a:m0});
 row(330,'Outbound map: Ben moves away from his light',440,4/3,1,k_('r_o'),k_('r_o')+3.2,k_('r_o1')-.4,k_('r_o1'),k_('r_o2'),'gap grows by 1 + 0.8 = 1.8 light-years each year','2.4 ÷ 1.8 = 1.33 years','1 + 1.33 × 0.6 = 1.8');
 row(770,'Homebound map: Ben chases his own light',108,12,-1,k_('r_h'),k_('r_h')+1.6,k_('r_h1')-.4,k_('r_h1'),k_('r_h2'),'gap grows by 1 − 0.8 = 0.2 light-years each year','2.4 ÷ 0.2 = 12 years','1 + 12 × 0.6 = 8.2');
 txt(x,'The two rows use different scales.',1840,1056,{size:22,color:DIM,align:'right',a:a*PE(t,k_('r_h'),k_('r_h')+.6)})}
add(k_('r_o')+3.2,'whoosh',.4);add(k_('r_o1')+.2,'chime',.4);add(k_('r_o2')+2.6,'chime',.5);add(k_('r_h')+1.6,'whoosh',.4);add(k_('r_h1')+.2,'chime',.4);add(k_('r_h2')+2.6,'chime',.5);

// all three, side by side
function three(t){back(t,.85);const Y=800,y1=PE(t,s('x6',1)-.1,s('x6',1)+.5),y2=PE(t,s('x6',2)-.1,s('x6',2)+.4),wB=6+5*y1*(1-y2),aB=1-.55*y2,wA=6+4*y2,aA=1-.6*y1*(1-y2);
 const P0=(p,c,w,a)=>line(g,p,c,w,a),cx=[400,960,1520],nm=['Map 1: Ben’s','Map 2: keeps coasting','Map 3: always with Ada'];
 cx.forEach((X,i)=>{const a=PE(t,s('x6')-.2+i*.3,s('x6')+.3+i*.3);g.save();g.globalAlpha=a;let C;
  if(i==0){const k=46,m=(T,Z)=>[X-92+Z*k,Y-T*k];P0([m(0,0),m(10,0)],BEN,wB,aB);P0([m(0,0),m(5,4),m(10,0)],ADA,wA,aA);C=m(5,4)}
  else if(i==1){const k=27.6,m=(T,Z)=>[X+184+G8*(Z-.8*T)*k,Y-G8*(T-.8*Z)*k];P0([m(0,0),m(10,0)],BEN,wB,aB);P0([m(0,0),m(5,4),m(10,0)],ADA,wA,aA);C=m(5,4)}
  else{const k=70,m=(T,Z,h)=>[X+84+Z*k,Y-T*k-h*40];P0([m(0,0,0),m(3,-2.4,0)],BEN,wB,aB);P0([m(3,-2.4,1),m(6,0,1)],BEN,wB,aB);P0([m(0,0,0),m(3,0,0)],ADA,wA,aA);P0([m(3,0,1),m(6,0,1)],ADA,wA,aA);dash([m(3,-2.8,0),m(3,.4,0)],INK,2.5,.8);dash([m(3,-2.8,1),m(3,.4,1)],INK,2.5,.8);C=[m(3,0,0)[0],m(3,0,0)[1]-20]}
  ring(g,...C,i==2?40:24+4*Math.sin(t*5),ADA,4,y2);g.restore();
  txt(x,nm[i],X,250,{size:40,font:'Fr',color:i?ADA:BEN,a});txt(x,'Ben 10',X-100,900,{size:54,font:'Fr',color:BEN,a});txt(x,'Ada 6',X+110,900,{size:54,font:'Fr',color:ADA,a})});
 txt(x,'Three maps, one answer',960,120,{size:56,font:'Fr',a:PE(t,s('x6')-.1,s('x6')+.4)});txt(x,'Ben coasts from start to finish',960,1000,{size:44,font:'Fr',color:BEN,a:y1*(1-y2)});txt(x,'Ada changes maps at the turn',960,1000,{size:44,font:'Fr',color:ADA,a:y2})}
add(s('x6')+.1,'chime',.6);
// ================= roads
const RD=(()=>{const A=[330,650],B=[1590,650],n=240,a=[],b=[];for(let i=0;i<=n;i++){const u=i/n;a.push([lerp(A[0],B[0],u),650+10*Math.sin(u*6.28)]);b.push([lerp(A[0],B[0],u)+90*Math.sin(u*12.566)*Math.sin(u*3.14),650-430*Math.max(0,Math.sin(u*Math.PI))**1.1+34*Math.sin(u*15.7)*Math.sin(u*3.14)])}const len=p=>{const c=[0];for(let i=1;i<p.length;i++)c.push(c[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));return c};return{A,B,a,b,la:len(a),lb:len(b)}})();
const[rc,rx]=mk(W,H);{const r=rng(21),G=rx.createLinearGradient(0,0,0,H);G.addColorStop(0,'#0c1a22');G.addColorStop(1,'#0a1218');rx.fillStyle=G;rx.fillRect(0,0,W,H);for(let k=0;k<17;k++){rx.strokeStyle='rgba(90,140,130,.13)';rx.lineWidth=1.5;const cx=300+r()*1400,cy=120+r()*850,b=r()*6;for(let q=1;q<6;q++){rx.beginPath();for(let a=0;a<=64;a++){const A=a/64*6.283,R=q*(26+k)*(1+.22*Math.sin(A*2+b)+.12*Math.sin(A*3+b*2));rx[a?'lineTo':'moveTo'](cx+R*1.5*Math.cos(A),cy+R*Math.sin(A))}rx.closePath();rx.stroke()}}for(const c of[RD.A,RD.B])for(let i=0;i<190;i++){const a=r()*6.28,R=r()**1.7*105;rx.fillStyle=`rgba(255,${195+r()*50|0},${120+r()*80|0},${.3+r()*.7})`;rx.fillRect(c[0]+Math.cos(a)*R*1.2,c[1]+Math.sin(a)*R,2+r()*3,2+r()*3)}}
const at=(p,l,k)=>{const d=k*l[l.length-1];let i=1;while(i<l.length-1&&l[i]<d)i++;const f=(d-l[i-1])/(l[i]-l[i-1]);return[lerp(p[i-1][0],p[i][0],f),lerp(p[i-1][1],p[i][1],f),i]};
function odo(v,X,y,c,a){if(a<=0)return;const d=String(Math.floor(v)).padStart(3,'0');for(let i=0;i<3;i++){g.save();g.globalAlpha=a;g.fillStyle='#0a0d14';g.strokeStyle=c;g.lineWidth=3;g.beginPath();g.roundRect(X-108+i*74,y-62,66,88,8);g.fill();g.stroke();g.restore();txt(x,d[i],X-75+i*74,y+8,{size:62,font:'JetBrains Mono',a})}txt(x,'miles',X+136,y+6,{size:32,color:DIM,align:'left',a})}
function road(t){F.drawImage(rc,0,0);const k=PE(t,s('g3')+.1,s('g3')+1.6),d=P(t,s('g3',1)-.2,s('g3',1)+2.6);const r=(p,l,c,z)=>{const n=Math.max(2,Math.floor(p.length*z)),q=p.slice(0,n);line(g,q,'#2c3642',26);line(g,q,c,4,.55);const e=E(d),a=at(p,l,e);if(d>0)line(g,p.slice(0,a[2]).concat([a]),c,7);dot(g,a[0],a[1],13,c,k,6)};r(RD.a,RD.la,BEN,k);r(RD.b,RD.lb,ADA,k);
 const e2=E(d),R=RD.lb.at(-1)/RD.la.at(-1),a=PE(t,s('g3')+1.4,s('g3')+2);odo(60*e2,900,790,BEN,a);odo(60*R*e2,900,400,ADA,a);txt(x,'Same start. Same finish. Different distance.',960,990,{size:46,font:'Fr',a:PE(t,s('g3',1)+1.5,s('g3',1)+2.1)})}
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
 const nz=PE(t,s('r1',2)+1.2,s('r1',2)+1.8);txt(x,'billionths of a second, against the clocks that stayed',1140,y+232,{size:22,color:DIM,align:'left',a:nz});txt(x,'speed, Earth’s spin and gravity combined',1140,y+268,{size:22,color:DIM,align:'left',a:PE(t,e('r1')-2.4,e('r1')-1.9)});pl.visible=false}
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

const SC=[[O(0),cakes,.3],[O(17.35),title,.3],[O(20.5),tripS,.3],[O(38.5),clock,.35],[O(66.75),rel,.35],[P2,rel,.12],[O(75.22),both,.25],[O(88.3),flash,.3],[O(94.95),map,.3],[O(143.5),turn,.25],[O(149.3),bend,.2],[s('x1')-.3,coast,.25],[s('n1')-.3,nowS,.25],[s('x4')-.35,stay,.25],[s('v1')-.35,views,.25],[s("v2")-.35,lightTrip,.25],[s('v3')-.35,views,.25],[s('x6')-.3,three,.25],[s('g3')-.35,road,.3],[O(161.1),odoT,.3],[O(174.9),fly,.35],[O(188.6),muon,.3],[O(198.8),own,.35],[O(205.78),rec,.25],[Z0,reunion,.35]];
// play order: title card first, then the birthday hook. The title is frames CA to CB, which follow the narration's timing.
const order=t=>t<(CB-CA)/30?t+CA/30:t<CB/30?t-(CB-CA)/30:t;// scenes that share the same map dissolve into each other instead of dipping to black
const XF=new Set([turn,bend,coast,nowS,stay,views,lightTrip,three]),XD=.5,[xc,xx]=mk(W,H);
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
