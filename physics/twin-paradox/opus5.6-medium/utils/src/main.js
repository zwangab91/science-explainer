import{W,H,BEN,ADA,INK,DIM,cl,lerp,P,E,PE,out,win,rng,mk,rgba,txt,line,dot,ring,flame,candle,dial,bust}from'./lib.js';
import*as D from'./three3d.js';const T=D.T;
const Q=await(await fetch('cues.json')).json(),L={},Q0=await(await fetch('cues_old.json')).json(),KN=[[0,0]];Q0.lines.forEach(l=>{const n=Q.lines.find(q=>q.id==l.id);if(!n)return;if(l.id=='e1')KN.push([l.t-.36,Q.lines.find(q=>q.id=='r2').e+.24],[l.t-.355,n.t-.355]);KN.push([l.t,n.t],[l.e,l.id=='c4'?Q.lines.find(q=>q.id=='d1').e:n.e])});KN.push([Q0.dur,Q.dur]);const O=t=>{for(let i=1;i<KN.length;i++)if(t<=KN[i][0]){const[a,b]=KN[i-1],[c,d]=KN[i];return b+(d-b)*(t-a)/(c-a)}return t+Q.dur-Q0.dur};window.KN=KN;Q.lines.forEach(l=>L[l.id]=l);
const s=(id,n=0)=>{const m=Q.marks[id+'_'+n];if(m!==undefined)return m;if(n||!L[id])throw Error('no start '+id+' '+n);return L[id].t},e=id=>L[id].e,k_=n=>{if(!(n in Q.marks))throw Error('no mark '+n);return Q.marks[n]},END=Q.dur+3;
await Promise.all(['400 40px Fr','300 40px Fr','300 40px FrI','400 40px Inter','600 40px Inter'].map(f=>document.fonts.load(f)));
const F=document.getElementById('F').getContext('2d'),[gc,g]=mk(W,H),[tc,x]=mk(W,H),[bc,b]=mk(W/4,H/4),[b2,bb]=mk(W/8,H/8);
const V=(a,b,c)=>new T.Vector3(a,b,c),cam=new T.PerspectiveCamera(35,W/H,.05,1000);
const look=(px,py,pz,tx,ty,tz,f=35,roll=0)=>{cam.fov=f;cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.position.set(px,py,pz);cam.lookAt(tx,ty,tz);cam.updateProjectionMatrix();cam.updateMatrixWorld()};
const proj=(a,b,c)=>{const v=V(a,b,c).project(cam);return[(v.x+1)*W/2,(1-v.y)*H/2]};
const gl=sc=>{D.R.render(sc,cam);F.drawImage(D.R.domElement,0,0);F.drawImage(F.canvas,0,4,W,3,0,0,W,3)};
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
// The title card is frames CA to CB, set in tts.py from the narration. SH moves the trip's hand-timed opening with it.
const[CA,CB]=Q.cut,TA=CA/30,SH=CB/30-20.5;
const sp=D.space(),ea=D.earth(1),sh=D.ship(),st=D.star(1);sp.add(ea,sh,st);
const reset=()=>{ea.visible=sh.visible=true;st.visible=false;ea.scale.setScalar(1);ea.position.set(0,0,0);sh.rotation.set(0,0,0);sh.scale.setScalar(1);sp.backgroundRotation.set(0,1.2,.5)};
function title(t){t=17.35+(t-TA)*3.15*30/(CB-CA);reset();const u=t-17.3;ea.spin(2.2+u*.012,u*.0008);ea.position.set(0,-1.28,0);const k=P(t,17.3,20.7);sh.scale.setScalar(.12);sh.position.set(lerp(-.9,1.5,k**1.25),lerp(-.3,.16,k),lerp(.6,-.4,k));sh.rotation.z=.3;sh.rotation.y=.35;sh.rotation.x=.4;sh.fire(1,t);look(0,.12,3.1,0,.12,0,38,-.04);gl(sp);
 const a=win(t,17.7,20.6,.6);txt(x,'The Twin Paradox',960,330,{size:159,fix:1,font:'Fr',w:300,a,sp:lerp(0,5,k)})}add(TA+.05,'whoosh',1);
// ================= the trip
const T0=s('t2')+.1,T1=s('t3')+2.6; // journey on screen
const trip=t=>P(t,T0,T1);const pos=u=>u<.5?u*2:2-2*u;
function tripS(t){reset();st.visible=true;const X=5.4;const k=PE(t,20.3+SH,23.4+SH);ea.spin(3.6+t*.02,t*.001);ea.position.set(-X,.2,0);ea.scale.setScalar(.95);st.position.set(X+.2,.3,-.5);st.scale.setScalar(.72);st.tick(t);
 look(lerp(-4.4,0,k),lerp(.5,.75,k),lerp(5,15.6,k),lerp(-4.4,0,k),lerp(.3,-.15,k),0,35);
 const u=trip(t),q=pos(u);sh.scale.setScalar(.42);sh.position.set(lerp(-X+1.75,X-1.7,q),.25,.4);sh.rotation.y=Math.PI*PE(u,.47,.5);sh.fire(Math.max(1-P(u,.05,.08),win(u,.49,.56,.02))*(u>0&&u<1?1:0),t);gl(sp);
 const A=proj(-X+1.1,.25,.4),B=proj(X-1.1,.25,.4),a=PE(t,22.4+SH,23.2+SH);
 g.save();g.setLineDash([3,15]);line(g,[[A[0],A[1]+92],[lerp(A[0],B[0],a),A[1]+92]],INK,3,.55*a);g.restore();txt(x,'4 light-years',960,A[1]+148,{size:38,font:'Fr',a});
 txt(x,'EARTH',proj(-X,0,0)[0],250,{size:22,sp:7,w:600,color:BEN,a});txt(x,'STAR',proj(X,0,0)[0],250,{size:22,sp:7,w:600,color:ADA,a});
 txt(x,'80% of light speed',proj(sh.position.x,0,0)[0],proj(0,1,0)[1],{size:26,color:ADA,a:win(t,T0+.3,T0+3.4,.4)});
 txt(x,'Idealized: steady 80% of light speed, near-instant turn. Not to scale.',960,1040,{size:24,color:DIM,a:PE(t,T0,T0+.6)});const c=PE(t,T0-.4,T0+.3);if(c>0){const y=905;txt(x,'YEARS ON EARTH',640,y-104,{size:22,sp:6,w:600,color:BEN,a:c});txt(x,'YEARS ON THE SHIP',1280,y-104,{size:22,sp:6,w:600,color:ADA,a:c});
  const f=v=>v.toFixed(1);txt(x,u>=1?'10':f(10*u),640,y+16,{size:112,font:'Fr',w:300,a:c});txt(x,u>=1?'6':f(6*u),1280,y+16,{size:112,font:'Fr',w:300,a:c})}
 if(u>=1){const z=P(t,T1,T1+1);ring(g,640,870,80+z*150,BEN,3,(1-z)*.6);ring(g,1280,870,80+z*150,ADA,3,(1-z)*.6)}}
add(T0,'whoosh',.7);add((T0+T1)/2,'turn',.7);add(T1,'chime',.8);

// ================= the stranger question: the same trip, drawn around Ada's ship
const SB=[k_('s_own')+.9,k_('s_back')+.1,k_('s_why')-.1];
function swap(t){reset();st.visible=true;const u=t<SB[1]?.5*P(t,SB[0],SB[1]):.5+.5*P(t,SB[1],SB[2]),q=pos(u),G=5;ea.spin(3.6+t*.02,t*.001);ea.scale.setScalar(.95);ea.position.set(-1.9-G*q,.2,0);st.position.set(7-G*q,.3,-.5);st.scale.setScalar(.72);st.tick(t);
 look(0,.75,15.6,0,-.15,0,35);sh.scale.setScalar(.42);sh.position.set(0,.25,.4);sh.rotation.y=Math.PI*PE(u,.47,.5);sh.fire(win(u,.49,.56,.02),t);gl(sp);
 txt(x,'Motion is relative',960,170,{size:64,font:'Fr',a:win(t,k_('s_rel')-.1,k_('s_own')+.1,.3)});txt(x,'Drawn around Ada’s ship: she never moves',960,170,{size:52,font:'Fr',color:ADA,a:PE(t,k_('s_own')+.2,k_('s_own')+.7)*(1-PE(t,k_('s_why')-.2,k_('s_why')+.1))});
 const c=proj(ea.position.x,1.5,0);txt(x,'BEN',c[0],c[1]-10,{size:26,sp:9,w:600,color:BEN});const d=proj(0,1.25,.4);txt(x,'ADA',d[0],d[1],{size:26,sp:9,w:600,color:ADA});
 txt(x,'So why isn’t Ben the younger one?',960,900,{size:66,font:'Fr',a:PE(t,k_('s_why'),k_('s_why')+.5)})}
add(SB[0],'whoosh',.6);add(SB[1],'turn',.6);
function facts(t){back(t,.9);const A=1-PE(t,k_('a_1')-.4,k_('a_1')),B=PE(t,k_('a_1')-.1,k_('a_1')+.4)*(1-PE(t,k_('a_2')-.4,k_('a_2'))),C=PE(t,k_('a_2')-.1,k_('a_2')+.4);
 txt(x,'Two facts',960,500,{size:120,font:'Fr',w:300,a:A*PE(t,s('a1')+.3,s('a1')+.9)});txt(x,'both found by experiment',960,590,{size:44,font:'Fr',color:DIM,a:A*PE(t,s('a1')+2.2,s('a1')+2.8)});
 const num=(n,a)=>{ring(g,210,150,54,INK,4,a);txt(x,n,210,172,{size:64,font:'Fr',a})};
 const streaks=(a,y0,y1,sd)=>{if(a<=0)return;const r=rng(sd);for(let i=0;i<46;i++){const y=lerp(y0,y1,r()),v=520+r()*260,L=60+r()*80,X=2050-((r()*2200+t*v)%2200);if(sd==8&&y>255&&y<810&&X>300&&X<1480)continue;line(g,[[X,y],[X+L,y]],'#9fb6e0',2,.28*a)}};
 if(B>0){streaks(B,230,900,8);hullP(960,535,1.5,B);g.save();g.globalAlpha=B;bust(g,'ada',860,590,300,{look:1,smile:1.1,blink:(t%3.1)<.12?1:0});const w=((t/1.15)%1),h=4*w*(1-w);dot(g,1085,680-220*h,20,'#ffe9b0',1,3);g.restore();num('1',B);
  txt(x,'Coasting feels exactly like standing still.',960,990,{size:54,font:'Fr',a:B*PE(t,k_('a_1b')+.3,k_('a_1b')+.9)})}
 if(C>0){num('2',C);streaks(C,600,830,9);const v=560,x0=560,x1=1560,T=(x1-x0)/v,w=((t-k_('a_2'))%(T+.35)+T+.35)%(T+.35)/T;for(const[y,who,col,nm]of[[400,'ben',BEN,'Ben, at home'],[740,'ada',ADA,'Ada, coasting']]){g.save();g.globalAlpha=C;bust(g,who,350,y,260,{look:1.2,blink:((t+y)%3.3)<.11?1:0});line(g,[[x0,y+60],[x1,y+60]],col,4,.8);for(let i=0;i<=10;i++)line(g,[[lerp(x0,x1,i/10),y+60],[lerp(x0,x1,i/10),y+60+(i%5?16:28)]],col,3,.8);if(w<1){const X=lerp(x0,x1,w);line(g,[[Math.max(x0,X-120),y],[X,y]],'#fff3c8',8,.6);dot(g,X,y,14,'#ffe9a0',1,5)}g.restore();txt(x,nm,350,y+168,{size:30,color:col,a:C})}
  txt(x,'Both measure exactly the same speed of light.',960,990,{size:54,font:'Fr',a:C*PE(t,k_('a_2b')+.6,k_('a_2b')+1.2)})}}
add(k_('a_1'),'chime',.4);add(k_('a_2'),'chime',.4);
// ================= light clock
const dash=(p,c,w,a)=>{if(a<=0)return;g.save();g.setLineDash([14,12]);line(g,p,c,w,a);g.restore()};
const mirror=(X,y,w,up,a=1)=>{g.save();g.globalAlpha*=a;const G=g.createLinearGradient(0,y,0,y+(up?-26:26));G.addColorStop(0,'#f2f7ff');G.addColorStop(.25,'#8fa4c4');G.addColorStop(1,'#2a3850');g.fillStyle=G;g.beginPath();g.roundRect(X-w/2,up?y-26:y,w,26,6);g.fill();g.restore()};
const zig=v=>{const q=((v%2)+2)%2;return q<1?q:2-q};
const hullP=(X,y,k,a,lc=1)=>{g.save();g.globalAlpha*=a;g.translate(X,y);g.scale(k*lc,k);g.beginPath();g.moveTo(350,0);g.bezierCurveTo(290,-120,190,-190,60,-190);g.lineTo(-170,-190);g.lineTo(-330,-262);g.lineTo(-330,-150);g.lineTo(-292,-120);g.lineTo(-292,120);g.lineTo(-330,150);g.lineTo(-330,262);g.lineTo(-170,190);g.lineTo(60,190);g.bezierCurveTo(190,190,290,120,350,0);g.closePath();const G=g.createLinearGradient(0,-190,0,190);G.addColorStop(0,'rgba(255,173,85,.20)');G.addColorStop(.5,'rgba(255,173,85,.05)');G.addColorStop(1,'rgba(255,173,85,.16)');g.fillStyle=G;g.fill();g.lineWidth=4/k;g.strokeStyle=ADA;g.stroke();g.fillStyle='rgba(255,173,85,.28)';g.beginPath();g.moveTo(-292,-62);g.lineTo(-345,-88);g.lineTo(-345,88);g.lineTo(-292,62);g.closePath();g.fill();g.stroke();for(const q of[-1,0,1]){g.beginPath();g.ellipse(195,q*58,15,20,0,0,7);g.fill();g.stroke()}g.restore()};
const c0=s('c1',1),TK=1;for(let i=1;c0+i*TK<s('c2')-.1;i++)add(c0+i*TK,'tick',i%2);
const RA=k_('c2_1')+1.25,HH=250,HL=HH-24,ZX=400,T5c=(s('c3')+.3-RA)/4.5,vL=HL/.6/T5c; // px/s of light: the ship crosses the picture once and never stops
const BRD=BEN;
// --- five ticks against three: both lights move at one speed, and run without a stop
const TW=[s('c3')+.35,k_('c_two')-.9,k_('c_two')+.35],T5=s('c4')-1.85-TW[2],RN=[[TW[0],TW[1]-TW[0]],[TW[2],T5]];
RN.forEach(([a,d],n)=>{for(let i=1;i<=5;i++)add(a+d*i/5,'tick',1);for(let i=1;i<=3;i++)if(i<3)add(a+d*i/3,'tick',0)});
// --- one tick: five steps of light along the slant, four of the ship, three up. STP = seconds for one step of light, the same in every picture
const STP=.72,SL=k_('c_sl')+.1,UPA=k_('c_a1')+.5,RT=k_('c_t1')+.2;
for(let i=1;i<=5;i++){add(SL+i*STP,'tick',i%2);add(RT+i*STP,'tick',1)}for(let i=1;i<=3;i++)add(UPA+i*STP,'tick',1);add(k_('c_3b')+.1,'chime',.5);add(k_('c_60')+.1,'chime',.6);
// --- a clock that is not made of light, after Feynman, Lectures on Physics I, 16-3: a ball and a flash of light start together at a plate in the middle
const BH=255,BA=k_('k_up')+.6,BCR=(k_('k_meet')+.25-BA)/4,BB=k_('k_too')+.05,BY=k_('k_any')+.35,BYR=(k_('k_g')-.9-BY)/6,BG=k_('k_g')+.35,BGR=(e('k3')-.2-BG)/(4*BCR/.6),BEND=s('c6')-.3;
add(BA,'tick',1);add(BA+2*BCR,'tick',1);add(BA+4*BCR,'chime',.9);add(k_('k_bell')+.6,'chime',.6);add(BY+3*BYR,'tick',1);add(BY+6*BYR,'chime',.6);add(BB+2*BCR/.6,'tick',1);add(BB+4*BCR/.6,'chime',.9);add(BG+(e('k3')-.2-BG),'chime',.5);
function ballRace(t){const o=PE(t,s('k1')-.3,s('k1')+.2)*(1-PE(t,BEND-.35,BEND));if(o<=0)return;const any=t>=BY-.3&&t<BG-.3,H=any?170:BH,N=any?6:4,rB=any?1.5:2,yM=285+BH,yT=yM-H,yB=yM+H,LT='#ffe3a0',BL='#58d6c0',ben=t>=BB-.45,heart=t>BG-.3?1:0;
 const on=Math.min(...[BB-.45,BY-.3,BG-.3].map(c=>P(Math.abs(t-c),0,.35))),a=o*on,rn=heart>0?[BG,(e('k3')-.2-BG)/4]:any?[BY,BYR]:ben?[BB,BCR/.6]:[BA,BCR],w=cl((t-rn[0])/rn[1],0,N),st=ben?4/3*(H-20):0,x0=ben?960-N*st/2:960,X=x0+w*st,yl=yM-(H-20)*zig(w)-10,yb=yM+10+(H-20)*zig(w/rB);
 const pl=(X,a_)=>{const W0=ben?150*.6/.6:420,wd=ben?126:420;mirror(X,yT,wd,1,a_);mirror(X,yB,wd,0,a_);g.save();g.globalAlpha*=a_;g.fillStyle='#8fa4c4';g.beginPath();g.roundRect(X-wd/2,yM-4,wd,8,4);g.fill();g.restore()};
 const intro=PE(t,k_('k_ball')-.1,k_('k_ball')+.4),hasL=PE(t,k_('k_race')+.2,k_('k_race')+.8);
 if(t<k_('k_ball')+.4){const z=o*(1-intro);txt(x,'What if the clock isn’t made of light?',960,540,{size:70,font:'Fr',w:300,a:z})}
 g.save();g.globalAlpha=a*intro;
 if(ben){for(let i=0;i<=N;i++)if(w>=i)pl(x0+i*st,.22);line(g,[[x0,yM],[X,yM]],DIM,2,.5)}pl(X,1);
 if(ben){const pL=[],pB=[];for(let i=0;i<Math.ceil(w);i++)pL.push([x0+i*st,yM-10-(H-20)*(i%2)]);for(let k=0;k*rB<w;k++)pB.push([x0+k*rB*st,yM+10+(H-20)*(k%2)]);pL.push([X,yl]);pB.push([X,yb]);line(g,pL,LT,5,.85);line(g,pB,heart>.5?'#ff8f86':BL,5,.85)}
 // before the race: the ball alone, bouncing between the middle plate and the lower one
 const w0=zig((t-k_('k_ball'))/(2*BCR)),pre=1-PE(t,k_('k_race')-.1,k_('k_race')+.5),yy=pre>0?lerp(yb,yM+10+(BH-20)*w0,pre):yb;
 const hrt=(X,Y,R,c)=>{g.save();g.translate(X,Y);g.scale(R,R);g.fillStyle=c;g.beginPath();g.moveTo(0,.95);g.bezierCurveTo(-1.5,-.1,-.95,-1.15,0,-.45);g.bezierCurveTo(.95,-1.15,1.5,-.1,0,.95);g.fill();g.restore()};
 if(heart<1){g.save();g.globalAlpha*=1-heart;dot(g,X,yy,24,BL,.35,2.2);{const G=g.createRadialGradient(X-7,yy-8,2,X,yy,21);G.addColorStop(0,'#d8fff7');G.addColorStop(.35,BL);G.addColorStop(1,'#1d6f63');g.fillStyle=G;g.beginPath();g.arc(X,yy,20,0,7);g.fill()}g.restore()}if(heart>0){g.save();g.globalAlpha*=heart;hrt(X,yy,30*(1+.12*Math.sin(t*9)),'#ff7a70');g.restore()}
 if(hasL>0)dot(g,X,yl,14,'#fff0c4',hasL,6);
 // the two meet: everything holds still while the bell rings
 {const b2=t-k_('k_bell')-.6;if(!ben&&b2>0)for(let i=0;i<3;i++)ring(g,X,yM,Math.max(0,b2-i*.13)*330,'#ffe9b0',5-i,cl(1-b2/1.5)*.9)}
 if(w>=N){const q=t-rn[0]-N*rn[1];for(let i=0;i<3;i++)ring(g,X,yM,Math.max(0,q-i*.13)*330,'#ffe9b0',5-i,cl(1-q/1.5)*.9);ring(g,X,yM,44+4*Math.sin(t*6),'#ffe9b0',4,cl(q*2))}g.restore();
 const A=a*intro,A0_=o*intro,lx=ben?0:1;
 // counts
 const nL=Math.floor(w/2+1e-6),nB=Math.floor(w/4+1e-6);if(ben){const S=any?50:60,bc=heart>.5?'#ff8f86':BL;for(let i=2;i<=N;i+=2)if(w>=i)txt(x,String(i/2),x0+(i-1)*st,yT+(any?108:150),{size:S,font:'Fr',color:LT,a:A*(w<N?P(w,i,i+.15):1)});for(let k=1;k*2*rB<=N;k++)if(w>=k*2*rB)txt(x,String(k),x0+(2*k-1)*rB*st,yB-(any?78:130),{size:S,font:'Fr',color:bc,a:A*(w<N?P(w,k*2*rB,k*2*rB+.15):1)})}
 else{const ca=A*PE(t,BA-.3,BA);txt(x,'light, there and back',1420,yT+110,{size:34,color:LT,a:ca});txt(x,String(nL),1420,yT+200,{size:88,font:'Fr',color:LT,a:ca});txt(x,'ball, there and back',1420,yM+110,{size:34,color:BL,a:ca});txt(x,String(nB),1420,yM+200,{size:88,font:'Fr',color:BL,a:ca});txt(x,'they meet',500,yM+14,{size:50,font:'FrI',a:A*(w>=4?1:0)})}
 txt(x,ben?'For Ben, the ship is moving':'On her ship',960,150,{size:50,font:'Fr',color:ben?BEN:ADA,a:A});
 const c1=ben?PE(t,k_('k_slow'),k_('k_slow')+.5)*(1-PE(t,k_('k_any')-.4,k_('k_any'))):0;{const y_=PE(t,k_('k_any')+.3,k_('k_any')+.8)*(1-PE(t,k_('k_g')-.4,k_('k_g')));txt(x,'A faster ball: other counts, and they still meet',960,920,{size:50,font:'Fr',a:A0_*y_});txt(x,'Played faster. Any speed works: if the counts don’t fit exactly, they fit as closely as you like.',960,972,{size:30,color:DIM,a:A0_*y_})}txt(x,'Longer trips for the light, so longer trips for the ball',960,920,{size:50,font:'Fr',a:A*c1});txt(x,'For Ben, the ball goes up and down at 60% of the speed Ada measures.',960,972,{size:30,color:DIM,a:A*c1*PE(t,k_('k_slow')+1,k_('k_slow')+1.6)});
 txt(x,'On her ship, everything keeps step with light',960,920,{size:50,font:'Fr',a:A*PE(t,k_('k_all')-.1,k_('k_all')+.5)});txt(x,'the same race, played faster',960,972,{size:28,color:DIM,a:A*heart*PE(t,BG,BG+.5)});
 txt(x,'After R. P. Feynman, The Feynman Lectures on Physics, vol. I, 16-3',960,1040,{size:24,color:DIM,a:o*PE(t,k_('k_race'),k_('k_race')+.6)})}
function clock(t){back(t);const a=t<s('c2')?1:0;
 if(t<s('c2')+.3){const o=1-PE(t,s('c2')-.35,s('c2')+.25),y0=290,y1=800,k=PE(t,s('c1')-.2,s('c1')+1);g.save();g.globalAlpha=o;mirror(960,y0,300*k,1);mirror(960,y1,300*k,0);const v=Math.max(0,(t-c0)/TK),z=zig(v);
  if(t>c0-.1){const y=lerp(y1-14,y0+14,z);for(let i=1;i<14;i++){const w=(v-i*.018);if(w>0)dot(g,960,lerp(y1-14,y0+14,zig(w)),13*(1-i/14),'#ffe9b0',.35*(1-i/14),2)}dot(g,960,y,15,'#fff0c4',PE(t,c0-.1,c0+.2),6);const fr=v%1,n=Math.floor(v);if(n>0)ring(g,960,n%2?y0+14:y1-14,20+fr*170,'#ffe3a0',3,(1-fr)*.7);txt(x,'tick',960+230,n%2?y0+24:y1+4,{size:52,font:'FrI',a:n>0?(1-fr)*o:0})}
  g.restore();txt(x,'mirror',960-230,y0+2,{size:28,color:DIM,a:o*win(t,s('c1',1),c0+4,.4)});txt(x,'mirror',960-230,y1+18,{size:28,color:DIM,a:o*win(t,s('c1',1),c0+4,.4)});txt(x,'light',960+90,560,{size:28,color:'#ffe3a0',a:o*win(t,c0+.1,c0+1.4,.3)})}
 const y1=690,y0=y1-HH; // fly-by
 const A=PE(t,s('c2')-.1,s('c2')+.6)*(1-PE(t,s('c3')-.3,s('c3')+.3));
 if(A>0){g.save();g.globalAlpha=A;const T5=HL/.6/vL,u=Math.max(0,(t-RA)/T5),ue=Math.min(u,4.6),step=HL*4/3,X=ZX+ue*step,sx=1,lc=lerp(1,.6,PE(t,RA-.45,RA));
  const still=t<RA,vb=still?(t-RA)*vL/HL:ue;hullP(X,(y0+y1)/2,1.05,1,lc);mirror(X,y0,120*lc,1);mirror(X,y1,120*lc,0);
  if(!still){const pts=[];for(let i=0;i<=Math.floor(ue);i++)pts.push([ZX+i*step*sx,i%2?y0+12:y1-12]);pts.push([X,lerp(y1-12,y0+12,zig(ue))]);line(g,pts,'#ffe3a0',5,.8);if(u<5&&ue%1<.3&&ue>1)ring(g,ZX+Math.floor(ue)*step*sx,Math.floor(ue)%2?y0+12:y1-12,14+ue%1*260,'#ffe3a0',3,.8*(1-ue%1/.3))}
  dot(g,X,lerp(y1-12,y0+12,zig(vb)),14,'#fff0c4',1,6);g.restore();txt(x,'On board: straight up, straight down',1240,580,{size:46,font:'Fr',color:ADA,a:A*win(t,k_('c_in')+.4,k_('c2_1')+.4,.4)});txt(x,'Seen from Earth',960,250,{size:50,font:'Fr',color:BEN,a:A*PE(t,k_('c2_1')+.4,k_('c2_1')+1)});
  if(!still){txt(x,'a slant is a longer path',960,930,{size:50,font:'Fr',color:'#ffe3a0',a:A*PE(t,k_('c_lng')-.1,k_('c_lng')+.5)});txt(x,'The moving ship is also shorter. We’ll come back to that.',960,1010,{size:26,color:DIM,a:A*PE(t,RA+.2,RA+.8)})}}
 // five ticks against three
 const Rr=PE(t,s('c3')-.1,s('c3')+.5)*(1-PE(t,s('c4')-.35,s('c4')+.1));
 if(Rr>0){g.save();g.globalAlpha=Rr;const h=290,yb=720,yt=yb-h,X1=330,X2=735,st=(h-28)*4/3,two=t>=TW[2]-.3,R=two?RN[1]:RN[0],fd=two?PE(t,TW[2]-.3,TW[2]-.02):1-PE(t,TW[2]-.65,TW[2]-.35),u=P(t,R[0],R[0]+R[1]),b=u*5,a=u*3,X=X2+a*st,mw=s=>s;
  mirror(X1,yt,150,1);mirror(X1,yb,150,0);line(g,[[X1,yb-12],[X1,yt+12]],BEN,3,.35);g.globalAlpha=Rr*fd;
  for(let i=0;i<=3;i++)if(a>=i-1e-6){mirror(X2+i*st,yt,90,1,.25);mirror(X2+i*st,yb,90,0,.25)}mirror(X,yt,90,1);mirror(X,yb,90,0);
  const ps=[];for(let i=0;i<=Math.min(2,Math.floor(a));i++)ps.push([X2+i*st,i%2?yt+14:yb-14]);ps.push([X,lerp(yb-14,yt+14,zig(a))]);line(g,ps,'#ffe3a0',5,.8);
  const tr=[];for(let i=1;i<12;i++){const v=b-i*.05;if(v>0)dot(g,X1,lerp(yb-14,yt+14,zig(v)),12*(1-i/12),'#ffe9b0',.35*(1-i/12),2)}
  dot(g,X1,lerp(yb-14,yt+14,zig(b)),15,'#fff0c4',1,6);dot(g,X,lerp(yb-14,yt+14,zig(a)),15,'#fff0c4',1,6);
  const fb=b%1,nb=Math.floor(b+1e-6),na=Math.floor(a+1e-6);if(nb>0&&fb<.5)ring(g,X1,nb%2?yt+14:yb-14,16+fb*200,BEN,4,1-2*fb);if(na>0&&a%1<.3)ring(g,X2+na*st,na%2?yt+14:yb-14,16+(a%1)*330,ADA,4,1-(a%1)/.3);
  g.restore();txt(x,'Ben’s clock',X1,yb+88,{size:36,color:BEN,a:Rr});txt(x,'Ada’s clock, seen from Earth',X2+1.5*st,yb+88,{size:36,color:ADA,a:Rr});
  txt(x,'the same speed of light',960,170,{size:50,font:'Fr',a:Rr*PE(t,k_('c3_1')+.3,k_('c3_1')+.9)*(1-PE(t,k_('c_two')-.1,k_('c_two')+.3))});txt(x,'longer path, same speed: a slower tick',960,970,{size:50,font:'Fr',a:Rr*PE(t,k_('c3_2')+1,k_('c3_2')+1.6)*(1-PE(t,k_('c_two')-.1,k_('c_two')+.3))});
  if(two){txt(x,String(nb),X1,yb+215,{size:120,font:'Fr',w:300,color:BEN,a:Rr*fd});for(let i=1;i<=na;i++)txt(x,String(i),X2+i*st,i%2?yt-44:yb+75,{size:54,font:'Fr',color:ADA,a:Rr*fd*(i==2?0:1)});txt(x,String(na),X2+1.5*st,yb+215,{size:120,font:'Fr',w:300,color:ADA,a:Rr*fd});txt(x,nb==1?'tick':'ticks',X1,yb+262,{size:30,color:DIM,a:Rr*fd});txt(x,na==1?'tick':'ticks',X2+1.5*st,yb+262,{size:30,color:DIM,a:Rr*fd})}}
 tri(t);ballRace(t)}
// one tick of her clock: 5 along the slant, 4 along the bottom, 3 up
function tri(t){const Z=PE(t,s('c4')-.05,s('c4')+.5)*(1-PE(t,s('k1')-.5,s('k1')-.15));if(Z<=0)return;g.save();g.globalAlpha=Z;const q=128,X=700,Y=800,B=X+4*q,H3=3*q,C=300,LT='#ffe3a0',m=k_,re=t>=RT-.25,fd=t<RT-.55?1:t<RT-.25?1-P(t,RT-.55,RT-.25):1;
 const f=re?cl((t-RT)/STP,0,5):cl((t-SL)/STP,0,5),Xm=X+.8*q*f,ym=Y-.6*q*f;
 mirror(X,Y-H3-12,80,1,.3);mirror(X,Y+12,80,0,.3);mirror(Xm,Y-H3-12,80,1);mirror(Xm,Y+12,80,0);
 const A2=PE(t,m('c_3b')-.2,m('c_3b')+.6),hs=PE(t,m('c_h')+.1,m('c_h')+1);if(hs>0)dash([[B,Y],[B,Y-H3*hs]],ADA,4,.7*(1-A2));
 g.save();g.fillStyle=`rgba(255,227,160,${.09*A2})`;g.beginPath();g.moveTo(X,Y);g.lineTo(B,Y);g.lineTo(B,Y-H3);g.fill();g.restore();
 line(g,[[X,Y],[re?B:Xm,Y]],INK,7,.8);line(g,[[X,Y],[Xm,ym]],LT,9,fd);if(re)line(g,[[X,Y],[B,Y-H3]],LT,4,.3);
 for(let i=0;i<=5;i++)if(f>=i-.01)dot(g,X+.8*q*i,Y-.6*q*i,9,LT,1,3);const sh=re?4:f*.8;for(let i=0;i<=4;i++)if(sh>=i-.01)dot(g,X+q*i,Y,8,INK,1,2.5);dot(g,Xm,ym,14,'#fff0c4',1,6);
 if(A2>0){line(g,[[B,Y],[B,Y-H3*A2]],ADA,9);for(let i=0;i<=3;i++)dot(g,B,Y-q*i,9,ADA,P(A2*3,i-.5,i),3)}
 const sq=PE(t,m('c_h')+1.5,m('c_h')+2.1);line(g,[[B-26,Y],[B-26,Y-26],[B,Y-26]],INK,4,.9*sq);
 txt(x,'For Ben',X+2*q,300,{size:50,font:'Fr',color:BEN,a:Z*PE(t,m('c_l')-.1,m('c_l')+.4)});
 const bu=(mk)=>1+.0*mk;txt(x,'light: 5 steps',X+2*q-60,Y-1.5*q-40,{size:46,font:'Fr',color:LT,align:'right',a:Z*PE(t,SL+5*STP-.2,SL+5*STP+.3)});txt(x,'ship: 4 steps',X+2*q,Y+92,{size:46,font:'Fr',a:Z*PE(t,SL+5*STP-.2,SL+5*STP+.3)});txt(x,'clock: 3 steps',B+34,Y-1.5*q+12,{size:46,font:'Fr',color:ADA,align:'left',a:Z*A2*(1-PE(t,m('c_pole')-.3,m('c_pole')+.1)+PE(t,m('c_a')-.2,m('c_a')+.2))});
 // the poles
 {const o=win(t,m('c_pole')-.1,m('c_a')-.1,.4);if(o>0){const X0=1570,L=230,y=800,im=win(t,m('c_pole2')+2.3,m('c_pole3')-.1,.35),tp=m('c_pole3')+1.2,d=t<m('c_pole3')?250*(1-.72*PE(t,m('c_pole2')+.1,m('c_pole2')+2)):70*(1-P(t,tp-1.2,tp));
   for(const[sg,c]of[[1,BEN],[-1,ADA]]){const Q_=X0-sg*(d+9);line(g,[[Q_,y],[Q_,y-L]],c,15,o)}
   dash([[X0-190,y-L-9],[X0+190,y-L-9]],INK,3,.8*o*PE(t,tp-.1,tp+.3));
   txt(x,im>0?'each shorter than the other?':t>=tp-.2?'the tips line up':'two equal poles',X0,y+72,{size:38,font:'Fr',a:Z*o*(im>0?im:1)*(t>=tp-.2?P(t,tp-.2,tp+.2):1)*(t>m('c_pole2')+1.9&&t<m('c_pole2')+2.3?1-P(t,m('c_pole2')+1.9,m('c_pole2')+2.3):1)});
   if(im>0){txt(x,'shorter?',X0-90,y-L-40,{size:32,font:'FrI',color:BEN,align:'right',a:Z*im});txt(x,'shorter?',X0+90,y-L-40,{size:32,font:'FrI',color:ADA,align:'left',a:Z*im})}}}
 // on board: the same flash, straight up
 {const o=PE(t,m('c_a')-.1,m('c_a')+.5);if(o>0){const u=re?cl((t-RT)/STP,0,3):cl((t-UPA)/STP,0,3);g.save();g.globalAlpha*=o;mirror(C,Y-H3-12,130,1);mirror(C,Y+12,130,0);if(u>0)line(g,[[C,Y],[C,Y-q*u]],LT,9,fd);for(let i=0;i<=3;i++)if(u>=i-.01)dot(g,C,Y-q*i,9,LT,1,3);dot(g,C,Y-q*u,14,'#fff0c4',1,6);g.restore();txt(x,'On her ship',C,300,{size:50,font:'Fr',color:ADA,a:Z*o});txt(x,'light: 3 steps',C,Y+92,{size:46,font:'Fr',color:LT,a:Z*PE(t,UPA+3*STP-.1,UPA+3*STP+.3)})}}
 if(re)txt(x,'Every step of light takes the same time.',960,130,{size:46,font:'Fr',a:Z*PE(t,RT-.2,RT+.3)});
 {const z=PE(t,m('c_60')-.1,m('c_60')+.5);if(z>0){txt(x,'5',1715,470,{size:150,font:'Fr',w:300,color:BEN,a:Z*z});txt(x,'for Ben',1715,520,{size:34,color:BEN,a:Z*z});txt(x,'3',1715,690,{size:150,font:'Fr',w:300,color:ADA,a:Z*z});txt(x,'for Ada',1715,740,{size:34,color:ADA,a:Z*z});txt(x,'3 ÷ 5 = 60%',1715,892,{size:54,font:'Fr',a:Z*PE(t,m('c_60')+1.6,m('c_60')+2.1)})}}
 g.restore()}
add(RA,'whoosh',.8);{const T5_=HL/.6/vL;for(let i=1;i<=4;i++)add(RA+i*T5_,'tick',i%2)}
// ================= the trip in years, then: did she outrun light?
const GO=[k_('c_5')+.3,k_('c_o3')+.1,k_('c_home')+.2,k_('c_six')+.1];
function years(t){back(t,.9);const x0=480,u=240,x1=x0+4*u,d1=PE(t,k_('d_1')-.3,k_('d_1')+.3),own=PE(t,k_('d_own')-.2,k_('d_own')+.5),y=lerp(430,330,own);
 const w=t<GO[2]?P(t,GO[0],GO[1]):1+P(t,GO[2],GO[3]),pw=t>=k_('d_1')-.3?1:w<1?w:2-w,nb=5*w,a=PE(t,s('c6')-.2,s('c6')+.4),f=v=>v.toFixed(1).replace('.0','');
 line(g,[[x0,y],[x1,y]],DIM,4,.6*a);for(let i=0;i<=4;i++)line(g,[[x0+i*u,y-12],[x0+i*u,y+12]],DIM,4,.8*a);dot(g,x0,y,24,BEN,a,3);dot(g,x1,y,24,'#ffd27a',a,4);txt(x,'Earth',x0,y+80,{size:34,color:BEN,a});txt(x,'the star',x1,y+80,{size:34,color:'#ffd27a',a});txt(x,'4 light-years',(x0+x1)/2,y-54,{size:50,font:'Fr',a});
 const C1=a*(1-d1);if(w>0&&w<=1)line(g,[[x0,y],[lerp(x0,x1,pw),y]],ADA,8,C1);if(w>1)line(g,[[x1,y],[lerp(x0,x1,pw),y]],ADA,8,C1);dot(g,lerp(x0,x1,pw),y-0,15,ADA,a*(1-own),5);txt(x,'Ada',lerp(x0,x1,pw),y-36,{size:30,color:ADA,a:a*(1-own)*(pw>.35&&pw<.65?0:1)});
 txt(x,'at 80% of the speed of light',960,y+80,{size:30,color:DIM,a:C1});
 txt(x,f(nb),640,800,{size:170,font:'Fr',w:300,color:BEN,a:C1});txt(x,'years for Ben',640,860,{size:34,color:DIM,a:C1});txt(x,f(.6*nb),1280,800,{size:170,font:'Fr',w:300,color:ADA,a:C1});txt(x,'years for Ada',1280,860,{size:34,color:DIM,a:C1});
 txt(x,'5 × 60% = 3',1280,930,{size:34,font:'Fr',color:DIM,a:C1*win(t,GO[1]-.2,GO[2]+.1,.3)});txt(x,'4 ÷ 0.8 = 5',640,930,{size:34,font:'Fr',color:DIM,a:C1*win(t,k_('c_5y')+.2,GO[2]+.1,.3)});
 const qz=d1*(1-own);txt(x,'4 light-years, in 3 years?',960,720,{size:84,font:'Fr',w:300,a:qz*PE(t,k_('d_1')+.5,k_('d_1')+1.1)});
 txt(x,'Did she outrun light?',960,830,{size:60,font:'FrI',color:ADA,a:qz*PE(t,k_('d_2')-.1,k_('d_2')+.4)});
 if(own>0){const Y=710,S0=k_('d_own')+1.2,S1=k_('d_24')-.3,z=P(t,S0,S1),X=x0+2.4*u*(1-z),sh_=PE(t,k_('d_24')-.05,k_('d_24')+.5);txt(x,'Ben’s map',230,y+14,{size:40,font:'Fr',color:BEN,a:own});txt(x,'Ada’s map',230,Y+14,{size:40,font:'Fr',color:ADA,a:own});
  line(g,[[x0,Y],[x0+2.4*u,Y]],'#ffd27a',8,sh_);for(let i=0;i<=4;i++)line(g,[[x0+i*u,Y-12],[x0+i*u,Y+12]],DIM,4,.55*own*(1-.0*i));line(g,[[x0,Y],[x1,Y]],DIM,3,.25*own);
  dot(g,x0,Y,17,ADA,own,5);txt(x,'Ada stands still',x0,Y+80,{size:32,color:ADA,a:own});dot(g,X,Y,24,'#ffd27a',own,4);if(z<1)line(g,[[X-40,Y-50],[X-110,Y-50],[X-94,Y-62],[X-110,Y-50],[X-94,Y-38]],'#ffd27a',4,own*(z<.75?1:0));txt(x,'the star comes to her',Math.max(X,x0+300),Y-84,{size:34,color:'#ffd27a',a:own*(1-sh_)});
  txt(x,f(Math.round(30*z)/10)+' years',1650,Y+20,{size:64,font:'Fr',color:ADA,a:own});if(sh_>0){ring(g,x0+2.4*u,Y,22,'#ffd27a',4,sh_);txt(x,'3 years at 0.8: only 2.4 light-years',x0+1.2*u+60,Y-46,{size:40,font:'Fr',color:'#ffd27a',a:sh_})}
  txt(x,'2.4 is 60% of 4',960,930,{size:56,font:'Fr',a:PE(t,k_('d_60')-.1,k_('d_60')+.5)});txt(x,'Lengths along the motion shrink. Her ship does too, on Ben’s map.',960,1000,{size:28,color:DIM,a:PE(t,k_('d_60')+.8,k_('d_60')+1.4)})}}
add(k_('c_5y')+.1,'chime',.4);add(k_('c_o3')+.1,'chime',.4);add(k_('c_ten')+.1,'chime',.5);add(k_('c_six')+.1,'chime',.5);add(k_('d_24'),'whoosh',.4);
// ================= relativity of motion
const P2=s('p2')-.15;
function rel(t){reset();const u=t-O(66.8);ea.spin(4.1+u*.015,u*.001);
 if(t<P2){const d=1.7+u*.5;sh.position.set(d,.15,.9);sh.scale.setScalar(.36);sh.rotation.y=.12;sh.fire(0,t);look(.95,.35,5.6,.95,.05,0,36);gl(sp);const q=proj(0,-1.15,0),r=proj(d,.15,.9);txt(x,'standing still?',q[0],q[1]+60,{size:36,font:'Fr',color:BEN,a:win(t,O(67.6),P2+.2,.4)});txt(x,'moving?',Math.min(r[0],1780),r[1]+100,{size:36,font:'Fr',color:ADA,a:win(t,O(67.9),P2+.2,.4)})}
 else{const w=t-P2,d=2.9+w*w*.35+w*1.25;ea.position.set(.25,.05,-d);sh.visible=false;look(0,0,0,0,0,-1,46,.02*Math.sin(t*.7));gl(sp);
  // porthole
  const X=960+4*Math.sin(t*1.3),Y=520+3*Math.cos(t*1.7),R=405;g.save();g.beginPath();g.rect(0,0,W,H);g.moveTo(X+R,Y);g.arc(X,Y,R,0,2*Math.PI,true);g.closePath();const G=g.createRadialGradient(X,Y,R,X,Y,1150);G.addColorStop(0,'#4a3626');G.addColorStop(.12,'#2a2019');G.addColorStop(1,'#0b0807');g.fillStyle=G;g.fill();for(const[r,w,c]of[[R+34,64,'#6d5a49'],[R+62,6,'#2a1d13'],[R+6,8,'#d8a56a'],[R+30,3,'#a98d70']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.arc(X,Y,r,0,7);g.stroke()}for(let i=0;i<12;i++){const a=i*Math.PI/6+.26,bx=X+Math.cos(a)*(R+36),by=Y+Math.sin(a)*(R+36);g.fillStyle='#2b1f16';g.beginPath();g.arc(bx,by,13,0,7);g.fill();g.fillStyle='#b99a78';g.beginPath();g.arc(bx-1.5,by-2,10,0,7);g.fill()}
  g.lineWidth=10;g.strokeStyle='rgba(190,215,255,.12)';g.beginPath();g.arc(X,Y,R-34,3.6,4.6);g.stroke();g.restore();bust(g,'ada',330,880,860,{look:1.4,smile:.7,blink:(t%3.1)<.12?1:0});
  txt(x,'Illustration: real Earthlight would be red-shifted and far dimmer.',1290,1045,{size:22,color:DIM,a:PE(t,P2+.6,P2+1.2)});txt(x,'“I’m standing still.”',1480,900,{size:40,font:'FrI',color:ADA,a:PE(t,s('p2')+1,s('p2')+1.6)});txt(x,'“The Earth is leaving.”',1480,962,{size:40,font:'FrI',color:BEN,a:PE(t,s('p2')+3,s('p2')+3.6)})}}
add(P2-.1,'whoosh',.6);
// ================= both right, then the tie
function both(t){back(t,.8);const m=PE(t,s('p4')-.2,s('p4')+1.6),b1=PE(t,L.p3.s[1]-.1,L.p3.s[1]+.5),a1=PE(t,s('p3',1)-.1,s('p3',1)+.5),u=t-(s('p3')-.25);const xb=lerp(430,700,m),xa=lerp(1490,1220,m);
 bust(g,'ben',xb,820,760,{age:0,look:1,blink:(t%3.3)<.12?1:0,smile:lerp(.8,.25,m)});bust(g,'ada',xa,820,760,{age:1.5*m,look:-1,blink:((t+1.5)%3.6)<.12?1:0,smile:lerp(.8,.25,m)});
 const o=1-PE(t,s('p4')-.3,s('p4')+.3);g.save();g.globalAlpha=o;
 for(const[k,X,col,c2,n,who]of[[b1,430,BEN,ADA,'Ada’s','ben'],[a1,1490,ADA,BEN,'Ben’s','ada']]){if(k<=0)continue;const d=X<960?1:-1,cx=X+d*235,cy=310;g.save();g.globalAlpha*=k;for(const[f,r]of[[.0,8],[.33,13],[.66,19]]){g.fillStyle=rgba(col,.22);g.beginPath();g.arc(lerp(X+d*120,cx-d*110,f),lerp(500,410,f),r,0,7);g.fill()}dial(g,cx,cy,120,u*.252,c2);dial(g,X-d*150,330,70,u*.42,col);g.restore();txt(x,n+' clock runs at 60%',cx,cy-150,{size:36,font:'Fr',color:c2,a:k*o});txt(x,'my clock',X-d*150,440,{size:24,color:DIM,a:k*o})}g.restore();
 txt(x,'worked out, after allowing for the light’s travel time',960,60,{size:26,color:DIM,a:b1*o});txt(x,'both right',960,640,{size:62,font:'Fr',a:PE(t,s('p3',2)+1.5,s('p3',2)+2)*o});
 const z=PE(t,s('p4')+1.6,s('p4')+2.3);txt(x,'younger?',xb,300,{size:52,font:'FrI',color:BEN,a:z});txt(x,'younger?',xa,300,{size:52,font:'FrI',color:ADA,a:z});const y=PE(t,s('p4',1)-.1,s('p4',1)+.4);txt(x,'What breaks the tie?',960,150,{size:64,font:'Fr',a:y})}
// ================= flashes
const FL=[s('f1',2)+1.35,s('f1',2)+2.45];FL.forEach(q=>add(q,'flash',1));
function flash(t){back(t);const u=t-(s('f1')-.35),yy=560,xb=350,xa=1570;for(const f of FL){const w=t-f;if(w<0)continue;for(const[X,c,d]of[[xb,BEN,1],[xa,ADA,-1]]){for(let i=0;i<3;i++)ring(g,X,yy-60,Math.max(0,w-i*.09)*620,c,7-i*2,cl(1-w/1.9)*(1-i*.3));const r=w*620;if(r<1100)dot(g,X+d*r,yy-60,13,c,cl(1.9-w),6)}}
 bust(g,'ben',xb,850,560,{look:1,blink:(t%3)<.1?1:0});bust(g,'ada',xa,850,560,{look:-1,blink:((t+1)%3.2)<.1?1:0});
 for(const[X,c,k]of[[xb,BEN,0],[xa,ADA,3]]){const n=FL.filter(f=>t>f).length;for(let i=0;i<2;i++)candle(g,X-34+i*68,yy-80,76,c,P(t,FL[i]-.12,FL[i]+.12),i+k,t)}
 txt(x,'Don’t argue. Count.',960,300,{size:78,font:'Fr',w:300,a:win(t,s('f1')+.3,s('f1',2)+.8,.5)});txt(x,'one birthday  =  one flash',960,960,{size:46,font:'Fr',a:PE(t,s('f1',2)+1.3,s('f1',2)+1.9)})}
// ================= the map
const M={x:800,y:985,u:80};const mp=(X,Tt)=>[M.x+X*M.u,M.y-Tt*M.u];const ax=T=>T<5?.8*T:8-.8*T;
const bF=[...Array(10)].map((_,i)=>{const te=i+1;let tr=te<=1?te/.2:(te+8)/1.8;return{te,xe:0,tr,xr:ax(tr)}}); // Ben's flashes: x=t-te meets Ada
const aF=[...Array(6)].map((_,i)=>{const te=(i+1)*5/3,xe=ax(te);return{te,xe,tr:te+xe,xr:0}});
function grid(a){g.save();g.globalAlpha*=a;for(let i=0;i<=10;i++)line(g,[mp(0,i),mp(4.4,i)],'#5a7099',1,.28);for(let i=0;i<=4;i++)line(g,[mp(i,0),mp(i,10.3)],'#5a7099',1,.28);line(g,[mp(0,0),mp(4.7,0)],DIM,2.5,.8);line(g,[mp(0,0),mp(0,10.5)],DIM,2.5,.5);g.restore()}
function axes(a,b){txt(x,'distance  →',M.x+130,M.y+48,{size:26,color:DIM,a});x.save();x.translate(M.x-36,M.y-400);x.rotate(-Math.PI/2);txt(x,'time (years on Earth)  →',0,0,{size:26,color:DIM,a:b});x.restore()}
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
const kB=[[k_('m_a0')+.2,0],[k_('m_a2')-1.1,5],[k_('m_a2')+.5,5],[k_('m_a9')+.5,10]],kA=[[k_('m_b0')+.1,0],[k_('m_b1')+.2,5],[k_('m_b3')+.3,9],[k_('m_b4')+1.8,9],[k_('m_b6'),10]];
const nB=t=>seg(t,kB),nA=t=>seg(t,kA);
const inv=(f,k,v)=>{let a=k[0][0],b=k[k.length-1][0];for(let i=0;i<40;i++){const m=(a+b)/2;f(m)<v-1e-9?a=m:b=m}return b};
bF.forEach((f,i)=>add(inv(nB,kB,f.tr),'ding',i));aF.forEach((f,i)=>add(inv(nA,kA,f.tr),'dong',i));add(k_('m_a2')+.2,'turn',.7);add(k_('m_b1')+.2,'turn',.5);
const got=(fs,n)=>fs.filter(f=>n>=f.tr-1e-6).length;
function map(t){back(t,.85);const m=k_,a=PE(t,s('m1')-.2,s('m1')+.7),pB=PE(t,s('m2')+.4,s('m2')+2.3),pA=PE(t,s('m2',1),s('m2',1)+1.9),T2=s('m5'),end=PE(t,s('m6')-.3,s('m6')+.4);grid(a);axes(PE(t,s('m1',1),s('m1',1)+.5),PE(t,s('m1',2)-.1,s('m1',2)+.4)*(1-PE(t,m('m_a')-.3,m('m_a')+.2)));
 const n1=nB(t),n2=nA(t),nr=t>=T2-.1&&t<T2+1.9?lerp(10,0,E(P(t,T2,T2+1.8))):-1,p1=t<T2+.1;
 pathB(pB);pathA(pA);if(pB>0&&t<m('m_a')){dot(g,...mp(0,10*pB),12,BEN,1,4);if(pA>0)dot(g,...mp(ax(10*pA),10*pA),12,ADA,1,4)}
 const on=PE(t,m('m_a')-.2,m('m_a')+.3),vb=Math.max(end,on*(1-PE(t,T2-.1,T2+.5))),va=Math.max(end,PE(t,T2+.2,T2+.7));
 flashes(bF,n1,BEN,vb*(1-end*.35));flashes(aF,n2,ADA,va*(1-end*.35));
 const nn=nr>=0?nr:p1?n1:n2;
 if(t>m('m_a')-.3&&t<s('m6')){line(g,[mp(-.15,nn),mp(4.6,nn)],INK,1.5,.35*on);dot(g,...mp(0,nn),11,BEN,on,4);dot(g,...mp(ax(nn),nn),11,ADA,on,4);const yy=Math.min(mp(0,nn)[1],mp(0,0)[1]-40);txt(x,'Ben: year '+yrs(nn),M.x+4.75*M.u,yy-14,{size:28,align:'left',color:BEN,a:on});txt(x,'Ada: year '+yrs(nn*.6),M.x+4.75*M.u,yy+28,{size:28,align:'left',color:ADA,a:on})}
 dash([mp(4,0),mp(4,10)],INK,2,.22*a);txt(x,'the star',M.x+4*M.u+18,M.y+48,{size:26,color:DIM,a:PE(t,s('m2',1)+.8,s('m2',1)+1.3)});
 const q=PE(t,s('m1')+.6,s('m1')+1.4),dB=PE(t,m('m_ten')-.1,m('m_ten')+.4),dA=PE(t,m('m_six')-.1,m('m_six')+.4);
 tally(330,'ben',ADA,got(aF,n2),6,q,t,'flashes from Ada',nn,Math.max(end,va,1-on));tally(1590,'ada',BEN,got(bF,n1),10,q,t,'flashes from Ben',.6*nn,Math.max(end,vb,1-on));
 lens(112,'ada',seenAda(n2),Math.min(1,va)*(nr>=0?0:PE(t,T2+1.9,T2+2.3)),t);lens(1808,'ben',seenBen(n1),on*Math.min(1,vb),t); // each telescope shows while its owner's flashes are being counted
 txt(x,'Faces age a little faster than real ones.',350,1056,{size:24,color:DIM,a:win(t,m('m_a')+.2,m('m_a2'),.4)});
 // slow and fast stretches: Ada's on her path, Ben's on his
 const br=(T0,T1,lab,c,a,left)=>{if(a<=0)return;const P0=left?[M.x-26,mp(0,T0)[1]-4]:[M.x+4.32*M.u,mp(0,T0)[1]-4],y1=mp(0,T1)[1]+4,d=left?12:-12;line(g,[[P0[0]+d,P0[1]],[P0[0],P0[1]],[P0[0],y1],[P0[0]+d,y1]],c,3.5,a);txt(x,lab,P0[0]+(left?-16:16),(P0[1]+y1)/2+12,{size:36,font:'Fr',color:c,align:left?'right':'left',a})};
 const z1=PE(t,m('m_a2')-.9,m('m_a2')-.3)*(1-PE(t,T2,T2+.4)),z2=PE(t,m('m_a9')+.5,m('m_a9')+1)*(1-PE(t,T2,T2+.4)),z3=PE(t,m('m_b3')+.1,m('m_b3')+.6),z4=PE(t,m('m_b6')+.3,m('m_b6')+.8);
 br(0,5,'slow: 1',ADA,Math.max(z1,end));br(5,10,'fast: 9',ADA,Math.max(z2,end));br(0,9,'slow: 3',BEN,z3,1);br(9,10,'fast: 3',BEN,z4,1);
 txt(x,'1 + 9 = 10',1590,1045,{size:62,font:'Fr',w:300,color:BEN,a:dB});txt(x,'3 + 3 = 6',330,1045,{size:62,font:'Fr',w:300,color:ADA,a:dA});
 const cap=(str,A,B,c=INK)=>txt(x,str,960,110,{size:50,font:'Fr',color:c,a:win(t,A,B,.35)});
 cap('Ben’s map: he stands still',s('m1')+.4,m('m_a')-.1,BEN);cap('Ben’s flashes, on their way to Ada',m('m_a'),m('m_a2')-.1,BEN);cap('Ada turns, and flies into the flashes',m('m_a2'),T2-.1,ADA);cap('The same years again: Ada’s flashes',T2,m('m_b1')-.1,ADA);cap('Ben has to wait for the news',m('m_b1'),m('m_b4')-.1,BEN);cap('Then the rest arrive, in a rush',m('m_b4'),s('m6')-.1,BEN);cap('They compare notes. They agree.',s('m6'),s('g1')-.3);
 for(const q of[m('m_a2')+.1,m('m_b1')+.2])ring(g,...mp(4,5),18+30*P(t,q,q+1.4),ADA,5,win(t,q,q+1.6,.3)*(1-P(t,q,q+1.6)))}
add(k_('m_ten')+.2,'chime',.7);add(k_('m_six')+.2,'chime',.6);
// ================= the turn is felt (force meters beside the map)
const TT=s('g1',2)+1.15;add(TT,'thud',1);
const kT=[[s('g1')-.4,3.1],[TT,5],[s('g2')-.2,6.8]];
const jolt=w=>w<0?0:Math.exp(-w*1.5)*Math.min(1,w/.07)*(1+.1*Math.sin(w*34)*Math.exp(-w*4));
function meter(X,who,col,name,t,F,a){g.save();const m0=s('g1')-.35,mv=PE(t,m0+.4,m0+1.1);g.globalAlpha=a;bust(g,who,X,lerp(380,330,mv),lerp(430,370,mv),{age:Math.min(10,seg(t,kT))*(who=='ben'?1:.6),look:who=='ben'?1:-1,blink:((t+X)%3.4)<.11?1:0,smile:1-F(t)*1.1});a*=PE(t,m0+.35,m0+.9);g.globalAlpha=a;const y=650,w=190;g.fillStyle='rgba(150,185,240,.07)';g.strokeStyle=rgba(col,.85);g.lineWidth=4;g.beginPath();g.roundRect(X-w,y-38,2*w,76,38);g.fill();g.stroke();line(g,[[X,y-24],[X,y+24]],DIM,2,.6);
 const d=F(t),bx=X+d*(w-42);for(const sd of[-1,1]){const p=[];for(let i=0;i<=26;i++){const q=i/26;p.push([lerp(X+sd*(w-6),bx+sd*26,q),y+(i%2?9:-9)*(q>.04&&q<.96)])}line(g,p,DIM,2.5,.7)}dot(g,bx,y,25,col,1,2.2);
 const Y=850,h=78;line(g,[[X-w,Y],[X+w,Y]],DIM,1.5,.35);const p=[];for(let i=0;i<=190;i++){const q=i/190;p.push([X-w+2*w*q,Y-h*F(t-(1-q)*6.5)])}line(g,p,col,5);dot(g,X+w,Y-h*d,8,col,1,3);g.restore();
 txt(x,'force meter',X,742,{size:26,color:DIM,a});txt(x,name,X,935,{size:40,font:'Fr',color:col,a:a*PE(t,who=='ada'?TT+.1:s('g1',3)-.1,who=='ada'?TT+.5:s('g1',3)+.4)})}
function turn(t){back(t,.85);const a=1,n=seg(t,kT);grid(.8);axes(.7,.7);pathB(1,.45);pathA(1,.45);line(g,[mp(0,0),mp(0,n)],BEN,7);line(g,n>5?[mp(0,0),mp(4,5),mp(ax(n),n)]:[mp(0,0),mp(ax(n),n)],ADA,7);dot(g,...mp(0,n),13,BEN,1,4);dot(g,...mp(ax(n),n),13,ADA,1,4);const w=t-TT;if(w>0)for(let i=0;i<2;i++)ring(g,...mp(4,5),14+(w*(130-i*45)),ADA,5,cl(1-w/1.3));
 meter(330,'ben',BEN,'no change',t,()=>0,a);meter(1590,'ada',ADA,'a jolt at the turn',t,q=>jolt(q-TT),a);txt(x,'The turn',960,90,{size:58,font:'Fr',color:ADA,a:PE(t,s('g1',1)-.05,s('g1',1)+.35)*(1-PE(t,k_('g_c')-.5,k_('g_c')-.1))});{const c=PE(t,k_('g_c')-.05,k_('g_c')+.35),z=PE(t,k_('g_t')-.05,k_('g_t')+.35);txt(x,'Coasting is relative.',930,90,{size:58,font:'Fr',align:'right',a:c});txt(x,'Turning is not.',960,90,{size:58,font:'Fr',color:ADA,align:'left',a:z})}txt(x,'Launch and landing are left out: the twins are side by side then.',960,150,{size:24,color:DIM,a:PE(t,s('g1',2)+1,s('g1',2)+1.6)})}
// ================= bend
function bend(t){back(t,.85);grid(.8);axes(.8,.8);const c=s('g2',1),k=PE(t,c-.1,c+.7),w=t-c;pathB(1,1,7);pathA(1,1,7+2*k);if(k>0){ring(g,...mp(4,5),22+5*Math.sin(t*5),ADA,4,.9*k);if(w>0)ring(g,...mp(4,5),14+w*120,ADA,4,cl(1-w/1.2))}txt(x,'her clock: fine',1500,470,{size:46,font:'Fr',a:PE(t,s('g2')+.7,s('g2')+1.2)});txt(x,'her path: a corner',1500,560,{size:46,font:'Fr',color:ADA,a:k})}
add(s('g2',1)+.3,'whoosh',.4);

const G8=5/3; // years on Ben's map for each of Ada's years
const yrs=v=>(Math.round(v*10+1e-6)/10).toFixed(1).replace(/\.0$/,'');
// Why "now" differs: one flash starts two clocks, on Ben's map and on the map that moves with Ada (outbound).
// On hers the clocks are 4 x 0.6 = 2.4 light-years apart, move left at 0.8c and tick at 0.6. Light from the middle reaches
// the star's clock at 1.2/1.8 and Ben's at 1.2/0.2 = 6 years; by then the star's clock shows 0.6 x (6 - 2/3) = 3.2.
// Ada stands where she and Ben part. The star's clock reaches her at 9, three of her years later, reading 0.6 x (9 - 2/3) = 5; Ben's then reads 0.6 x 3 = 1.8.
const N1=1.2/1.8,VQ=6/(k_('o_late')+.5-k_('o_in')+.3),Q0_=-1.05,kN=[[k_('o_in')-.3+Q0_/VQ,Q0_],[k_('o_late')+.5,6],[k_('q_run')+.4,6.4],[k_('q_5')-.2,9]],tN0=k_('o_in')-.3,tN1=tN0+N1/VQ;
function nowS(t){back(t,.85);const Y=430,r=90,us=150,tA=k_('n_tog')+.2,D5=k_('n_5b')+.3-tA,F1=D5/2.5,f1=tA-F1,sw=PE(t,kN[0][0]-1.1,kN[0][0]-.4),a1=PE(t,k_('n_back')-.1,k_('n_back')+.5),a2=1-PE(t,k_('n_back')-.5,k_('n_back')-.1);
 const ck=(X,c,v,nm,a,da=1,r_=r)=>{if(a<=0)return;dial(g,X,Y,r_,v/12,c,a);txt(x,yrs(v),X,Y+r+66,{size:58,font:'Fr',color:c,a:a*da});txt(x,nm,Math.min(X,1745),Y-r-24,{size:30,color:c,a})};
 const pulse=(X0,X1,a)=>{if(a<=0)return;const d=Math.sign(X1-X0)*Math.min(90,Math.abs(X1-X0));line(g,[[X1-d,Y],[X1,Y]],'#fff3c8',9,.6*a);dot(g,X1,Y,13,'#ffe9a0',a,5)};
 const eq=(str,sub,X,y,a,c=INK)=>{txt(x,str,X,y,{size:54,font:'Fr',color:c,a});txt(x,sub,X,y+46,{size:27,color:DIM,a})};
 const span=(A,B,y,a,c)=>{line(g,[[A,y],[B,y]],c,3,.8*a);for(const X of[A,B])line(g,[[X,y-14],[X,y+14]],c,3,.8*a)};
 // the question: what is Ben doing right now?
 if(a2>0){const a=a2*PE(t,s('n1')-.1,s('n1')+.5),n=PE(t,k_('n1_1')-.1,k_('n1_1')+.4),q=PE(t,k_('n1_2')-.1,k_('n1_2')+.6),z=PE(t,k_('n1_2')+2,k_('n1_2')+2.6);
  txt(x,'now',960,lerp(480,230,q),{size:190,font:'FrI',w:300,a:a*n});g.save();g.globalAlpha=a;bust(g,'ada',1500,620,420,{age:3,look:-1,blink:(t%3.3)<.11?1:0});bust(g,'ben',420,620,420,{age:1.8,look:1,blink:((t+1)%3.6)<.11?1:0});g.restore();
  dash([[640,620],[1280,620]],INK,3,.5*a);txt(x,'light-years apart',960,680,{size:30,color:DIM,a});txt(x,'What is Ben doing right now?',960,960,{size:58,font:'Fr',a:a*z})}
 if(sw<1&&a1>0){const a=a1*cl(1-2*sw),A=660,B=1260,k=cl((t-f1)/F1),v=5*P(t,tA,tA+D5),b2=PE(t,k_('n_clock')+.2,k_('n_clock')+.8),d4=PE(t,k_('n_clock')+.9,k_('n_clock')+1.4);
  txt(x,'Ben’s map: both clocks stand still',960,120,{size:48,font:'Fr',color:BEN,a});line(g,[[A+r,Y],[B-r,Y]],DIM,2,.35*a*b2);ck(A,BEN,v,'Ben’s clock',a);ck(B,INK,v,'the star’s clock',a*b2);
  span(A,B,Y+230,a*d4,DIM);txt(x,'4 light-years',960,Y+205,{size:36,font:'Fr',a:a*d4});
  const ov=win(t,k_('n_tog')-.1,1e9,.4);if(ov>0){const gx=lerp(A,B,v/5);dot(g,gx,Y+230,13,ADA,a*ov,5);txt(x,v>0?'Ada '+yrs(.6*v):'Ada leaves',gx,Y+286,{size:32,font:'Fr',color:ADA,a:a*ov});
   txt(x,v>=5-1e-6?'She arrives: both clocks say 5':'Both start at 0, just as Ada leaves',960,960,{size:42,font:'Fr',a:a*(v>=5-1e-6?PE(t,k_('n_5b')+.3,k_('n_5b')+.7):win(t,k_('n_tog')+.3,k_('n_five')-.1,.4))})}
  if(t<f1)ring(g,960,Y,16+3*Math.sin(t*6),'#ffe9a0',3,.8*a*PE(t,k_('n_flash')+.6,k_('n_flash')+1.2));else if(k<1){pulse(960,960-300*k,a);pulse(960,960+300*k,a)}
  txt(x,'The same distance each way, at the same speed',960,960,{size:42,font:'Fr',a:a*win(t,k_('n_same')-.3,k_('n_tog')+.1,.4)})}
 if(sw>0){const a=cl(2*sw-1),q=seg(t,kN),M=1490,A=M-1.2*us-.8*q*us,B=A+2.4*us,XA=M-6*us,on=PE(q,5.8,6),n=Math.max(0,q-6),c9=PE(t,k_('q_ag')-.2,k_('q_ag')+.4),bv=.6*n;
  txt(x,'Ada’s map going out: she stands still',960,90,{size:46,font:'Fr',color:ADA,a});txt(x,'Both clocks move left at 80% of light speed.',960,140,{size:28,color:DIM,a});line(g,[[A+r,Y],[B-r,Y]],DIM,2,.35*a);
  dash([[XA,690],[XA,770]],ADA,2.5,.6*a);if(q<=0)ring(g,M,Y,16,'#ffe9a0',3,.8*a*PE(q,-.4,-.15));
  const dB=q<6?0:PE(t,k_('q_b2')-.1,k_('q_b2')+.3),dS=PE(t,k_('q_5')+1,k_('q_5')+1.4);
  ck(A,BEN,bv,'Ben’s clock',a,dB,62);ck(B,INK,.6*Math.max(0,q-N1),'the star’s clock',a,dS,62); // the figures wait for the voice; the hands don't
  if(q>0&&q<6)pulse(M,M-q*us,a);if(q>0&&q<N1)pulse(M,M+q*us,a);
  if(q<9)for(const X of[A,B])arrow(X,Y+r+100,a*(q>Q0_?1:0));
  span(A,B,Y+r+150,a*win(t,kN[0][0]-.7,tN1-.05,.4),'#ffd27a');{const o=a*win(t,kN[0][0]-.7,k_('o_out')-.2,.4);txt(x,'2.4 light-years apart on her map, not 4',1330,836,{size:36,font:'Fr',color:'#ffd27a',a:o});txt(x,'Drawn to the same scale as before.',1330,884,{size:28,color:DIM,a:o})};
  const e0=PE(t,tN1,tN1+.4)*(1-PE(t,k_('q_run')-2,k_('q_run')-1.6));txt(x,'starts early',B,Y+r+152,{size:36,font:'Fr',color:INK,a:a*e0});txt(x,'starts late',A,Y+r+152,{size:36,font:'Fr',color:BEN,a:a*PE(t,kN[1][0],kN[1][0]+.4)*(1-PE(t,k_('q_run')-2,k_('q_run')-1.6))});
  txt(x,'For Ada, they never started together.',1330,850,{size:44,font:'Fr',a:a*win(t,k_('o_not')+.3,k_('q_run')-.2,.4)});
  g.save();g.globalAlpha=a*(.3+.7*on);bust(g,'ada',XA,860,220,{age:n,look:q>8?.6:-1,blink:(t%3.4)<.11?1:0});g.restore();txt(x,'Ada '+yrs(n),XA,1022,{size:40,font:'Fr',color:ADA,a:a*on});txt(x,'Ada’s place on this map',XA,1016,{size:26,color:DIM,a:a*(1-on)});
  const X=1350;txt(x,'Same place, same moment: every map agrees on this 5.',X,836,{size:34,font:'Fr',color:INK,a:a*c9*(1-PE(t,k_('q_far')+.1,k_('q_far')+.5))});
  ring(g,B,Y,78+4*Math.sin(t*5),ADA,5,a*c9*(1-PE(t,k_('q_far')-.2,k_('q_far')+.3)));ring(g,A,Y,78+4*Math.sin(t*5),BEN,5,a*PE(t,k_('q_far'),k_('q_far')+.5));
  span(A,B,Y+r+110,a*PE(t,k_('q_far')+1.4,k_('q_far')+1.9),DIM);{const z=PE(t,k_('q_b2')+1.1,k_('q_b2')+1.5),z0=PE(t,k_('q_b2')+.7,k_('q_b2')+1.05),f=PE(t,k_('q_far')+1.4,k_('q_far')+1.9);txt(x,'behind',(A+B)/2,Y+r+164,{size:34,font:'Fr',a:a*f*(1-z0)});txt(x,'5 − 1.8 = 3.2 behind',(A+B)/2,Y+r+164,{size:34,font:'Fr',a:a*z})}
  eq('3 × 0.6 = 1.8','Ben’s clock “now”, on her map going out',X,836,a*win(t,k_('q_b2')-.1,k_('q_both')-.1,.4),BEN);txt(x,'This is how both twins can be right:',X,830,{size:40,font:'Fr',a:a*PE(t,k_('q_both')+.1,k_('q_both')+.6)});txt(x,'they disagree about which',X,905,{size:50,font:'Fr',color:ADA,a:a*PE(t,k_('q_both2')-.1,k_('q_both2')+.5)});txt(x,'moments are “the same time”.',X,965,{size:50,font:'Fr',color:ADA,a:a*PE(t,k_('q_both2')-.1,k_('q_both2')+.5)});}}
const arrow=(X,y,a)=>{line(g,[[X+46,y],[X-46,y]],DIM,4,a);line(g,[[X-28,y-14],[X-46,y],[X-28,y+14]],DIM,4,a)};
add(k_('n1_1'),'chime',.4);{const tA=k_('n_tog')+.2,D5=k_('n_5b')+.3-tA;add(tA-D5/2.5,'flash',.5);for(const i of[0,1])add(tA,'tick',i)}add(k_('n_5b')+.3,'chime',.5);add(tN0,'flash',.5);add(tN1,'tick',1);add(kN[1][0],'tick',0);add(k_('q_5')+1.1,'chime',.5);add(k_('q_b2')+.1,'chime',.5);
// The same flash on the map that moves with Ada on the way home: both clocks move right at 0.8, so Ben's runs into the light (0.667) and the star's
// is caught at 6. By then Ben's clock shows 0.6 x (6 - 0.667) = 3.2, and it stays 3.2 ahead. When the star's clock says 5 (time 14.33), Ben's says 8.2.
const IQ=[k_('i_in')-.1,k_('i_star')+1.5,k_('i_82')-.2],QE=6+5/.6;
function homeS(t){back(t,.85);const Y=430,us=200,m=k_,o1=1-PE(t,m('i_map')+1.7,m('i_map')+2.3),o2=PE(t,m('i_map')+2.05,m('i_map')+2.7),nw=PE(t,m('i_map')-.05,m('i_map')+.4),n0=PE(t,m('i_map')-.5,m('i_map')-.1);
 txt(x,'Ada’s map going out',960,90,{size:46,font:'Fr',color:ADA,a:1-n0});txt(x,'Ada’s new map, coming home: she stands still',960,90,{size:46,font:'Fr',color:ADA,a:nw});txt(x,'Now both clocks move right at 80% of light speed.',960,142,{size:28,color:DIM,a:PE(t,m('i_map')+.8,m('i_map')+1.4)});
 const rarr=(X,y,a)=>{line(g,[[X-46,y],[X+46,y]],DIM,4,a);line(g,[[X+28,y-14],[X+46,y],[X+28,y+14]],DIM,4,a)};
 const ck=(X,c,v,nm,a,da=1)=>{if(a<=0)return;dial(g,X,Y,90,v/12,c,a);txt(x,yrs(v),X,Y+156,{size:58,font:'Fr',color:c,a:a*da});txt(x,nm,X,Y-114,{size:30,color:c,a})};
 if(o1>0){const A=700,B=1180,w=t-m('i_turn')-.35;line(g,[[A+90,Y],[B-90,Y]],DIM,2,.35*o1);dial(g,A,Y,90,1.8/12,BEN,o1);txt(x,'Ben’s clock',A,Y-114,{size:30,color:BEN,a:o1});txt(x,'1.8',A,Y+156,{size:58,font:'Fr',color:BEN,a:o1*(1-n0)});txt(x,'?',A,Y+156,{size:58,font:'Fr',color:BEN,a:o1*nw});ck(B,INK,5,'the star’s clock',o1);ring(g,B,Y,102+4*Math.sin(t*5),ADA,5,o1*win(t,m('i_five')-.1,m('i_map')+.6,.3));
  for(const X of[A,B]){arrow(X,Y+205,o1*(1-n0));rarr(X,Y+205,o1*nw)}g.save();g.globalAlpha=o1;bust(g,'ada',B,830,250,{age:3,look:lerp(1,-1,PE(t,m('i_turn')+.3,m('i_turn')+.8)),blink:(t%3.4)<.11?1:0});g.restore();txt(x,'Ada 3',B,1010,{size:40,font:'Fr',color:ADA,a:o1});if(w>0&&w<1.4)for(let i=0;i<2;i++)ring(g,B,800,40+w*(200-i*60),ADA,5,o1*cl(1-w/1.3))}
 if(o2>0){const q=t<IQ[0]?-.7*(1-P(t,IQ[0]-.9,IQ[0])):t<IQ[1]?6*P(t,IQ[0],IQ[1]):6+5/.6*P(t,IQ[1],IQ[2]),cam_=(.8*Math.max(0,q-3.2)*us),M=520+.8*q*us-cam_,A=M-1.2*us,B=M+1.2*us,F0=520-cam_,bv=.6*Math.max(0,q-N1),sv=.6*Math.max(0,q-6),a=o2;
  // the ruler of her new map: one mark for each light-year; the picture follows the clocks along it
  for(let i=-3;i<16;i++){const X=F0+i*us;if(X>-50&&X<2000)line(g,[[X,Y+262],[X,Y+282]],ADA,3,.45*a)}line(g,[[0,Y+272],[W,Y+272]],ADA,2,.3*a);
  line(g,[[A+90,Y],[B-90,Y]],DIM,2,.35*a);ck(A,BEN,bv,'Ben’s clock',a,q>=N1?1:.0);ck(B,INK,sv,'the star’s clock',a,q>=6?1:0);for(const X of[A,B])rarr(X,Y+205,a);
  const pulse=(X0,X1,a)=>{if(a<=0)return;const d=Math.sign(X1-X0)*Math.min(90,Math.abs(X1-X0));line(g,[[X1-d,Y],[X1,Y]],'#fff3c8',9,.6*a);dot(g,X1,Y,13,'#ffe9a0',a,5)};
  if(q<=0)ring(g,M,Y,16,'#ffe9a0',3,.8*a);if(q>0&&q<N1)pulse(F0,F0-q*us,a);if(q>0&&q<6)pulse(F0,F0+q*us,a);
  const tN=IQ[0]+N1/6*(IQ[1]-IQ[0]);txt(x,'starts early',A,Y+335,{size:44,font:'Fr',color:BEN,a:a*win(t,tN,m('i_beh')-.2,.35)});txt(x,'starts late',B,Y+335,{size:44,font:'Fr',a:a*win(t,IQ[1],m('i_beh')-.2,.3)});
  txt(x,'the same flash, on her new map',A+1.2*us,Y+335,{size:40,font:'FrI',color:'#ffe3a0',a:a*(1-PE(t,tN-.35,tN))});txt(x,'The picture follows the clocks along her map.',470,1040,{size:24,color:DIM,a:a*win(t,IQ[1]+.3,IQ[2],.4)});
  // behind, then ahead
  const sp_=(A,B,y,a)=>{line(g,[[A,y],[B,y]],INK,3,.8*a);for(const X of[A,B])line(g,[[X,y-14],[X,y+14]],INK,3,.8*a)};const ah=PE(t,m('i_ah')+.1,m('i_ah')+.6);
  txt(x,'going out: Ben’s clock 3.2 behind',640,850,{size:42,font:'Fr',color:DIM,a:a*PE(t,m('i_beh')-.1,m('i_beh')+.4)*(1-PE(t,m('i_82')-.3,m('i_82')+.1))});txt(x,'coming home: 3.2 ahead',640,925,{size:54,font:'Fr',color:BEN,a:a*ah*(1-PE(t,m('i_82')-.3,m('i_82')+.1))});
  const XA=F0+(1.2+.8*QE)*us;if(XA<2200){g.save();g.globalAlpha=a;bust(g,'ada',XA,845,230,{age:3,look:-1,blink:(t%3.4)<.11?1:0});g.restore();txt(x,'Ada 3',XA,1012,{size:40,font:'Fr',color:ADA,a})}
  ring(g,B,Y,102+4*Math.sin(t*5),ADA,5,a*PE(t,IQ[2],IQ[2]+.4));const z=PE(t,m('i_82')-.1,m('i_82')+.4);ring(g,A,Y,102+4*Math.sin(t*5),BEN,5,a*z);txt(x,'5 + 3.2 = 8.2',620,880,{size:72,font:'Fr',color:BEN,a:a*z});txt(x,'Ben’s clock “now”, just after the turn',620,936,{size:30,color:DIM,a:a*z})}}
add(k_('i_turn')+.3,'turn',.7);add(IQ[0],'flash',.5);add(IQ[0]+N1/6*(IQ[1]-IQ[0]),'tick',0);add(IQ[1],'tick',1);add(k_('i_ah')+.1,'chime',.4);add(k_('i_82')+.1,'chime',.6);
const kS=[[k_('y_line')+.3,0],[k_('y_18')+2.3,3]];
const SWG=[k_('y_jump')-.3,k_('y_jump')+2.3],SF=[k_('y_soft')+.9,e('x4')+.9];
function stay(t){back(t,.85);const m=k_,n=seg(t,kS),f=PE(t,SWG[0],SWG[1]),soft=PE(t,m('y_soft')-.1,m('y_soft')+.6),sw=E(P(t,SF[0],SF[1])),ben0=n<3?.6*n:lerp(1.8,8.2,f),a0=PE(t,s('x4')-.2,s('x4')+.4),LX=640,LY=985,u=82,Lp=(T,X)=>[LX+X*u*1.35,LY-T*u],w=.9;
 // the gentler turn: her speed changes evenly from 0.8 out to 0.8 home over 2w years; "now" is tilted by her speed at each moment
 const xs=T=>T<5-w?.8*T:T>5+w?.8*(10-T):.8*(5-w)+.8*((T-5+w)-(T-5+w)**2/(2*w)),vs=T=>T<5-w?.8:T>5+w?-.8:.8*(1-(T-5+w)/w),TS=5-w+2*w*sw,benS=TS-vs(TS)*xs(TS);
 const TA_=n*G8,XA=ax(TA_),ben=lerp(ben0,benS,soft),L=Lp;
 // the chart is stretched sideways by 1.35 to open it up; years and light-years have their own scales
 dash([L(0,4),L(10.2,4)],INK,2,.3*a0);txt(x,'the star',L(0,4)[0]+18,L(.15,0)[1],{size:28,color:DIM,align:'left',a:a0});txt(x,'Ben’s map',L(0,2)[0],160,{size:30,color:DIM,a:a0});
 line(g,[L(0,0),L(10,0)],BEN,6,.4);line(g,[L(0,0),L(5,4),L(10,0)],ADA,6,.4*(1-.6*soft));line(g,[L(0,0),L(TA_,XA)],ADA,8,1-soft);
 if(soft>0){const p=[];for(let i=0;i<=60;i++){const T=10*i/60;p.push(L(T,xs(T)))}line(g,p,ADA,7,.85*soft);for(let i=0;i<=14;i++){const k=i/14;if(k>sw+1e-6)break;const T=5-w+2*w*k;line(g,[L(T-vs(T)*xs(T),0),L(T,xs(T))],INK,2,.3*soft)}}
 if(f>0){g.save();g.globalAlpha=.16*(1-soft);g.fillStyle=INK;g.beginPath();g.moveTo(...L(5,4));g.lineTo(...L(1.8,0));g.lineTo(...L(ben0,0));g.fill();g.restore()}
 line(g,[L(0,0),L(Math.min(ben,1.8),0)],BEN,10);if(f>0)line(g,[L(1.8,0),L(ben0,0)],'#ffffff',10,.7*(1-.5*soft));
 for(let i=1;i<=10;i++)dot(g,...L(i,0),8,BEN,ben>=i-.01?1:.5,3);for(let i=1;i<=6;i++)dot(g,...L(i*G8,ax(i*G8)),8,ADA,(n>=i-.01?1:.5)*(1-soft),3);
 const NA=soft>0?[lerp(L(TA_,XA)[0],L(TS,xs(TS))[0],soft),lerp(L(TA_,XA)[1],L(TS,xs(TS))[1],soft)]:L(TA_,XA),NB=L(ben,0),pu=1+.8*win(t,k_('y_now'),k_('y_now')+1.8,.4)*Math.abs(Math.sin((t-k_('y_now'))*4));line(g,[NB,NA],INK,5*pu,.95*PE(t,k_('y_line')-.2,k_('y_line')+.2));dot(g,...NB,15,BEN,1,4);dot(g,...NA,15,ADA,1,4);
 txt(x,'Ben '+yrs(ben),LX-30,NB[1]+14,{size:54,font:'Fr',color:BEN,align:'right',a:a0*(1-soft)});txt(x,'Ada '+yrs(n),NA[0]+34,NA[1]+14,{size:46,font:'Fr',color:ADA,align:'left',a:a0*(1-soft)});
 txt(x,'her “now”',(NA[0]+NB[0])/2+(f>.5?-64:-46),(NA[1]+NB[1])/2+(f>.5?58:-26),{size:34,font:'FrI',a:PE(n,1.3,1.8)*(1-win(t,SWG[0]-.3,SWG[1]+.2,.3))*(1-soft)});
 const wt=t-SWG[0]-.1;if(wt>0&&wt<1.4)for(let i=0;i<2;i++)ring(g,...L(5,4),14+wt*(110-i*40),ADA,5,cl(1-wt/1.3));
 txt(x,'6.4 years',L(5,1.25)[0],L(5,0)[1]+14,{size:58,font:'Fr',a:PE(t,k_('y_miss')-.1,k_('y_miss')+.4)*(1-soft)});
 // where his ten years are, on her two maps
 {const X=1420,o=(z)=>PE(t,m('y_miss')+z,m('y_miss')+z+.4)*(1-soft),r=(y,v,l,c,a)=>{txt(x,v,X+110,y,{size:58,font:'Fr',color:c,align:'right',a});txt(x,l,X+140,y-4,{size:32,color:DIM,align:'left',a})};r(360,'1.8','going out',BEN,o(.2));r(440,'6.4','at the turn',INK,o(.6));r(520,'1.8','coming home',BEN,o(1));line(g,[[X,548],[X+370,548]],INK,3,.6*o(1.3));r(615,'10','years for Ben',BEN,o(1.4))}
 txt(x,'What Ada calls “now”, just before and after the turn',960,90,{size:44,font:'Fr',color:ADA,a:a0*(1-PE(t,k_('y_noth')-.6,k_('y_noth')-.1))});txt(x,'Ben didn’t jump 6.4 years. Her “now” did.',960,90,{size:52,font:'Fr',a:PE(t,k_('y_noth')-.1,k_('y_noth')+.4)*(1-soft)});txt(x,'A gentler turn: her “now” sweeps instead of jumping',960,90,{size:48,font:'Fr',color:ADA,a:PE(t,m('y_soft')+.5,m('y_soft')+1)})}
add(SWG[0],'whoosh',.9);add(lerp(...SWG,.45),'whoosh',.7);add(SWG[1]-.4,'thud',.6);add(SWG[1]+.1,'chime',.5);add(SF[0],'whoosh',.5);
// The same trip, seen twice: Ben on Ada's map ("now"), and Ben in her telescope (old light). n = Ada's own years.
const kV=[[k_('w_go'),0],[k_('w_one')+.5,3],[k_('w_nine')-.1,3],[k_('w_nine')+1.9,6]],tJ=k_('w_one')+.9;
function views(t){back(t,.85);const V0=s('v1'),n=seg(t,kV),J=PE(t,tJ,tJ+.35),mapB=n<=3?.6*n+6.4*J:8.2+.6*(n-3),see=n<=3?n/3:1+3*(n-3),a=PE(t,V0-.2,V0+.3),A=480,B=1440,c=960,Y=400;
 txt(x,'On her map, right now',A,120,{size:46,font:'Fr',color:BEN,a});txt(x,'In her telescope',B,120,{size:46,font:'Fr',color:INK,a});
 dial(g,A,Y,190,mapB/12,BEN,a);scope(B,Y,225,'ben',see,a,t);
 for(const[X,v,q]of[[A,mapB,J>0&&J<1],[B,see,0]]){txt(x,yrs(v),X,770,{size:130,font:'Fr',w:300,color:q?INK:BEN,a});txt(x,(yrs(v)=='1'?'year':'years')+' for Ben',X,820,{size:28,color:DIM,a})}
 const w=t-tJ;if(w>0&&w<1.2)ring(g,A,Y,200+w*150,INK,5,.8*(1-w/1.2));
 const h=PE(t,tJ+.3,tJ+.8)*(1-PE(t,k_('w_nine')-.1,k_('w_nine')+.2));txt(x,'jumps 1.8 → 8.2',A,880,{size:38,font:'Fr',color:INK,a:h});txt(x,'no jump: still 1',B,880,{size:38,font:'Fr',color:INK,a:h});
 const z=PE(t,kV[3][0]-.2,kV[3][0]+.2);txt(x,'1.8 + 6.4 + 1.8 = 10',A,880,{size:42,font:'Fr',color:BEN,a:z});txt(x,'1 + 9 = 10',B,880,{size:42,font:'Fr',color:INK,a:z});
 // Ada's own clock
 g.save();g.globalAlpha=a;bust(g,'ada',c,470,250,{age:n,look:-1,blink:((t+1)%3.7)<.11?1:0});g.restore();txt(x,'Ada '+yrs(n),c,650,{size:46,font:'Fr',color:ADA,a});
 const P0=q=>[lerp(560,1360,q/6),1006];line(g,[P0(0),P0(6)],ADA,4,.3*a);line(g,[P0(0),P0(n)],ADA,7,a);for(let i=0;i<=6;i++)dot(g,...P0(i),6,ADA,(n>=i-.01?1:.4)*a,3);dot(g,...P0(n),12,ADA,a,4);txt(x,'turn',P0(3)[0],1048,{size:26,color:INK,a});txt(x,'goodbye',P0(0)[0],1048,{size:26,color:DIM,a});txt(x,'reunion',P0(6)[0],1048,{size:26,color:DIM,a});txt(x,'Real light would also change color.',1440,966,{size:24,color:DIM,a})}
add(tJ,'whoosh',.8);add(tJ+.3,'thud',.5);for(let i=2;i<=10;i++)add(lerp(kV[2][0],kV[3][0],(i-1)/9),'tick',i%2);add(kV[3][0],'chime',.7);
// ================= roads
const RD=(()=>{const A=[330,650],B=[1590,650],n=240,a=[],b=[];for(let i=0;i<=n;i++){const u=i/n;a.push([lerp(A[0],B[0],u),650+10*Math.sin(u*6.28)]);b.push([lerp(A[0],B[0],u)+90*Math.sin(u*12.566)*Math.sin(u*3.14),650-430*Math.max(0,Math.sin(u*Math.PI))**1.1+34*Math.sin(u*15.7)*Math.sin(u*3.14)])}const len=p=>{const c=[0];for(let i=1;i<p.length;i++)c.push(c[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));return c};return{A,B,a,b,la:len(a),lb:len(b)}})();
const[rc,rx]=mk(W,H);{const r=rng(21),G=rx.createLinearGradient(0,0,0,H);G.addColorStop(0,'#0c1a22');G.addColorStop(1,'#0a1218');rx.fillStyle=G;rx.fillRect(0,0,W,H);for(let k=0;k<17;k++){rx.strokeStyle='rgba(90,140,130,.13)';rx.lineWidth=1.5;const cx=300+r()*1400,cy=120+r()*850,b=r()*6;for(let q=1;q<6;q++){rx.beginPath();for(let a=0;a<=64;a++){const A=a/64*6.283,R=q*(26+k)*(1+.22*Math.sin(A*2+b)+.12*Math.sin(A*3+b*2));rx[a?'lineTo':'moveTo'](cx+R*1.5*Math.cos(A),cy+R*Math.sin(A))}rx.closePath();rx.stroke()}}for(const c of[RD.A,RD.B])for(let i=0;i<190;i++){const a=r()*6.28,R=r()**1.7*105;rx.fillStyle=`rgba(255,${195+r()*50|0},${120+r()*80|0},${.3+r()*.7})`;rx.fillRect(c[0]+Math.cos(a)*R*1.2,c[1]+Math.sin(a)*R,2+r()*3,2+r()*3)}}
const at=(p,l,k)=>{const d=k*l[l.length-1];let i=1;while(i<l.length-1&&l[i]<d)i++;const f=(d-l[i-1])/(l[i]-l[i-1]);return[lerp(p[i-1][0],p[i][0],f),lerp(p[i-1][1],p[i][1],f),i]};
function odo(v,X,y,c,a){if(a<=0)return;const d=String(Math.floor(v)).padStart(3,'0');for(let i=0;i<3;i++){g.save();g.globalAlpha=a;g.fillStyle='#0a0d14';g.strokeStyle=c;g.lineWidth=3;g.beginPath();g.roundRect(X-108+i*74,y-62,66,88,8);g.fill();g.stroke();g.restore();txt(x,d[i],X-75+i*74,y+8,{size:62,font:'JetBrains Mono',a})}txt(x,'miles',X+136,y+6,{size:32,color:DIM,align:'left',a})}
function road(t){F.drawImage(rc,0,0);const k=PE(t,s('g3')+.1,s('g3')+1.6),d=P(t,s('g3',1)-.2,s('g3',1)+2.6);const r=(p,l,c,z)=>{const n=Math.max(2,Math.floor(p.length*z)),q=p.slice(0,n);line(g,q,'#2c3642',26);line(g,q,c,4,.55);const e=E(d),a=at(p,l,e);if(d>0)line(g,p.slice(0,a[2]).concat([a]),c,7);dot(g,a[0],a[1],13,c,k,6)};r(RD.a,RD.la,BEN,k);r(RD.b,RD.lb,ADA,k);
 const e2=E(d),R=RD.lb.at(-1)/RD.la.at(-1),a=PE(t,s('g3')+1.4,s('g3')+2);odo(60*e2,900,790,BEN,a);odo(60*R*e2,900,400,ADA,a);txt(x,'Same start. Same finish. Different distance.',960,990,{size:46,font:'Fr',a:PE(t,s('g3',1)+1.5,s('g3',1)+2.1)})}
add(s('g3',1)-.1,'whoosh',.35);
// ================= odometer for time
const SW=s('g4',1)+.3,SWD=4.6,ZD=s('g5',2)+.2,kD=[[0,0],[1.7,3],[2.3,3],[3.6,4],[4.4,4],[6.0,4.9]];for(let i=1;i<=10;i++)add(SW+SWD*i/10,'tick',0);for(let i=1;i<=6;i++)add(SW+SWD*i/6,'tick',1);
function odoT(t){back(t,.85);grid(.8);axes(.8,.8);const z1=s('g5',1)+.2,u=t-ZD,fr=10*P(t,SW,SW+SWD),dt=t>z1;
 const sm=(t,k)=>{for(let i=0;i<k.length-1;i++)if(t<k[i+1][0])return lerp(k[i][1],k[i+1][1],E(cl((t-k[i][0])/(k[i+1][0]-k[i][0]))));return k[k.length-1][1]},bx=u>0?sm(u,kD):4*(1-PE(t,z1,z1+2)),be=bx/5,tau=10*Math.sqrt(1-be*be),T_=q=>mp(q<5?bx*q/5:bx*(10-q)/5,q);
 pathB(1,1,u<0&&t>z1+1.6?10:6);if(u>0)for(let i=1;i<=8;i++){const q=i*.6;if(q<bx)line(g,[mp(0,0),mp(q,5),mp(0,10)],ADA,1.5,.22)}
 line(g,[mp(0,0),mp(bx,5),mp(0,10)],ADA,6,u<0&&bx<.02?.5:1);
 if(t>SW-.3&&!dt){const a=win(t,SW-.3,z1,.3);line(g,[mp(-.2,fr),mp(4.6,fr)],INK,2,.5*a);dot(g,...mp(0,fr),11,BEN,a,4);dot(g,...T_(fr),11,ADA,a,4)}
 for(let i=1;i<=10;i++)if(fr>=i-.001)dot(g,...mp(0,i),10,BEN,1,3);for(let i=1;i<=Math.floor(tau+1e-6);i++)if(fr>=10*i/tau-.001)dot(g,...T_(10*i/tau),10,ADA,1,3);
 const a=PE(t,s('g4',1)-.1,s('g4',1)+.4),oth=dt&&Math.abs(bx-4)>.01;
 txt(x,'BEN’S CLOCK',430,400,{size:24,sp:6,w:600,color:BEN,a});txt(x,String(Math.floor(fr+.001)),430,540,{size:150,font:'Fr',w:300,a});txt(x,Math.floor(fr+.001)==1?'year':'years',430,600,{size:34,color:DIM,a});
 txt(x,oth?'A CLOCK ON THIS PATH':'ADA’S CLOCK',1500,400,{size:24,sp:6,w:600,color:ADA,a});txt(x,dt?yrs(tau):String(Math.floor(.6*fr+.001)),1500,540,{size:150,font:'Fr',w:300,a});txt(x,!dt&&Math.floor(.6*fr+.001)==1?'year':'years',1500,600,{size:34,color:DIM,a});
 txt(x,'A clock is an odometer for time',960,110,{size:52,font:'Fr',a:PE(t,s('g4')-.2,s('g4')+.4)*(1-PE(t,s('g5')-.1,s('g5')+.3))});txt(x,'Straight path, most time',960,110,{size:52,font:'Fr',color:BEN,a:win(t,z1+1.7,ZD+.2,.35)});txt(x,'Bigger detour, less time',960,110,{size:52,font:'Fr',color:ADA,a:PE(t,ZD+.3,ZD+.7)})}
add(s('g5',1)+.3,'whoosh',.5);add(ZD+.3,'whoosh',.5);
// ================= the puzzle: on her maps, where did Ben's years go?
function gone(t){back(t,.85);const X0=330,U=126,Y=730,A=PE(t,k_('j_obj')-.3,k_('j_obj')+.4),a=PE(t,k_('j_a')-.1,k_('j_a')+.5),b=PE(t,k_('j_b')-.1,k_('j_b')+.5),d=PE(t,k_('j_d')+.9,k_('j_d')+2.6),f=PE(t,k_('j_f')-.1,k_('j_f')+.5),PX=v=>X0+v*U;
 const A0=PE(t,k_('j_na')-.1,k_('j_na')+.5);txt(x,'Ada is younger. Settled.',960,540,{size:88,font:'Fr',w:300,a:win(t,s('j1')-.1,k_('j_na')-.1,.3)});txt(x,'A second question',960,110,{size:56,font:'Fr',a:win(t,k_('j_na'),k_('j_obj')-.1,.3)});txt(x,'On Ada’s maps',960,110,{size:56,font:'Fr',color:ADA,a:A});txt(x,'one going out, one coming home',960,164,{size:30,color:DIM,a:A});
 g.save();g.globalAlpha=A0;bust(g,'ada',640,350,330,{age:3,look:1,blink:(t%3.3)<.11?1:0,smile:.6});g.globalAlpha=A;bust(g,'ben',1280,350,330,{age:lerp(1.8,10,d),look:-1,blink:((t+1)%3.6)<.11?1:0});g.restore();dial(g,430,330,70,t*.3,ADA,A);dial(g,1490,330,70,t*.18,BEN,A);txt(x,'stands still',640,560,{size:30,color:DIM,a:A});txt(x,'moves, so his clock runs at 60%',1280,560,{size:30,color:DIM,a:A});
 const ba=PE(t,k_('j_a')-.4,k_('j_a')+.2);line(g,[[PX(0),Y],[PX(10),Y]],BEN,4,.3*ba);for(let i=0;i<=10;i++){line(g,[[PX(i),Y-12],[PX(i),Y+12]],BEN,3,.5*ba);if(i==0||i==10&&d>0)txt(x,i?'10':'0',PX(i)+(i?36:-30),Y+12,{size:34,font:'Fr',color:BEN,a:i?d:ba})}txt(x,'years of Ben’s life',PX(0)-20,Y+12,{size:26,color:DIM,align:'right',a:0});
 const w=(t,m)=>1.8*P(t,m,m+1.6),bar=(v,n,lab,k)=>{if(k<=0||n<=0)return;g.save();g.globalAlpha=k;g.fillStyle=BEN;g.beginPath();g.roundRect(PX(v),Y-26,n*U,52,8);g.fill();g.restore();txt(x,'1.8',PX(v)+.9*U,Y-46,{size:46,font:'Fr',color:BEN,a:k*P(n,1.5,1.8)});txt(x,lab,PX(v)+.9*U,Y+62,{size:28,color:INK,a:k*P(n,1.5,1.8)})};txt(x,'3 years × 60% = 1.8',PX(6),Y-46,{size:46,font:'Fr',a:win(t,k_('j_18')-.1,k_('j_d')+.5,.4)});
 bar(0,w(t,k_('j_18')-1.5),'going out',a);bar(lerp(1.8,8.2,d),w(t,k_('j_b')+.5),'coming home',b);
 const c=win(t,k_('j_c'),k_('j_d')+.9,.35);line(g,[[PX(0),Y+92],[PX(0),Y+106],[PX(3.6),Y+106],[PX(3.6),Y+92]],INK,3,.8*c);txt(x,'3.6 years',PX(1.8),Y+158,{size:46,font:'Fr',a:c});
 if(d>0){g.save();g.beginPath();g.roundRect(PX(1.8)+5,Y-26,(lerp(1.8,8.2,d)-1.8)*U-10,52,8);g.strokeStyle=rgba(INK,.7*d);g.lineWidth=3;g.setLineDash([12,10]);g.stroke();g.restore();txt(x,'?',PX(5),Y+24,{size:72+6*Math.sin(t*3)*f,font:'Fr',a:P(d,.7,1)*lerp(.5,1,f)});txt(x,'At the door, he has had ten birthdays.',960,920,{size:44,font:'Fr',color:BEN,a:PE(t,k_('j_d')+1.8,k_('j_d')+2.4)*(1-PE(t,k_('j_f')-.2,k_('j_f')+.2))});txt(x,'Where are the missing years?',960,920,{size:52,font:'Fr',a:PE(t,k_('j_f')+.1,k_('j_f')+.6)})}}
add(k_('j_18')-1.5,'whoosh',.3);add(k_('j_b')+.5,'whoosh',.3);add(k_('j_d')+1,'whoosh',.6);add(k_('j_d')+2.5,'thud',.5);
// ================= muon ring
const rg=D.ringScene();const lifeR=(()=>{const r=rng(77);return[...Array(70)].map(()=>[-Math.log(1-r()*.97),r(),r()])})();
function muon(t){const u=t-s('r2')+.35,sim=Math.max(0,t-k_('r_go')-3)*.15; // sim in ring lifetimes
 rg.mu.forEach((m,i)=>{const[l,p,q]=lifeR[i],a=p*6.283-t*3.1,al=sim<l?1:cl(1-(sim-l)*9);m.visible=al>0;m.position.set(Math.cos(a)*rg.R0+(q-.5)*.1,(q-.5)*.12,Math.sin(a)*rg.R0);m.material.opacity=al;m.scale.setScalar(.3+(1-al)*.7*(al>0))});
 const A=.5+u*.05;look(Math.sin(A)*7.4,2.5,Math.cos(A)*7.4,0,-.8,0,43);gl(rg.s);
 txt(x,'CERN muon storage ring, 1970s',960,110,{size:38,font:'Fr',a:PE(t,k_('r_go')-.1,k_('r_go')+.6)});txt(x,'schematic, slowed down enormously',960,158,{size:24,color:DIM,a:PE(t,k_('r_go')-.1,k_('r_go')+.6)});const a=PE(t,s('r2',1)-.6,s('r2',1)),k=PE(t,s('r2',1),s('r2',1)+1.9),X=480,w=740;if(a>0){x.save();x.globalAlpha=a*.6;x.fillStyle='#03050b';x.beginPath();x.roundRect(170,800,1580,200,18);x.fill();x.restore();for(const[y,c,f,n,v]of[[862,DIM,1/29.3,'at rest','2.2 millionths of a second'],[942,ADA,1,'in the ring','64 millionths of a second']]){txt(x,n,X-28,y+11,{size:32,align:'right',a});const L=Math.min(w*f,w*k);x.save();x.globalAlpha=a;x.fillStyle=c;x.fillRect(X,y-14,L,28);x.restore();txt(x,v,X+w*f+20,y+10,{size:28,align:'left',a:f<1?a*P(k,0,.2):PE(t,s('r2',1)+1.6,s('r2',1)+2.1)})}}
 {const z=PE(t,k_('r_turn'),k_('r_turn')+.6);txt(x,'They turn about a billion billion times harder than gravity pulls us.',960,510,{size:36,font:'Fr',color:ADA,a:z});txt(x,'Yet their speed alone accounts for the longer life, to within 0.2%.',960,566,{size:30,color:INK,a:z*PE(t,k_('r_turn')+1,k_('r_turn')+1.6)})}}
// ================= everyone's own clock
const pp=(()=>{const r=rng(31),o=[];for(let j=0;j<4;j++)for(let i=0;i<7;i++){o.push({x:150+i*270+(j%2)*70+(r()-.5)*50,y:200+j*225+(r()-.5)*40,v:.12+r()*.5,p:r(),d:r()*1.6,c:r()<.5?BEN:ADA,r:38+r()*26})}return o})();
function own(t){back(t,.9);const c=PE(t,s('e1',1)-.1,s('e1',1)+.5),k=PE(t,s('e1',2)-.3,s('e1',2)+.3);const big=1-k;if(big>0){g.save();g.globalAlpha=big;dial(g,960,520,250,(t-O(199))*.12,INK,PE(t,O(198.9),O(199.8)));const q=PE(t,s('e1',1)+.7,s('e1',1)+1.4);line(g,[[700,780],[lerp(700,1220,q),lerp(780,260,q)]],'#ff6b5a',14,q>0?1:0);g.restore();txt(x,'one clock for everything',960,890,{size:46,font:'Fr',a:win(t,O(199.5),s('e1',2)-.2,.4)})}
 if(k>0)pp.forEach(o=>{const z=PE(t,s('e1',2)-.3+o.d*.35,s('e1',2)+.3+o.d*.35);dial(g,o.x,o.y+8*Math.sin(t*.8+o.p*9),o.r*z,o.p+(t-O(204))*o.v,o.c,z)});txt(x,'everyone carries their own',960,1010,{size:52,font:'Fr',a:PE(t,s('e1',2)+.3,s('e1',2)+.9)})}
function rec(t){back(t,.85);const a=PE(t,s('e2')+.1,s('e2')+1.6),q=PE(t,s('e2',1),s('e2',1)+1.8);grid(.35);pathB(a,1,9);if(a<1)dot(g,...mp(0,10*a),13,BEN,1,5);if(q>0){pathA(q,1,9);if(q<1)dot(g,...mp(ax(10*q),10*q),13,ADA,1,5)}for(let i=1;i<=10;i++)if(a*10>=i)dot(g,...mp(0,i),8,BEN,1,3);for(let i=1;i<=6;i++){const T=i*5/3;if(q*10>=T-.01)dot(g,...mp(ax(T),T),8,ADA,1,3)}
 {const z=PE(t,s('e2',2)-.1,s('e2',2)+.3);ring(g,...mp(0,0),26+5*Math.sin(t*5),INK,4,z);txt(x,'goodbye',M.x-60,M.y+8,{size:40,font:'Fr',align:'right',a:z})}
 txt(x,'straight through time',M.x-60,560,{size:46,font:'Fr',color:BEN,align:'right',a});txt(x,'a detour through space',M.x+4*M.u+60,600,{size:46,font:'Fr',color:ADA,align:'left',a:q})}
// ================= reunion
const Z0=s('e2',3)-.15,BL=e('e3')+1.0;add(BL,'blow',1);
function reunion(t){const v=i=>1-P(t,BL+.05+(i%5)*.09,BL+.3+(i%5)*.09);const b=K.ben.set(v,t),a=K.ada.set(v,t);const k=PE(t,s('e3')-.9,s('e3')+.9);K.pb.position.x=lerp(-1.62,-1.02,k);K.pa.position.x=lerp(1.62,1.02,k);const z0=K.pa.position.z;K.pa.position.z=z0+.06*k;K.amb.intensity=.7*b;K.amb.fr.intensity=5*b;K.pb.set(.03+b*.8,(t%3.2)<.12||t>BL-.1?1:0);K.pa.set(.03+a*.8,((t+1.4)%3.4)<.12||t>BL-.1?1:0);const u=E(P(t,Z0,BL+1));look(lerp(.6,0,u),lerp(2.15,1.95,u),lerp(7.4,6.2,u),0,1.08,0,35);gl(K.s);K.pb.position.x=-1.62;K.pa.position.x=1.62;K.pa.position.z=z0;
 const o=1-PE(t,s('e3')-.8,s('e3')-.3);const p=proj(-1.62,0,1.6)[0],q=proj(1.62,0,1.6)[0];txt(x,'10 years',p,990,{size:64,font:'Fr',color:BEN,a:PE(t,s('e2',4)-.1,s('e2',4)+.4)*o});txt(x,'6 years',q,990,{size:64,font:'Fr',color:ADA,a:PE(t,s('e2',5)-.1,s('e2',5)+.4)*o});
 // smoke
 if(t>BL+.2)for(const[c,n]of[[-1.62,10],[1.62,6]])for(let i=0;i<n;i+=1){const an=(i+.5)/n*6.283+Math.PI/2,r=n>6?.64:.56,P0=proj(c+Math.cos(an)*r,1.1,Math.sin(an)*r),w=t-BL-.2;line(g,[...Array(14)].map((_,j)=>[P0[0]+Math.sin(j*.5+w*2+i)*j*1.3,P0[1]-j*11*cl(w*1.2)]),'#c9ced8',4,.13*cl(1-(w-1)/1.6))}
 const dk=PE(t,BL+.7,BL+2.2);F.fillStyle=`rgba(2,2,5,${dk})`;F.fillRect(0,0,W,H);txt(x,'Your path. Your time.',960,560,{size:84,font:'Fr',w:300,a:PE(t,BL+2,BL+2.9)*(1-PE(t,END-1.1,END-.1)),sp:1});txt(x,'Einstein 1905   ·   Feynman 1963   ·   Bailey et al. 1977',960,1000,{size:24,color:DIM,a:PE(t,BL+2.4,BL+3.2)*(1-PE(t,END-1.1,END-.1))})}

const SC=[[0,cakes,.3],[CA/30,title,.3],[CB/30,tripS,.3],[s('q1')-.3,swap,.25],[s('a1')-.5,facts,.3],[s('c1')-.4,clock,.35],[s('c6')-.3,years,.25],[O(66.75),rel,.35],[P2,rel,.12],[s('p3')-.25,both,.25],[s('f1')-.35,flash,.3],[s('m1')-.3,map,.3],[s('g1')-.35,turn,.25],[s('g2')-.25,bend,.2],[s('g3')-.35,road,.3],[s('g4')-.3,odoT,.3],[s('r2')-.35,muon,.3],[s('j1')-.4,gone,.3],[s('n1')-.35,nowS,.25],[s('i1')-.35,homeS,.25],[s('x4')-.35,stay,.25],[s('v1')-.35,views,.25],[s('e1')-.35,own,.35],[s('e2')-.25,rec,.25],[Z0,reunion,.35]];
// play order: title card first, then the birthday hook. The title is frames CA to CB, which follow the narration's timing.
const order=t=>t<(CB-CA)/30?t+CA/30:t<CB/30?t-(CB-CA)/30:t;// scenes that share the same map dissolve into each other instead of dipping to black
const XF=new Set([turn,bend]),XD=.5,[xc,xx]=mk(W,H);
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
