import * as T from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {ss,lin,clamp} from './util.js';
import * as S1 from './s_lab.js';import * as S2 from './s_sea.js';import * as S3 from './s_pack.js';import * as S4 from './s_pit.js';import * as S5 from './s_vend.js';import * as S6 from './s_misc.js';
const q=new URLSearchParams(location.search),W=+(q.get('w')||1920),H=W*9/16;
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H);R.setPixelRatio(1);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.NoToneMapping;R.outputColorSpace=T.LinearSRGBColorSpace;R.autoClear=false;
const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4});
const bloomRT=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType});
const bloom=new UnrealBloomPass(new T.Vector2(W/2,H/2),.45,.6,1.0);
const FX={fade:1,exp:1,vig:1,bloom:.45,sat:1};
const fin=new T.ShaderMaterial({uniforms:{t:{value:null},time:{value:0},fade:{value:1},exp:{value:1},vig:{value:1},sat:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`uniform sampler2D t;uniform float time,fade,exp,vig,sat;varying vec2 u;
vec3 aces(vec3 v){mat3 a=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777),b=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);v=a*v;v=(v*(v+.0245786)-.000090537)/(v*(.983729*v+.4329510)+.238081);return clamp(b*v,0.,1.);}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 d=u-.5;vec3 c=texture2D(t,u).rgb;c*=exp*1.25;c*=1.-vig*smoothstep(.25,.95,length(d*vec2(1.,.8))*1.25)*.65;float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,sat);c=aces(c);c=pow(c,vec3(1./2.2));c+=(h(gl_FragCoord.xy+fract(time)*vec2(913.,517.))-.5)*.022;gl_FragColor=vec4(c*fade,1.);}`,depthTest:false,depthWrite:false});
const fq=new T.Mesh(new T.PlaneGeometry(2,2),fin),fs=new T.Scene();fs.add(fq);const fc=new T.OrthographicCamera(-1,1,1,-1,0,1);
const out=document.createElement('canvas');out.width=W;out.height=H;document.body.appendChild(out);const g=out.getContext('2d',{willReadFrequently:false});g.scale(W/1920,W/1920);
const api={R,W,H,FX,g,
 draw(scene,cam,vp){const [x,y,w,h]=vp||[0,0,1,1];rt.viewport.set(x*W,y*H,w*W,h*H);rt.scissor.set(x*W,y*H,w*W,h*H);rt.scissorTest=true;R.setRenderTarget(rt);cam.aspect=w*W/(h*H);cam.updateProjectionMatrix();R.clearDepth();if(scene.background||vp)R.clear();R.render(scene,cam)}};
const TX={text(s,x,y,o={}){const a=o.a??1;if(a<=0)return;g.save();g.globalAlpha=a;g.font=`${o.w||600} ${o.s||54}px "${o.f||'Inter Display'}", Inter`;g.textAlign=o.al||'center';g.textBaseline='middle';g.letterSpacing=(o.ls||0)+'px';if(!o.ns){g.shadowColor='rgba(0,0,0,.75)';g.shadowBlur=22*W/1920}g.fillStyle=o.c||'#fff';g.fillText(s,x,y);g.restore()}};
api.text=TX.text;
const tl=await(await fetch('/timeline.json')).json();const L=tl.lines;api.L=L;
await Promise.all([document.fonts.load('600 40px "Inter Display"'),document.fonts.load('600 40px Inter')]).catch(()=>{});
const only=q.get('only');const mods={l:S1,s:S2,p:S3,i:S4,v:S5,m:S6};
for(const k in mods){if(!only||only.includes(k))await mods[k].init(api)}
// shot table: [start, fn, fadeIn, fadeOut(before end)]
const shots=[...S1.shots(L,api),...S2.shots(L,api),...S3.shots(L,api),...S4.shots(L,api),...S5.shots(L,api),...S6.shots(L,api)].sort((a,b)=>a.t-b.t);
shots.forEach((s,i)=>s.end=i+1<shots.length?shots[i+1].t:tl.dur);
window.SHOTS=shots.map(s=>[s.t,s.n]);
// Fades: the first drawing pass darkened the picture before the lettering was laid on top; later passes darken both together.
// The film keeps first-pass frames up to 92 s, except two spans that were drawn again (51.4 to 52.2 s and 85.6 to 86.3 s).
const OLD=t=>t<92&&!(t>=51.4&&t<=52.2)&&!(t>=85.6&&t<=86.3);
function one(t,al){let s=shots[0];for(const x of shots)if(x.t<=t+1e-6)s=x;Object.assign(FX,{fade:1,exp:1,vig:1,bloom:.45,sat:1});const ov=[];api.over=f=>ov.push(f);
 R.setRenderTarget(rt);rt.viewport.set(0,0,W,H);rt.scissor.set(0,0,W,H);R.setClearColor(0,1);R.clear();
 s.f(t,t-s.t,s.end-s.t);
 let f=FX.fade;if(s.fi)f*=ss(0,s.fi,t-s.t);if(s.fo)f*=1-ss(s.end-s.fo,s.end,t);
 rt.viewport.set(0,0,W,H);rt.scissor.set(0,0,W,H);if(FX.bloom>0){bloom.strength=FX.bloom;const sf=false;bloom.highPassUniforms.luminosityThreshold.value=bloom.threshold=sf?.65:1;bloom.highPassUniforms.smoothWidth.value=sf?.9:.01;R.setRenderTarget(null);bloom.render(R,bloomRT,rt,0,false)}
 fin.uniforms.t.value=rt.texture;Object.assign(fin.uniforms.time,{value:t%7.3});for(const k of['exp','vig','sat'])fin.uniforms[k].value=FX[k];fin.uniforms.fade.value=OLD(t)?f:1;R.setRenderTarget(null);R.setViewport(0,0,W,H);R.render(fs,fc);
 g.globalAlpha=al;g.drawImage(R.domElement,0,0,1920,1080);g.globalAlpha=1;api.f=f;return ov}
function grab(t){let s=shots[0];for(const x of shots)if(x.t<=t+1e-6)s=x;let ov;const n=s.mb&&s.mb(t)?(s.ms||4):1;for(let i=0;i<n;i++){const tt=Math.min(t+i/n*.5/30,s.end-1e-4);ov=one(n>1?tt:t,1/(i+1))}ov.forEach(h=>h());if(api.f<1&&!OLD(t)){g.save();g.globalAlpha=1-api.f;g.fillStyle='#000';g.fillRect(0,0,1920,1080);g.restore()}return s.n}
window.frame=async(t,qual=.96)=>{const n=grab(t);const b=await new Promise(r=>out.toBlob(r,'image/jpeg',qual));const a=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<a.length;i+=32768)s+=String.fromCharCode.apply(null,a.subarray(i,i+32768));return btoa(s)};
window.ready=true;
