import * as THREE from 'three';import {makeBlock,makeGlobe,makeHill,ll} from './extra.js';import {patch} from './world.js';
export async function draw(c){const {cam,wd,X,W,H,K,R,comp,rp,bl,fin,TL,GOLDc,ICEc,MAYA,LEO}=c;
 const L=Object.fromEntries(TL.lines.map(l=>[l.i,l]));const T=(i,k=0)=>k<0?L[i].t1:L[i].s[k];
 const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(t,a,b)=>{const x=cl((t-a)/(b-a));return x*x*(3-2*x)},lp=(a,b,x)=>a+(b-a)*x;
 // piecewise-linear / smooth keyed value
 const key=(t,k,s=0)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0]){const u=(t-k[i-1][0])/(k[i][0]-k[i-1][0]);return lp(k[i-1][1],k[i][1],s?u*u*(3-2*u):u)}return k[k.length-1][1]};
 const kv=(t,k)=>k[0][1].map((_,j)=>key(t,k.map(q=>[q[0],q[1][j]]),1));
 const blk=makeBlock(),glb=await makeGlobe(),hil=await makeHill(patch);
 // --- text helpers (1920 space)
 const font=(s,w=500,f='Inter')=>`${w} ${s}px ${f}`;
 const txt=(s,x,y,sz,col='#fff',a=1,o={})=>{if(a<=0)return;X.save();X.globalAlpha=a;X.font=font(sz,o.w||500,o.f||'Inter');X.textAlign=o.al||'center';X.textBaseline='middle';X.shadowColor='rgba(0,4,14,.95)';X.shadowBlur=(o.b??16)*K;X.fillStyle=col;if(o.ls)X.letterSpacing=o.ls+'px';X.fillText(s,x,y);if(!o.nb)X.fillText(s,x,y);X.restore()};
 const rr=(x,y,w,h,r)=>{X.beginPath();X.roundRect(x,y,w,h,r)};
 const chip=(s,x,y,sz,col,a,o={})=>{if(a<=0)return;X.save();X.globalAlpha=a;X.font=font(sz,600);const w=X.measureText(s).width+sz*1.3,h=sz*1.75;rr(x-w/2,y-h/2,w,h,h/2);X.fillStyle='rgba(6,11,22,.80)';X.fill();X.lineWidth=2.5;X.strokeStyle=col;X.stroke();X.fillStyle=o.tc||'#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(s,x,y+sz*.05);X.restore()};
 const line=(x0,y0,x1,y1,col,w,a=1,d)=>{if(a<=0)return;X.save();X.globalAlpha=a;X.strokeStyle=col;X.lineWidth=w;X.lineCap='round';if(d)X.setLineDash(d);X.beginPath();X.moveTo(x0,y0);X.lineTo(x1,y1);X.stroke();X.restore()};
 const dot=(x,y,r,col,a=1)=>{if(a<=0)return;X.save();X.globalAlpha=a;X.fillStyle=col;X.shadowColor=col;X.shadowBlur=18*K;X.beginPath();X.arc(x,y,r,0,7);X.fill();X.restore()};
 const V=new THREE.Vector3();const pj=(cm,x,y,z)=>{V.set(x,y,z).project(cm);return[(V.x+1)*960,(1-V.y)*540]};
 const tag=(cm,x,y,z,s,col,a)=>{const p=pj(cm,x,y,z);line(p[0],p[1]-6,p[0],p[1]-34,col,3,a);chip(s,p[0],p[1]-56,26,col,a)};
 const ns=1/.299792458;
 // --- station shot
 const station=(fr,t,p,q,fov,o={})=>{wd.set(fr,t,o);wd.rainM.uniforms.fall.value=o.fall||0;wd.rainM.uniforms.st.value=o.st||0;wd.rainM.uniforms.px.value=K*1.0;cam.position.set(...p);cam.fov=fov;cam.lookAt(...q);cam.updateProjectionMatrix();cam.updateMatrixWorld();wd.house.visible=!!o.house;wd.maya.pose(o.mp??.6);wd.leo.pose(o.lp??1.2);
  bl.strength=o.bl??.5;bl.threshold=.9;fin.uniforms.ex.value=o.ex??1.12;rp.scene=wd.scene;rp.camera=cam;R.resetState();wd.reflect(R,cam);R.resetState();comp.render()};
 const other=(s,cm,o={})=>{bl.strength=o.bl??.45;bl.threshold=o.th??.85;fin.uniforms.ex.value=o.ex??1;wd.set('N',0,{fi:0});cm.updateProjectionMatrix();cm.updateMatrixWorld();rp.scene=s;rp.camera=cm;R.resetState();comp.render()};
 // clock strip: when each thing happens according to one person
 const strip=(a,who,col,t,lo,hi,ev)=>{if(a<=0)return;const x0=330,x1=1590,y=985;const px=v=>lerpx(v);const lerpx=v=>x0+(x1-x0)*(v-lo)/(hi-lo);X.save();X.globalAlpha=a;const g=X.createLinearGradient(0,850,0,1080);g.addColorStop(0,'rgba(3,7,16,0)');g.addColorStop(.4,'rgba(3,7,16,.78)');g.addColorStop(1,'rgba(3,7,16,.92)');X.fillStyle=g;X.fillRect(0,850,1920,230);X.restore();
  txt(who,70,y-13,27,col,a,{al:'left',w:600});txt('billionths of a second',70,y+20,19,'#aebbd0',a,{al:'left'});
  line(x0,y,x1,y,'#6f7f9b',3,a);for(let v=Math.ceil(lo/20)*20;v<=hi;v+=20){line(px(v),y-7,px(v),y+7,'#6f7f9b',2,a);txt(''+v,px(v),y+30,20,'#aebbd0',a,{nb:1})}
  const P=cl(px(t),x0,x1);line(x0,y,P,y,col,5,a);dot(P,y,8,'#fff',a);
  for(const e of ev){const k=a*ss(t,e.t-.01,e.t+1.2);if(k<=0)continue;const up=e.up||0;line(px(e.t),y-10,px(e.t),y-34-up*36,e.c,3,k);dot(px(e.t),y,9,e.c,k);txt(e.s,px(e.t)+(e.dx||0),y-52-up*36,27,e.c,k,{w:600,al:e.al||'center'})}};
 const lo=(s,a,y=930,sz=30,col='#dfe7f4')=>txt(s,960,y,sz,col,a);
 const plate=(x,y,w,h,a)=>{if(a<=0)return;X.save();X.globalAlpha=a;const g=X.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,'rgba(3,7,16,.80)');g.addColorStop(.55,'rgba(3,7,16,.55)');g.addColorStop(1,'rgba(3,7,16,0)');X.translate(x,y);X.scale(w,h);X.fillStyle=g;X.fillRect(-1,-1,2,2);X.restore()};
 // --- shots -------------------------------------------------------------
 const S=[];const shot=(a,b,f,x=0)=>S.push({a,b,f,x});
 const h1=T('h1'),TT=T('h5',-1)+.55;
 shot(0,T('h3')-.15,t=>{const l=t<h1?-1:key(t,[[h1,0],[h1+4.4,9.5]]);const u=ss(t,0,5.4);station('P',l,[lp(9,6.5,u),lp(2.2,1.9,u),lp(19,16.2,u)],[lp(1.6,1.0,u),2.9,-1],50,{age:[t-h1,t-h1],bl:.6});fin.uniforms.fade.value=1});
 shot(T('h3')-.15,T('h4')-.15,t=>{const u=(t-T('h3'))/3.6;const l=key(t,[[T('h3')-.15,10.2],[T('h4'),13.6]]);station('P',l,[lp(-2.0,-1.7,u),1.68,lp(-.02,.08,u)],[-.12,1.5,1.15],33,{mp:.6,ex:1.0,bl:.4,house:1,hz:.12});
   plate(400,870,430,170,ss(u,.02,.15));chip('MAYA',960-560,820,30,MAYA,ss(u,.02,.15));txt('“Same moment.”',960-560,890,54,'#fff',ss(u,.42,.55),{f:'Fraunces'})});
 shot(T('h4')-.15,T('h5')-.1,t=>{const u=(t-T('h4'))/3.6;const l=key(t,[[T('h4')-.15,5.9],[T('h5'),9.8]]);const x=.6*l;station('P',l,[x+lp(1.0,.8,u),1.68,lp(1.6,1.35,u)],[x-.05,1.52,-.95],30,{ex:1.0,bl:.4,hz:.12});
   plate(1480,870,430,170,ss(u,.02,.15));chip('LEO',960+520,820,30,LEO,ss(u,.02,.15));txt('“Front one first.”',960+520,890,54,'#fff',ss(u,.5,.62),{f:'Fraunces'})});
 shot(T('h5')-.1,T('a1')-.5,t=>{const u=(t-T('h5'))/7;const l=key(t,[[T('h5')-.1,8.5],[T('a1'),15]]);station('P',l,[lp(-10,-12.5,u),lp(2.0,3.0,u),lp(12,15,u)],[lp(2,1,u),lp(2.2,3.6,u),-1.4],42);
   const a=ss(t,TT,TT+.7)*(1-ss(t,T('a1')-1.2,T('a1')-.6));X.save();X.globalAlpha=a*.55;X.fillStyle='#02060e';X.fillRect(0,0,1920,1080);X.restore();txt('The Relativity of Simultaneity',960,500,108,'#fff',a,{f:'Fraunces',b:30});txt('Why “now” depends on who is asking',960,612,38,'#ffd59a',ss(t,TT+.7,TT+1.3)*a)});
 // a: Maya
 shot(T('a1')-.5,T('a2')-.35,t=>{const u=ss(t,T('a1')-.5,T('a2'));const l=key(t,[[T('a1')-.5,-9],[T('a2')-.3,-.6]]);station('P',l,[lp(-7.5,-4.6,u),lp(1.0,1.5,u),lp(6.2,5.4,u)],[lp(2.0,1.6,u),1.75,-1],40,{ex:1.2});lo('Slowed about a hundred million times',ss(t,T('a1')+1,T('a1')+1.6)*(1-ss(t,T('a2')-.9,T('a2')-.4)),985,30)},.5);
 const wide=(z=25,y=3.6,x=0,ty=2.7,f=34)=>[[x,y,z],[x,ty,0],f];
 const evP=[{t:0,s:'both bolts',c:'#fff'},{t:12*ns,s:'both flashes reach Maya',c:MAYA}];
 const tA=t=>key(t,[[T('a2')-.35,-.7],[T('a2')+.15,0],[T('a3')-.1,2.6],[T('a3',1),4.6],[T('a3',2)+.9,12.04],[T('a4',-1)+1.4,14.6]]);
 shot(T('a2')-.35,T('b1')-.35,t=>{const l=tA(t);const z=key(t,[[T('a2'),27],[T('a4')-1,24],[T('a4',-1),19]],1);const w=wide(z);station('P',l,...w,{age:[t-T('a2')-.15,t-T('a2')-.15],sh:1});
   const b=ss(t,T('a2')+.6,T('a2')+1)*(1-ss(t,T('a3')-.6,T('a3')-.2)),f=ss(t,T('a2',1)-.1,T('a2',1)+.3)*(1-ss(t,T('a3')-.6,T('a3')-.2));let p=pj(cam,-12,0,.7);chip('back bolt',p[0],p[1]+48,28,ICEc,b);p=pj(cam,12,0,.7);chip('front bolt',p[0],p[1]+48,28,GOLDc,f);
   const d=ss(t,T('a3',1)-.1,T('a3',1)+.5)*(1-ss(t,T('b1')-1,T('b1')-.5));const q=pj(cam,-12,0,2.4),m=pj(cam,0,0,2.4),r=pj(cam,12,0,2.4);for(const[g,s]of[[q,1],[r,-1]]){line(g[0],g[1],m[0]-s*14,m[1],'#ffffff',3,d*.85);line(g[0],g[1]-12,g[0],g[1]+12,'#fff',3,d*.85);txt('12 m',(g[0]+m[0])/2,g[1]+30,30,'#fff',d,{w:600})}line(m[0],m[1]-12,m[0],m[1]+12,MAYA,4,d);
   tag(cam,0,1.8,1.15,'Maya',MAYA,ss(t,T('a3')+1.4,T('a3')+1.8)*(1-ss(t,T('b1')-.8,T('b1')-.4)));strip(ss(t,T('a2')+.2,T('a2')+.8),"Maya's clock",MAYA,l*ns,-5,115,evP)});
 // b1: Leo runs into the front flash
 const evL=[{t:0,s:'both bolts',c:'#fff'},{t:7.5*ns,s:'front flash meets Leo',c:GOLDc,al:'left',dx:-20,up:1},{t:12*ns,s:'both reach Maya',c:MAYA},{t:30*ns,s:'back flash catches Leo',c:ICEc}];
 shot(T('b1')-.35,T('b2')-.3,t=>{const l=key(t,[[T('b1')-.35,-1],[T('b1')+.3,0],[T('b1',1)+.7,7.5],[T('b1',2)+1.5,30],[T('b2'),31]]);const x=key(l,[[0,2],[30,11]],1);station('P',l,[x,3.6,27],[x,2.7,0],35);
   tag(cam,.6*l,1.8,-.95,'Leo',LEO,ss(t,T('b1')+.2,T('b1')+.6));tag(cam,0,1.8,1.15,'Maya',MAYA,.75*ss(t,T('b1')+.2,T('b1')+.6));txt('60% of light speed',1700,80,28,LEO,ss(t,T('b1')+.9,T('b1')+1.5),{w:600});strip(1,"Maya's clock",MAYA,l*ns,-5,115,evL)});
 shot(T('b2')-.3,T('b3')-.3,t=>{const u=(t-T('b2'))/7;const l=key(t,[[T('b2')-.3,4.8],[T('b3'),10.5]]);const x=.6*l;station('P',l,[x+lp(3.4,2.6,u),1.75,lp(3.4,2.9,u)],[x+.55,1.55,-.95],32,{bl:.42,hz:.12});const a=ss(t,T('b2',2)-.1,T('b2',2)+.3)*(1-ss(t,T('b3')-.7,T('b3')-.35));plate(1330,850,520,130,a);txt('“That’s just a delay.”',1330,850,66,'#fff',a,{f:'Fraunces'})});
 // b3: baseballs, seen from an ordinary train
 const t0b=T('b3',1)-.7;const bu=t=>cl((t-t0b)/2*.25,0,.95);
 shot(T('b3')-.3,T('b4')-.3,t=>{const u=bu(t);const w=wide(27.5,3.4,0,2.0,34);station('N',0,...w,{px:-20*u,fall:9*u+t*.0,st:.0});wd.balls.forEach((b,i)=>{b.visible=true});
   const fx=15-60*u,bx=-15+20*u;wd.balls[0].position.set(fx,1.55,.35);wd.balls[1].position.set(bx,1.55,.35);wd.balls[0].rotation.set(0,0,t*9);wd.balls[1].rotation.set(0,0,-t*4);wd.balls.forEach(b=>b.scale.setScalar(1.5));R.resetState();wd.reflect(R,cam);R.resetState();comp.render();
   X.save();X.setTransform(K,0,0,K,0,0);X.drawImage(R.domElement,0,0,1920,1080);
   const p=pj(cam,fx,1.55,.35),q=pj(cam,bx,1.55,.35);const a=ss(t,T('b3')+1.2,T('b3')+1.7);const F=ss(t,t0b,t0b+.3)*(1-ss(u,.27,.36));const B=ss(t,T('b3',2)-.3,T('b3',2)+.1)*(1-ss(u,.80,.9));
   line(p[0]+34,p[1],p[0]+230,p[1],GOLDc,7,F*.7);line(q[0]-34,q[1],q[0]-100,q[1],ICEc,7,B*.7);chip('60 meters per second',p[0],p[1]+64,27,GOLDc,F);chip('20 meters per second',q[0],q[1]+64,27,ICEc,B);
   tag(cam,0,1.8,-.95,'Leo',LEO,a);txt('An ordinary train, 20 meters per second',960,70,30,'#dfe7f4',ss(t,T('b3')+.2,T('b3')+.7)*(1-ss(t,T('b4')-.6,T('b4')-.3)));
   const m=ss(t,T('b3',3)-.1,T('b3',3)+.3);const g=X.createLinearGradient(0,800,0,1080);g.addColorStop(0,'rgba(3,7,16,0)');g.addColorStop(.35,'rgba(3,7,16,.8)');g.addColorStop(1,'rgba(3,7,16,.92)');X.globalAlpha=m;X.fillStyle=g;X.fillRect(0,800,1920,280);X.globalAlpha=1;
   txt('back ball: 15 m at 20 m/s took 0.75 s',560,925,32,ICEc,ss(t,T('b3',3)+1.0,T('b3',3)+1.5)*(u>=.75||t>T('b3',3)+1?1:0),{w:600});txt('front ball: 15 m at 60 m/s took 0.25 s',1360,925,32,GOLDc,m,{w:600});txt('Half a second later to arrive, half a second longer on the way. Thrown together.',960,1000,36,'#fff',ss(t,T('b3',4)-.1,T('b3',4)+.2),{w:600});X.restore()});
 shot(T('b4')-.3,T('c1')-.4,t=>{const u=(t-T('b4'))/7;const l=key(t,[[T('b4')-.3,6.2],[T('c1')-.4,11.5]]);const x=.6*l;station('P',l,[x-lp(1.7,1.3,u),1.7,lp(2.9,2.5,u)],[x+.75,1.5,-.95],32,{bl:.42,hz:.12});
   const a=ss(t,T('b4',1)-.1,T('b4',1)+.4)*(1-ss(t,T('c1')-.9,T('c1')-.45));X.save();X.globalAlpha=a;rr(1180,360,620,330,26);X.fillStyle='rgba(5,10,21,.72)';X.fill();X.restore();txt('speed of light, measured by',1490,410,26,'#aebbd0',a);txt('Maya',1290,490,38,MAYA,a,{w:600,al:'left'});txt('299,792,458 m/s',1770,490,38,'#fff',a,{w:600,al:'right'});const b=a*ss(t,T('b4',2)-.1,T('b4',2)+.3);txt('Leo',1290,590,38,LEO,b,{w:600,al:'left'});txt('299,792,458 m/s',1770,590,38,'#fff',b,{w:600,al:'right'})});
 // c: Leo's frame
 const Tw=(x=0,z=30)=>[[x,3.6,z],[x,2.6,0],35];
 shot(T('c1')-.4,T('c3')-.25,t=>{const l=key(t,[[T('c1')-.4,-40],[T('c3'),-9.6]]);const z=key(t,[[T('c1'),15],[T('c2')+1,30.5]],1);station('T',l,[0,lp(2.4,3.6,(z-15)/15),z],[0,lp(1.9,2.6,(z-15)/15),0],35);
   chip("Leo's view",960,76,34,LEO,ss(t,T('c1'),T('c1')+.5));tag(cam,0,1.8,-.95,'Leo',LEO,ss(t,T('c1')+.3,T('c1')+.7));const m=wd.st.maya;tag(cam,m,1.8,1.15,'Maya',MAYA,m<14&&m>-14?.8*ss(t,T('c1')+.3,T('c1')+.7):0);
   const d=ss(t,T('c2')+.7,T('c2')+1.3);const q=pj(cam,-15,-.4,0),o=pj(cam,0,-.4,0),r=pj(cam,15,-.4,0);for(const[g,s]of[[q,1],[r,-1]]){line(g[0],g[1]+40,o[0]-s*14,o[1]+40,'#fff',3,d*.85);line(g[0],g[1]+28,g[0],g[1]+52,'#fff',3,d*.85);txt('15 m',(g[0]+o[0])/2,g[1]+72,30,'#fff',d,{w:600})}line(o[0],o[1]+28,o[0],o[1]+52,LEO,4,d);
   txt('same distance, same speed',960,985,40,'#fff',ss(t,T('c2',2)-.05,T('c2',2)+.4),{w:600})});
 shot(T('c3')-.25,T('c4')-.3,t=>{const u=(t-T('c3'))/3;const l=key(t,[[T('c3')-.25,2.6],[T('c4'),9.5]]);station('T',l,[lp(1.3,1.0,u),1.68,lp(1.9,1.6,u)],[-.12,1.5,-.95],32,{bl:.42,hz:.12});chip("Leo's view",960,76,34,LEO,1);});
 const evT=[{t:0,s:'front bolt',c:GOLDc},{t:15*ns,s:'front flash reaches Leo',c:GOLDc,up:1},{t:18*ns,s:'back bolt',c:ICEc},{t:24*ns,s:'both reach Maya',c:MAYA,up:1},{t:33*ns,s:'back flash reaches Leo',c:ICEc}];
 const tC=t=>key(t,[[T('c4')-.3,-10],[T('c4',1)+.4,-9],[T('c5',1)+.1,9],[T('c6')-.4,25.5]]);
 shot(T('c4')-.3,T('c6')-.3,t=>{const l=tC(t);const tf=T('c4',1)+.4,tb=T('c5',1)+.1;station('T',l,...Tw(),{age:[t-tf,t-tb]});chip("Leo's view",960,76,34,LEO,1);tag(cam,0,1.8,-.95,'Leo',LEO,1);const m=wd.st.maya;tag(cam,m,1.8,1.15,'Maya',MAYA,m>-15.5?.8:0);
   let p=pj(cam,15,2.9,0);chip('front bolt: first',p[0]-60,p[1]-110,30,GOLDc,ss(t,tf+.1,tf+.4)*(1-ss(t,tf+3.4,tf+3.9)));p=pj(cam,-15,2.9,0);chip('back bolt: 60 billionths of a second later',p[0]+250,p[1]-110,30,ICEc,ss(t,tb+.1,tb+.4)*(1-ss(t,tb+3.6,tb+4)));strip(1,"Leo's clock",LEO,(l+9)*ns,-5,115,evT)});
 shot(T('c6')-.3,T('e1')-.6,t=>{const l=key(t,[[T('c6')-.3,1.5],[T('c6',1)-.2,14.8],[T('e1')-.6,24.5]]);const x=key(t,[[T('c6')-.3,-4.5],[T('c6',1),-8],[T('c6',2),-8],[T('c6',2)+1.4,0]],1),z=key(t,[[T('c6')-.3,17],[T('c6',1),15],[T('c6',2),15],[T('c6',2)+1.4,30]],1);station('T',l,[x,lp(2.3,3.6,(z-15)/15),z],[x,lp(2.0,2.6,(z-15)/15),0],35);chip("Leo's view",960,76,34,LEO,1);const m=wd.st.maya;tag(cam,m,1.8,1.15,'Maya',MAYA,1);tag(cam,0,1.8,-.95,'Leo',LEO,1);strip(1,"Leo's clock",LEO,(l+9)*ns,-5,115,evT)});
 // e/f: the block
 const bc=blk.cam;const col=x=>new THREE.Color(x);const mark=(x,y,z,s,cc,a,o={})=>{const p=pj(bc,x,y,z);dot(p[0],p[1],o.r||9,cc,a);if(s)chip(s,p[0]+(o.dx||0),p[1]+(o.dy??-26),25,cc,a)};
 shot(T('e1')-.6,T('g1')-.5,t=>{const u=blk.u,E3=T('e3'),E4=T('e4'),F1=T('f1');
   const top=key(t,[[T('e1',1)-.2,-9.9],[T('e1',2)-.4,22.5]]);u.topT.value=top;const mx=ss(t,T('e1',2)-.3,T('e1',2)+1.0);u.stk.value=1-mx;u.vol.value=mx;if(t>=T('e1',2)-.4)u.topT.value=24;
   const an=key(t,[[T('e1')-.6,-1.25],[T('e1',2),-.72],[E4,-.60],[E4+2.2,.42],[F1,.40],[F1+1.8,.03],[T('g1'),-.05]],1),el=key(t,[[T('e1')-.6,1.05],[T('e1',1)+1,.50],[E3,.46],[F1,.44],[F1+1.8,.62],[T('g1'),.60]],1),ds=key(t,[[T('e1')-.6,64],[T('e1',2),90],[E3,80],[T('g1'),76]],1);const ty=key(t,[[T('e1')-.6,-8],[T('e1',2),6.0]],1);
   bc.position.set(2+Math.sin(an)*Math.cos(el)*ds,ty+Math.sin(el)*ds,Math.cos(an)*Math.cos(el)*ds);bc.lookAt(2,ty,0);blk.upd();
   // slices
   let s=[0,0,0],cc=MAYA,nm='';
   if(t>=T('e2')-.2&&t<E3-.2){s=[key(t,[[T('e2')+.2,-9],[T('e2',1)+.3,0],[T('e2',1)+1.3,0],[E3-.3,7]]),0,ss(t,T('e2')-.2,T('e2')+.3)*(1-ss(t,E3-.6,E3-.2))];nm="Maya's now"}
   else if(t>=E3-.2&&t<E4-.2){cc=LEO;s=[key(t,[[E3+.2,0],[E3+1.6,-7.2-2],[T('e3',1)+.7,-7.2],[T('e3',1)+1.1,-7.0],[T('e3',-1)-.3,7.2],[E4-.2,8.4]]),.6*ss(t,E3-.1,E3+1.1),ss(t,E3-.2,E3+.2)*(1-ss(t,E4-.6,E4-.2))];nm="Leo's now"}
   else if(t>=E4-.2&&t<F1-.3){cc='#c9a2ff';s=[key(t,[[E4+.2,0],[E4+1.6,-9.2],[T('e4',1)+.9,-7.2],[T('e4',1)+1.2,-7.0],[T('e4',1)+3.2,7.2],[F1,9.5]]),-.6*ss(t,E4-.1,E4+1.1),ss(t,E4-.2,E4+.2)*(1-ss(t,F1-.8,F1-.3))];nm='Someone riding the other way'}
   else if(t>=T('f1',1)-.3){cc='#ffffff';const p=ss(t,T('f2')-.6,T('f2')+.1);let k,x0,y0;if(t<T('f2')-.25){k=.97*Math.sin(cl((t-T('f1',3)+.9)/5.4)*Math.PI*2.0);x0=0;y0=12}else{k=.97*Math.sin(cl((t-T('f2'))/4.2)*Math.PI*2);x0=12;y0=0}s=[y0-k*x0,k,ss(t,T('f1',1)+.2,T('f1',1)+.7)*(1-ss(t,T('f2')-.6,T('f2')-.3)*(t<T('f2')-.25?1:0))*(t>=T('f2')-.25?ss(t,T('f2')-.2,T('f2')+.2):1)*(1-ss(t,T('g1')-1,T('g1')-.5))];nm=''}
   u.s1.value.set(s[0],s[1],s[2],0);u.c1.value.set(cc).convertSRGBToLinear;u.c1.value.set(cc);u.gh.value=.4;
   other(blk.scene,bc,{bl:.35,th:1.0,ex:1.45});X.save();X.setTransform(K,0,0,K,0,0);X.drawImage(R.domElement,0,0,1920,1080);
   const a=mx*(1-ss(t,T('g1')-.9,T('g1')-.5));const at=(x,y)=>s[2]*(1-cl(Math.abs(s[0]+s[1]*x-y)/1.1));const hit=(x,y)=>{const k=at(x,y);if(k>0){const p=pj(bc,x,y,0);X.save();X.globalAlpha=k*.9;X.strokeStyle='#fff';X.lineWidth=4;X.beginPath();X.arc(p[0],p[1],18+26*(1-k),0,7);X.stroke();X.restore()}};
   mark(12,0,0,'front bolt',GOLDc,a,{dx:70,dy:46});mark(-12,0,0,'back bolt',ICEc,a,{dx:-70,dy:46});hit(12,0);hit(-12,0);
   const f=ss(t,F1-.2,F1+.3)*a;mark(0,12,1.15,'its light reaches Maya',MAYA,f*(1-ss(t,T('f2')-.5,T('f2'))),{dx:0,dy:-62});if(f>0&&t<T('f2')){const g=ss(t,T('f1',2)-.2,T('f1',2)+1.6);const p=pj(bc,12,0,0),q=pj(bc,12-12*g,12*g,1.15*g);line(p[0],p[1],q[0],q[1],GOLDc,5,f*(1-ss(t,T('f2')-.5,T('f2'))));hit(0,12)}
   if(nm){chip(nm,960,82,40,cc,s[2])}
   const ax=ss(t,T('e1',2)+.2,T('e1',2)+.8)*a;const p0=pj(bc,-21.5,-8,5),p1=pj(bc,-21.5,20,5);line(p0[0],p0[1],p1[0],p1[1],'#9fb0cc',3,ax);const dy=Math.sign(p1[1]-p0[1]);line(p1[0],p1[1],p1[0]-10,p1[1]-dy*16,'#9fb0cc',3,ax);line(p1[0],p1[1],p1[0]+10,p1[1]-dy*16,'#9fb0cc',3,ax);txt('time',p1[0],p1[1]-28,28,'#c6d3e8',ax);
   const sq=[(l,x)=>0];if(t>E3&&t<F1-.3&&s[2]>0){const first=t<E4-.2?'front':'back';const kk=t<E4-.2?T('e3',1)+.75:T('e4',1)+1;const v1=t>kk&&s[0]>-7.21,v2=t>kk&&s[0]>7.0;const c1=first=='front'?GOLDc:ICEc,c2=first=='front'?ICEc:GOLDc;txt('first: '+first+' bolt',760,1010,36,c1,s[2]*(v1?1:0),{w:600});txt('second: '+(first=='front'?'back':'front')+' bolt',1180,1010,36,c2,s[2]*(v2?1:0),{w:600})}
   if(t>T('e2')&&t<E3-.2)txt('both bolts together',960,1010,36,'#fff',s[2]*(s[0]>=0?1:0),{w:600});
   txt('cause always comes before effect',960,1010,36,'#fff',ss(t,T('f1',3)+1.6,T('f1',3)+2.1)*(1-ss(t,T('f2')-.5,T('f2')-.1)),{w:600});txt('too far apart for light to link them: order can flip',960,1010,36,'#fff',ss(t,T('f2')+.6,T('f2')+1.1)*(1-ss(t,T('g1')-.9,T('g1')-.5)),{w:600});X.restore()},.5);
 // g1,g2: globe
 shot(T('g1')-.5,T('g3')-.6,t=>{const g=glb;const m=ss(t,T('g1',-1)-.1,T('g2')+1.6);g.g.rotation.y=lp(-.02,.0,0)+(t-T('g1'))*.018*1+lp(0,.55,m)+.1;const la=lp(34,30,m)*Math.PI/180,lo=lp(-96,-96,m)*Math.PI/180;const d=lp(2.35,4.7,m);const o=ll(lp(30,30,m),-97,d);g.cam.position.copy(o);g.cam.lookAt(ll(20,-97,lp(.45,.0,m)));g.sun.value.set(...ll(35,-60,1).toArray()).normalize();
   const pu=ss(t,T('g1',1)-.6,T('g1',1)+2.6);g.plane.position.copy(g.arc(pu));g.plane.visible=g.trail.visible=t<T('g2')+.8;g.trail.geometry.setDrawRange(0,Math.floor(80*pu)*36);
   const s0=T('g2',1)+.8,s1=T('g2',1)+6.2,p=cl((t-s0)/(s1-s0))*g.NC;const vis=ss(t,T('g2',1)-.6,T('g2',1)+.2);g.dots.forEach((q,i)=>{q.visible=vis>0;const on=cl(p-i+.5);const f=i==0?1:on;q.material.color.setRGB(lp(.25,2.6,f),lp(.32,2.0,f),lp(.42,.9,f));q.scale.setScalar(vis*(i==0?1.5:1))});g.pulse.visible=p>0&&p<g.NC;if(g.pulse.visible)g.pulse.position.copy(ll(0,-160+p*360/g.NC,1.03));
   other(g.s,g.cam,{bl:.5,th:.95,ex:1.15});X.save();X.setTransform(K,0,0,K,0,0);X.drawImage(R.domElement,0,0,1920,1080);
   g.g.updateMatrixWorld();const w=q=>{const v=q.clone().applyMatrix4(g.g.matrixWorld);return pj(g.cam,v.x,v.y,v.z)};
   const a=ss(t,T('g1',1)+1.6,T('g1',1)+2.1)*(1-ss(t,T('g1',-1)+.1,T('g1',-1)+.5));let e=w(g.arc(.5));chip('about 11 billionths of a second',e[0],e[1]-90,34,'#fff',a);
   const v=ss(t,T('g2',1)+.1,T('g2',1)+.6);txt('Clocks set by light, one after the next, around the equator',960,70,32,'#dfe7f4',v*(1-ss(t,T('g3')-1.1,T('g3')-.7)));
   const D=ss(t,s1-.1,s1+.4)*(1-ss(t,T('g3')-1.1,T('g3')-.7));e=w(g.dots[0].position);const y=925;const e1=w(g.dots[g.NC-1].position);chip('first',e[0]+46,e[1]-62,26,'#ffffff',v*(1-ss(t,T('g3')-1.1,T('g3')-.7)));line(e[0],e[1]-10,e[0]+30,e[1]-38,'#fff',2,v);chip('last',e1[0]-46,e1[1]-62,26,GOLDc,D);line(e1[0],e1[1]-10,e1[0]-30,e1[1]-38,GOLDc,2,D);X.save();X.globalAlpha=D;rr(560,y-60,800,150,24);X.fillStyle='rgba(5,10,21,.80)';X.fill();X.restore();txt('last clock vs. first clock',960,y-22,28,'#aebbd0',D);txt('207 billionths of a second behind',960,y+34,44,GOLDc,D,{w:600});X.restore()},.5);
 // g3: hill
 shot(T('g3')-.6,T('z1')-.6,t=>{const h=hil,u=ss(t,T('g3')-.6,T('z1'));const wt=t-T('g3')+.6;h.walk.pose(wt);h.walk.position.set(1.3,0,2.4-wt*.62);h.sit.pose(3+wt*.5);h.cam.position.set(lp(.3,.1,u),lp(1.75,1.9,u),lp(6.6,7.4,u));h.cam.lookAt(0,lp(2.5,2.9,u),-3);
   h.gal.position.set(30,104,-330);h.gal.scale.set(250,250,1);h.gal.lookAt(h.cam.position);h.gal.rotateZ(.55);h.gal.material.uniforms.a.value=1.0;other(h.s,h.cam,{bl:.4,ex:1.3});X.save();X.setTransform(K,0,0,K,0,0);X.drawImage(R.domElement,0,0,1920,1080);
   txt('Andromeda galaxy',1350,130,32,'#dfe7f4',ss(t,T('g3',1)-.2,T('g3',1)+.3),{al:'left'});txt('2.5 million light years away',1350,172,26,'#aebbd0',ss(t,T('g3',1)+1.4,T('g3',1)+1.9),{al:'left'});
   const a=ss(t,T('g3',3)-.1,T('g3',3)+.3);const card=(x,y,s,d,cc,a)=>{if(a<=0)return;X.save();X.globalAlpha=a;rr(x-190,y-80,380,160,22);X.fillStyle='rgba(5,10,21,.82)';X.fill();X.lineWidth=3;X.strokeStyle=cc;X.stroke();X.restore();txt(s,x,y-38,24,'#b9c6da',a);txt(d,x,y+20,54,cc,a,{f:'Fraunces'})};
   card(330,430,'“now” in Andromeda','Monday',ICEc,a);const p=[1590,560];card(p[0],p[1],'“now” in Andromeda','Friday',GOLDc,ss(t,T('g3',3)+1.0,T('g3',3)+1.4));
   plate(960,1015,620,60,ss(t,T('g3',3)+1.9,T('g3',3)+2.4));lo('Neither can see it. That light will take 2.5 million years to arrive.',ss(t,T('g3',3)+1.9,T('g3',3)+2.4),1015,29);X.restore()},.6);
 // z
 shot(T('z1')-.6,T('z2',1)-.2,t=>{const u=ss(t,T('z1')-.6,T('z2',1));const l=key(t,[[T('z1')-.6,1],[T('z2',1),12.1]]);station('P',l,[lp(-6,-2.5,u),lp(2.2,2.8,u),lp(20,21.5,u)],[lp(-.6,.3,u),lp(2.6,3.1,u),-1],48);
   txt('Light: the same speed for everyone.',960,890,46,'#fff',ss(t,T('z1',1)-.1,T('z1',1)+.4)*(1-ss(t,T('z2')-.6,T('z2')-.2)),{f:'Fraunces'});txt('Now: not the same for everyone.',960,962,46,'#ffd59a',ss(t,T('z1',2)+.2,T('z1',2)+.7)*(1-ss(t,T('z2')-.6,T('z2')-.2)),{f:'Fraunces'})},.6);
 shot(T('z2',1)-.2,T('z2',2)-.1,t=>{const u=(t-T('z2',1));station('P',12.6+u*1.2,[-1.85+u*.06,1.68,.0],[.1,1.5,1.15],33,{ex:1,bl:.4,house:1,hz:.12})});
 shot(T('z2',2)-.1,T('z2',3)-.1,t=>{const u=(t-T('z2',2));const l=8.6+u*1.2;station('P',l,[.6*l+.95-u*.05,1.68,1.45],[.6*l-.05,1.52,-.95],30,{ex:1,bl:.4,hz:.12})});
 shot(T('z2',3)-.1,TL.dur+1,t=>{const u=(t-T('z2',3))/6;const l=14+u*7;station('P',l,[lp(0,-1,u),lp(3.0,5.2,u),lp(20,30,u)],[lp(0,0,u),lp(3.2,6.4,u),-1],42);const a=ss(t,T('z2',3)+1.5,T('z2',3)+2.3);txt('There is no single “now.”',960,430,96,'#fff',a,{f:'Fraunces',b:30});},.35);
 const off=document.createElement('canvas');off.width=W;off.height=H;const ox=off.getContext('2d');
 const one=(s,t)=>{X.setTransform(K,0,0,K,0,0);
   // render, copy 3D, then overlays: overlays are recorded by running the shot with a proxy copy step
   const cr=comp.render.bind(comp);comp.render=()=>{cr();X.save();X.setTransform(K,0,0,K,0,0);X.globalAlpha=1;X.drawImage(R.domElement,0,0,1920,1080);X.restore()};try{s.f(t)}finally{comp.render=cr}};
 return t=>{fin.uniforms.sd.value=(t*13.7)%1;let i=S.findIndex(s=>t>=s.a&&t<s.b);if(i<0)i=S.length-1;const s=S[i];fin.uniforms.fade.value=1;
  if(s.x&&t<s.a+s.x&&i>0){one(S[i-1],t);ox.drawImage(c.R.domElement.ownerDocument.querySelector('canvas'),0,0);one(s,t);X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=1-ss(t,s.a,s.a+s.x);X.drawImage(off,0,0);X.restore()}else one(s,t);
  const fd=Math.min(ss(t,0,.5),1-ss(t,TL.dur-1.4,TL.dur-.1));if(fd<1){X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=1-fd;X.fillStyle='#000';X.fillRect(0,0,W,H);X.restore()}}}
