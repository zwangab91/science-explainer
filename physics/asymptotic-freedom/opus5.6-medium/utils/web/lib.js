import * as THREE from 'three';
export {THREE};
export const W=1920,H=1080;
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*x*(x*(6*x-15)+10)};
export const lin=(a,b,x)=>cl((x-a)/(b-a));
export const mix=(a,b,k)=>a+(b-a)*k;
export const win=(t,a,b,f=.5,g=f)=>ss(a,a+f,t)*(1-ss(b-g,b,t));
export const spring=(x,f=3,d=4)=>x<=0?0:1-Math.exp(-d*x)*Math.cos(f*2*Math.PI*x);
let S=12345;export const seed=s=>{S=s};export const rnd=()=>{S|=0;S=S+0x6D2B79F5|0;let t=Math.imul(S^S>>>15,1|S);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const gauss=()=>Math.sqrt(-2*Math.log(1-rnd()))*Math.cos(6.28318*rnd());
export const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
export const col=(r,g,b)=>new THREE.Vector3(r,g,b);
export const C={red:col(1,.16,.13),green:col(.16,1,.42),blue:col(.2,.42,1),cyan:col(.12,.85,1),amber:col(1,.55,.14),elec:col(.25,.6,1),violet:col(.62,.3,1),pink:col(1,.25,.55),white:col(1,1,1),gold:col(1,.72,.32),grey:col(.55,.62,.75)};
export const NOISE=`
float h31(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),
mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*ns(p);p=p*2.03+7.1;a*=.5;}return s;}
vec3 curlish(vec3 p){return vec3(ns(p),ns(p+31.3),ns(p+57.7))-.5;}
`;
export const setOp=(o,v)=>{o.visible=v>.002;o.traverse(m=>{if(m.material&&m.material.uniforms&&m.material.uniforms.uOp)m.material.uniforms.uOp.value=v*(m.userData.op??1)})};
export const setT=(o,t)=>o.traverse(m=>{if(m.material&&m.material.uniforms&&m.material.uniforms.uT)m.material.uniforms.uT.value=t});
// ---- points: body sets vec3 p, float size (world units), vec3 c, float a
export function points(n,attrs,body,u={},frag=null){
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(n*3),3));
  let decl='';for(const k in attrs){const [sz,f]=attrs[k];const a=new Float32Array(n*sz);for(let i=0;i<n;i++){const v=f(i);if(sz===1)a[i]=v;else for(let j=0;j<sz;j++)a[i*sz+j]=v[j]}g.setAttribute(k,new THREE.BufferAttribute(a,sz));decl+=`attribute ${['','float','vec2','vec3','vec4'][sz]} ${k};`}
  let ud='';const U={uT:{value:0},uOp:{value:1}};for(const k in u){const v=u[k];U[k]={value:v};ud+=`uniform ${typeof v==='number'?'float':v.isVector2?'vec2':v.isVector4?'vec4':'vec3'} ${k};`}
  const m=new THREE.ShaderMaterial({uniforms:U,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
  vertexShader:`uniform float uT,uOp;${ud}${decl}varying vec3 vC;varying float vA;varying vec2 vX;${NOISE}
  void main(){vec3 p=position;float size=.03;vec3 c=vec3(1);float a=1.;vX=vec2(0);${body}
  vec4 mv=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mv;float ws=length(modelMatrix[0].xyz);float px=size*ws*projectionMatrix[1][1]*${H/2}.*2./max(.05,-mv.z);
  float k_=1.;if(px<2.){k_=px*px/4.;px=2.;}if(px>420.){px=420.;}gl_PointSize=px;vC=c;vA=a*uOp*k_*smoothstep(.1,.8,-mv.z);if(vA<.0015)gl_Position=vec4(9,9,9,1);}`,
  fragmentShader:`varying vec3 vC;varying float vA;varying vec2 vX;void main(){vec2 q=gl_PointCoord*2.-1.;float r=dot(q,q);if(r>1.)discard;${frag||'float d=exp(-r*4.5)*(1.-r);gl_FragColor=vec4(vC*d*vA,1.);'}}`});
  const o=new THREE.Points(g,m);o.frustumCulled=false;o.u=U;return o}
// ---- jewel orb
const sph=new THREE.SphereGeometry(1,72,48);
export function orb(c,r=1,o={}){
  const g=new THREE.Group();
  const m=new THREE.ShaderMaterial({transparent:true,uniforms:{uT:{value:0},uOp:{value:1},uC:{value:c.clone()},uE:{value:o.e??1},uS:{value:rnd()*50}},
  vertexShader:`varying vec3 n,v,o;void main(){o=position;vec4 mv=modelViewMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);v=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}`,
  fragmentShader:`uniform float uT,uOp,uE,uS;uniform vec3 uC;varying vec3 n,v,o;${NOISE}void main(){vec3 N=normalize(n);float f=1.-max(dot(N,v),0.);
  vec3 q=o*1.7+uS;q+=1.6*curlish(q*1.1+uT*.22);float s=fbm(q*1.3+vec3(0,uT*.12,0));s=smoothstep(.3,.72,s);
  float core=pow(1.-f,3.);vec3 hot=mix(uC,vec3(1),.55);
  vec3 c=uC*(.05+.75*s)*(.35+.65*core)+hot*core*s*s*.9+uC*pow(f,2.6)*1.7+hot*pow(f,7.)*1.2;
  vec3 L=normalize(vec3(-.5,.75,.6));float sp=pow(max(dot(reflect(-L,N),v),0.),48.);c+=vec3(1)*sp*.55;
  gl_FragColor=vec4(c*uE,uOp);}`});
  const s=new THREE.Mesh(sph,m);s.scale.setScalar(r);g.add(s);
  const h=halo(c,r*(o.h??4.2),o.hi??.34);g.add(h);g.orb=s;g.halo=h;return g}
export function halo(c,r,i=.4){const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{uOp:{value:1},uC:{value:c.clone()},uI:{value:i},uR:{value:r}},
  vertexShader:`uniform float uR;varying vec2 q;void main(){q=position.xy*2.;vec4 mv=modelViewMatrix*vec4(0,0,0,1);float s=length(modelMatrix[0].xyz);mv.xy+=position.xy*2.*uR*s;gl_Position=projectionMatrix*mv;}`,
  fragmentShader:`uniform float uOp,uI;uniform vec3 uC;varying vec2 q;void main(){float r=length(q);if(r>1.)discard;float d=.055/(r*r*1.6+.05)*pow(max(0.,1.-r),2.2);gl_FragColor=vec4(uC*d*uI*uOp,1.);}`});
  const o=new THREE.Mesh(new THREE.PlaneGeometry(1,1),m);o.frustumCulled=false;o.u=m.uniforms;return o}
// ---- glassy shell
export function shell(c,r,i=1,p=2.6){const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{uT:{value:0},uOp:{value:1},uC:{value:c.clone()},uI:{value:i},uW:{value:.05}},
  vertexShader:`uniform float uT,uW;varying vec3 n,v,o;${NOISE}void main(){o=position;vec3 p=position*(1.+uW*(fbm(position*1.6+uT*.35)-.45)*2.);vec4 mv=modelViewMatrix*vec4(p,1.);n=normalize(normalMatrix*normal);v=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}`,
  fragmentShader:`uniform float uT,uOp,uI;uniform vec3 uC;varying vec3 n,v,o;${NOISE}void main(){float f=1.-abs(dot(normalize(n),v));float s=fbm(o*2.6+uT*.2);gl_FragColor=vec4(uC*uI*uOp*(pow(f,${p.toFixed(1)})*(.35+1.1*s)*smoothstep(1.,.93,f)+.012),1.);}`});
  const o=new THREE.Mesh(sph,m);o.scale.setScalar(r);o.u=m.uniforms;return o}
// ---- cord between A and B
export function cord(cA,cB){
  const g=new THREE.Group();const U={uT:{value:0},uA:{value:V()},uB:{value:V()},uSag:{value:0},uR:{value:.1},uVib:{value:0},uI:{value:1},uCA:{value:cA.clone()},uCB:{value:cB.clone()},uOp:{value:1}};
  const path=`uniform vec3 uA,uB;uniform float uSag,uVib,uR,uT;vec3 pathP(float u){vec3 p=mix(uA,uB,u);float w=4.*u*(1.-u);p.y-=uSag*w;p.y+=uVib*sin(u*3.14159*3.)*sin(uT*47.);p.z+=uVib*sin(u*3.14159*2.)*sin(uT*39.+1.);p.x+=uSag*.05*sin(uT*1.3)*w;return p;}
  mat3 frame(float u){vec3 T=normalize(pathP(u+.01)-pathP(u-.01));vec3 B=normalize(cross(T,vec3(.02,.03,1.)));return mat3(T,B,cross(T,B));}`;
  const cyl=new THREE.CylinderGeometry(1,1,1,20,120,true);
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:U,
  vertexShader:`${path}varying float u,vf;varying vec3 n,v;void main(){u=position.y+.5;mat3 F=frame(u);float e=smoothstep(0.,.07,u)*smoothstep(1.,.93,u);vec3 nn=F*vec3(0,position.x,position.z);vec3 p=pathP(u)+nn*uR*1.5*mix(.45,1.,e);vec4 mv=modelViewMatrix*vec4(p,1.);n=normalize(normalMatrix*nn);v=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}`,
  fragmentShader:`uniform float uT,uI,uOp;uniform vec3 uCA,uCB;varying float u;varying vec3 n,v;${NOISE}void main(){float d=abs(dot(normalize(n),v));float s=fbm(vec3(u*16.-uT*2.2,n.xy*1.4));vec3 c=mix(uCA,uCB,smoothstep(.2,.8,u));c=mix(c,vec3(1.,.62,.3),.45*(1.-abs(2.*u-1.)));gl_FragColor=vec4((c*pow(d,2.2)*(.12+.75*s)+vec3(1.,.9,.8)*pow(d,14.)*.35)*uI*uOp*.6,1.);}`});
  const tube=new THREE.Mesh(cyl,m);tube.frustumCulled=false;g.add(tube);
  const N=5200;const pts=points(N,{aU:[2,i=>[rnd(),rnd()]],aK:[2,i=>[Math.floor(rnd()*7),rnd()]]},`
   float u=fract(aU.x+uT*.05*(aK.y-.5)*2.);mat3 F=frame(u);float e=smoothstep(0.,.1,u)*smoothstep(1.,.9,u);float L=length(uB-uA);
   float th=aK.x*.8976+u*L*2.6+uT*(1.4+.45*sin(aK.x*2.4))+aU.y*.35;float rr=uR*mix(.4,1.05,e)*(.75+.35*sin(aK.x*2.+uT+u*6.));
   p=pathP(u)+F*vec3(0,cos(th)*rr,sin(th)*rr);size=.028+.02*aK.y;c=mix(mix(uCA,uCB,smoothstep(.15,.85,u)),vec3(1.,.75,.45),.5*aK.y);a=.5*uI*(.5+.5*sin(uT*5.+aU.x*90.));`,{});
  // splice path helpers
  pts.material.vertexShader=pts.material.vertexShader.replace('uniform float uT,uOp;','uniform float uOp,uI;uniform vec3 uCA,uCB;'+path);pts.material.uniforms=U;pts.u=U;
  g.add(pts);g.u=U;return g}
// ---- stars / dust
export function dust(n,R,c,sz=.02,i=.5){return points(n,{aP:[3,()=>[(rnd()-.5)*2*R,(rnd()-.5)*1.3*R,(rnd()-.5)*2*R]],aS:[2,()=>[rnd(),rnd()]]},`p=aP+vec3(sin(uT*.13+aS.x*40.),cos(uT*.11+aS.y*40.),sin(uT*.09+aS.x*9.))*.35;size=${sz.toFixed(3)}*(.4+1.8*aS.x*aS.x);c=uC;a=${i.toFixed(2)}*(.3+.7*aS.y)*(.75+.25*sin(uT*1.4+aS.x*60.));`,{uC:c.clone()})}
// ---- pipeline
export function pipeline(canvas){
  const R=new THREE.WebGLRenderer({canvas,antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});R.setPixelRatio(1);R.setSize(W,H,false);R.autoClear=false;R.outputColorSpace=THREE.LinearSRGBColorSpace;R.setClearColor(0,1);
  const mk=(w,h,d,s=0)=>new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,depthBuffer:d,samples:s,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter});
  const A=mk(W,H,true),B=mk(W,H,true),M=mk(W,H,false);const mips=[];for(let i=1;i<=6;i++)mips.push([mk(W>>i,H>>i,false),mk(W>>i,H>>i,false)]);
  const cam=new THREE.OrthographicCamera(-1,1,1,-1,0,1),quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2)),sc=new THREE.Scene();sc.add(quad);
  const vs='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0,1);}';
  const mat=(f,u)=>new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:'varying vec2 u;'+f,uniforms:u,depthTest:false,depthWrite:false});
  const mMix=mat('uniform sampler2D a,b;uniform float ka,kb;void main(){gl_FragColor=vec4(min(texture2D(a,u).rgb*ka+texture2D(b,u).rgb*kb,vec3(40.)),1.);}',{a:{value:null},b:{value:null},ka:{value:1},kb:{value:0}});
  const mDn=mat('uniform sampler2D a;uniform vec2 px;void main(){vec3 s=texture2D(a,u).rgb*.2;s+=.12*(texture2D(a,u+px*vec2(1,1)).rgb+texture2D(a,u+px*vec2(-1,1)).rgb+texture2D(a,u+px*vec2(1,-1)).rgb+texture2D(a,u+px*vec2(-1,-1)).rgb);s+=.08*(texture2D(a,u+px*vec2(2,0)).rgb+texture2D(a,u+px*vec2(-2,0)).rgb+texture2D(a,u+px*vec2(0,2)).rgb+texture2D(a,u+px*vec2(0,-2)).rgb);gl_FragColor=vec4(s,1.);}',{a:{value:null},px:{value:new THREE.Vector2()}});
  const mUp=mat('uniform sampler2D a,b;uniform vec2 px;uniform float k;void main(){vec3 s=texture2D(a,u).rgb*.25;s+=.125*(texture2D(a,u+px*vec2(1,0)).rgb+texture2D(a,u-px*vec2(1,0)).rgb+texture2D(a,u+px*vec2(0,1)).rgb+texture2D(a,u-px*vec2(0,1)).rgb);s+=.0625*(texture2D(a,u+px).rgb+texture2D(a,u-px).rgb+texture2D(a,u+px*vec2(1,-1)).rgb+texture2D(a,u+px*vec2(-1,1)).rgb);gl_FragColor=vec4(texture2D(b,u).rgb+s*k,1.);}',{a:{value:null},b:{value:null},px:{value:new THREE.Vector2()},k:{value:.8}});
  const mF=mat(`uniform sampler2D a,b;uniform float ex,t,tt,bl,ca,fl;uniform vec3 fog;${NOISE}float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*17.13)*43758.5453);}
  vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
  void main(){vec2 d=u-.5;float r2=dot(d*vec2(1.,.62),d*vec2(1.,.62));vec2 o=d*r2*ca;vec3 c=vec3(texture2D(a,u+o).r,texture2D(a,u).g,texture2D(a,u-o).b);c+=texture2D(b,u).rgb*bl;vec3 fp=vec3(d.x*2.6,d.y*1.7,tt*.035);float fn=ns(fp*1.3+2.*ns(fp*1.1+4.))*.65+.35*ns(fp*3.1+9.);c+=fog*fn*fn*exp(-r2*2.5);c*=ex;
  c+=vec3(.0022,.0032,.0062)*(1.-r2*2.);c*=1.-1.15*r2;c+=fl*vec3(1.,.9,.8);c=aces(c*1.05);c=pow(c,vec3(1./2.2));c+=(h(gl_FragCoord.xy)-.5)*.022;gl_FragColor=vec4(c,1.);}`,{a:{value:null},b:{value:null},ex:{value:1},t:{value:0},tt:{value:0},fog:{value:new THREE.Vector3()},bl:{value:.16},ca:{value:.02},fl:{value:0}});
  const pass=(m,to)=>{quad.material=m;R.setRenderTarget(to);R.render(sc,cam)};
  return {R,draw(list,post){ // list [{scene,camera,k}]
    [A,B].forEach((rt,i)=>{if(list[i]){R.setRenderTarget(rt);R.clear();R.render(list[i].scene,list[i].camera)}});
    mMix.uniforms.a.value=A.texture;mMix.uniforms.b.value=B.texture;mMix.uniforms.ka.value=list[0]?.k??0;mMix.uniforms.kb.value=list[1]?.k??0;pass(mMix,M);
    let src=M;for(const [d] of mips){mDn.uniforms.a.value=src.texture;mDn.uniforms.px.value.set(1/src.width,1/src.height);pass(mDn,d);src=d}
    let up=mips[5][0];for(let i=4;i>=0;i--){mUp.uniforms.a.value=up.texture;mUp.uniforms.b.value=mips[i][0].texture;mUp.uniforms.px.value.set(1/up.width,1/up.height);pass(mUp,mips[i][1]);up=mips[i][1]}
    const u=mF.uniforms;u.a.value=M.texture;u.b.value=up.texture;u.ex.value=post.ex??1;u.t.value=post.t%10;u.fl.value=post.fl??0;u.tt.value=post.t;u.fog.value.copy(post.fog);pass(mF,null)}}}
