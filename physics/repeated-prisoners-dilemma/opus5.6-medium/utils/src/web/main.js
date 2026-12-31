import * as T from 'three';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {ss} from './util.js';import * as SH from './shots.js';
const q=new URLSearchParams(location.search),W=+(q.get('w')||1920),H=Math.round(W*9/16);
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.NoToneMapping;R.outputColorSpace=T.LinearSRGBColorSpace;R.autoClear=true;R.setClearColor(0,1);
const dt=new T.DepthTexture(W,H);dt.type=T.UnsignedIntType;
const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4,depthTexture:dt}),r2=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType}),r3=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType});
const bloom=new UnrealBloomPass(new T.Vector2(W/2,H/2),.4,.6,1);
const vs='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
// a single stray, extremely bright pixel would flood the glow of the whole frame
const cap=new T.ShaderMaterial({uniforms:{t:{value:null}},vertexShader:vs,depthTest:false,depthWrite:false,fragmentShader:`uniform sampler2D t;varying vec2 u;float k(float x){return x>=0.?min(x,24.):0.;}void main(){vec3 c=texture2D(t,u).rgb;gl_FragColor=vec4(k(c.r),k(c.g),k(c.b),1.);}`});
const dof=new T.ShaderMaterial({uniforms:{t:{value:null},d:{value:null},n:{value:.1},f:{value:100},foc:{value:5},ap:{value:0},asp:{value:16/9}},vertexShader:vs,depthTest:false,depthWrite:false,fragmentShader:`uniform sampler2D t,d;uniform float n,f,foc,ap,asp;varying vec2 u;
float z(vec2 p){float q=texture2D(d,p).x*2.-1.;return 2.*n*f/(f+n-q*(f-n));}float coc(float z){return clamp(ap*abs(1./foc-1./z)*foc,0.,.014);}
void main(){float z0=z(u),c0=coc(z0);vec3 s=texture2D(t,u).rgb;float w=1.;if(ap>0.&&c0>.0009){float an=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5)*6.28;for(int i=0;i<26;i++){float fi=float(i)+.5,r=sqrt(fi/26.)*.014,a=fi*2.39996+an;vec2 o=vec2(cos(a),sin(a)*asp)*r;float zi=z(u+o),ci=coc(zi);float c=zi>z0?min(ci,c0*1.2):ci;float k=smoothstep(r-.0015,r+.0008,c);s+=min(texture2D(t,u+o).rgb,vec3(12.))*k;w+=k;}}gl_FragColor=vec4(s/w,1.);}`});
const fin=new T.ShaderMaterial({uniforms:{t:{value:null},time:{value:0},fade:{value:1},exp:{value:1},vig:{value:1},sat:{value:1}},vertexShader:vs,depthTest:false,depthWrite:false,fragmentShader:`uniform sampler2D t;uniform float time,fade,exp,vig,sat;varying vec2 u;
vec3 aces(vec3 v){mat3 a=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777),b=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);v=a*v;v=(v*(v+.0245786)-.000090537)/(v*(.983729*v+.4329510)+.238081);return clamp(b*v,0.,1.);}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 d=u-.5;vec3 c=max(texture2D(t,u).rgb,0.);c*=exp*1.3;c*=1.-vig*smoothstep(.25,.95,length(d*vec2(1.,.8))*1.25)*.5;float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,sat);c=pow(aces(c),vec3(1./2.2));c+=(h(gl_FragCoord.xy+fract(time)*vec2(913.,517.))-.5)*.014;gl_FragColor=vec4(c*fade,1.);}`});
const fq=new T.Mesh(new T.PlaneGeometry(2,2),fin),fs=new T.Scene();fs.add(fq);const fc=new T.OrthographicCamera(-1,1,1,-1,0,1);
const fsq=(m,to)=>{fq.material=m;R.setRenderTarget(to);R.render(fs,fc)};
const out=document.createElement('canvas');out.width=W;out.height=H;const g=out.getContext('2d');g.scale(W/1920,W/1920);
let ov=[],MA=1,TT=0;
const DEF={exp:1,vig:1,bloom:.25,th:1.1,rad:.6,sat:1.06,foc:0,ap:0,a:1,rect:null};
const api={R,W,H,g,
 // render scene; o.a alpha, o.rect=[x,y,w,h] in 1920x1080 space (centre crop)
 draw(sc,cam,o={}){const F={...DEF,...o};if(F.a<=.002)return;cam.aspect=16/9;cam.updateProjectionMatrix();cam.updateMatrixWorld();R.setRenderTarget(rt);R.render(sc,cam);cap.uniforms.t.value=rt.texture;fsq(cap,r3);let src=r3;
  if(F.ap>0){const U=dof.uniforms;U.t.value=r3.texture;U.d.value=dt;U.n.value=cam.near;U.f.value=cam.far;U.foc.value=F.foc;U.ap.value=F.ap;fsq(dof,r2);src=r2}
  if(F.bloom>0){bloom.strength=F.bloom;bloom.radius=F.rad;bloom.threshold=F.th;R.autoClear=false;bloom.render(R,null,src,0,false);R.autoClear=true}
  const U=fin.uniforms;U.t.value=src.texture;U.time.value=TT%7.3;U.exp.value=F.exp;U.vig.value=F.vig;U.sat.value=F.sat;U.fade.value=1;fsq(fin,null);
  g.globalAlpha=F.a*MA;if(F.rect){const[x,y,w,h]=F.rect;const k=W/1920,sw=h*(16/9)>=w?w/(h*16/9)*W:W,sh=h*(16/9)>=w?H:H;g.drawImage(R.domElement,(W-sw)/2,0,sw,sh,x,y,w,h)}else g.drawImage(R.domElement,0,0,1920,1080);g.globalAlpha=1},
 text(s,x,y,o={}){const a=o.a??1;if(a<=.003)return;g.save();g.globalAlpha=a;g.font=`${o.w||500} ${o.s||44}px ${o.f||'Inter'}`;g.textAlign=o.al||'center';g.textBaseline='middle';g.letterSpacing=(o.ls||0)+'px';if(!o.ns){g.shadowColor=o.sc||'rgba(0,0,0,.75)';g.shadowBlur=(o.sh??20)*W/1920}g.fillStyle=o.c||'#fbf6ec';g.fillText(s,x,y);g.restore()},
 over:f=>ov.push(f),proj(cam,v){const p=v.clone().project(cam);return[(p.x*.5+.5)*1920,(.5-p.y*.5)*1080]}};
const tl=await(await fetch('/timeline.json')).json();await Promise.all(["600 40px Cormorant","500 40px Cormorant",'500 40px Fraunces','500 40px Inter','600 40px Inter'].map(f=>document.fonts.load(f)));await SH.init(api);
const shots=SH.shots(tl.lines,api,tl.dur).sort((a,b)=>a.t-b.t);shots.forEach((s,i)=>s.end=i+1<shots.length?shots[i+1].t:tl.dur);window.SHOTS=shots.map(s=>[+s.t.toFixed(2),s.n]);
const FAST=q.get('fast');
window.frame=async(t,qual=.95)=>{let s=shots[0];for(const x of shots)if(x.t<=t+1e-6)s=x;TT=t;const n=FAST?1:(typeof s.mb=='function'?s.mb(t):s.mb||1);let o0;g.fillStyle='#000';g.fillRect(0,0,1920,1080);
 for(let i=0;i<n;i++){ov=[];const ti=Math.min(t+i/n*.5/24,s.end-1e-4);MA=1/(i+1);s.f(ti,ti-s.t,s.end-s.t);if(!i)o0=ov}MA=1;
 let f=1;if(s.fi)f*=ss(0,s.fi,t-s.t);if(s.fo)f*=1-ss(s.end-s.fo,s.end-.02,t);if(f<1){g.globalAlpha=1-f;g.fillStyle='#000';g.fillRect(0,0,1920,1080);g.globalAlpha=1}
 o0.forEach(h=>h(f));
 const b=await new Promise(r=>out.toBlob(r,'image/jpeg',qual));const a=new Uint8Array(await b.arrayBuffer());let z='';for(let i=0;i<a.length;i+=32768)z+=String.fromCharCode.apply(null,a.subarray(i,i+32768));return btoa(z)};
window.ready=true;
