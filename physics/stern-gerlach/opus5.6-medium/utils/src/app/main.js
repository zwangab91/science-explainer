import {T,ss,clamp,DU} from './kit.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
const q=new URLSearchParams(location.search),W=+(q.get('w')||1920),H=W*9/16;
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H);R.setPixelRatio(1);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.NoToneMapping;R.outputColorSpace=T.LinearSRGBColorSpace;R.autoClear=true;R.setClearColor(0,1);
const dt=new T.DepthTexture(W,H);dt.type=T.UnsignedIntType;
const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4,depthTexture:dt});
const r2=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType});
const bloom=new UnrealBloomPass(new T.Vector2(W/2,H/2),.5,.65,1);
const vs='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const dof=new T.ShaderMaterial({uniforms:{t:{value:null},d:{value:null},n:{value:.1},f:{value:100},foc:{value:5},ap:{value:0},mx:{value:99},asp:{value:16/9}},vertexShader:vs,depthTest:false,depthWrite:false,fragmentShader:`uniform sampler2D t,d;uniform float n,f,foc,ap,asp,mx;varying vec2 u;
float z(vec2 p){float q=texture2D(d,p).x*2.-1.;return 2.*n*f/(f+n-q*(f-n));}float coc(float z){return clamp(ap*abs(1./foc-1./z)*foc,0.,.014);}
void main(){float z0=z(u),c0=coc(z0);vec3 s=texture2D(t,u).rgb;float w=1.;if(ap>0.){float an=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5)*6.28;for(int i=0;i<32;i++){float fi=float(i)+.5,r=sqrt(fi/32.)*.014,a=fi*2.39996+an;vec2 o=vec2(cos(a),sin(a)*asp)*r;float zi=z(u+o),ci=coc(zi);float c=zi>z0?min(ci,c0*1.2):ci;float k=smoothstep(r-.0015,r+.0008,c);s+=min(texture2D(t,u+o).rgb,vec3(12.))*k;w+=k;}}s/=w;float pk=max(s.r,max(s.g,s.b));float kn=.5*mx;if(pk>kn)s*=(kn+kn*(1.-exp(-(pk-kn)/kn)))/pk;gl_FragColor=vec4(s,1.);}`});
const fin=new T.ShaderMaterial({uniforms:{t:{value:null},time:{value:0},fade:{value:1},exp:{value:1},vig:{value:1},wh:{value:0}},vertexShader:vs,depthTest:false,depthWrite:false,fragmentShader:`uniform sampler2D t;uniform float time,fade,exp,vig,wh;varying vec2 u;
vec3 aces(vec3 v){mat3 a=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777),b=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);v=a*v;v=(v*(v+.0245786)-.000090537)/(v*(.983729*v+.4329510)+.238081);return clamp(b*v,0.,1.);}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 d=u-.5;vec3 c=texture2D(t,u).rgb*exp;c*=1.-vig*smoothstep(.3,1.,length(d*vec2(1.,.8))*1.3)*.6;c+=wh;c=pow(aces(c),vec3(1./2.2));c+=(h(gl_FragCoord.xy+fract(time)*vec2(913.,517.))-.5)*.02;gl_FragColor=vec4(c*fade,1.);}`});
const fq=new T.Mesh(new T.PlaneGeometry(2,2),fin),fs=new T.Scene();fs.add(fq);const fc=new T.OrthographicCamera(-1,1,1,-1,0,1);
const out=document.createElement('canvas');out.width=W;out.height=H;const g=out.getContext('2d');g.scale(W/1920,W/1920);
const FX={};
const pm=new T.PMREMGenerator(R);
const api={R,W,H,FX,g,pm,fsq(m,target){fq.material=m;R.setRenderTarget(target);R.render(fs,fc)},RoomEnvironment,
 text(s,x,y,o={}){const a=o.a??1;if(a<=.003)return;g.save();g.globalAlpha=a;g.font=`${o.w||500} ${o.s||44}px ${o.f||'In'}`;g.textAlign=o.al||'center';g.textBaseline='middle';g.letterSpacing=(o.ls||0)+'px';g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=(o.sh??18)*W/1920;g.fillStyle=o.c||'#fff';g.fillText(s,x,y);g.restore()},
 note(s,a=1){api.text(s,1920/2,1020,{s:26,w:400,c:'rgba(255,255,255,.62)',a})},
 proj(cam,x,y,z){const v=new T.Vector3(x,y,z).project(cam);return[(v.x*.5+.5)*1920,(.5-v.y*.5)*1080,v.z]}};
const tl=await(await fetch(`/${q.get('tl')||'timeline'}.json`)).json();
await Promise.all(['600 40px Fr','400 40px Fr','500 40px In','400 40px In'].map(f=>document.fonts.load(f)));
const {build}=await import('./film.js');
const only=(q.get('only')||'').split(',').filter(Boolean);
const shots=await build(api,tl.lines,tl.dur,only);shots.forEach((s,i)=>s.end=i+1<shots.length?shots[i+1].t:tl.dur);
if(only.length){const E=await(await fetch('/ends.json')).json();for(const s of shots)for(const e of E)if(e[0]==s.n)s.end=e[2]}
window.SHOTS=shots.map(s=>[s.n,+s.t.toFixed(2),+s.end.toFixed(2)]);
function one(t,al){let s=shots[0];for(const x of shots)if(x.t<=t+1e-6)s=x;
 Object.assign(FX,{fade:1,exp:1,vig:1,bloom:.5,thr:1,rad:.65,wh:0,foc:0,ap:0,mx:99,over:null});
 const r=s.f(t,t-s.t,s.end-s.t);if(!r)return s;const[sc,cam]=r;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 DU.dt.value=null;DU.ud.value=0;DU.rs.value.set(W,H);cam.layers.enable(0);if(FX.ap>0)cam.layers.disable(1);else cam.layers.enable(1);R.setRenderTarget(rt);R.render(sc,cam);
 let src=rt;if(FX.ap>0){Object.assign(dof.uniforms.t,{value:rt.texture});dof.uniforms.d.value=dt;dof.uniforms.n.value=cam.near;dof.uniforms.f.value=cam.far;dof.uniforms.foc.value=FX.foc;dof.uniforms.ap.value=FX.ap;dof.uniforms.mx.value=FX.mx;api.fsq(dof,r2);src=r2;DU.dt.value=dt;DU.ud.value=1;cam.layers.set(1);R.autoClear=false;R.shadowMap.autoUpdate=false;R.setRenderTarget(r2);R.render(sc,cam);R.autoClear=true;R.shadowMap.autoUpdate=true}
 if(FX.bloom>0){bloom.strength=FX.bloom;bloom.radius=FX.rad;bloom.threshold=FX.thr;R.autoClear=false;bloom.render(R,null,src,0,false);R.autoClear=true}
 let f=FX.fade;if(s.fi)f*=ss(0,s.fi,t-s.t);if(s.fo)f*=1-ss(s.end-s.fo,s.end,t);
 const U=fin.uniforms;U.t.value=src.texture;U.time.value=t%7.3;U.exp.value=FX.exp;U.vig.value=FX.vig;U.wh.value=FX.wh;U.fade.value=f;api.fsq(fin,null);
 g.globalAlpha=al;g.drawImage(R.domElement,0,0,1920,1080);g.globalAlpha=1;s.ff=f;return s}
window.frame=async(t,q=.95)=>{let s0=shots[0];for(const x of shots)if(x.t<=t+1e-6)s0=x;const n=s0.mb?s0.mb:1;let s,ov;for(let i=0;i<n;i++){s=one(Math.min(t+i/n*.5/30,s0.end-1e-4),1/(i+1));if(i==0)ov=FX.over}
 if(ov){g.save();const T0=api.text;api.text=(a,b,c,o={})=>T0(a,b,c,{...o,a:(o.a??1)*(o.nofade?1:s.ff)});ov();api.text=T0;g.restore()}
 const b=await new Promise(r=>out.toBlob(r,'image/jpeg',q));const a=new Uint8Array(await b.arrayBuffer());let z='';for(let i=0;i<a.length;i+=32768)z+=String.fromCharCode.apply(null,a.subarray(i,i+32768));return btoa(z)};
window.ready=true;
