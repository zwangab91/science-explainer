import {THREE,ss,win,clamp,lerp,Glob} from './lib.js';import{build}from'./scenes.js';
const q=new URLSearchParams(location.search),W=+q.get('w')||1920,H=W*9/16,k=W/1920;
const C=await(await fetch('/src/cues.json')).json(),mag=await(await fetch('/assets/mag.json')).json(),sup=await(await fetch('/assets/sup.json')).json(),needM=await(await fetch('/assets/needles.json')).json(),need=new Float32Array(await(await fetch('/assets/needles.bin')).arrayBuffer());
for(const[f,s,w,st]of[['spectral-latin-200-normal','Spectral','200','normal'],['spectral-latin-300-normal','Spectral','300','normal'],['spectral-latin-200-italic','Spectral','200','italic'],['spectral-latin-300-italic','Spectral','300','italic'],['inter-latin-400-normal','InterX','400','normal']]){const ff=new FontFace(s,`url(/assets/${f}.woff2)`,{weight:w,style:st});await ff.load();document.fonts.add(ff)}
const flake=await new THREE.TextureLoader().loadAsync('/assets/flake_big.png');flake.colorSpace=THREE.NoColorSpace;
const cv=document.createElement('canvas');const R=new THREE.WebGLRenderer({canvas:cv,antialias:false,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);R.outputColorSpace=THREE.LinearSRGBColorSpace;R.autoClear=false;Glob.uRes.value.set(W,H);
const{at,X,S}=build(C,{flake,mag,sup,need,needM});window.at=at;window.C=C;
const rt=(w,h,s=0)=>new THREE.WebGLRenderTarget(Math.ceil(w),Math.ceil(h),{type:THREE.HalfFloatType,samples:s,depthBuffer:s>0,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter});
const A=rt(W,H,4),B=rt(W,H,4);const dn=[],up=[];for(let i=1;i<=6;i++){dn.push(rt(W>>i,H>>i));up.push(rt(W>>i,H>>i))}
const tri=new THREE.BufferGeometry();tri.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,3,-1,0,-1,3,0]),3));const qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),qs=new THREE.Scene(),qm=new THREE.Mesh(tri);qm.frustumCulled=false;qs.add(qm);
const pass=(u,f)=>new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:u,vertexShader:`varying vec2 v;void main(){v=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`varying vec2 v;`+f});
const run=(m,t)=>{qm.material=m;R.setRenderTarget(t);R.render(qs,qc)};const U=v=>({value:v});
const bg=pass({uT:U(0),uC:U(new THREE.Vector3)},`uniform float uT;uniform vec3 uC;void main(){vec2 p=(v-.5)*vec2(1.78,1.);float d=length(p-vec2(.15*sin(uT*.05),.08));gl_FragColor=vec4(mix(vec3(.013,.026,.058),vec3(.0025,.004,.011),smoothstep(.0,1.,d)),1.);}`);
const mixm=pass({a:U(null),b:U(null),k:U(0)},`uniform sampler2D a,b;uniform float k;void main(){gl_FragColor=mix(texture2D(a,v),texture2D(b,v),k);}`);const M1=rt(W,H);
const down=pass({a:U(null),px:U(new THREE.Vector2)},`uniform sampler2D a;uniform vec2 px;void main(){vec3 c=texture2D(a,v).rgb*.4;for(int i=0;i<4;i++){vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.);c+=.15*texture2D(a,v+o*px).rgb;}gl_FragColor=vec4(min(c,vec3(30.)),1.);}`);
const upm=pass({a:U(null),b:U(null),px:U(new THREE.Vector2)},`uniform sampler2D a,b;uniform vec2 px;void main(){vec3 c=vec3(0.);for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)c+=texture2D(b,v+vec2(x,y)*px).rgb*(x==0?2.:1.)*(y==0?2.:1.)/16.;gl_FragColor=vec4(texture2D(a,v).rgb+c*.95,1.);}`);
const tc=document.createElement('canvas');tc.width=W;tc.height=H;const g=tc.getContext('2d',{willReadFrequently:true});const tt=new THREE.CanvasTexture(tc);tt.premultiplyAlpha=true;tt.generateMipmaps=false;tt.minFilter=THREE.LinearFilter;tt.colorSpace=THREE.NoColorSpace;
const fin=pass({a:U(null),b:U(null),tx:U(tt),uT:U(0),lid:U(0),fl:U(0),fd:U(1),dim:U(0),ld:U(0)},`uniform sampler2D a,b,tx;uniform float uT,lid,fl,fd,dim,ld;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 p=(v-.5);vec3 c=texture2D(a,v).rgb*.92+texture2D(b,v).rgb*.055;c*=1.-dim*.75;c*=1.-ld*.72*smoothstep(.34,.06,v.x)*smoothstep(.5,.15,abs(v.y-.47));vec2 q=p*vec2(1.78,1.);c+=vec3(1.,.80,.50)*fl*(.75*exp(-dot(q,q)*2.6)+2.4*exp(-dot(q,q)*20.)+.10);
c*=1.-.55*smoothstep(.25,1.05,length(q));c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(1./2.2));
vec4 t=texture2D(tx,v);c=c*(1.-t.a)+t.rgb;
float e=lid*1.25;float yy=abs(p.y+.10*(1.-p.x*p.x*4.)*(p.y>0.?-1.:1.)*(1.-lid))*2.;float o=smoothstep(1.12-e*1.15,1.02-e*1.15-.12*lid,yy);c*=mix(1.,o,step(.001,lid));
c*=fd;c+=(h(v*vec2(1920.,1080.)+fract(uT*7.13)*91.)-.5)*.022*fd;gl_FragColor=vec4(c,1.);}`);
// ---- text
const INK='236,242,250',AM='255,184,107',CYN='140,214,255';
function T(s,x,y,size,al,o={}){if(al<=.003)return;g.save();g.scale(k,k);g.font=`${o.st||''} ${o.w||200} ${size}px ${o.f||'Spectral'}`;g.textBaseline='alphabetic';const ls=(o.ls||0)*size;g.letterSpacing=ls+'px';let w=g.measureText(s).width-ls;let X0=o.al=='l'?x:o.al=='r'?x-w:x-w/2;const rv=o.rv;
  if(!o.ns){g.shadowColor='rgba(2,5,14,.8)';g.shadowBlur=24*k}
  if(rv===undefined){g.fillStyle=`rgba(${o.c||INK},${al})`;g.fillText(s,X0,y)}else{let cx=0;const n=s.length;for(let i=0;i<n;i++){const kk=ss(i/n*.7,i/n*.7+.3,rv);if(kk>0){g.fillStyle=`rgba(${o.c||INK},${al*kk})`;g.fillText(s[i],X0+g.measureText(s.slice(0,i)).width,y+(1-kk)*size*.12)}}}g.restore()}
const cap=(s,x,y,al,c)=>T(s,x,y,30,al,{f:'InterX',w:400,ls:.04,c});
function text(t){g.clearRect(0,0,W,H);const w=(a,b,f=.6,h=.5)=>win(t,a,b,f,h);
  T('Symmetry and Generalized Symmetries',960,1002,84,win(t,.45,5.1,.6,.6),{rv:ss(.45,2.0,t)});let a=w(at('b1')-.1,at('b2')+.0,.5,.7);T('Symmetry',1130,500,116,a,{al:'l',rv:ss(at('b1')-.1,at('b1')+1.1,t)});T('a change that changes nothing',1134,578,48,a*ss(at('b1',.35),at('b1',.7),t),{al:'l',st:'italic',w:300,c:CYN});
  a=w(at('b2')+.0,at('b2',.36),.4,.4);T('6 turns',1130,540,84,a,{al:'l'});a=w(at('b2',.4),at('b3')+.2,.5,.5);T('any turn at all',1230,550,72,a,{al:'l'});
  const nm=['here','there','next Tuesday'];if(t>at('b4')-.3&&t<at('c1'))nm.forEach((n,i)=>{const p=S.crashS.screen(i);const s=at(['b4','b5','b6'][i],i==2?.2:.45);T(n,p[0],p[1]+(i==2?-250:62),46,w(s,at('c1')-.3,.35,.4),{st:'italic',w:300})});
  a=w(at('c1',.18),at('c1',.62),.6,.5);T('Emmy Noether',1240,470,76,a,{al:'l',rv:ss(at('c1',.18),at('c1',.32),t)});T('1918',1242,530,40,a,{al:'l',c:CYN,st:'italic',w:300});
  a=w(at('c1',.62),at('c2')-.1,.5,.4);T('a symmetry',1240,450,62,a,{al:'l'});T('protects',1240,520,40,a,{al:'l',st:'italic',w:300,c:CYN});T('something that never changes',1240,590,48,a*ss(at('c1',.78),at('c1',.88),t),{al:'l'});
  a=w(at('c2',.1),at('c3')-.35,.5,.35);T('same today as tomorrow',530,930,46,a,{st:'italic',w:300});T('energy',1455,930,60,a*ss(at('c2',.5),at('c2',.75),t));if(t<at('c3')){cap('height',1700,330,a*ss(at('c2',.15),at('c2',.4),t),AM);cap('motion',1700,800,a*ss(at('c2',.15),at('c2',.4),t),CYN)}
  a=w(at('c3',.05),at('c4')-.35,.5,.35);T('same here as there',960,150,46,a,{st:'italic',w:300});T('momentum',960,960,60,a*ss(at('c3',.4),at('c3',.6),t));
  a=w(at('c4',.82),at('c5',.2),.5,.6);T('electric charge',960,960,64,a);
  let LD=0;const big=(n,l,al,x=250,c,sz=190)=>{LD=Math.max(LD,al);T(String(n),x,560,sz,al,{c});cap(l,x,622,al,INK)};
  a=w(at('c5',.75),at('d1',.3),.6,.8);big(S.charges.count,'in the bag',a,250,AM);
  a=w(at('e1',.2),at('e2',.1),.5,.5);if(a>0){big(`${S.bundle.in} − ${S.bundle.out} = 0`,'in, minus out',a,300,undefined,104)}
  a=w(at('e2',.62),at('e5',.55),.5,.8);big(S.bundle.count,'through the hoop',a,270,CYN);
  a=w(at('f1',.55),at('f2',.03),.6,.4);T('Generalized symmetry',960,520,120,a,{rv:ss(at('f1',.55),at('f1',.85),t)});cap('Gaiotto, Kapustin, Seiberg and Willett, 2014',960,600,w(at('f1',.75),at('f2',.03),.5,.4));
  if(t>at('f2')-.3&&t<at('g1')){const L=[['dots','in a bag'],['lines','through a hoop'],['sheets','along a thread']];L.forEach((l,i)=>{const p=S.lad3.xy(i),al=(S.lad3.on||[0,0,0])[i]*(1-ss(at('g1')-.6,at('g1')-.2,t));T(l[0],p[0],830,64,al);T(l[1],p[0],884,36,al,{st:'italic',w:300,c:CYN})})}
  a=w(at('g2',.78),at('g3',.05),.6,.6);T('a hidden symmetry',960,220,72,a,{rv:ss(at('g2',.78),at('g2',.9),t)});
  a=w(at('g3',.5),at('g3',1)+.3,.6,.5);T('makes a wave',960,220,72,a);
  a=w(at('h3',.45),at('h4')-.3,.5,.9);T('light',960,585,150,a,{c:'46,30,12',w:300,ns:1});
  a=w(at('h4',.42),at('i1')-.4,.8,.6);T('“the shadow of a speculation”',960,520,84,a,{st:'italic',rv:ss(at('h4',.42),at('h4',.68),t)});a=w(at('h4',.02),at('h4',.36),.6,.5);T('Michael Faraday',960,520,84,a);T('1846',960,588,44,a,{st:'italic',w:300,c:CYN});
  a=w(at('i2',.3),at('j1')-.3,.4,.5);big(S.sup.count,'threads',a,250,AM);
  a=w(at('j1',.2),at('j2')-.3,.6,.4);T('A change that changes nothing',1090,490,50,a,{al:'l'});T('protects something you can count.',1090,562,50,a*ss(at('j1',.68),at('j1',.85),t),{al:'l',c:CYN});
  if(t>at('j2')-.3&&t<at('j3')){const L=[['Symmetry','dots in a bag'],['Generalized symmetry','lines through a hoop']];L.forEach((l,i)=>{const p=S.lad2.xy(i),al=(S.lad2.on||[0,0])[i]*(1-ss(at('j2',1)+.1,at('j2',1)+.5,t));T(l[0],p[0],886,60,al);T(l[1],p[0],942,38,al,{st:'italic',w:300,c:CYN})})}
  fin.uniforms.ld.value=LD;tt.needsUpdate=true}
const vb=S.flake.cam;
function draw(sc,t,target,G){Glob.uT.value=G;bg.uniforms.uT.value=G;R.setRenderTarget(target);R.setClearColor(0,1);R.clear();run(bg,target);sc.update(t);R.setRenderTarget(target);R.clearDepth();R.render(sc.sc,sc.cam)}
window.frame=(t,ql=.95)=>{let i=0;while(i+1<X.length&&X[i+1][1]<=t)i++;const[s,a,f,m]=X[i];const kf=i?ss(a,a+f,t):1;let src=A;
  if(kf<1&&i){const[p,,,pm]=X[i-1];draw(p,pm?pm(t):t,B,t);draw(s,m?m(t):t,A,t);if(p===s){}else{mixm.uniforms.a.value=B.texture;mixm.uniforms.b.value=A.texture;mixm.uniforms.k.value=kf;run(mixm,M1);src=M1}}else draw(s,m?m(t):t,A,t);
  let pv=src.texture,pw=W,ph=H;for(let i=0;i<6;i++){down.uniforms.a.value=pv;down.uniforms.px.value.set(1/pw,1/ph);run(down,dn[i]);pv=dn[i].texture;pw=dn[i].width;ph=dn[i].height}
  let u=dn[5].texture;for(let i=4;i>=0;i--){upm.uniforms.a.value=dn[i].texture;upm.uniforms.b.value=u;upm.uniforms.px.value.set(1/dn[i+1].width,1/dn[i+1].height);run(upm,up[i]);u=up[i].texture}
  text(t);const F=fin.uniforms;F.a.value=src.texture;F.b.value=u;F.uT.value=t;const bl=x=>ss(x,x+.17,t)*(1-ss(x+1.05,x+1.4,t));F.lid.value=Math.max(bl(at('a2',.75)),bl(at('j3',.75)));
  F.fl.value=win(t,at('h2',.6),at('h4')+.2,1.8,1.9)*1.25+.18*win(t,at('a5',.88),at('b1')-.2,.6,.6);F.dim.value=win(t,at('f1',.4),at('f2',.03),.7,.6)*.55+win(t,at('h4',.3),at('i1'),1,.6)*.35;F.fd.value=ss(0,.6,t)*(1-ss(at('END')-1.6,at('END')-.2,t));
  run(fin,null);return cv.toDataURL('image/jpeg',ql)};
window.info=()=>({charges:S.charges.count,b:[S.bundle.in,S.bundle.out,S.bundle.count]});window.END=at('END');window.ready=1;
