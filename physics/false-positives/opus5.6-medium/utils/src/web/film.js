import * as THREE from 'three';import {smooth,lin,mix,win,rng} from './gl.js';import {Plates} from './plate.js';import {Crowd} from './crowd.js';
const AMB=[1,.50,.12],RED=[1,.055,.035],BLU=[.13,.40,1],OFF=[0,0,0];
export async function film(ctx){const{R,W,H,K,X,cam,ren,TL}=ctx;const L={};TL.lines.forEach(l=>L[l.i]=l);const S=(i,k=0)=>L[i].s[k],E=i=>L[i].t1;
const PL=await Plates(['test_wide','test_macro','kit_amb','kit_fire','al_amb','al_led']),C=await Crowd(R);
// ---------- camera and words
const look=(p,q,fov=32)=>{cam.position.set(...p);cam.fov=fov;cam.up.set(0,1,0);cam.lookAt(...q);cam.updateProjectionMatrix();cam.updateMatrixWorld();cam.matrixWorldInverse.copy(cam.matrixWorld).invert()};
const m3=(a,b,k)=>a.map((x,i)=>mix(x,b[i],k)),ez=k=>k*k*(3-2*k);
const move=(t,a,b,A,B)=>{const k=ez(lin(a,b,t));look(m3(A[0],B[0],k),m3(A[1],B[1],k),mix(A[2]||32,B[2]||32,k))};
const pr=(x,y,z)=>{const v=new THREE.Vector3(x,y,z).project(cam);return[(v.x+1)*960,(1-v.y)*540]};
const tx=(s,x,y,z,a,o={})=>{if(a<=.003)return;X.save();X.globalAlpha=a;X.scale(K,K);X.font=`${o.w||(o.f?500:600)} ${z}px ${o.f||'Inter'}`;X.textAlign=o.al||'center';X.textBaseline='middle';X.letterSpacing=(o.ls??0)+'px';X.shadowColor='rgba(0,0,0,.9)';X.shadowBlur=(o.sb??22)*K;X.fillStyle=o.c||'#fff';X.fillText(s,x,y);X.shadowBlur*=.35;X.fillText(s,x,y);X.restore()};
const cA='#ffb75e',cR='#ff6a56',cB='#8fc0ff',cG='rgba(255,255,255,.80)';
const dot=(x,y,r,c,a)=>{if(a<=.003)return;X.save();X.globalAlpha=a;X.scale(K,K);X.shadowColor=c;X.shadowBlur=18*K;X.fillStyle=c;X.beginPath();X.arc(x,y,r,0,7);X.fill();X.restore()};
// a line of the legend: coloured lantern, number, words
const scrim=(a,x=0,y=0,rx=900,ry=460)=>{if(a<=.003)return;X.save();X.globalAlpha=a;X.scale(K,K);X.translate(x,y);X.scale(1,ry/rx);const g=X.createRadialGradient(0,0,0,0,0,rx);g.addColorStop(0,'rgba(2,5,14,.80)');g.addColorStop(.55,'rgba(2,5,14,.50)');g.addColorStop(1,'rgba(2,5,14,0)');X.fillStyle=g;X.fillRect(-rx,-rx*2,rx*2,rx*4);X.restore()};
const leg=(n,s,c,y,a,x=120)=>{dot(x,y,11,c,a);tx(n,x+34,y,54,a,{al:'left',c});X.save();X.font='600 54px Inter';const w=X.measureText(n).width;X.restore();tx(s,x+34+w+16,y+4,38,a,{al:'left'})};
const note=(s,a)=>tx(s,960,1032,25,a,{c:'rgba(255,255,255,.78)',w:500});
const show=(sc,o)=>{ren(sc,o);X.drawImage(R.domElement,0,0,W,H)};
// ---------- people
const mkp=(r,x,z,o={})=>({v:r()*16|0,x,z,x0:x,z0:z,a:(r()-.5)*.45,ph:r(),w:0,id:0,io:r()*2,s:.95+r()*.1,tint:.75+r()*.5,c:OFF,...o});
const idle=(ps,t)=>{for(const p of ps){let k=(t/4.6+p.io)%2;p.id=k<1?ez(k):ez(2-k)}};
const shuffle=(n,r)=>{const a=[...Array(n).keys()];for(let i=n-1;i>0;i--){const j=r()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const scl=(c,k)=>k<=0?OFF:[c[0]*k,c[1]*k,c[2]*k],mc=(a,b,k)=>[mix(a[0],b[0],k),mix(a[1],b[1],k),mix(a[2],b[2],k)];
// the big crowd: 100 x 100; ten sick, one in each tenth of the square so that all can be seen
const r=rng(11),BIG=[];for(let i=0;i<100;i++)for(let j=0;j<100;j++)BIG.push(mkp(r,(j-49.5)*1.2+(r()-.5)*.22,(49.5-i)*1.2+(r()-.5)*.5));
const sick=new Set();for(let k=0;k<10;k++)sick.add((((k/2|0)*20+4+r()*12)|0)*100+((k%2)*50+6+r()*38|0));
const healthy=shuffle(10000,rng(5)).filter(i=>!sick.has(i));const fp=new Set(healthy.slice(0,100));BIG.forEach((p,i)=>{p.sick=sick.has(i);p.fp=fp.has(i)});
const rest=BIG.filter(p=>!p.sick&&!p.fp),POS=BIG.filter(p=>p.sick||p.fp);
// the same crowd when one in ten is sick: 1,000 sick (990 found), 90 of 9,000 healthy light up
const sh2=shuffle(10000,rng(21));sh2.forEach((i,k)=>{BIG[i].k2=k<990?1:k<1000?2:k<1090?3:0});
// the 110 who step forward: ten rows of eleven, one sick in each row
const FZ=87,DX=1.5,F=[];{const q=rng(8);let last=-1;for(let i=0;i<10;i++){let c;do c=q()*11|0;while(Math.abs(c-last)<2);last=c;for(let j=0;j<11;j++)F.push(mkp(q,(j-5)*DX+(q()-.5)*.15,FZ-i*DX+(q()-.5)*.15,{row:i,sick:j==c,d:q()}))}}
F.forEach((p,i)=>{p.keep=i==46});if(F[46].sick)F[47].keep=!(F[46].keep=false);
// the same 110 sorted: the ten sick in front
const G=[];{const q=rng(9);for(let i=0;i<11;i++)for(let j=0;j<10;j++)G.push(mkp(q,(j-4.5)*DX+(q()-.5)*.12,FZ-i*DX+(q()-.5)*.12,{sick:i==0,row:i,d:q()}))}
// 60 doctors and students, 1978
const D=[];{const q=rng(14);for(let i=0;i<5;i++)for(let j=0;j<12;j++)D.push(mkp(q,(j-5.5)*1.5+(q()-.5)*.3,80-i*1.6+(q()-.5)*.2,{d:q()}));shuffle(60,rng(4)).forEach((i,k)=>D[i].g=k<27?1:k<38?2:0)}
// deal out the 16 people so that the same person never stands close by
const deal=(ps,cols,q)=>{ps.forEach((p,i)=>{let v,n=0;do v=q()*16|0;while(++n<200&&ps.some((o,j)=>j<i&&o.v==v&&Math.abs((j/cols|0)-(i/cols|0))<3&&Math.abs(j%cols-i%cols)<(n<80?3:2)));p.v=v})};deal(D,12,rng(3));deal(F,11,rng(7));deal(G,10,rng(2));
// a thousand people
const M1=[];{const q=rng(31);for(let i=0;i<25;i++)for(let j=0;j<40;j++)M1.push(mkp(q,(j-19.5)*1.3+(q()-.5)*.3,40-i*1.3+(q()-.5)*.4,{sick:i==9&&j==26}))}
// eleven people
const EL=[];{const q=rng(6),vs=[4,12,1,10,7,15,0,9,3,13,8];for(let j=0;j<11;j++)EL.push(mkp(q,(j-5)*1.05,80+Math.abs(j-5)*.10,{sick:j==7,v:vs[j],a:-(j-5)*.05}))}
// a thousand screened women: 116 called back, 5 with cancer
const B1=[];{const q=rng(41);for(let i=0;i<25;i++)for(let j=0;j<40;j++)B1.push(mkp(q,(j-19.5)*1.3+(q()-.5)*.3,40-i*1.3+(q()-.5)*.4,{v:q()*8|0,d:q()}));const o=shuffle(1000,rng(12)).filter(i=>1);const ca=[[4,8],[6,30],[11,18],[17,7],[18,33]].map(a=>a[0]*40+a[1]);o.filter(i=>!ca.includes(i)).slice(0,111).forEach(i=>B1[i].g=1);ca.forEach(i=>B1[i].g=2)}
const ME=mkp(rng(77),0,80,{v:5,a:0,s:1,tint:1});
// ---------- the scale of chance: equal steps in odds. One positive from a 99% test multiplies the odds by 99.
const MPD=7/Math.log10(99),lo=p=>Math.log10(p/(1-p)),PX=p=>lo(p)*MPD,P0=.001,P1=.99*P0/(.99*P0+.01*(1-P0)),P2=.99*P1/(.99*P1+.01*(1-P1));
const road=new THREE.Group();{const mm=(c)=>new THREE.MeshBasicMaterial({color:new THREE.Color(...c)});const b=new THREE.Mesh(new THREE.BoxGeometry(60,.02,.07),mm([.55,.62,.8]));b.position.set(0,.02,81.2);road.add(b);for(const[p,c]of[[P0,[.8,.9,1.2]],[P1,[1.6,.8,.2]],[P2,[.8,.9,1.2]]]){const s=new THREE.Mesh(new THREE.BoxGeometry(.10,.03,1.3),mm(c));s.position.set(PX(p),.025,81.2);road.add(s);const q=new THREE.Mesh(new THREE.BoxGeometry(.05,1.0,.05),mm(c));q.position.set(PX(p),.5,81.9);q.visible=false;road.add(q)}C.scene.add(road)}road.visible=false;
const crowd=(ps,o={})=>{C.draw(ps,cam,o);show(C.scene,{bloom:.38,thr:.9,...o.r})};
const scan=(t,a,b,z0,z1,g=1)=>{const k=lin(a,b,t);const z=mix(z0,z1,k);C.U.scan.value.set(z,g*win(t,a-.3,b+.3,.3),0,0);return z};const noscan=()=>C.U.scan.value.set(1e4,0,0,0);
const behind=rest;// those who tested negative stay where they are
// ---------- test strip: two lines drawn on the picture
const strip=(Q,c,u,w,col,a)=>{if(a<=.003)return;const P=(s,v)=>{const x=mix(mix(c[0][0],c[1][0],s),mix(c[3][0],c[2][0],s),v),y=mix(mix(c[0][1],c[1][1],s),mix(c[3][1],c[2][1],s),v);return Q.map(x,y)};X.save();X.scale(K,K);X.globalCompositeOperation='multiply';for(let i=0;i<7;i++){const h=w*(.55+i*.11);X.globalAlpha=1-Math.pow(1-a,1/5);X.fillStyle=col;X.beginPath();[[u-h,.03],[u+h,.03],[u+h,.93],[u-h,.93]].forEach((p,j)=>{const q=P(...p);j?X.lineTo(...q):X.moveTo(...q)});X.fill()}X.restore()};
const CW=[[.4618,.7104],[.5638,.6813],[.5533,.6519],[.4534,.6796]],CM=[[.3443,.5606],[.7287,.4959],[.705,.3381],[.3374,.3972]]; // corners of the strip in the two pictures, printed by bl/test.py
// ================= shots
const sh=[];const shot=(a,b,f)=>sh.push([a,b,f]);
const tA=S('h1',3)-.25,tB=S('h3')-.35,tT=E('h3')+.75,tD=S('d1')-.45;
shot(0,tA,t=>{const k=t/tA;show(PL('test_wide',1.5,null,0,mix(.50,.52,k),mix(.56,.60,k),mix(1.12,1.32,ez(k))),{bloom:.15,vg:.9});strip(PL,CW,.742,.020,'rgb(158,52,86)',smooth(1.6,4.5,t)*.95);
 X.save();X.globalAlpha=1-smooth(0,.9,t);X.fillStyle='#000';X.fillRect(0,0,W,H);X.restore()});
shot(tA,tT,t=>{const k=ez(lin(tA,tT,t)),dk=smooth(tB,tB+.6,t);show(PL('test_macro',1.45*mix(1,.10,dk),null,0,mix(.50,.49,k),mix(.50,.44,k),mix(1.08,1.32,k)),{bloom:.15,vg:.9+.5*dk});const a=smooth(tA+.35,S('h1',4)+.3,t);strip(PL,CM,.742,.020,'rgb(158,52,86)',.95);strip(PL,CM,.312,.020,'rgb(165,58,92)',a*.86);
 const h=S('h2');const q=win(t,h+.9,tB+.1);tx('99% accurate',960,868,76,q);tx('Chance that you are sick?',960,948,40,win(t,S('h2',1),tB+.1),{c:cG,w:500});
 const g=S('h3'),n=S('h3',1);const a9=win(t,g+.55,tT+.3),st=smooth(n+.1,n+.4,t);tx('99%',mix(960,560,smooth(n-.1,n+.5,t)),520,220,a9*(1-.62*st),{f:'Fraunces'});if(st>0){X.save();X.scale(K,K);X.globalAlpha=st;X.strokeStyle=cR;X.lineWidth=9;X.beginPath();X.moveTo(385,535);X.lineTo(385+350*st,515);X.stroke();X.restore()}
 tx('9%',1330,520,290,smooth(n+.75,n+1.05,t)*(1-smooth(tT-.3,tT,t)*0),{f:'Fraunces',c:cA})});
shot(tT,tD,t=>{noscan();idle(BIG,t);for(const p of BIG)p.c=p.sick||p.fp?scl(AMB,1.3):OFF;move(t,tT-1.5,tD+1,[[-26,7,86],[-4,3,20],34],[[-8,27,108],[0,0,20],34]);crowd(BIG,{near:60,lgrow:.02});const a=win(t,tT+.45,tD+.05,.6);X.save();X.globalAlpha=a*.35;X.fillStyle='#000';X.fillRect(0,0,W,H);X.restore();tx('False Positives',960,470,170,a,{f:'Fraunces',ls:-2});tx('Why a good test can be wrong about you',960,606,46,win(t,tT+1,tD+.05,.6),{w:500,c:'rgba(255,255,255,.92)'})});
// 1978
shot(tD,S('a1')-.45,t=>{noscan();idle(D,t);const s=k=>S('d1',k),e=S('a1')-.45;for(const p of D){let c=OFF;const a=smooth(s(2)+.4+p.d*1.2,s(2)+.7+p.d*1.2,t),b=smooth(s(4)+.1+p.d*.8,s(4)+.4+p.d*.8,t);if(p.g==1)c=scl(AMB,a*(1-.80*smooth(s(3),s(3)+.6,t)));if(p.g==2)c=scl(BLU,b*1.2);p.c=c}
 move(t,tD-.5,e+.5,[[-8.5,2.0,90.5],[-1.5,1.75,76],34],[[5.5,4.6,98.5],[.4,1.9,77],34]);crowd(D,{near:60,moon:1.6});
 const q=win(t,s(1)+1.2,s(2)-.05);tx('The puzzle, 1978',120,110,34,q,{al:'left',c:cG,w:500});tx('1 person in 1,000 has the disease.',120,166,42,q,{al:'left'});tx('5 in 100 healthy people test positive anyway.',120,222,42,win(t,s(1)+2.4,s(2)-.05),{al:'left'});tx('You test positive. Are you sick?',120,278,42,win(t,s(1)+4,s(2)-.05),{al:'left',c:cA});
 const w=win(t,s(2)+.5,e+.05);leg('27 of 60','said 95%',cA,130,w);leg('Right answer','about 2%','#ffffff',206,win(t,s(3)+.2,e+.05));leg('11 of 60','got it right',cB,282,win(t,s(4)+.2,e+.05));note('Casscells, Schoenberger and Graboys, New England Journal of Medicine, 1978',win(t,s(1)+.6,e+.05))});
// ten thousand people
const a1=S('a1')-.45,a2=S('a2')-.5,a3=S('a3')-.6,a4=E('a3')+.35;
shot(a1,a2+.2,t=>{noscan();idle(BIG,t);for(const p of BIG)p.c=OFF;const k=ez(lin(a1+.2,a2,t));look([mix(-2.0,-26,k),mix(1.65,62,k**1.15),mix(65.5,146,k**.8)],[mix(-.4,0,k),mix(1.5,-2,k),mix(55,10,k)],mix(34,38,k));crowd(BIG,{near:130,lgrow:.02,moon:mix(1.1,1.75,k)});scrim(0);tx('10,000 people',960,930,70,win(t,S('a1',1)+.25,a2+.25))});
const V2=[[-26,62,146],[0,-2,10],38],V2b=[[-14,68,142],[0,-2,10],38];
shot(a2+.2,a3,t=>{noscan();idle(BIG,t);let n=0;const h=S('a2',1);for(const p of BIG){p.c=OFF;if(p.sick){const q=h+.1+n*.19;p.c=scl(RED,1.5*smooth(q,q+.25,t)*(1-smooth(S('a2',3)+.5,S('a2',3)+1.5,t)));n++}}move(t,a2+.2,a3,V2,V2b);crowd(BIG,{near:40,lgrow:.03,halo:1.7,moon:1.75});const e=S('a2',3)+1.2;scrim(win(t,S('a2')+.5,e),0,60);tx('1 in 1,000',120,120,44,win(t,S('a2')+.5,e),{al:'left',c:cG});leg('10','sick',cR,190,win(t,h+.4,e))});
shot(a3,a4,t=>{noscan();idle(BIG,t);for(const p of BIG)p.c=OFF;move(t,a3,a4,[[14,3.4,70],[2,1.2,50],30],[[5,4.6,71],[-6,.9,50],30]);crowd(BIG,{near:140,moon:1.6});const s=S('a3',1);scrim(win(t,s,a4+.1),0,60);tx('99% accurate means:',120,110,40,win(t,s,a4+.1),{al:'left',c:cG,w:500});leg('99 of 100','sick people test positive',cR,186,win(t,s+1.7,a4+.1));leg('99 of 100','healthy people test negative',cB,262,win(t,s+4.9,a4+.1))});
const z4=S('a5')-.35,sA=a4+.45,sB=S('a4')+2.3;
shot(a4,z4,t=>{idle(BIG,t);const z=scan(t,sA,sB,62,-62,.9);let n=0;for(const p of BIG){p.c=OFF;if(p.sick||p.fp){const q=sA+(62-p.z)/124*(sB-sA),k=smooth(q,q+.25,t);if(t>q)n++;p.c=scl(AMB,1.4*k)}}move(t,a4,z4,[[-24,54,150],[0,-2,14],38],[[-10,64,145],[0,-2,11],38]);crowd(BIG,{near:40,lgrow:.03,halo:1.4,moon:1.7});leg(String(n),n==1?'positive test':'positive tests',cA,130,win(t,sA+.3,z4+.1));noscan()});
// stepping forward
const s5=S('a5',1)-.35,a6=S('a6')-.55;const WK=[];{const q=rng(52);const lanes=[-7,-5,-4,-2,-1,1,2,4,6,8];lanes.forEach((l,i)=>WK.push(mkp(q,l*1.2,0,{a:0,zs:[47,41,55,50,37,53,44,57,48,39][i],go:q()*.5})))}
shot(z4,s5,t=>{noscan();idle(BIG,t);const near=BIG.filter(p=>!p.sick&&!p.fp);for(const p of near)p.c=OFF;for(const p of WK){const st=C.M[p.v].step,sp=st/C.M[p.v].T;p.z=p.zs+sp*(t-z4)+1.5;p.w=1;p.ph=p.go+(p.z-p.zs)/(st*p.s);p.c=scl(AMB,1.3)}const k=lin(z4,s5,t);look([mix(2.4,1.5,k),mix(1.75,1.95,k),mix(68.2,69,k)],[-.6,1.25,50],38);crowd([...near,...WK],{near:150,moon:1.45,r:{bloom:.45}})});
const FC=(t,f)=>{for(const p of F)p.c=f(p)};
shot(s5,a6,t=>{noscan();idle(behind,t);idle(F,t);for(const p of behind)p.c=OFF;for(const p of F){const st=C.M[p.v].step*p.s,sp=C.M[p.v].step/C.M[p.v].T,ta=s5+.2+p.row*.30+p.d*.5,rem=Math.max(0,ta-t);const y=rem>0?rem*sp:0;p.z=p.z0-y;p.w=smooth(0,.35,rem);p.ph=p.d-y/st;p.c=scl(AMB,1.3)}
 move(t,s5,a6,[[-6,3.2,97],[0,1.2,80],36],[[-1.5,4.2,99.5],[0,1.1,80],36]);crowd([...F,...behind],{near:118,cz:50,half:70});leg('110','positive tests',cA,130,win(t,S('a5',1)+.3,a6+.1));
 const y=S('a5',3)-.1,pk=[F[2],F[8],F[17],F[5]];const i=Math.min(3,Math.floor((t-y)/.62));if(t>y){const p=pk[i],q=pr(p.x,2.12*p.s+.02,p.z);tx('you?',q[0],q[1],46,smooth(0,.12,(t-y)-i*.62)*(1-smooth(a6-.25,a6,t)))}});
const b1=S('b1')-.8;
shot(a6,b1,t=>{noscan();idle(behind,t);idle(F,t);for(const p of behind)p.c=OFF;const r1=S('a6',1)+.35,h1=S('a6',3)+.25;for(const p of F){p.z=p.z0;p.w=0;const a=smooth(r1+p.row*.10,r1+p.row*.10+.3,t),b=smooth(h1+p.d*.7,h1+p.d*.7+.35,t);p.c=p.sick?mc(scl(AMB,1.3),scl(RED,1.6),a):mc(scl(AMB,1.3*(1-.55*smooth(r1,r1+.6,t))),scl(BLU,1.0),b)}
 move(t,a6,S('a6',4)+1,[[-1.5,6.5,101],[-.5,.6,80.6],36],[[-1.5,14,100],[-2.2,0,81.0],36]);crowd([...F,...behind],{near:112,cz:50,half:70,lgrow:.02});
 leg('10','sick',cR,130,win(t,r1,b1+.1));leg('100','healthy',cB,206,win(t,h1,b1+.1));const q=win(t,S('a6',4)+1.3,b1+.1);tx('10 ÷ 110',120,330,44,q,{al:'left',c:cG,w:500});tx('about 9%',120,408,84,win(t,S('a6',5)-.1,b1+.1),{al:'left',f:'Fraunces',c:cA});note('Average numbers, rounded',q)});
// why
const b2=S('b2')-.6;
shot(b1,b2,t=>{noscan();idle(BIG,t);const gl=smooth(S('b1',2)-.1,S('b1',2)+1.6,t),dm=smooth(S('b1',3)-.2,S('b1',3)+.8,t);for(const p of behind)p.c=scl(BLU,.16*gl*(1-.72*dm));for(const p of F){p.z=p.z0;p.w=0;p.c=scl(p.sick?RED:BLU,p.sick?1.6:1.1)}
 move(t,b1,S('b1',2)+2.5,[[-1.5,10,103],[-1.5,0,80],36],[[-26,44,146],[-3,-2,38],34]);crowd([...F,...behind],{near:112,cz:20,half:90,lgrow:.022,halo:1.2,pool:1.7,moon:1.05});
 scrim(win(t,S('b1',2)+.3,b2+.1),0,60,1050,460);tx('9,990 healthy people',120,120,40,win(t,S('b1',2)+.3,b2+.1),{al:'left',c:cB});leg('1% of them','is about 100 false alarms',cB,186,win(t,S('b1',3)+.3,b2+.1));leg('10','sick people',cR,262,win(t,S('b1',3)+2.6,b2+.1))});
const c1=S('c1')-.65;
shot(b2,c1,t=>{noscan();idle(behind,t);idle(G,t);const g=smooth(S('b2',3)-.1,S('b2',3)+.9,t);for(const p of behind)p.c=OFF;for(const p of G)p.c=p.sick?scl(RED,1.5):scl(BLU,1.05*g);const k=ez(lin(S('b2',2)+.5,S('b2',4)+.2,t)),j=lin(b2,S('b2',3),t);look([mix(mix(-1.4,-.4,j),-1.5,k),mix(2.1,15,k),mix(103.5,101,k)],[mix(0,-2.4,k),mix(1.7,0,k),mix(86,80.2,k)],36);crowd([...G,...behind],{near:112,cz:50,half:70});
 const q=win(t,S('b2',1)+.1,S('b2',3)+.0);tx('If I’m sick, will the test say so?',960,120,52,q);tx('99%',960,216,104,win(t,S('b2',2)-.05,S('b2',3)),{f:'Fraunces',c:cA});const u=win(t,S('b2',3)+.15,c1+.1);tx('If the test says so, am I sick?',120,120,52,u,{al:'left'});tx('9%',120,226,120,win(t,S('b2',4)-.05,c1+.1),{al:'left',f:'Fraunces',c:cA})});
// smoke alarm
const c2=S('c1',1)-.2,c3=S('c1',2)-.25,e1=S('e1')-.7;const beep=t=>{const k=(t-ctx.B0)%2.2;return t<ctx.B0?0:[0,.5,1.0].some(x=>k>x&&k<x+.32)?1:0};ctx.B0=c2+.9;
shot(c1,c2,t=>{const k=lin(c1,c2,t);const l=smooth(.45,.55,k)*(1-smooth(.62,.75,k));show(PL('al_amb',1.0,'al_led',1.6*l,.5,mix(.50,.49,k),mix(1.0,1.08,k)),{bloom:.2,vg:1.0})});
shot(c2,c3,t=>{const k=lin(c2,c3,t),f=smooth(c2,c2+.5,t),fl=.85+.15*Math.sin(t*17)*Math.sin(t*7.3+1)+.08*Math.sin(t*31);show(PL('kit_amb',.25,'kit_fire',.36*f*fl,mix(.50,.48,k),mix(.47,.46,k),mix(1.04,1.12,k),{fire:f,smoke:.9,led:beep(t)*1.2,t}),{bloom:.16,vg:.9})});
shot(c3,e1,t=>{const k=lin(c3,e1,t);show(PL('kit_amb',1.05,null,0,mix(.50,.485,k),mix(.47,.455,k),mix(1.04,1.16,k),{smoke:.8*(1-.3*k),led:beep(t)*(t<S('c1',4)-.7?1.3:0),t:t+7}),{bloom:.25,vg:.8});const s=S('c1',3);scrim(win(t,s+.1,e1+.1),0,360,1250,420);tx('US poll: the last time your smoke alarm sounded',120,300,34,win(t,s+.1,e1+.1),{al:'left',c:cG,w:500});tx('63% everyday cooking, smoke or steam',120,362,60,win(t,s+.5,e1+.1),{al:'left',c:cA});tx('5% a real fire',120,436,60,win(t,s+1.3,e1+.1),{al:'left',c:cR});note('Harris Poll for the National Fire Protection Association, 2010. People could say yes to more than one cause',win(t,s+.1,e1+.1))});
// not useless
const e1b=S('e1',3)-.3,e1c=S('e1',5)-.3,e2=S('e2')-.6;
shot(e1,e1b,t=>{noscan();idle(M1,t);for(const p of M1)p.c=p.sick?scl(RED,1.6*smooth(S('e1',2),S('e1',2)+.5,t)):OFF;move(t,e1,e1b,[[-9,17,69],[0,1,26],38],[[2,22,69],[0,1,26],38]);crowd(M1,{near:90,lgrow:.03,halo:1.6,moon:1.6});const q=win(t,S('e1',2)+.3,e1b+.1);tx('Before the test',120,120,40,q,{al:'left',c:cG,w:500});tx('1 in 1,000',120,196,88,q,{al:'left',f:'Fraunces'})});
shot(e1b,e1c,t=>{noscan();idle(EL,t);for(const p of EL)p.c=scl(p.sick?RED:BLU,p.sick?1.3:.9);const k=lin(e1b,e1c,t);look([mix(-.6,.4,k),1.75,91.4],[0,1.62,80],37);crowd(EL,{near:20});const q=win(t,S('e1',3)+.1,e1c+.1);tx('After one positive',120,120,40,q,{al:'left',c:cG,w:500});tx('1 in 11',120,196,88,q,{al:'left',f:'Fraunces',c:cA});tx('90 times higher',1800,170,56,win(t,S('e1',4)+.5,e1c+.1),{al:'right'})});
const NEG=BIG.filter(p=>Math.hypot(p.x,p.z-50)>.1);
shot(e1c,e2,t=>{noscan();idle(BIG,t);for(const p of BIG)p.c=OFF;ME.x=.9;ME.z=63.6;ME.a=.06;ME.c=OFF;idle([ME],t);const k=lin(e1c,e2,t);look([mix(.1,.3,k),1.55,mix(68.4,68.0,k)],[mix(.05,.15,k),1.38,63],34);crowd([ME,...BIG],{near:150,moon:1.7});const q=win(t,S('e1',5)+.3,e2+.1);tx('After a negative',120,120,40,q,{al:'left',c:cG,w:500});tx('1 in 100,000',120,196,88,win(t,S('e1',6)-.1,e2+.1),{al:'left',f:'Fraunces',c:cB})});
// Bayes' rule: walking along the scale of chance
const f1=S('f1')-.75;
shot(e2,f1,t=>{noscan();road.visible=true;idle([ME],t);const st=C.M[ME.v].step,w0=S('e2',1)+.1,dst=PX(P1)-PX(P0),sp=1.36,w1=w0+dst/sp;const y=dst*lin(w0,w1,t);ME.a=mix(0,Math.PI/2,smooth(w0-.7,w0+.1,t))*(1-.8*smooth(w1+.0,w1+.8,t));ME.w=smooth(w0-.15,w0+.2,t)*(1-smooth(w1-.2,w1+.2,t));ME.ph=y/st;ME.x=PX(P0)+y;ME.z=80.6;ME.c=scl(AMB,1.2);
 const cx=mix(PX(P0)+1.2,PX(P1)+.9,ez(lin(w0-.5,w1+.8,t)));look([cx-.6,2.0,90.6],[cx,1.25,80.5],38);crowd([ME],{near:5,cz:80,half:30,pool:2.6});
 const lb=(p,s1,s2,c,a)=>{const q=pr(PX(p),0,81.9);tx(s1,q[0],q[1]+42,40,a,{c});tx(s2,q[0],q[1]+84,27,a,{c:cG,w:500})};lb(P0,'1 in 1,000','before',"#fff",win(t,e2+.4,f1+.1));lb(P1,'1 in 11','after one positive',cA,win(t,w0+1.5,f1+.1));lb(P2,'10 in 11','after a second',"#fff",win(t,S('e2',3)-.6,f1+.1));tx('Bayes’ rule',120,120,64,win(t,S('e2')+.2,f1+.1),{al:'left',f:'Fraunces'});tx('certain  →',1800,120,44,win(t,S('e2',3)+.1,f1+.1),{al:'right',c:cR});note('Each positive from this test multiplies the odds by 99, so every step is the same length',win(t,w0+2.2,f1+.1));road.visible=false});
// a second test
const f2=S('f2')-.75;
shot(f1,f2,t=>{idle(F,t);const o=smooth(f1+.7,f1+1.5,t),qa=S('f1',1)+.9,qb=S('f1',1)+3.2;scan(t,qa,qb,90,71,1.0);const r2=S('f1',2)+.1,h2=S('f1',3)+1.9;for(const p of F){p.z=p.z0;p.w=0;p.c=mc(scl(AMB,1.3),OFF,o);if(p.sick)p.c=t>r2?scl(RED,1.6*smooth(r2+p.row*.08,r2+p.row*.08+.3,t)):p.c;if(p.keep&&t>h2)p.c=scl(BLU,1.4*smooth(h2,h2+.4,t))}
 move(t,f1,f2,[[4,7.5,101],[-.6,.5,80.5],36],[[0,13.5,100],[-2.2,0,80.8],36]);crowd(F,{near:112,cz:80,half:40,lgrow:.02,moon:1.5});noscan();
 leg('10','sick, positive again',cR,130,win(t,r2+.3,f2+.1));leg('1','healthy, positive again',cB,206,win(t,h2+.2,f2+.1));tx('10 ÷ 11',120,330,44,win(t,S('f1',4)-.2,f2+.1),{al:'left',c:cG,w:500});tx('about 91%',120,408,84,win(t,S('f1',4)+1.0,f2+.1),{al:'left',f:'Fraunces',c:cA});note('Works if the second test does not repeat the first one’s mistakes',win(t,S('f1',1)+1.2,f2+.1))});
// symptoms
const f2b=S('f2',2)-.3,g1=S('g1')-.75;
shot(f2,f2b,t=>{noscan();idle(BIG,t);for(const p of BIG)p.c=OFF;ME.w=0;ME.x=-.9;ME.z=63.8;ME.a=.05;ME.c=scl(AMB,1.2);idle([ME],t);const k=lin(f2,f2b,t);look([mix(-.2,-.45,k),1.6,mix(69.2,68.4,k)],[mix(.3,.1,k),1.38,63],34);crowd([ME,...BIG],{near:150,moon:1.6})});
shot(f2b,g1,t=>{idle(BIG,t);const r0=S('f2',2)+1.0,q0=S('f2',4)-.1,q1=q0+2.2;scan(t,q0,q1,62,-62,.8);for(const p of BIG){p.c=OFF;const h=(p.io*.5)%1,q=q0+(62-p.z)/124*(q1-q0),z=smooth(q,q+.25,t);if(p.k2==1||p.k2==2)p.c=scl(RED,smooth(r0+h*2.2,r0+h*2.2+.4,t)*(p.k2==1?mix(.55,1.1,z):mix(.55,0,z)));if(p.k2==3)p.c=scl(BLU,1.5*z)}
 move(t,f2b,g1,[[24,60,148],[0,-2,12],38],[[8,68,143],[0,-2,10],38]);crowd(BIG,{near:20,lgrow:.016,halo:.75,pool:1.4,moon:1.6,gain:.7,r:{bloom:.28}});noscan();
 scrim(win(t,S('f2',2)+.8,g1+.1),0,120,1100,620);tx('People with your symptoms: 1 in 10 is sick',120,120,42,win(t,S('f2',2)+.8,q0+.1),{al:'left'});leg('990','sick, test positive',cR,130,win(t,q0+.8,g1+.1));leg('90','healthy, test positive',cB,206,win(t,q0+1.2,g1+.1));tx('990 ÷ 1,080',120,330,44,win(t,S('f2',5)-.1,g1+.1),{al:'left',c:cG,w:500});tx('about 92%',120,408,84,win(t,S('f2',5)+.9,g1+.1),{al:'left',f:'Fraunces',c:cA})});
// mammograms
const z1=S('z1')-.8;
shot(g1,z1,t=>{noscan();idle(B1,t);const q0=S('g1',1)+3.6,q1=S('g1',2)+.3,q2=S('g1',4)+.1;for(const p of B1){p.c=OFF;if(p.g){const a=smooth(q0+p.d*1.4,q0+p.d*1.4+.3,t);p.c=p.g==2?mc(scl(AMB,1.3*a),scl(RED,1.8),smooth(q1,q1+.5,t)):mc(scl(AMB,1.3*a*(1-.55*smooth(q1,q1+.5,t))),scl(BLU,1.1),smooth(q2+p.d*.6,q2+p.d*.6+.4,t))}}
 move(t,g1,z1,[[8,12,66],[.3,2.2,28],43],[[-3,22.5,72],[-.6,2.2,26],42]);crowd(B1,{near:110,lgrow:.025,moon:1.5});
 scrim(win(t,S('g1',1)+1.6,z1+.1),0,120,1050,560);tx('Out of 1,000 screening mammograms',120,120,42,win(t,S('g1',1)+1.6,z1+.1),{al:'left'});leg('116','called back',cA,190,win(t,q0+.3,z1+.1));leg('5','cancer',cR,266,win(t,q1,z1+.1));leg('111','false alarms',cB,342,win(t,q2,z1+.1));const cb=win(t,S('g1',3)-.1,z1+.1);scrim(cb,960,950,900,150);note('1.7 million US mammograms, 2007 to 2013. Lehman and colleagues, Radiology, 2017',win(t,S('g1',1)+.3,z1+.1));tx('A call back means more pictures, not a diagnosis. Go back for them.',960,922,44,cb);tx('Mammograms also miss some cancers',960,976,30,cb,{c:cG,w:500})});
// ending
const z2=S('z2')-.55,END=TL.dur;
shot(z1,z2,t=>{noscan();idle(behind,t);idle(F,t);for(const p of behind)p.c=OFF;for(const p of F){p.z=p.z0;p.w=0;p.c=scl(AMB,1.25)}move(t,z1,z2,[[7.5,2.2,94.5],[1.5,1.45,82],34],[[4,1.9,94],[.6,1.75,82],34]);crowd([...F,...behind],{near:125,cz:50,half:70});tx('How often is it right?',960,140,60,win(t,S('z1',1)+.1,z2+.1));tx('How rare is the thing it’s looking for?',960,226,60,win(t,S('z1',2)+.1,z2+.1),{c:cA})});
shot(z2,END+1,t=>{noscan();idle(behind,t);idle(F,t);const g=smooth(S('z2')+2.0,S('z2')+3.6,t);for(const p of behind)p.c=OFF;for(const p of F){p.z=p.z0;p.w=0;p.c=mc(scl(AMB,1.3),scl(p.sick?RED:BLU,p.sick?1.7:1.15),g)}const k=ez(lin(z2,END,t));look([mix(4,-20,k),mix(5,56,k),mix(101,160,k)],[mix(.5,-1,k),mix(1,-2,k),mix(80,44,k)],34);crowd([...F,...behind],{near:112,cz:20,half:90,lgrow:.02,halo:1.1,moon:mix(1,1.6,k)});const b=smooth(END-1.8,END-.2,t);X.save();X.globalAlpha=b;X.fillStyle='#000';X.fillRect(0,0,W,H);X.restore();tx('A positive is a reason to check again, not to ignore it.',960,960,50,win(t,TL.lines.at(-1).t1+.1,END-.35))});
window.inside=ps=>ps.filter(p=>{const q=pr(p.x,1,p.z);return q[0]>8&&q[0]<1912&&q[1]>8&&q[1]<1072}).length;window.SETS={sick:BIG.filter(p=>p.sick),POS,k2:BIG.filter(p=>p.k2),F,G,D,EL,called:B1.filter(p=>p.g),MS:M1.filter(p=>p.sick)};window.SHOTS=sh.map(s=>[+s[0].toFixed(3),+s[1].toFixed(3)]);window.CUES={sA,sB,qa:S('f1',1)+.9,qb:S('f1',1)+3.2,B0:ctx.B0,beepEnd:S('c1',4)-.7,c2,c3,tT,q0:S('f2',4)-.1,mam:S('g1',1)+3.6};
return t=>{for(let i=sh.length-1;i>=0;i--)if(t>=sh[i][0]){X.globalAlpha=1;sh[i][2](t);break}}}
