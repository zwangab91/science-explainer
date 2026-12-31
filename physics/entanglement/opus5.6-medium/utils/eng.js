import * as T from 'three';export {T};
const q=new URLSearchParams(location.search);export const S=+(q.get('s')||1),W=1920,H=1080,PW=Math.round(W*S),PH=Math.round(H*S);
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t;
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*x*(x*(x*6-15)+10)};
export const win=(t,a,b,i=.5,o=.5)=>ss(a,a+i,t)*(1-ss(b-o,b,t));
export const pop=x=>{x=clamp(x);const c=1.9;return x<=0?0:1+(c+1)*(x-1)**3+c*(x-1)**2};
export const hash=n=>{let x=Math.imul((n|0)^0x9E3779B9,0x85ebca6b);x^=x>>>13;x=Math.imul(x,0xc2b2ae35);x^=x>>>16;x=Math.imul(x,0x27d4eb2f);x^=x>>>15;return(x>>>0)/4294967296};
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export const cv=document.createElement('canvas');cv.width=PW;cv.height=PH;
export const R=new T.WebGLRenderer({canvas:cv,antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});
R.setPixelRatio(1);R.setSize(PW,PH,false);R.autoClear=false;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.outputColorSpace=T.LinearSRGBColorSpace;
const rt=(w,h,o={})=>new T.WebGLRenderTarget(Math.max(1,w),Math.max(1,h),{type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:false,...o});
export const main=rt(PW,PH,{samples:4,depthBuffer:true});
export const ov=document.createElement('canvas');ov.width=PW;ov.height=PH;export const g=ov.getContext('2d');
const ovT=new T.CanvasTexture(ov);ovT.generateMipmaps=false;ovT.minFilter=T.LinearFilter;ovT.premultiplyAlpha=true;
const N=6,dn=[],up=[];for(let i=0;i<N;i++){dn.push(rt(PW>>(i+1),PH>>(i+1)));up.push(rt(PW>>(i+1),PH>>(i+1)))}
const qs=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qm=new T.Mesh(new T.PlaneGeometry(2,2));qs.add(qm);
const vs='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const M=(fs,un)=>new T.ShaderMaterial({vertexShader:vs,fragmentShader:'varying vec2 u;'+fs,uniforms:un,depthTest:false,depthWrite:false});
const mB=M(`uniform sampler2D a,o;uniform vec2 px;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 d=vec2(float(i%2)-.5,float(i/2)-.5)*px;vec3 k=texture2D(a,u+d).rgb;float l=max(k.r,max(k.g,k.b));k*=smoothstep(.75,1.7,l);vec4 q=texture2D(o,u+d);k+=pow(q.rgb,vec3(2.2))*.55;c+=min(k,vec3(9.));}gl_FragColor=vec4(c*.25,1.);}`,{a:{value:null},o:{value:ovT},px:{value:new T.Vector2()}});
const mD=M(`uniform sampler2D a;uniform vec2 px;void main(){vec3 c=texture2D(a,u).rgb*.25;for(int i=0;i<4;i++){vec2 d=vec2(float(i%2)*2.-1.,float(i/2)*2.-1.)*px;c+=texture2D(a,u+d).rgb*.125;c+=texture2D(a,u+d.yx*vec2(1.6,0.)*float(i%2*2-1)).rgb*.0625;}gl_FragColor=vec4(c,1.);}`,{a:{value:null},px:{value:new T.Vector2()}});
const mU=M(`uniform sampler2D a,b;uniform vec2 px;uniform float k;void main(){vec3 c=vec3(0.);for(int y=-1;y<2;y++)for(int x=-1;x<2;x++)c+=texture2D(b,u+vec2(x,y)*px).rgb*float((2-abs(x))*(2-abs(y)))/16.;gl_FragColor=vec4(texture2D(a,u).rgb+c*k,1.);}`,{a:{value:null},b:{value:null},px:{value:new T.Vector2()},k:{value:.9}});
export const fin=M(`uniform sampler2D a,b,o;uniform float t,fade,dim,bl;
 vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*7.13)*43758.5453);}
 void main(){vec3 c=texture2D(a,u).rgb;c*=1.-dim;vec3 b0=texture2D(b,u).rgb;c+=b0*bl;vec2 v=u-.5;c*=1.-dot(v,v)*.75;c=aces(c*1.05);c=pow(c,vec3(1./2.2));
 vec4 q=texture2D(o,u);c=c*(1.-q.a)+q.rgb;c+=(h(u*vec2(1920.,1080.))-.5)*.018;gl_FragColor=vec4(c*fade,1.);}`,{a:{value:null},b:{value:null},o:{value:ovT},t:{value:0},fade:{value:1},dim:{value:0},bl:{value:.20}});
const pass=(m,t)=>{qm.material=m;R.setRenderTarget(t);R.setViewport(0,0,t?t.width:PW,t?t.height:PH);R.setScissorTest(false);R.render(qs,qc)};
export function begin(){R.setRenderTarget(main);main.viewport.set(0,0,PW,PH);main.scissorTest=false;R.setClearColor(0,1);R.clear();g.setTransform(S,0,0,S,0,0);g.clearRect(0,0,W,H);g.globalAlpha=1}
export function draw(sc,cam,x0=0,x1=1){ // render into a vertical slice of the frame
 const X=Math.round(PW*x0),w=Math.round(PW*x1)-X;if(w<4)return;cam.aspect=w/PH;cam.updateProjectionMatrix();
 main.viewport.set(X,0,w,PH);main.scissor.set(X,0,w,PH);main.scissorTest=true;R.setRenderTarget(main);R.clearDepth();R.render(sc,cam);main.scissorTest=false}
export function end(t,o={}){ovT.needsUpdate=true;
 mB.uniforms.a.value=main.texture;mB.uniforms.px.value.set(1/PW,1/PH);pass(mB,dn[0]);
 for(let i=1;i<N;i++){mD.uniforms.a.value=dn[i-1].texture;mD.uniforms.px.value.set(1/dn[i-1].width,1/dn[i-1].height);pass(mD,dn[i])}
 let p=dn[N-1];for(let i=N-2;i>=0;i--){mU.uniforms.a.value=dn[i].texture;mU.uniforms.b.value=p.texture;mU.uniforms.px.value.set(1/p.width,1/p.height);pass(mU,up[i]);p=up[i]}
 fin.uniforms.a.value=main.texture;fin.uniforms.b.value=p.texture;fin.uniforms.t.value=t%10;fin.uniforms.fade.value=o.fade??1;fin.uniforms.dim.value=o.dim??0;pass(fin,null)}
// environment for glossy things
const es=new T.Scene();{const b=(x,y,z,w,h,c,k)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)};
 es.background=new T.Color(.012,.016,.03);b(-4,4,3,3,2,'#cfe0ff',7);b(5,3,-1,1.2,5,'#ffd9b0',5);b(0,6,-3,5,1.2,'#8fb4ff',4);b(0,-5,0,10,10,'#10141f',1);b(-5,0,-4,1,5,'#5f7cff',2)}
export const env=new T.PMREMGenerator(R).fromScene(es,.03).texture;
// sprites
export class Dots{constructor(N){this.N=N;const G=new T.InstancedBufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));G.setIndex([0,1,2,0,2,3]);
 const mk=(n,s)=>{const a=new T.InstancedBufferAttribute(new Float32Array(N*s),s);a.setUsage(T.DynamicDrawUsage);G.setAttribute(n,a);return a};this.p=mk('pp',4);this.c=mk('cc',4);
 this.mesh=new T.Mesh(G,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:`attribute vec4 pp,cc;varying vec4 vc;varying vec2 v;void main(){vec4 P=modelViewMatrix*vec4(pp.xyz,1.);P.xy+=position.xy*pp.w;v=position.xy;vc=cc;gl_Position=projectionMatrix*P;}`,
 fragmentShader:`varying vec4 vc;varying vec2 v;void main(){float r=dot(v,v);if(r>1.)discard;gl_FragColor=vec4(vc.rgb*vc.a*exp(-r*6.)*(1.-r),1.);}`}));this.mesh.frustumCulled=false;this.mesh.renderOrder=9;this.g=G;this.k=0}
 begin(){this.k=0}add(x,y,z,s,c,a){if(this.k>=this.N||a<.003)return;const k=this.k++;this.p.setXYZW(k,x,y,z,s);this.c.setXYZW(k,c.r,c.g,c.b,a)}end(){this.g.instanceCount=this.k;this.p.needsUpdate=this.c.needsUpdate=true}}
