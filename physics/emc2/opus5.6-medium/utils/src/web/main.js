import * as T from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {clamp,lerp,lin,ss,win} from './u.js';import * as U from './u.js';
import {boxScene} from './s_box.js';import {molScene,cellScene,townScene,atomScene,flameScene} from './s_mid.js';import {sunScene,fuseScene,trapScene,bodyScene,protonScene} from './s_late.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1920),H=W*9/16,K=W/1920;
const TL=await(await fetch('/timeline.json')).json(),L=TL.lines,D=TL.dur;
await Promise.all(['400 40px Fr','600 40px Fr','italic 400 40px Fr','400 40px In','500 40px In','600 40px In'].map(f=>document.fonts.load(f,'E=mc²')));
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H,false);R.toneMapping=T.ACESFilmicToneMapping;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
const env=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.03).texture;
const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4});const cp=new EffectComposer(R,rt);const rp=new RenderPass(new T.Scene,new T.PerspectiveCamera);const bl=new UnrealBloomPass(new T.Vector2(W/2,H/2),.5,.6,.9);cp.addPass(rp);cp.addPass(bl);cp.addPass(new OutputPass());
const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');const c2=document.createElement('canvas');c2.width=W;c2.height=H;const g2=c2.getContext('2d');
const img=n=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src='/pl/'+n+'.jpg'});
const wide=[];{const l=await Promise.all([...Array(41).keys()].map(i=>img('wide_+'+(i*.165).toFixed(3).padStart(6,'0'))));let last=null;l.forEach((x,i)=>{if(x)last=x;wide[i]=last})}
const close=await img('close_+06.000'),clip=await img('clip');
// ---------- 2D helpers (coordinates in 1920x1080)
function txt(G,s,x,y,sz,o={}){G.save();G.globalAlpha*=o.a??1;G.font=`${o.i?'italic ':''}${o.w||400} ${sz}px ${o.f||'In'}`;G.fillStyle=o.c||U.INK;G.textAlign=o.al||'center';G.textBaseline='alphabetic';G.letterSpacing=(o.ls||0)+'px';if(!o.ns){G.shadowColor='rgba(0,0,0,.75)';G.shadowBlur=(o.sb||18)*K}G.fillText(s,x,y);G.restore()}
function pill(G,s,x,y,sz,a,c){if(a<=0)return;G.save();G.globalAlpha*=a;G.font=`500 ${sz}px In`;const w=G.measureText(s).width+sz*1.4;G.fillStyle='rgba(10,12,22,.86)';G.beginPath();G.roundRect(x-w/2,y-sz*1.12,w,sz*1.6,sz*.8);G.fill();G.restore();txt(G,s,x,y,sz,{a,c,w:500,ns:1})}
const X={W,txt,pill,U,T,TL,L,ss,win,lerp,lin,clamp};
function plate(G,im,z,cx,cy,a=1,dx=0,dy=0){if(!im)return(x,y)=>[x,y];G.save();G.globalAlpha*=a;const w=1920/z,h=1080/z,x=clamp(cx-w/2,0,1920-w),y=clamp(cy-h/2,0,1080-h);G.drawImage(im,x*im.width/1920,y*im.height/1080,w*im.width/1920,h*im.height/1080,0,0,1920,1080);G.restore();return(px,py)=>[(px-x)*z,(py-y)*z]}
function radial(G,x,y,r,col,a){if(a<=0)return;G.save();G.globalCompositeOperation='lighter';G.globalAlpha*=a;const q=G.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,col+'ff');q.addColorStop(.35,col+'66');q.addColorStop(1,col+'00');G.fillStyle=q;G.fillRect(x-r,y-r,2*r,2*r);G.restore()}
const RN=U.rng(9),motes=[...Array(60)].map(()=>[RN()*1920,RN()*1080,RN()*6.28,.4+RN(),RN()]);
function dust(G,t,a){G.save();G.globalCompositeOperation='lighter';for(const m of motes){const x=(m[0]+14*m[3]*t+30*Math.sin(t*.3+m[2]))%1920,y=(m[1]-9*m[3]*t+1080*9+20*Math.sin(t*.4+m[2]*2))%1080;G.globalAlpha=a*(.10+.16*m[4])*(.6+.4*Math.sin(t*.9+m[2]*3));G.fillStyle='#ffd9a8';G.beginPath();G.arc(x,y,1.1+1.7*m[4],0,7);G.fill()}G.restore()}
const cupR=(d)=>{const t=d*Math.PI/180;// projected cup centre, from Blender camera
  const p=(x,z)=>{const cy=3.9,dy=-(3.9-2.95),D=13.5,n=Math.hypot(D,dy),f=[0,D/n,dy/n],u=[0,-dy/n,D/n];const v=[x,13.5,z-cy];const zz=v[1]*f[1]+v[2]*f[2],yy=v[1]*u[1]+v[2]*u[2];const s=42/36*1920;return[960+s*v[0]/zz,540-s*yy/zz]};
  const A=2.55,H=5.2,o=-3.35+.6;return{r:p(A*Math.cos(t),H-A*Math.sin(t)+o),l:p(-A*Math.cos(t),H+A*Math.sin(t)+o)}};
function tea(G,d,z,cx,cy,t,heat,la,tempR,o={}){const f=clamp(d,0,6.6)/.165,i=Math.min(39,Math.floor(f));const m=plate(G,wide[i],z,cx,cy);plate(G,wide[i+1],z,cx,cy,f-i);
  const q=cupR(d),r=m(...q.r),l=m(...q.l);const fl=1+.05*Math.sin(t*2.1)+.03*Math.sin(t*5.3);radial(G,r[0],r[1]+6*z,190*z,'#ff7a22',.42*heat*fl);radial(G,r[0],r[1]+10*z,420*z,'#ff5a10',.12*heat*fl);
  dust(G,t,1);
  if(la>0){txt(G,'20 °C',l[0]-225*z,l[1]+10*z,44,{a:la,w:500,c:U.ICE});txt(G,Math.round(tempR)+' °C',r[0]+225*z,r[1]+10*z,44,{a:la,w:500,c:heat>.5?U.AMB:U.ICE})}
  return{r,l}}
const tilt=(x)=>x<=0?0:6*(1-Math.exp(-1.7*x)*(Math.cos(2.5*x)+.68*Math.sin(2.5*x)));// damped balance
function vig(G,a=.55){const q=G.createRadialGradient(960,520,420,960,540,1180);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,`rgba(0,0,0,${a})`);G.fillStyle=q;G.fillRect(0,0,1920,1080)}
function note(G,s,a){pill(G,s,960,1040,24,a*.95,U.DIM)}
// equation glyph layout
function eq(G,parts,x,y,sz,a){G.save();G.font=`400 ${sz}px Fr`;for(const p of parts)txt(G,p.s,x+p.x*sz,y+(p.y||0)*sz,sz*(p.k||1),{f:'Fr',i:p.i,a:a*(p.a??1),c:p.c,al:'center',sb:30});G.restore()}
// ---------- shots
const S={};const gl=(n,mk)=>{S[n]={mk}};
gl('box',()=>boxScene(X));gl('mol',()=>molScene(X));gl('cells',()=>cellScene(X));gl('town',()=>townScene(X));gl('atom',()=>atomScene(X));gl('flame',()=>flameScene(X));gl('sun',()=>sunScene(X));gl('fuse',()=>fuseScene(X));gl('trap',()=>trapScene(X));gl('body',()=>bodyScene(X));gl('proton',()=>protonScene(X));
function draw3(G,n,t){const s=S[n];if(!s.o){s.o=s.mk();if(s.o.env!==0){s.o.scene.environment=env;s.o.scene.environmentIntensity=s.o.env??.4}}const o=s.o;o.upd(t);rp.scene=o.scene;rp.camera=o.cam;R.toneMappingExposure=o.exp??1;const b=o.bloom||[.5,.6,.9];bl.strength=b[0];bl.radius=b[1];bl.threshold=b[2];cp.render();G.drawImage(R.domElement,0,0,1920,1080);vig(G,o.vig??.5);o.hud&&o.hud(G,t)}
const t0=i=>L[i].t0,t1=i=>L[i].t1;
const EQ={E:{s:'E',i:0},eq:{s:'='},m:{s:'m',i:1},c:{s:'c',i:1},two:{s:'2',k:.55}};
const SH=[
 ['tea1',-1,t0(2)-.55,(G,t)=>{const ts=t0(1)+1.55,d=tilt(t-ts),z=1+.05*lin(0,t0(1),t)+.10*ss(t0(1),t0(2),t);tea(G,d,z,960,lerp(540,500,ss(0,8,t)),t,ss(4.9,6.0,t),win(3.6,99,t,.6),lerp(20,95,ss(4.9,6.2,t)));vig(G);
   note(G,'Tilt hugely exaggerated. No real balance could show it.',ss(ts+.7,ts+1.4,t));G.fillStyle=`rgba(0,0,0,${1-ss(0,1.2,t)})`;G.fillRect(0,0,1920,1080)}],
 ['close',t0(2)-.55,t1(2)+.75,(G,t)=>{const u=t-t0(2);plate(G,close,1.03+.05*lin(-1,6,u),960,540);radial(G,970,560,430,'#ff6a18',.22+.03*Math.sin(t*2));dust(G,t,1);vig(G)}],
 ['title',t1(2)+.75,t0(4)-.35,(G,t)=>{const u=t-t1(2)-.75;G.save();G.filter='blur(14px)';plate(G,close,1.12+.03*lin(0,11,u),960,540);G.restore();G.fillStyle='rgba(6,6,14,.80)';G.fillRect(0,0,1920,1080);radial(G,960,520,760,'#ff8a30',.20*ss(0,1.5,u));dust(G,t,1);
   const a=ss(.35,1.3,u),k=1+.012*u;G.save();G.translate(960,600);G.scale(k,k);txt(G,'E = mc²',0,0,250,{f:'Fr',a,ls:lerp(26,2,ss(.3,2.2,u)),sb:50});G.restore();vig(G,.6)}],
 ['box',t0(4)-.35,t0(11)-.2,(G,t)=>draw3(G,'box',t)],
 ['eq',t0(11)-.2,t0(13)-.3,(G,t)=>{const u=t-t0(11);G.fillStyle='#07080f';G.fillRect(0,0,1920,1080);radial(G,960,500,900,'#3a4f9a',.22);radial(G,960,560,700,'#ff8a30',.12+.16*ss(t0(12)+1,t1(12),t));dust(G,t,1);
   const a1=ss(.1,.8,u),a2=ss(2.6,3.2,u),a3=ss(4.7,5.4,u),q=ss(t0(12)+.25,t0(12)+1.5,t),sz=230;
   // m = E / c^2  ->  E = m c^2
   const P=(x0,y0,x1,y1,b=0)=>[lerp(x0,x1,q),lerp(y0,y1,q)-b*Math.sin(Math.PI*q)];const m=P(-1.25,.1,.62,.1,-.75),E=P(.75,-.38,-1.35,.1,.45),c=P(.62,.72,1.32,.1,-.35);
   eq(G,[{...EQ.m,x:m[0],y:m[1],a:a1},{...EQ.eq,x:lerp(-.35,-.45,q),y:.1,a:a1},{...EQ.E,x:E[0],y:E[1],a:a2,c:U.AMB},{...EQ.c,x:c[0],y:c[1],a:a3,c:'#bcd8ff'},{...EQ.two,x:c[0]+.42,y:c[1]-.30,a:a3,c:'#bcd8ff'}],960,540,sz,1);
   G.save();G.globalAlpha=a3*(1-ss(0,.4,q));G.fillStyle=U.INK;G.fillRect(960+.33*sz,540-.12*sz,lerp(0,.95*sz,a3),6);G.restore();
   const b=1-ss(0,.3,q);txt(G,'mass gained',960-1.25*sz,540+.1*sz+72,32,{a:a1*b,c:U.DIM});txt(G,'energy of the light',960+1.45*sz,540-.52*sz,32,{al:'left',a:a2*b,c:U.AMB});txt(G,'speed of light, squared',960+1.45*sz,540+.58*sz,32,{al:'left',a:a3*b,c:'#bcd8ff'});
   const e=ss(t1(12)-.2,t1(12)+.5,t);vig(G,.5)}],
 ['mol',t0(13)-.3,t0(14)-.3,(G,t)=>draw3(G,'mol',t)],
 ['cells',t0(14)-.3,t0(16)-.6,(G,t)=>draw3(G,'cells',t)],
 ['clip',t0(16)-.6,t0(16)+5.15,(G,t)=>{const u=t-t0(16);plate(G,clip,1.02+.05*lin(-1,7,u),960,560);radial(G,960,560,700,'#ffb060',.10*ss(3.6,5.1,u));dust(G,t,.8);vig(G);txt(G,'1 gram',960,250,84,{f:'Fr',a:ss(3.0-.6,3.4,u)})}],
 ['town',t0(16)+5.15,t0(17)-.35,(G,t)=>draw3(G,'town',t)],
 ['clip2',t0(17)-.35,t0(17)+2.5,(G,t)=>{const u=t-t0(17);const e=Math.pow(lin(0,2.6,u),2.4);plate(G,clip,1.08+5*e,1400,480);vig(G)}],
 ['atom',t0(17)+2.5,t0(17)+5.55,(G,t)=>draw3(G,'atom',t)],
 ['flame',t0(17)+5.55,t0(18)-.4,(G,t)=>draw3(G,'flame',t)],
 ['sun',t0(18)-.4,t0(18)+1.75,(G,t)=>draw3(G,'sun',t)],
 ['fuse',t0(18)+1.75,t0(19)-.2,(G,t)=>draw3(G,'fuse',t)],
 ['sun',t0(19)-.2,t0(21)-.45,(G,t)=>draw3(G,'sun',t)],
 ['trap',t0(21)-.45,t0(23)-.5,(G,t)=>draw3(G,'trap',t)],
 ['body',t0(23)-.5,t1(23)-1.1,(G,t)=>draw3(G,'body',t)],
 ['proton',t1(23)-1.1,t0(25)-.3,(G,t)=>draw3(G,'proton',t)],
 ['body',t0(25)-.3,t0(26)-.5,(G,t)=>draw3(G,'body',t)],
 ['tea2',t0(26)-.5,D+1,(G,t)=>{const A=t0(27)+.4,B=t1(27)+.6,h=t<t0(28)-1?1-ss(A,B,t):ss(t0(28)-.6,t0(28)+1.0,t);const d=t<t0(28)-1?6*(1-ss(A,B,t)):tilt(t-t0(28)-.25);const T_=20+75*h;const u=t-t0(26);
   const e=ss(t1(28)+.3,t1(28)+1.6,t);G.save();if(e>0)G.filter=`blur(${10*e}px)`;const q=tea(G,d,lerp(1.16,1.03,ss(0,10,u)),960,500,t,h,win(t0(27)-.6,t1(28)+.4,t,.5),T_);
   // warmth drifting away
   for(let i=0;i<26;i++){const p=((t-A)*.32+i*.618)%1,on=win(A,B+1,t,.8);if(on>0&&t>A)radial(G,q.r[0]+(i%7-3)*32*(1+p*2)+20*Math.sin(t+i),q.r[1]-60-p*430,60+90*p,'#ff8a3a',.10*on*Math.sin(Math.PI*p))}
   G.restore();vig(G);note(G,'Tilt hugely exaggerated',ss(0,.6,u)*(1-e));
   G.fillStyle=`rgba(6,6,14,${.62*e})`;G.fillRect(0,0,1920,1080);txt(G,'E = mc²',960,590,200,{f:'Fr',a:e,sb:50});G.fillStyle=`rgba(0,0,0,${ss(D-1.1,D-.1,t)})`;G.fillRect(0,0,1920,1080)}]];
window.SHOTS=SH.map(s=>s.slice(0,3));window.L=L;
const XF=.45;
window.frame=(t,q=.93)=>{g.setTransform(K,0,0,K,0,0);g.globalAlpha=1;g.filter='none';let i=SH.findIndex(s=>t>=s[1]&&t<s[2]);g.fillStyle='#000';g.fillRect(0,0,1920,1080);
  // crossfade straddles the cut
  let j=-1,m=0;if(i+1<SH.length&&SH[i][2]-t<XF/2){j=i+1;m=.5-(SH[i][2]-t)/XF}else if(i>0&&t-SH[i][1]<XF/2){j=i;i=i-1;m=.5+(t-SH[j][1])/XF}
  g.save();SH[i][3](g,t);g.restore();if(j>=0){g2.setTransform(K,0,0,K,0,0);g2.clearRect(0,0,1920,1080);g2.save();SH[j][3](g2,t);g2.restore();g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=m*m*(3-2*m);g.drawImage(c2,0,0);g.restore()}
  return c.toDataURL('image/jpeg',q).split(',')[1]};
window.ready=true;
