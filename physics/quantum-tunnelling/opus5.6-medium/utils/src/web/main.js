import * as T from 'three';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {ss} from './util.js';
import * as A from './s_sun.js';import * as B from './s_wave.js';import * as C from './s_atom.js';import * as D from './s_chip.js';
const q=new URLSearchParams(location.search),W=+(q.get('w')||1920),H=W*9/16;
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H);R.setPixelRatio(1);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.NoToneMapping;R.outputColorSpace=T.LinearSRGBColorSpace;R.autoClear=false;
const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4}),brt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType});
const bloom=new UnrealBloomPass(new T.Vector2(W/2,H/2),.5,.7,.8);bloom.highPassUniforms.smoothWidth.value=.5;
const FX={};
const fin=new T.ShaderMaterial({uniforms:{t:{value:null},time:{value:0},fade:{value:1},exp:{value:1},dim:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`uniform sampler2D t;uniform float time,fade,exp,dim;varying vec2 u;
vec3 aces(vec3 v){mat3 a=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777),b=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);v=a*v;v=(v*(v+.0245786)-.000090537)/(v*(.983729*v+.4329510)+.238081);return clamp(b*v,0.,1.);}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 d=u-.5;vec3 c=texture2D(t,u).rgb*exp*1.2;c*=1.-smoothstep(.25,.95,length(d*vec2(1.,.8))*1.25)*.55;c*=1.-dim;c=pow(aces(c),vec3(1./2.2));c+=(h(gl_FragCoord.xy+fract(time)*vec2(913.,517.))-.5)*.02;gl_FragColor=vec4(c*fade,1.);}`,depthTest:false,depthWrite:false});
const fs=new T.Scene();fs.add(new T.Mesh(new T.PlaneGeometry(2,2),fin));const fc=new T.OrthographicCamera(-1,1,1,-1,0,1);
const out=document.createElement('canvas');out.width=W;out.height=H;document.body.appendChild(out);const g=out.getContext('2d');g.scale(W/1920,W/1920);
const api={R,W,H,FX,g,
 draw(s,cam){R.setRenderTarget(rt);cam.aspect=16/9;cam.updateProjectionMatrix();R.render(s,cam)},
 clear(c){R.setRenderTarget(rt);R.setClearColor(c,1);R.clear()},
 proj(v,cam){const p=v.clone().project(cam);return[(p.x+1)*960,(1-p.y)*540]},
 text(s,x,y,o={}){const a=o.a??1;if(a<=0)return;g.save();g.globalAlpha=a;g.font=`${o.w||500} ${o.s||44}px ${o.f||'"Inter Display",Inter'}`;g.textAlign=o.al||'center';g.textBaseline='middle';g.letterSpacing=(o.ls||0)+'px';g.shadowColor='rgba(0,0,0,.8)';g.shadowBlur=18*W/1920;g.fillStyle=o.c||'#fff';g.fillText(s,x,y);g.restore()}};
const L=(await(await fetch('/timeline.json')).json());api.L=L.lines;api.dur=L.dur;api.sim=await(await fetch('/sim.json')).json();
api.bin=async n=>new Float32Array(await(await fetch('/'+n)).arrayBuffer());
await document.fonts.load('600 40px Fr');await document.fonts.load('500 40px "Inter Display"').catch(()=>{});
for(const m of[A,B,C,D])await m.init(api);
const shots=[A,B,C,D].flatMap(m=>m.shots(api.L,api)).sort((a,b)=>a.t-b.t);
shots.forEach((s,i)=>s.end=i+1<shots.length?shots[i+1].t:L.dur);window.SHOTS=shots.map(s=>[s.t,s.n]);
window.frame=async(t,qual=.96)=>{let s=shots[0];for(const x of shots)if(x.t<=t+1e-6)s=x;Object.assign(FX,{fade:1,exp:1,bloom:.5,dim:0});const ov=[];api.over=f=>ov.push(f);
 api.clear(0x05070c);s.f(t,t-s.t,s.end-s.t);let f=FX.fade;if(s.fi)f*=ss(0,s.fi,t-s.t);if(s.fo)f*=1-ss(s.end-s.fo,s.end,t);
 bloom.strength=FX.bloom;R.setRenderTarget(null);bloom.render(R,brt,rt,0,false);
 const u=fin.uniforms;u.t.value=rt.texture;u.time.value=t%7.3;u.exp.value=FX.exp;u.dim.value=FX.dim;u.fade.value=f;R.setRenderTarget(null);R.setViewport(0,0,W,H);R.render(fs,fc);
 g.globalAlpha=1;g.drawImage(R.domElement,0,0,1920,1080);api.f=f;ov.forEach(h=>h());
 const b=await new Promise(r=>out.toBlob(r,'image/jpeg',qual));const a=new Uint8Array(await b.arrayBuffer());let z='';for(let i=0;i<a.length;i+=32768)z+=String.fromCharCode.apply(null,a.subarray(i,i+32768));return btoa(z)};
window.ready=true;
