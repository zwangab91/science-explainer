import {T,V,begin,draw,end,cv,g,W,H,clamp,mix,ss,win,pop,hash} from './eng.js';
import {C,lin,earthSet,moonSet,spaceSet,labSet,delftSet,DEM} from './sets.js';
import {al,txt,serif,rr,panel,arrow,lamp,tick,line} from './info.js';
const TM=await (await fetch('timing.json')).json(),Q={};TM.cues.forEach(c=>Q[c.id]=c);export const D=TM.dur;
const s=i=>Q[i].s,e=i=>Q[i].e,w=(i,k)=>mix(s(i),e(i),k); // w: moment inside a line
const fl=[['Fraunces','fraunces',600,'normal'],['Fraunces','fraunces',400,'italic'],['Inter','inter',400,'normal'],['Inter','inter',600,'normal'],['Inter','inter',700,'normal']];
await Promise.all(fl.map(async([f,p,wt,st])=>{const F=new FontFace(f,`url(/node_modules/@fontsource/${p}/files/${p}-latin-${wt}-${st}.woff2)`,{weight:wt,style:st});await F.load();document.fonts.add(F)}));
const ES=earthSet(),MS=moonSet(),SP=spaceSet(),LB=labSet(),DF=delftSet();
const cam=(f,x,y,z,a,b,c)=>{const k=new T.PerspectiveCamera(f,16/9,.1,2000);k.position.set(x,y,z);k.lookAt(a,b,c);return k};
// ---- physics: exact probabilities, seeded draws
const cos2=d=>Math.cos(d*Math.PI/360)**2; // match probability for detectors d degrees apart
const pairDraw=(i,d,seed=0)=>{const a=hash(i*3+seed)<.5?0:1;return[a,hash(i*3+1+seed)<cos2(d)?a:1-a]};
const AA=[0,90],BA=[45,-45]; // detector directions for a blue / red lamp
const wins=(x,y,a,b)=>((a^b)==(x&y));
const SD=+(new URLSearchParams(location.search).get('sd')||24e5),NR=10000,PL=new Float32Array(NR+1),QU=new Float32Array(NR+1);{let p=0,q=0;for(let i=1;i<=NR;i++){const x=hash(i*7+13e5)<.5?0:1,y=hash(i*7+13e5+1)<.5?0:1;p+=wins(x,y,0,0);const[a,b]=pairDraw(i,Math.abs(AA[x]-BA[y]),SD);q+=wins(x,y,a,b);PL[i]=p/i;QU[i]=q/i}}
console.log('simulated',PL[NR],QU[NR]);
// ---- booths
const setB=(sc,t,o,k)=>{sc.booth.set(t,{seed:k,...o});sc.tick(t)};
function split(t,A,B,{div=1,z=9.2,sway=.5}={}){setB(ES,t,A,1);setB(MS,t,B,2);MS.e.m.rotation.y=2.3+t*.01;
 const x=Math.sin(t*.13)*sway;draw(ES,cam(34,x-.25,2.0,z,0,1.36,0),0,.5);draw(MS,cam(34,x+.25,2.0,z,0,1.36,0),.5,1);
 if(div){const G=g.createLinearGradient(0,0,0,H);G.addColorStop(0,'rgba(200,215,255,0)');G.addColorStop(.5,'rgba(200,215,255,.55)');G.addColorStop(1,'rgba(200,215,255,0)');g.fillStyle=G;g.fillRect(W/2-1.5,0,3,H)}}
const names=(a=1,y=992)=>{al(a,()=>{const G=g.createLinearGradient(0,900,0,H);G.addColorStop(0,'rgba(4,7,16,0)');G.addColorStop(1,'rgba(4,7,16,.78)');g.fillStyle=G;g.fillRect(0,900,W,180)});txt('ALICE',480,y,30,{c:C.A,a,ls:7});txt('on Earth',480,y+38,24,{a:a*.75,w:400});txt('BOB',1440,y,30,{c:C.B,a,ls:7});txt('on the Moon',1440,y+38,24,{a:a*.75,w:400})};
// a list of rounds [t, x, y, a, b, delay to answer, end]
const rnd=(t,L)=>{let r=null;for(const q of L)if(t>=q[0])r=q;if(!r)return[{},{},null,0,0];const[t0,x,y,a,b,dl=1.2,tE=1e9]=r,off=1-ss(tE-.25,tE,t),on=ss(t0,t0+.12,t)*off,k=dl==null?0:clamp((t-t0-dl)/.55)*off,k2=dl==null?0:clamp((t-t0-dl-.12)/.55)*off;return[{lamp:x,on,ans:a,a:k},{lamp:y,on,ans:b,a:k2},r,dl==null?0:clamp((t-t0-dl-.75)/.4)*off,on]};
const verdict=(ok,k,sx=0)=>{if(k<=0)return;al(k,()=>{g.fillStyle='rgba(8,12,25,.85)';g.beginPath();g.arc(960+sx,430,74*pop(k),0,7);g.fill();g.strokeStyle=ok?C.win:C.lose;g.lineWidth=4;g.stroke()});tick(960+sx,430,78,ok,k,k)};
// ---- space, to scale
function space(t,{z=112,x=0,y=0,pulses=[],pair=0}={}){SP.e.m.rotation.y=3.6+t*.02;SP.e.sp.value=t*.0006;const d=SP.d;d.begin();const X0=-DEM/2+1,X1=DEM/2-1737.4/6371,DUR=(384400-6371-1737)/299792.458;
 for(const p of pulses){const u=(t-p.t)/DUR;if(u<0||u>1.6)continue;const a=u<1?1:1-ss(1,1.6,u),q=Math.min(u,1);for(let i=0;i<60;i++){const f=q-i*.004;if(f<0)break;const xx=p.dir>0?mix(X0,X1,f):mix(X1,X0,f);d.add(xx,0,0,i?.5*(1-i/60)+.12:1.5,lin(p.c||'#fff'),(i?.28*(1-i/60):1.6)*a)}}
 if(pair>0){for(const s of[-1,1])for(let i=0;i<26;i++){const xx=s*(pair-i*.35);if(xx*s<0)break;d.add(xx,0,0,i?.45*(1-i/26)+.1:1.9,lin(s<0?'#b9a2ff':'#b9a2ff'),i?.3*(1-i/26):1.5)}}
 d.end();const c=cam(20,x,y,z,x*.9,y,0);draw(SP,c);return X=>960+(X-x*.95)/(z*Math.tan(10*Math.PI/180)*16/9)*960}
// ---- detector stage
const PXU=1080/(2*11*Math.tan(17.5*Math.PI/180)),CY=462;
function lab(t,A,B,{z=11,xa=-3.6,xb=3.6,y=.5}={}){LB.D[0].g.position.set(xa,y,0);LB.D[1].g.position.set(xb,y,0);LB.D[0].set(t,A.ang||0,A);LB.D[1].set(t,B.ang||0,B);LB.d.begin();for(let i=0;i<140;i++){const h=j=>hash(i*5+j+400);LB.d.add((h(0)-.5)*22,(h(1)-.5)*12+Math.sin(t*.2+i)*.3,-3-h(2)*8,.03+.05*h(3),lin('#8ea4ff'),.35*(.5+.5*Math.sin(t*.7+i)))}LB.d.end();draw(LB,cam(35,0,0,z,0,0,0))}
const bare=t=>lab(t,{orb:0,ring:0},{orb:0,ring:0});
// repeated measurements: rate per second, angle difference as a function of time
const meas=(t,t0,rate,ang,seed)=>{if(t<t0)return{i:-1,a:0,b:0,show:0,flash:0};const u=(t-t0)*rate,i=Math.floor(u),f=u-i;const[a,b]=pairDraw(i,ang(t0+(i+.25)/rate),seed);return{i,a,b,show:clamp((f-.18)/.22)*(1-ss(.9,1,f)),flash:f>.18?Math.exp(-(f-.18)*7):0}};
const px=x=>960+x*PXU;
// ---- the four questions
const QS=[[0,0],[0,1],[1,0],[1,1]];
function tiles(t,y,f){const w0=390,gap=36,x0=960-(4*w0+3*gap)/2;QS.forEach(([x,yy],i)=>{const o=f(i,x,yy);const X=x0+i*(w0+gap),k=o.in;if(k<=0)return;al(k,()=>{const dy=(1-pop(k))*40;panel(X,y+dy,w0,o.h||440,1,o.st||'rgba(170,195,255,.22)');lamp(X+110,y+80+dy,36,x);lamp(X+w0-110,y+80+dy,36,yy);txt('Alice',X+110,y+146+dy,22,{c:C.A,w:600});txt('Bob',X+w0-110,y+146+dy,22,{c:C.B,w:600});o.body?.(X,y+dy,w0)})})}
// ---- the plan loop
const NP=[[600,350],[600,760],[1320,350],[1320,760]]; // Alice blue, Alice red, Bob blue, Bob red
function plan(t,o){ // o.v values, o.k node visibility, o.l link visibility [bb, br, rb, rr]
 const L=[[0,2,0],[0,3,0],[1,2,0],[1,3,1]];
 L.forEach(([i,j,df],n)=>{const k=o.l[n];if(k<=0)return;const A=NP[i],B=NP[j],u0=112/Math.hypot(B[0]-A[0],B[1]-A[1]),p=(u)=>[mix(A[0],B[0],mix(u0,1-u0,u)),mix(A[1],B[1],mix(u0,1-u0,u))];const known=o.k[i]>=1&&o.k[j]>=1,ok=((o.v[i]^o.v[j])==df);const c=!known?'rgba(190,205,245,.75)':ok?C.win:C.lose;const[a,b]=[p(0),p(k)];g.save();g.shadowColor=c;g.shadowBlur=16;const jit=known&&!ok?3*Math.sin(t*34):0;line(a[0],a[1]+jit,b[0],b[1]+jit,c,known&&!ok?7:5,1,df?[4,17]:null);g.restore();
  if(k>=1){const m=p(n==1||n==2?.27:.5);const lb=df?'must differ':'must match';if(n==0||n==3)txt(lb,960,A[1]+(n?54:-46),30,{c:known?c:C.ink,w:600});if(known)al(1,()=>{g.fillStyle='rgba(6,9,20,.92)';g.beginPath();g.arc(m[0],m[1],30,0,7);g.fill();tick(m[0],m[1],32,ok)})}});
 NP.forEach(([x,y],i)=>{const q=i%2,k=o.n[i];if(k<=0)return;al(k,()=>{const c=q?C.red:C.blue;g.save();g.shadowColor=c;g.shadowBlur=30;g.fillStyle='rgba(10,14,30,.95)';g.strokeStyle=c;g.lineWidth=7;g.beginPath();g.arc(x,y,92*pop(k),0,7);g.fill();g.stroke();g.restore();const F=o.flip?.[i]??o.v[i];if(o.k[i]>0)arrow(x,y,104,F,'#fff',1,pop(o.k[i]));else txt('?',x,y+4,72,{f:'Fraunces',a:.55});
  const sx=i<2?x-124:x+124,A=i<2?'right':'left';txt(i<2?'Alice':'Bob',sx,y-18,34,{al:A,c:i<2?C.A:C.B,w:700});txt(q?'on red':'on blue',sx,y+22,28,{al:A,c:q?'#ff8f85':'#8cc4ff',w:600})})})}
const PLANS=[];for(let i=0;i<16;i++){const v=[i>>3&1,i>>2&1,i>>1&1,i&1];PLANS.push({v,n:QS.filter(([x,y])=>wins(x,y,v[x],v[2+y])).length})}
// ---- chart with the wall
function chart(t,o){const x0=300,x1=1620,y0=880,y1=250,Y=p=>mix(y0,y1,(p-.5)/.5);al(o.a,()=>{
 for(const p of[.5,.75,1]){if(p!=.75)line(x0,Y(p),x1,Y(p),'rgba(180,200,255,.18)',2);txt(Math.round(p*100)+'%',x0-24,Y(p),30,{al:'right',w:600,a:p==.75?1:.6,c:p==.75?'#ffd9a0':C.ink})}
 const wl=o.wall;if(wl>0){const G=g.createLinearGradient(0,Y(.75)-90,0,Y(.75));G.addColorStop(0,'rgba(255,190,110,0)');G.addColorStop(1,'rgba(255,190,110,.20)');g.fillStyle=G;g.fillRect(x0,Y(.75)-90,(x1-x0)*wl,90);g.save();g.shadowColor='#ffb45c';g.shadowBlur=24;line(x0,Y(.75),mix(x0,x1,wl),Y(.75),'#ffb04f',7);g.restore()}
 const cur=(A,n,c)=>{if(n<2)return;g.save();g.beginPath();g.rect(x0,y1-30,x1-x0+4,y0-y1+60);g.clip();g.beginPath();const st=Math.max(1,Math.floor(n/1200));for(let i=1;i<=n;i+=(i<200?1:st)){const X=mix(x0,x1,i/NR),yy=Y(A[i]);i==1?g.moveTo(X,yy):g.lineTo(X,yy)}g.strokeStyle=c;g.lineWidth=6;g.lineJoin='round';g.shadowColor=c;g.shadowBlur=20;g.stroke();g.restore();const X=mix(x0,x1,n/NR);g.save();g.shadowColor=c;g.shadowBlur=30;g.fillStyle='#fff';g.beginPath();g.arc(X,Y(A[n]),9,0,7);g.fill();g.restore()};
 if(o.lim>0){line(x0,Y(cos2(45)),mix(x0,x1,o.lim),Y(cos2(45)),'rgba(200,180,255,.9)',3,1,[14,14]);txt('quantum limit  85.4%',x1,Y(cos2(45))-34,30,{al:'right',c:'#d6c8ff',a:o.lim})}
 cur(PL,Math.round(o.p*NR),'#fff3dc');cur(QU,Math.round(o.q*NR),'#b79bff');
 if(o.p>0||o.q>0){txt('rounds played',(x0+x1)/2,y0+58,26,{a:.7,w:400});txt('0',x0,y0+34,24,{a:.6,w:400});txt('10,000',x1,y0+34,24,{a:.6,w:400})}})}
const sect=[]; // [start, draw]
const add=(t,f)=>sect.push([t,f]);
// ================= A
add(0,t=>{const u=ss(0,5,t);setB(ES,t,{lamp:0,on:.0,look:.9*ss(2.2,3.4,t)},1);draw(ES,cam(34,mix(2.6,1.7,u),mix(1.25,1.7,u),mix(4.4,7.2,u),mix(.25,1.1,u),mix(1.25,2.1,u),0));return{fade:ss(0,1,t)}});
add(s('a2')-.05,t=>{setB(ES,t,{lamp:0,on:0,look:.5},1);const u=t-s('a2');draw(ES,cam(34,-1.4+u*.1,1.55,7.0,.35,2.05,0));txt('EARTH',1500,930,34,{c:C.A,a:ss(.1,.6,u),ls:12})});
add(w('a2',.47),t=>{const u=t-w('a2',.47);setB(MS,t,{lamp:0,on:0,look:-.6},2);draw(MS,cam(36,-1.4-u*.12,1.5,7.2,.35,1.95,0));txt('THE MOON',1500,930,34,{c:C.B,a:ss(.1,.6,u),ls:12})});
add(s('a3')-.1,t=>{const t0=w('a3',.42),u=t-s('a3');const P=space(t,{z:mix(114,108,u/6),pulses:[{t:t0,dir:-1},{t:t0+2.1,dir:1}]});const a=ss(.2,.9,u);txt('Alice',P(-DEM/2),610,30,{c:C.A,a});txt('Bob',P(DEM/2),610,30,{c:C.B,a});txt('Earth and Moon, sizes and distance to scale',960,985,26,{a:.6*a,w:400});const L=ss(t0+.2,t0+.7,t);txt('a flash of light, in real time',960,470,32,{a:L,w:400});txt('1.3 seconds each way',960,620,38,{a:ss(t0+1.1,t0+1.6,t),c:'#fff'})});
add(s('a4')-.1,t=>{const u=t-s('a4');space(t,{z:108-u*.8});const k=ss(w('a4',.12),w('a4',.72),t);const p=ss(s('a5')+.1,s('a5')+.8,t);serif(Math.round(75*k)+'%',960,520,mix(230,250,k),{a:k*(1-p),c:'#ffd9a0'});txt('the best that logic allows',960,690,36,{a:ss(w('a4',.8),w('a4',.95),t)*(1-p),w:400});if(p>0){serif(Math.round(mix(75,85,p))+'%',960,520,mix(250,300,pop(p)),{a:p,c:'#cbb8ff'})}return{dim:.35*k}});
add(s('a6')-.1,t=>{const u=t-s('a6'),b=s('b1')-s('a6');space(t,{z:mix(108,98,ss(0,7,u)),pair:1.5+u*4.6});const a=win(u,.15,b-.1,.9,.5);serif('Entanglement',960,385,mix(168,176,u/6),{a,ls:2});txt("AND BELL'S THEOREM",960,650,40,{a:win(u,1.7,b-.1,.8,.5),ls:14,c:'#cbb8ff'});return{fade:1-ss(b-.35,b-.1,u)}});
// ================= B
{const b1=s('b1'),L=[];for(let i=0;i<4;i++)L.push([w('b1',.5)+i*.9,[0,1,0,1][i],[1,1,0,0][i],0,0,null,w('b1',.5)+i*.9+.75]);
L.push([s('b2')-.15,1,0,0,1,1.15,s('b3')-.05],[s('b3')+.1,0,1,0,0,.9,s('b4')-.02],[s('b4')+.15,1,1,0,1,1.6,s('b5')-.1]);
add(b1-.1,t=>{const[A,B,r,v]=rnd(t,L);split(t,A,B);names(ss(b1+.3,b1+1,t));const m=ss(s('b3')+.6,s('b3')+1.2,t)*(1-ss(s('b4')-.3,s('b4'),t)),d=ss(s('b4')+.3,s('b4')+.9,t);if(t>s('b3'))verdict(true,v);
 if(m)serif('Match to win',960,130,64,{a:m});if(d){lamp(735,128,24,1,d);lamp(800,128,24,1,d);serif('Differ to win',1050,130,64,{a:d})}return{fade:ss(b1-.1,b1+.35,t)}})}
add(s('b5')-.05,t=>{split(t,{look:.7},{look:-.7},{z:9.2});names();txt('any plan, agreed in advance',960,130,40,{a:ss(s('b5')+.3,s('b5')+1,t),w:400})});
add(w('b5',.33),t=>{const T0=w('b5',.40),T1=w('b5',.70),t0=t>=T1?T1:T0,u=t-t0;const P=space(t,{z:106,pulses:[{t:t0,dir:1,c:'#ffe2b0'},{t:t0,dir:-1,c:'#b0ffe9'}]});const xe=P(-DEM/2),xm=P(DEM/2);
 if(u>0){lamp(xe,440,17,1,ss(0,.1,u));lamp(xm,440,17,0,ss(0,.1,u))}txt('Alice',xe,610,30,{c:C.A});txt('Bob',xm,610,30,{c:C.B});
 const bx=560,bw=800,sc=1.4,bar=(y,l,d,c)=>{rr(bx,y-13,bw,26,13,'rgba(180,200,255,.10)');const q=clamp(u,0,d);if(q>0)rr(bx,y-13,Math.max(26,bw*q/sc),26,13,c);txt(l,bx-24,y,30,{al:'right'});txt(q.toFixed(2)+' s',bx+bw+24,y,30,{al:'left',c:u>=d?c:C.ink})};bar(790,'Time to answer',1,'#8dffb0');bar(860,'Light needs',(384400-6371-1737)/299792.458,'#ffe2b0');
 const k=clamp((u-1)/.3);arrow(xe,352,58,0,'#fff',k,pop(k));arrow(xm,352,58,1,'#fff',k,pop(k));txt('real time, to scale',960,985,26,{a:.55,w:400})});
{const L=[[s('b6')+.1,1,0,0,0,1.3]];add(s('b6')-.1,t=>{const[A,B]=rnd(t,L);const u=t-s('b6');split(t,{...A,look:.9},{...B,look:-.9});const k=ss(.9,1.5,u);txt('sees',480,120,28,{a:k*.7,w:400});txt('sees',1440,120,28,{a:k*.7,w:400});lamp(420,180,26,1,k);lamp(1380,180,26,0,k);serif('?',540,180,64,{a:k});serif('?',1500,180,64,{a:k})})}
// ================= C
{const L=[];for(let i=0;i<5;i++)L.push([s('c1')+.3+i*.62,[0,1,0,1,0][i],[0,0,1,1,0][i],0,0,.0]);
add(s('c1')-.1,t=>{let[A,B]=rnd(t,L);const k=clamp((t-w('c1',.55))/.5);A={...A,ans:0,a:k};B={...B,ans:0,a:clamp(k-.02)};split(t,A,B);names()});}
add(s('c2')-.1,t=>{bare(t);const c2=s('c2');tiles(t,300,(i,x,y)=>{const ok=wins(x,y,0,0),vt=i<3?w('c2',.55)+i*.28:w('c2',.80);return{in:ss(c2+.1+i*.22,c2+.6+i*.22,t),h:470,st:t>vt?(ok?'rgba(141,255,176,.6)':'rgba(255,107,208,.75)'):undefined,body:(X,Y,ww)=>{const a=ss(w('c2',.33),w('c2',.4),t);arrow(X+110,Y+245,96,0,'#fff',a,pop(a));arrow(X+ww-110,Y+245,96,0,'#fff',a,pop(a));tick(X+ww/2,Y+385,84,ok,1,clamp((t-vt)/.4))}}});
 const k=ss(s('c3')-.1,s('c3')+.4,t);serif('3 out of 4  =  75%',960,890,84,{a:k,c:'#ffd9a0'});txt('Both always answer up',960,215,38,{a:ss(c2+.2,c2+.8,t),w:400});});
add(s('c4')-.1,t=>{bare(t);const n=[0,1,2,3].map(i=>ss(w('c5',.06+i*.05),w('c5',.06+i*.05)+.5,t)*(.4+.6*ss(w('c5',.42+i*.15),w('c5',.42+i*.15)+.35,t))),q=t<w('c5',.35)?0:1;
 const kk=[s('c6')+w('c6',.35)-s('c6'),w('c7',.72),w('c6',.72),w('c6',.86)],k=kk.map(x=>clamp((t-x)/.45));
 const l=[ss(w('c6',.5),w('c6',.68),t),ss(w('c6',.6),w('c6',.8),t),ss(s('c7')+.2,w('c7',.45),t),ss(s('c8')+.1,w('c8',.45),t)];
 const F=[[1,w('c9',.12)],[2,w('c9',.36)],[0,w('c9',.60)],[3,w('c9',.84)]],v=[0,0,0,0],fv=[0,0,0,0];F.forEach(([i,tt])=>{const u=ss(tt,tt+.35,t);fv[i]+=u;if(u>.5)v[i]^=1});
 plan(t,{v,n,k,l,flip:fv});serif('A plan is four arrows',960,135,62,{a:win(t,s('c5')+.1,s('c6'),.5,.4)});serif('Can one plan win all four?',960,135,62,{a:win(t,s('c4'),s('c5')-.05,.5,.3)});serif('Some link always breaks',960,135,62,{a:ss(w('c9',.5),w('c9',.75),t),c:'#ffc0ea'});
 if(t<s('c5')+.2)QS.forEach(([x,y],i)=>{const a=win(t,s('c4')+i*.12,s('c5')+.2,.35,.3),X=960+(i-1.5)*250;lamp(X-44,540,34,x,a);lamp(X+44,540,34,y,a)})});
add(s('c10')-.1,t=>{bare(t);const c=s('c10');serif('Sixteen plans',960,110,62,{a:ss(c,c+.5,t)});PLANS.forEach((p,i)=>{const X=960+((i%8)-3.5)*215,Y=(i<8?345:720),k=ss(c+.15+i*.07,c+.55+i*.07,t);al(k,()=>{panel(X-96,Y-155,192,320,1,p.n==3?'rgba(255,207,138,.55)':'rgba(170,195,255,.2)');p.v.forEach((v,j)=>{const x=X+(j<2?-46:46),y=Y-92+(j%2)*88;g.fillStyle=j%2?'rgba(255,59,59,.30)':'rgba(63,155,255,.30)';g.beginPath();g.arc(x,y,36,0,7);g.fill();arrow(x,y,44,v)});const r=ss(w('c10',.28)+i*.05,w('c10',.28)+.3+i*.05,t);txt(`${p.n} of 4`,X,Y+118,34,{a:r,w:700,c:p.n==3?'#ffd9a0':'#9aa6c8'})});
  const d0=w('c10',.62),h=Math.floor((t-d0)*7);if(t>d0&&t<e('c10')+.3&&Math.floor(hash(h+5)*16)==i)rr(X-102,Y-161,204,332,26,null,'#fff',6)});
 txt('left: Alice   right: Bob',960,965,28,{a:.6*ss(c+.4,c+1,t),w:400});txt('dice only pick one of these at random',960,1015,32,{a:ss(w('c10',.62),w('c10',.7),t),w:600})});
add(s('c11')-.1,t=>{bare(t);const u=t-s('c11');chart(t,{a:ss(0,.4,u),wall:ss(0,.9,u),p:0,q:0});serif('No plan beats 75%',960,430,100,{a:ss(.5,1.1,u),c:'#ffd9a0'})});
// ================= D
const nm=(a=1)=>{txt('Alice',px(-3.6),CY+270,32,{c:C.A,a});txt('Bob',px(3.6),CY+270,32,{c:C.B,a})};
add(s('d1')-.1,t=>{const u=t-s('d1'),k=ss(w('d1',.45),w('d1',.45)+1.7,t),x=mix(.0,3.6,k),r=ss(s('d2')-.4,s('d2')+.3,t);const j=.28*(1-k);
 const am=[0,50,-70,120,30][Math.min(4,Math.max(0,Math.floor((t-w('d2',.12))/.75)+1))]||0,pr=[0,50,-70,120,30][Math.min(4,Math.max(0,Math.floor((t-w('d2',.12))/.75)))]||0,f=((t-w('d2',.12))/.75)%1,a=t<w('d2',.12)||t>w('d2',.12)+3?(t>w('d2',.12)+3?30:0):mix(pr,am,ss(0,.6,f));
 const b=-a*.7+ (t>w('d2',.12)?20*ss(0,1,t-w('d2',.12)):0),m=meas(t,w('d2',.6),.95,()=>90,5e4);
 lab(t,{ring:r,ang:a,orb:1,show:m.show,ans:m.a,flash:m.flash},{ring:r,ang:b,orb:1,show:m.show,ans:m.b,flash:m.flash},{xa:-x-j,xb:x+j,y:mix(0,.5,k)});nm(r);
 serif('An entangled pair',960,850,60,{a:win(t,w('d1',.5),s('d2')-.1,.5,.4)});const z=ss(w('d2',.66),w('d2',.74),t);arrow(730,880,80,0,'#fff',z);txt('along',790,880,34,{al:'left',a:z,w:400});arrow(1040,880,80,1,'#fff',z);txt('against',1100,880,34,{al:'left',a:z,w:400})});
{const R0=3.2,t0=s('d3')-.1;add(t0,t=>{const m=meas(t,t0,R0,()=>75,6e4);lab(t,{ang:30,show:m.show,ans:m.a,flash:m.flash*.6},{ang:-1+0,show:m.show,ans:m.b,flash:m.flash*.6});nm();
 // the counters run a larger batch of the same draws
 const n=Math.floor(clamp((t-t0)/3.4)*600)+1;let a=0,b=0;for(let i=0;i<n;i++){const[p,q]=pairDraw(i,31,6e4);a+=!p;b+=!q}
 [[px(-3.6),a/n],[px(3.6),b/n]].forEach(([X,p])=>{[0,1].forEach(j=>{const P=j?1-p:p,x=X+(j?85:-85);rr(x-32,960-170*P,64,170*P,8,'rgba(203,184,255,.75)');arrow(x,995,34,j);txt(Math.round(P*100)+'%',x,960-170*P-26,30,{w:700})})})})}
{const t0=s('d4')-.05,R0=2.3;add(t0,t=>{const a=70*ss(w('d4',.72),w('d4',.95),t)-45*ss(e('d4')+.1,e('d4')+.6,t)*0,m=meas(t,w('d4',.14),R0,()=>0,7e4);lab(t,{ang:a,show:m.show,ans:m.a,flash:m.flash},{ang:a,show:m.show,ans:m.b,flash:m.flash});nm();
 panel(800,210,320,560,ss(t0+.3,t0+.8,t));for(let j=0;j<6;j++){const i=m.i-j-(m.show<.5&&t<w('d4',.14)+(m.i+.5)/R0?1:0);if(i<0)continue;const[p,q]=pairDraw(i,0,7e4),y=275+j*86;al(1-j*.13,()=>{arrow(870,y,58,p,C.A);arrow(960,y,58,q,C.B);tick(1055,y,44,p==q)})}
 serif('Same direction: always match',960,900,64,{a:ss(w('d4',.45),w('d4',.6),t)})})}
{const t0=s('d5')-.1;add(t0,t=>{const d=45*ss(s('d5')+.4,w('d5',.45),t)+90*ss(s('d6')-.1,w('d6',.55),t),rel=70;const m=meas(t,t0+.2,3,x=>45*ss(s('d5')+.4,w('d5',.45),x)+90*ss(s('d6')-.1,w('d6',.55),x),8e4);const a=70*(1-ss(t0,t0+.9,t));
 lab(t,{ang:a,show:m.show,ans:m.a,flash:m.flash*.7},{ang:a+d,show:m.show,ans:m.b,flash:m.flash*.7});nm();
 al(ss(t0+.6,t0+1.1,t),()=>{const X=px(3.6),r=1.62*PXU,a0=(a-90)*Math.PI/180,a1=(a+d-90)*Math.PI/180;line(X,CY,X+r*Math.cos(a0),CY+r*Math.sin(a0),C.A,4,.85,[8,12]);g.strokeStyle='#fff';g.lineWidth=5;g.beginPath();g.arc(X,CY,r*.93,a0,a1);g.stroke();const q=(a0+a1)/2;if(d>8)serif(Math.round(d)+'°',X+Math.cos(q)*(r+52),CY+Math.sin(q)*(r+40),46)});
 const k=ss(t0+.3,t0+.9,t);panel(700,215,520,480,k);al(k,()=>{const gx=x=>mix(770,1170,x/180),gy=p=>mix(610,290,p);line(770,610,1170,610,'rgba(200,215,255,.35)',2);line(770,610,770,290,'rgba(200,215,255,.35)',2);g.beginPath();for(let x=0;x<=180;x+=3)x?g.lineTo(gx(x),gy(cos2(x))):g.moveTo(gx(x),gy(cos2(x)));g.strokeStyle='rgba(203,184,255,.35)';g.lineWidth=5;g.stroke();g.beginPath();for(let x=0;x<=d;x+=1)x?g.lineTo(gx(x),gy(cos2(x))):g.moveTo(gx(x),gy(cos2(x)));g.strokeStyle='#cbb8ff';g.lineWidth=8;g.stroke();g.fillStyle='#fff';g.shadowColor='#cbb8ff';g.shadowBlur=24;g.beginPath();g.arc(gx(d),gy(cos2(d)),13,0,7);g.fill();g.shadowBlur=0;for(const x of[0,45,90,135,180])txt(x+'°',gx(x),642,22,{a:.75,w:400});txt('angle between detectors',970,672,20,{a:.6,w:400});txt('100%',760,290,20,{al:'right',a:.7,w:400});txt('0',760,610,20,{al:'right',a:.7,w:400})});
 serif(`Match ${Math.round(100*cos2(d))}%`,960,850,100,{a:k,c:'#dccfff'});})}
// ================= E
{const RAY=[[0,C.A,0,w('e1',.18),'Alice'],[90,C.A,1,w('e1',.42),'Alice'],[45,C.B,0,w('e1',.80),'Bob'],[-45,C.B,1,w('e1',.93),'Bob']];
add(s('e1')-.1,t=>{const g1=ss(RAY[1][3]-.1,RAY[1][3]+.4,t),h1=ss(RAY[3][3]-.1,RAY[3][3]+.35,t);
 const cyc=t>s('e2')?[[0,0],[1,0],[0,1],[1,1]][t>s('e3')-.1?3:Math.min(2,Math.floor((t-w('e2',.12))/1.0)<0?0:Math.floor((t-w('e2',.12))/1.0))]:null;
 const sm=(arr,def)=>def;let A=mix(0,90,g1),B=mix(45,-45,h1);if(cyc){A=AA[cyc[0]];B=BA[cyc[1]]}const m=meas(t,s('e2'),2,()=>Math.abs(A-B),9e4);
 lab(t,{ang:A,show:cyc?m.show:0,ans:m.a,orb:1,needle:1},{ang:B,show:cyc?m.show:0,ans:m.b,needle:1},{xa:-4.35,xb:4.35});txt('Alice',px(-4.35),CY+270,32,{c:C.A});txt('Bob',px(4.35),CY+270,32,{c:C.B});
 const O=[960,560],R=330,P=(d,r)=>[O[0]+r*Math.sin(d*Math.PI/180),O[1]-r*Math.cos(d*Math.PI/180)];
 if(cyc){lamp(px(-4.35),CY+335,24,cyc[0]);lamp(px(4.35),CY+335,24,cyc[1])}else{lamp(px(-4.35),CY+335,24,g1>.5?1:0,ss(RAY[0][3]-.3,RAY[0][3],t));lamp(px(4.35),CY+335,24,h1>.5?1:0,ss(RAY[2][3]-.3,RAY[2][3],t))}
 // arcs: the three 45 degree gaps, then the wide one
 const arc=(d0,d1,r,c,k,lb,wd=0)=>{if(k<=0)return;al(k,()=>{g.strokeStyle=c;g.lineWidth=8;g.shadowColor=c;g.shadowBlur=18;g.beginPath();g.arc(O[0],O[1],r,(d0-90)*Math.PI/180,(mix(d0,d1,k)-90)*Math.PI/180);g.stroke();g.shadowBlur=0;const p=P((d0+d1)/2,r-(wd?-62:44));txt(lb,p[0],p[1],wd?44:28,{w:700,c})})};
 const q=i=>ss(w('e2',.12)+i*1.0,w('e2',.12)+i*1.0+.5,t),dm=1-.72*ss(s('e3'),s('e3')+.5,t);arc(0,45,210,C.win,q(0)*dm,'45°');arc(45,90,210,C.win,q(1)*dm,'45°');arc(-45,0,210,C.win,q(2)*dm,'45°');const k3=ss(s('e3')+.2,w('e3',.45),t);arc(-45,90,265,'#ff9ade',k3,'');
 RAY.forEach(([d,c,q,tt,n])=>{const k=ss(tt-.15,tt+.35,t);if(k<=0)return;const hi=k3>0&&!q?.35:1;al(hi,()=>{const p=P(d,R*k);g.save();g.shadowColor=c;g.shadowBlur=16;line(O[0],O[1],p[0],p[1],c,7);g.restore();const h=P(d,(R+48)*k);lamp(h[0],h[1],27,q,k);const l=P(d,(R+48)*k);txt(n,l[0]+(d>60?0:0),l[1]+(d>60?52:-50),28,{c,w:700,a:k})})});g.fillStyle='#fff';g.beginPath();g.arc(O[0],O[1],9,0,7);g.fill();
 serif('45° apart: match 85%',960,900,68,{a:win(t,w('e2',.30),s('e3')+.1,.5,.4),c:C.win});serif('135° apart: differ 85%',960,900,68,{a:ss(w('e3',.5),w('e3',.7),t),c:'#ffb4e6'});
 if(t<s('e2')+.5)txt('two directions each',960,900,34,{a:win(t,s('e1')+.4,s('e2')+.4,.5,.4),w:400})})}
add(s('e4')-.1,t=>{bare(t);const u=t-s('e4');tiles(t,270,(i,x,y)=>({in:ss(i*.12,.4+i*.12,u),h:430,st:'rgba(141,255,176,.45)',body:(X,Y,ww)=>{const d=Math.abs(AA[x]-BA[y]);txt(`${d}° apart`,X+ww/2,Y+205,30,{w:400});txt(x&y?'must differ':'must match',X+ww/2,Y+245,30,{w:600,c:x&y?'#ffb4e6':C.win});serif(Math.round(85*ss(.5+i*.12,1.3+i*.12,u))+'%',X+ww/2,Y+345,96,{c:'#dccfff'})}}));serif('Every question: 85%',960,850,84,{a:ss(w('e4',.3),w('e4',.6),t)})});
// ================= F
{const pT=t=>ss(s('f1')+.8,s('f2')+1.6,t),qT=t=>ss(s('f3')+.1,s('f3')+3.0,t);
add(s('f1')-.1,t=>{const i=Math.floor((t-s('f1'))*9),x=hash(i*7+13e5)<.5?0:1,y=hash(i*7+13e5+1)<.5?0:1,p=pT(t),q=qT(t);const[a,b]=q>0?pairDraw(i,Math.abs(AA[x]-BA[y]),SD):[0,0];bare(t);{const a0=ss(s('f1')+.4,s('f1')+.9,t);panel(850,88,220,132,a0);lamp(915,122,17,x,a0);lamp(1005,122,17,y,a0);arrow(915,178,46,a,'#fff',a0);arrow(1005,178,46,b,'#fff',a0)}
 chart(t,{a:ss(s('f1'),s('f1')+.5,t),wall:1,p,q,lim:ss(s('f4')+.2,s('f4')+1.2,t)});
 const n=Math.max(1,Math.round(p*NR)),m=Math.max(1,Math.round(q*NR));txt('BEST PLAN',560,118,26,{c:'#ffcf8a',ls:5,a:ss(s('f1')+.6,s('f1')+1,t)});serif((100*PL[n]).toFixed(1)+'%',560,180,82,{c:'#ffd9a0',a:ss(s('f1')+.8,s('f1')+1.1,t)});
 txt('ENTANGLED PAIR',1360,118,26,{c:'#cbb8ff',ls:5,a:ss(s('f3'),s('f3')+.4,t)});serif((100*QU[m]).toFixed(1)+'%',1360,180,82,{c:'#dccfff',a:ss(s('f3')+.1,s('f3')+.5,t)});})}
// ================= G
const mini=(X,Y,a,v0,v1,c)=>al(a,()=>{panel(X-120,Y,240,150,1,c);lamp(X-55,Y+42,20,0);lamp(X+55,Y+42,20,1);arrow(X-55,Y+103,56,v0);arrow(X+55,Y+103,56,v1)});
add(s('g1')-.1,t=>{const g1=s('g1'),k=ss(w('g1',.72),w('g1',.72)+1.6,t),x=mix(1.0,3.6,k),c=ss(w('g1',.38),w('g1',.5),t);lab(t,{ring:0},{ring:0},{xa:-x,xb:x,y:.9});const Y=560;mini(px(-x),Y,c,0,0,C.A);mini(px(x),Y,c,0,0,C.B);txt('secret answers?',960,Y+230,40,{a:c*(1-ss(s('g2'),s('g2')+.4,t)),w:400});
 const p=ss(w('g2',.18),w('g2',.3),t);serif("That's just a plan",960,280,84,{a:p,c:'#ffd9a0'});serif('75%',960,870,130,{a:ss(w('g2',.56),w('g2',.70),t),c:'#ffd9a0'});txt('at best',960,965,34,{a:ss(w('g2',.56),w('g2',.70),t),w:400})});
add(s('g3')-.1,t=>{const u=t-s('g3');space(t,{z:98,pair:0});serif("Bell's theorem",960,340,150,{a:ss(0,.6,u)});txt('JOHN BELL, 1964',960,470,34,{a:ss(w('g3',.35),w('g3',.5),t),ls:9,c:'#cbb8ff'});const a=ss(1.0,1.7,u);txt('If far-apart answers come only from a shared past, with nothing passing between,',960,640,42,{a,w:400});txt('the score cannot beat 75%.',960,704,42,{a,w:700,c:'#ffd9a0'});return{dim:.55}});
{const t0=s('g4')-.1,R0=3.1,al_=i=>AA[hash(i*3+77)<.5?0:1];add(t0,t=>{const T1=w('g4',.36),m=(()=>{const u=(t-t0)*R0,i=Math.floor(u),f=u-i;const x=hash(i*3+77)<.5?0:1,xp=hash(i*3-3+77)<.5?0:1;const[a,b]=pairDraw(i,Math.abs(AA[x]-45),12e4);return{i,f,a,b,x,xp,show:clamp((f-.3)/.2)*(1-ss(.92,1,f)),flash:f>.3?Math.exp(-(f-.3)*7):0}})();
 const fA=1-.0*ss(T1,T1+.5,t);lab(t,{ang:mix(AA[m.xp],AA[m.x],ss(0,.28,m.f)),show:m.show,ans:m.a,flash:m.flash*.6},{ang:45,show:m.show,ans:m.b,flash:m.flash*.6});nm();lamp(px(-3.6)+90,CY+268,20,m.x);
 const L=ss(T1-.2,T1+.4,t);txt('Alice keeps changing her question',px(-3.6),CY+340,30,{a:ss(w('g4',.66),w('g4',.76),t),w:400});
 panel(840,170,240,640,L);txt("Bob's answers",960,215,28,{c:C.B,a:L});for(let j=0;j<8;j++){const i=m.i-j-(m.f<.4?1:0);if(i<0)continue;const[,b]=(()=>{const x=hash(i*3+77)<.5?0:1;return pairDraw(i,Math.abs(AA[x]-45),12e4)})();arrow(960,280+j*66,48,b,'#fff',L*(1-j*.09))}
 // long run of Bob's draws, split by Alice's question
 let u=[0,0],n=[0,0];const N=Math.floor(4000*clamp((t-t0)/4))+2;for(let i=0;i<N;i++){const x=hash(i*3+77)<.5?0:1;const[,b]=pairDraw(i,Math.abs(AA[x]-45),12e4);n[x]++;u[x]+=!b}
 [0,1].forEach(x=>{const X=px(3.6)-190,Y=CY+335+x*56,a=ss(w('g4',.66)+x*.25,w('g4',.76)+x*.25,t);txt('Alice on',X,Y,30,{al:'left',a,w:400});lamp(X+150,Y,17,x,a);txt(`Bob up ${Math.round(100*u[x]/Math.max(1,n[x]))}%`,X+190,Y,32,{al:'left',a,w:700})})})}
add(s('g5')-.1,t=>{bare(t);const g5=s('g5'),k=ss(w('g5',.28),w('g5',.5),t),n=15;let c=0;const ya=mix(270,420,k),yb=mix(770,590,k);txt('Alice',150,ya,34,{c:C.A,al:'left'});txt('Bob',150,yb,34,{c:C.B,al:'left'});for(let i=0;i<n;i++){const X=310+i*100,a=ss(g5+i*.03,g5+.3+i*.03,t),x=hash(i*7+13)<.5?0:1,y=hash(i*7+14)<.5?0:1,[p,q]=pairDraw(i,Math.abs(AA[x]-BA[y]),14e4),ok=wins(x,y,p,q);c+=ok;lamp(X,ya-66,15,x,a);arrow(X,ya,56,p,'#fff',a);lamp(X,yb+66,15,y,a);arrow(X,yb,56,q,'#fff',a);const v=clamp((t-w('g5',.5)-i*.05)/.35);tick(X,505,42,ok,v,v)}
 txt('each list alone: random',960,520,40,{a:win(t,g5+.3,w('g5',.33),.4,.3),w:400});serif('together: a pattern',960,180,72,{a:ss(w('g5',.45),w('g5',.6),t)});txt('No message can be sent this way.',960,870,44,{a:ss(w('g5',.58),w('g5',.67),t),w:600,c:'#dccfff'});txt('Whether something hidden links them is still debated.',960,940,34,{a:ss(w('g5',.74),w('g5',.82),t),w:400})});
// ================= H
function delft(t,pul){const u=t-s('h1');DF.dia.forEach((d,i)=>{d.m.rotation.y=t*.5+i;d.position.y=1+.05*Math.sin(t*1.3+i)});const d=DF.d;d.begin();for(const i of[0,1]){const x=i?6.4:-6.4;d.add(x,1,0,1.5,lin(i?C.B:C.A),.5);d.add(x,1,0,.22+.05*Math.sin(t*5),lin('#d9ccff'),2.2)}pul?.(d);d.end();const c=cam(34,mix(-3.5,0,ss(0,7,u)),mix(3.4,6.0,ss(0,7,u)),mix(11,17.5,ss(0,7,u)),mix(-2.2,0,ss(0,7,u)),mix(.8,.5,ss(0,7,u)),0);draw(DF,c);return c}
const prj=(c,x,y,z)=>{const v=V(x,y,z).project(c);return[960+v.x*960,540-v.y*540]};
add(s('h1')-.1,t=>{const h=s('h1'),tp=w('h1',.74),sl=.66e6;const c=delft(t,d=>{const u=(t-tp)/2.82;if(u>0&&u<1.25)for(const q of[0,1])for(let i=0;i<40;i++){const f=Math.min(1,u)-i*.006;if(f<0)break;d.add(q?mix(6.4,-6.4,f):mix(-6.4,6.4,f),1,0,i?.22*(1-i/40)+.05:.55,lin(q?'#b0ffe9':'#ffe2b0'),(i?.4*(1-i/40):1.8)*(1-ss(1,1.25,u)))}});
 serif('Delft, 2015',960,110,76,{a:ss(w('h1',.18),w('h1',.27),t)});const a=ss(w('h1',.42),w('h1',.5),t),A=prj(c,-6.4,1,0),B=prj(c,6.4,1,0);txt('electron in a diamond',A[0],A[1]-120,28,{a,c:C.A});txt('electron in a diamond',B[0],B[1]-120,28,{a,c:C.B});const k=ss(w('h1',.52),w('h1',.62),t)*(1-ss(tp-.3,tp,t));txt('1,280 meters',960,A[1]-56,44,{a:k});line(A[0]+90,A[1],mix(A[0]+90,B[0]-90,ss(w('h1',.52),w('h1',.62),t)),A[1],'rgba(230,238,255,.7)',3,k,[10,12]);
 const z=ss(tp-.2,tp+.2,t);al(z,()=>{const us=clamp((t-tp)/2.82)*4.27;const bx=640,bw=720;[['Round finished',4.18,C.win,850],['Light arrives',4.27,'#ffe2b0',920]].forEach(([l,d,c,y])=>{rr(bx,y-12,bw,24,12,'rgba(180,200,255,.14)');const q=Math.min(us,d);if(q>0)rr(bx,y-12,Math.max(24,bw*q/4.27),24,12,c);txt(l,bx-24,y,30,{al:'right'});txt(us>=d-.001?d.toFixed(2)+' µs':'',bx+bw+24,y,30,{al:'left',c})});txt('slowed down about 700,000 times',960,985,24,{a:.6,w:400})})});
{const ord=[...Array(245).keys()].sort((a,b)=>hash(a+3100)-hash(b+3100)),win_=new Set(ord.slice(0,196));
add(s('h2')-.1,t=>{delft(t);const h=s('h2'),k=ss(h+.1,w('h2',.75),t),n=Math.round(245*k);let c=0;for(let i=0;i<245;i++){const X=960+((i%35)-17)*40,Y=390+Math.floor(i/35)*48,ok=win_.has(i);if(i<n){c+=ok;g.fillStyle=ok?C.win:'rgba(150,160,200,.35)';g.shadowColor=C.win;g.shadowBlur=ok?10:0;g.beginPath();g.arc(X,Y,ok?12:8,0,7);g.fill();g.shadowBlur=0}else{g.fillStyle='rgba(180,200,255,.12)';g.beginPath();g.arc(X,Y,5,0,7);g.fill()}}
 serif(`${c} wins`,760,230,92,{c:C.win});txt(`${n} rounds`,1190,236,44,{w:400});serif('80%',960,850,150,{a:ss(w('h2',.86),w('h2',.96),t),c:'#dccfff'});txt('dots show the totals, not the order of play',960,1010,22,{a:.5,w:400});return{dim:.82}})}
{const Z='0.'+'0'.repeat(107)+'1';add(s('h3')-.1,t=>{const h=s('h3'),z=w('h3',.27),q=ss(z-.2,z+.3,t);bare(t);al(1-q,()=>{serif('Just luck?',960,350,90,{a:ss(h,h+.4,t)});serif('4%',960,570,200,{a:ss(w('h3',.10),w('h3',.16),t),c:'#ffd9a0'});txt('chance that the best plan would do this well in 245 rounds',960,740,34,{a:ss(w('h3',.10),w('h3',.16),t),w:400})});
 al(q,()=>{serif('Zurich, 2023',960,130,76);const n=Math.round(1048576*ss(z+.4,w('h3',.55),t));serif(n.toLocaleString('en-US'),960,290,130,{c:C.win});txt('rounds',960,385,34,{w:400});txt('score 75.9%, above the wall at 75%',960,460,36,{a:ss(w('h3',.56),w('h3',.62),t),c:'#dccfff'});const m=Math.floor(clamp((t-w('h3',.72))/(e('h3')-w('h3',.72)+.4))*110);if(m>0)txt('chance of luck: less than',960,560,34,{w:400});for(let r=0;r<3;r++){const sub=Z.slice(r*37,Math.min(m,(r+1)*37));if(sub){g.font='600 58px Inter';txt(sub,260,650+r*86,58,{al:'left',ls:1.2,c:'#ffd9a0'})}}if(m>=110)txt('1',260+0,0,1,{a:0})})})}
// ================= I
{const L=[];for(let i=0;i<14;i++){const x=hash(i*7+500)<.5?0:1,y=hash(i*7+501)<.5?0:1,[a,b]=pairDraw(i,Math.abs(AA[x]-BA[y]),15e4);L.push([s('i1')+i*1.55,x,y,a,b,.35,s('i1')+i*1.55+1.45])}
add(s('i1')-.1,t=>{const[A,B]=rnd(t,L);split(t,A,B,{z:9.6});names(1);const p=(q,a)=>{al(a,()=>rr(960-320,72,640,110,55,'rgba(8,12,25,.80)','rgba(170,195,255,.3)'));serif(q,960,128,52,{a})};p('Not a secret plan',win(t,w('i2',.1),w('i2',.60),.4,.3));p('Can’t send a message',ss(w('i2',.62),w('i2',.72),t));return{fade:ss(s('i1')-.1,s('i1')+.3,t)}});}
add(s('i3')-.1,t=>{const u=t-s('i3');const P=space(t,{z:mix(104,112,ss(0,9,u)),pair:Math.min(DEM/2-1.2,3+u*9)});txt('Alice',P(-DEM/2),610,30,{c:C.A,a:.9*(1-ss(4,5,u))});txt('Bob',P(DEM/2),610,30,{c:C.B,a:.9*(1-ss(4,5,u))});serif('Linked more tightly than any plan allows',960,330,66,{a:win(t,w('i3',.3),s('i4')+.1,.6,.4)});txt('What does it say about reality?',960,330,46,{a:win(t,s('i4')+.2,s('i5')-.2,.5,.3),w:400})});
add(s('i5')-.1,t=>{const u=t-s('i5'),b=s('i6')-s('i5'),x=ss(D-1.4,D-.1,t);space(t,{z:112+u*.6});const k=ss(.2,.8,u),q=ss(b+.1,b+.8,u);serif('75%',mix(960,560,q),500,mix(260,190,q),{a:k,c:'#ffd9a0'});txt('a plan',mix(960,560,q),650,40,{a:k,w:400});serif('85%',1360,500,mix(190,270,pop(q)),{a:q,c:'#dccfff'});txt('nature',1360,665,40,{a:q,w:400});txt("ENTANGLEMENT AND BELL'S THEOREM",960,930,28,{a:ss(b+2,b+2.8,u)*.8,ls:9});return{fade:1-x,dim:.4}});
const NF=[s('b1')-.1];
window.shot=(t,q)=>{let f=sect[0][1];for(const[a,b]of sect)if(t>=a-1e-6)f=b;begin();const o=f(t)||{};end(t,o);return cv.toDataURL('image/jpeg',q)};
window.ready=1;
