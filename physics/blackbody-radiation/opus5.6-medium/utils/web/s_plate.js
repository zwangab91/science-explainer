import * as T from 'three';import {ss,lerp,lin,clamp} from './util.js';import {pill} from './kit.js';import {bb,RJ,css,band,C2} from './bb.js';
const TX={};let scene,cam,m,api;
export async function init(a){api=a;const meta=await(await fetch('/p/meta.json')).json();
 await Promise.all(Object.entries(meta).map(async([n,[w,h]])=>{const b=await(await fetch(`/p/${n}.bin`)).arrayBuffer();const t=new T.DataTexture(new Uint16Array(b),w,h,T.RGBAFormat,T.HalfFloatType);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;TX[n]=t}));
 const U={vp:{value:new T.Vector4(0,0,1,1)},th:{value:0},time:{value:0},steam:{value:0},sp:{value:new T.Vector4(.322,.235,.11,.42)},sc:{value:new T.Vector3(1,.9,.8)}};for(let i=0;i<8;i++){U['t'+i]={value:null};U['w'+i]={value:new T.Vector3()}}
 const S=[0,1,2,3,4,5,6,7];
 m=new T.ShaderMaterial({uniforms:U,depthTest:false,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 u;uniform vec4 vp,sp;uniform float th,time,steam;uniform vec3 sc;${S.map(i=>`uniform sampler2D t${i};uniform vec3 w${i};`).join('')}
 float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+vec2(3.1,1.7);a*=.5;}return s;}
 vec3 pal(float x){x=clamp(x,0.,1.);vec3 c=mix(vec3(.004,.002,.03),vec3(.10,.012,.28),smoothstep(0.,.16,x));c=mix(c,vec3(.55,.02,.26),smoothstep(.14,.34,x));c=mix(c,vec3(.95,.17,.02),smoothstep(.32,.55,x));c=mix(c,vec3(1.,.55,.03),smoothstep(.52,.76,x));return mix(c,vec3(1.1,1.02,.62),smoothstep(.75,1.,x));}
 void main(){vec2 q=vp.xy+(u-.5)*vp.zw+.5;vec3 c=vec3(0.);${S.map(i=>`c+=texture2D(t${i},q).rgb*w${i};`).join('')}
 if(steam>0.){vec2 s=(q-sp.xy)/sp.zw;float y=s.y;float a=smoothstep(0.,.10,y)*smoothstep(1.,.25,y);vec2 g=vec2(s.x*1.4,y*2.6);float wx=(fb(vec2(y*2.2-time*.32,time*.10))-.47)*1.1*y;float d=s.x-wx;float w=.24+.32*y;float f=fb(vec2(d*5.,y*3.4-time*.62)+fb(vec2(d*3.+4.,y*2.6-time*.45))*1.4);float st=exp(-d*d/(w*w)*2.2)*smoothstep(.38,.78,f)*a;c+=sc*st*steam;}
 if(th>=1.)c=pal(pow(max(c.r,0.),.82)*1.02)*1.05;
 gl_FragColor=vec4(c,1.);}`});
 scene=new T.Scene();const q=new T.Mesh(new T.PlaneGeometry(2,2),m);q.frustumCulled=false;scene.add(q);cam=new T.PerspectiveCamera()}
export function plate(list,o={}){const U=m.uniforms;let i=0;const any=Object.values(TX)[0];for(;i<8;i++){const e=list[i];U['t'+i].value=e?TX[e[0]]:any;const w=e?e[1]:0;U['w'+i].value.set(...(Array.isArray(w)?w:[w,w,w]))}
 const z=1/(o.zoom||1);U.vp.value.set(o.x||0,o.y||0,z,z);U.th.value=o.th?1:0;U.time.value=o.t||0;U.steam.value=o.steam||0;if(o.sc)U.sc.value.set(...o.sc);else U.sc.value.set(1,.86,.74);api.draw(scene,cam)}
const mul=(c,k)=>c.slice(0,3).map(x=>x*k);
const STEAM=.16;
export const kilnT=[1]; 
const barE=(L,ref,pk)=>pk*Math.pow(10,L-ref);
export function tempTag(api,T,x,y,a,o={}){api.text(o.s||`${(Math.round(T/10)*10).toLocaleString('en-US')} °C`,x,y,{s:o.sz||64,w:600,a,al:o.al||'center'})}
export function shots(L,a){const t=i=>L[i].t0,e=i=>L[i].t1,S=[];
 const zo=(u,D,a,b)=>lerp(a,b,ss(-.2*D,1.1*D,u));
 // tea: evening, then the old rule switches on
 S.push({t:0,n:'tea',fi:1.0,f:(tt,u,D)=>{const x0=t(0)+5.3,k=ss(x0,x0+2.1,tt),g=s=>Math.pow(ss(s,s+.55,tt),1.5);const b=RJ;const w1=t(1);
   const ka=7*Math.pow(k,3)+.0,sp=g(w1+1.25),tb=g(w1+1.95),pe=g(w1+2.5);const ad=1/(1+.9*k+1.2*tb);
   plate([['t_lamp',ad*1.15],['t_tea',mul(b,ka*1.0)],['t_cup',mul(b,1.6*Math.pow(k,3))],['t_spoon',mul(b,5*sp)],['t_table',mul(b,3.2*tb)],['t_person',mul(b,5*pe)],['t_room',mul(b,4*ss(w1+2.9,w1+3.9,tt))]],{zoom:zo(u,D,1.0,1.13),x:lerp(0,-.035,ss(0,D,u)),y:lerp(0,-.03,ss(0,D,u)),t:tt,steam:STEAM*(1-k)});
   a.FX.bloom=.35+.9*k;a.FX.exp=1+1.5*ss(w1+3.1,w1+4.2,tt);
   a.over(()=>{pill(a,'19th-century physics, taken literally',985,ss(x0+.4,x0+1.2,tt)*(1-ss(w1+2.6,w1+3.2,tt)))})}});
 S.push({t:t(2)-.35,n:'title',f:(tt,u,D)=>{const k=Math.exp(-u*2.6);plate([['t_lamp',.0]]);a.FX.bloom=0;a.over(()=>{const g=a.g;g.save();g.globalAlpha=k;g.fillStyle='rgb(226,238,255)';g.fillRect(0,0,1920,1080);g.restore();
   const T=lerp(900,3300,ss(.5,4.2,u)),c=bb(T),mx=Math.max(...c.slice(0,3)),o=ss(.35,1.4,u)*(1-ss(D-.6,D-.05,u));const col=css(c.slice(0,3).map(x=>Math.pow(Math.max(x/mx,.02),.8)));g.save();g.shadowColor=col;g.shadowBlur=60*o;a.text('Blackbody Radiation',960,500,{f:'Fraunces',s:138,w:600,a:o,c:col,ns:1});g.restore();a.text('why hot things glow',960,628,{f:'Fraunces',s:46,w:400,a:o*.8*ss(1.2,2.2,u),c:'#e9dccb'})})}});
 // heat camera
 S.push({t:t(3)-.5,n:'therm',fi:.5,fo:.35,f:(tt,u,D)=>{const w=ss(t(3)+1.7,t(3)+3.3,tt);const o={zoom:zo(u,D,1.10,1.0),x:lerp(-.03,0,ss(0,D,u)),y:lerp(-.025,0,ss(0,D,u)),t:tt};
   const X=lerp(-20,1940,w);a.wipe=[()=>plate([['t_lamp',1.15]],{...o,steam:STEAM}),()=>{plate([['t_therm',1]],{...o,th:1});},w];
   if(w<=0)a.wipe[0]();else if(w>=1)a.wipe[1]();else{a.split(X/1920,a.wipe[1],a.wipe[0])}
   a.FX.bloom=.3;a.over(()=>{const g=a.g;if(w>0&&w<1){g.save();g.fillStyle='rgba(255,255,255,.85)';g.fillRect(X-2,0,4,1080);g.restore()}
    a.text('heat camera (infrared)',90,80,{s:36,w:500,al:'left',a:ss(.1,.4,w)});
    const l=(s,x,y,t0)=>a.text(s,x,y,{s:44,w:600,a:ss(t0,t0+.4,tt)*(1-ss(D-.8,D-.4,u))});const z=1/ (o.zoom);const px=(X0,Y0)=>[960+(X0/960-1-0)*960/z*1-o.x*1920/z,540+(Y0-540)/z+o.y*1080/z];
    l('tea, about 60 °C',...px(630,752),t(3)+3.2);l('you, about 34 °C',...px(700,215),t(3)+4.4)})}});
 // iron
 const TP=tt=>{const k=[[t(4)-.5,300],[t(4)+1.6,560],[t(4)+4.4,798],[t(4)+7.9,845],[t(5)+1.4,1150],[t(5)+2.6,1380],[t(5)+3.9,1600],[e(5)+3,1680]];for(let i=0;i<k.length-1;i++)if(tt<k[i+1][0])return lerp(k[i][1],k[i+1][1],ss(k[i][0]-.0,k[i+1][0],tt)*.6+.4*lin(k[i][0],k[i+1][0],tt));return 1680};
 a.ironPlate=(T0,lamp,o,pkMul=1)=>{const c0=bb(T0),lum=[[700,.0],[770,.018],[800,.055],[860,.18],[1150,1.0],[1380,2.8],[1600,7],[1700,8]];let pk=0;for(let i=0;i<lum.length-1;i++)if(T0>=lum[i][0]&&T0<=lum[i+1][0])pk=Math.exp(lerp(Math.log(lum[i][1]+1e-3),Math.log(lum[i+1][1]+1e-3),lin(lum[i][0],lum[i+1][0],T0)));if(T0<700)pk=0;if(T0>1700)pk=8;pk*=pkMul;
   const l=[['i_lamp',lamp]];const pr=[.80,.88,.945,.985,1,.985];for(let i=0;i<6;i++){const c=bb(Math.max(500,T0*pr[i]));l.push(['i_h'+i,mul(c,barE(c[3],c0[3],pk))])}plate(l,o)};
 S.push({t:t(4)-.45,n:'iron',fi:.5,f:(tt,u,D)=>{const T0=TP(tt);const lamp=lerp(3.2,.35,ss(t(4)+1.2,t(4)+4.2,tt))*lerp(1,.35,ss(t(5)+.6,t(5)+3,tt));a.ironPlate(T0,lamp,{zoom:zo(u,D,1.0,1.16),x:lerp(0,.015,ss(0,D,u)),y:lerp(0,.035,ss(0,D,u))});a.FX.bloom=.3+.12*ss(1000,1600,T0);
   a.over(()=>{const C=T0-273;tempTag(a,C,1700,965,ss(.6,1.4,u),{s:C<100?'cold':undefined});a.text('invisible infrared only',1700,1022,{s:30,w:500,a:.8*ss(400,520,T0)*(1-ss(740,790,T0))});a.text('first visible glow',1700,1022,{s:30,w:500,a:.8*ss(790,800,T0)*(1-ss(880,980,T0))})})}});
 // colours join in
 S.push({t:t(6)-.45,n:'mix',f:(tt,u,D)=>{plate([['t_lamp',0]]);a.FX.bloom=0;a.FX.vig=0;const T0=lerp(1700,5772,ss(.9,4.6,u));a.over(()=>{const g=a.g,X=250,W=920,Y=800,H=520;const o=ss(0,.4,u);g.save();g.globalAlpha=o;
    const v=l=>Math.pow(700/l,5)*Math.expm1(C2/700/T0)/Math.expm1(C2/l/T0);let mx=1;for(let l=400;l<=700;l+=10)mx=Math.max(mx,v(l));
    g.beginPath();g.moveTo(X,Y);const N=300;for(let i=0;i<=N;i++){const l=700-300*i/N;g.lineTo(X+W*i/N,Y-H*v(l)/mx)}g.lineTo(X+W,Y);g.closePath();const q=g.createLinearGradient(X,0,X+W,0);for(let i=0;i<=40;i++)q.addColorStop(i/40,css(band(700-300*i/40)));g.fillStyle=q;g.fill();g.fillStyle='rgba(255,255,255,.35)';g.fillRect(X,Y,W,2);
    const c=bb(T0),m=Math.max(...c.slice(0,3)),cs=css(c.slice(0,3).map(x=>Math.max(0,x/m)));const R=170,cx=1500,cy=520;const rg=g.createRadialGradient(cx,cy,R*.8,cx,cy,R*2.2);rg.addColorStop(0,css(c.slice(0,3).map(x=>x/m),.55));rg.addColorStop(1,css(c.slice(0,3).map(x=>x/m),0));g.fillStyle=rg;g.fillRect(cx-R*3,cy-R*3,R*6,R*6);g.fillStyle=cs;g.beginPath();g.arc(cx,cy,R,0,7);g.fill();g.restore();
    a.text('the visible colors in the glow',X+W/2,Y+60,{s:34,w:500,a:o*.9});a.text('what you see',cx,Y+60,{s:34,w:500,a:o*.9});tempTag(a,T0-273,cx,220,o);a.text("the Sun's surface",cx,285,{s:32,w:500,a:.85*ss(4.3,4.8,u)})})}});
 // kiln
 const kT=(tt)=>lerp(300,1300,ss(t(8)+1.4,t(9)-.3,tt)*.5+.5*lin(t(8)+1.4,t(9)-.3,tt));const bod=['walls','white','black','shiny','clay','blue'],lag=[0,-.035,.03,.055,-.02,.04];
 S.push({t:t(7)-.5,n:'kiln',fi:.5,f:(tt,u,D)=>{const T0=kT(tt),d=ss(t(8)+3.6,t(9)+.3,tt),c0=bb(T0);let pk=T0<760?0:Math.exp(lerp(Math.log(.02),Math.log(.85),ss(760,1230,T0)));const l=[['k_lamp',lerp(.72,.0,ss(t(8)+1.3,t(8)+4.3,tt))]];bod.forEach((b,i)=>{const T1=Math.max(500,T0*(1+lag[i]*(1-d)*1.0+(i?.0012:0)*lag[i]*0));const c=bb(T1);l.push(['k_'+b,pk?mul(c,barE(c[3],c0[3],pk)*.62):0])});plate(l,{zoom:zo(u,D,1,1.07)});a.FX.bloom=.25;a.FX.vig=lerp(1,.25,d);
   a.over(()=>{tempTag(a,T0-273,1690,985,ss(t(8)+1.0,t(8)+1.8,tt)*(1-0),{s:T0<330?'cold':undefined});a.text('everything at the same temperature',90,985,{s:34,w:500,al:'left',a:.9*ss(t(9)+.2,t(9)+.9,tt)})})}});
 S.push({t:t(10)-.35,n:'kiln2',f:(tt,u,D)=>{const q=(x,y)=>ss(x,y,tt);const c1=t(10),TT=lerp(lerp(1300,930,q(c1+8.2,c1+9.7)),1400,q(c1+9.7,t(11)+.9)),pq=TT<=1300?Math.exp(lerp(Math.log(.02),Math.log(.85),ss(760,1230,TT))):lerp(.85,2.6,ss(1300,1750,TT)),c=mul(bb(TT),.62*pq),k=q(c1-.35,c1+.1),blk=lerp(1,1,k);const sh=q(c1+2.0,c1+2.5),rf=q(c1+4.2,c1+5.4),al=q(c1+6.6,c1+7.9);
   const W={white:al,clay:al,blue:al,walls:rf*1,black:lerp(1,lerp(.0,1,rf),sh),shiny:lerp(1-k,1,sh)};const z=(n,b)=>lerp(1,b,k);
   const l=bod.map(b=>['k_'+b,mul(c,lerp(1,W[b],k))]);const fx=lerp(-.12,.26,sh),z1=lerp(lerp(1.07,1.5,k),lerp(1.5,1.0,q(c1+6.4,c1+8.2)),1);const pf=k*(1-q(c1+6.4,c1+8.2));plate(l,{zoom:lerp(1.07,1.55,pf),x:fx*pf*.72,y:-.05*pf});a.FX.bloom=.25;a.FX.vig=.25;
   a.over(()=>{const o=(x,y)=>q(x,x+.4)*(1-q(y-.4,y));a.text("black pot: strong glow of its own",960,985,{s:38,w:600,a:o(c1+.2,c1+2.1)});a.text('shiny jug: weak glow of its own',960,985,{s:38,w:600,a:o(c1+2.4,c1+4.4)});a.text('+ glow reflected from the walls',960,985,{s:38,w:600,a:o(c1+4.6,c1+6.9)});a.text('= the same light',960,985,{s:38,w:600,a:o(c1+7.0,c1+8.5)});
    tempTag(a,TT-273,960,540,q(c1+8.4,c1+8.9)*(1-q(t(11)+.5,t(11)+.9)),{sz:120});a.text('blackbody radiation',960,540,{f:'Fraunces',s:104,w:600,a:q(t(11)+1.0,t(11)+1.8)*(1-q(e(11)+.5,e(11)+.95)),c:'#fff4e2'})})}});
 // the tea again, old rule
 S.push({t:t(15)-.3,n:'blaze',fo:.25,f:(tt,u,D)=>{const k=Math.pow(ss(0,1.2,u),2);plate([['t_lamp',.5],['t_tea',mul(RJ,9*k)],['t_cup',mul(RJ,3*k)],['t_spoon',mul(RJ,1.5*k)],['t_table',mul(RJ,.45*k)],['t_person',mul(RJ,.8*k)]],{zoom:lerp(1.35,1.45,u/D),x:-.13,y:-.12,t:tt});a.FX.bloom=.4+.9*k;a.over(()=>{pill(a,'old rule, visible light alone: 1.6 × the Sun’s surface',985,ss(.4,.9,u))})}});
 // ending
 S.push({t:t(29)-.5,n:'endiron',fi:.4,f:(tt,u,D)=>{const T0=lerp(1500,1080,ss(0,D,u));a.ironPlate(T0,.4,{zoom:zo(u,D,1.22,1.1),x:.02,y:.035},.9);a.FX.bloom=.42;a.over(()=>{a.text('Heat is shaking.',960,900,{f:'Fraunces',s:64,w:600,a:ss(t(29)+4.9,t(29)+5.3,tt)*(1-ss(D-.3,D,u))})})}});
 S.push({t:t(30)-.45,n:'end2',fi:.6,fo:2.2,f:(tt,u,D)=>{plate([['t_lamp',lerp(.66,.15,ss(.8,3.0,u))]],{zoom:zo(u,D,1.02,1.32),x:lerp(-.01,-.11,ss(0,D,u)),y:lerp(-.01,-.085,ss(0,D,u)),t:tt,steam:STEAM*.8});a.FX.bloom=.4}});
 return S}
