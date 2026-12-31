import * as T from 'three';import {clamp,ss,lerp,rng,V,canvasTex,mesh,std,envFrom,noise,fbm} from './util.js';
export const GOLD=[1.0,.56,.16],COLD=[.16,.36,1.0],OFF=[.05,.055,.07],IV=[.95,.9,.8];
export const mixc=(a,b,t)=>[0,1,2].map(i=>lerp(a[i],b[i],t));
let ENV,R0,FL,NM;export const M={};
export function init(R){R0=R;
 ENV=envFrom(R,(s,b)=>{b([1,.9,.76],7,0,9,1,9,.3,5);b([.45,.62,1],2.4,-12,4,-2,.3,8,9);b([1,.7,.42],1.6,12,3,3,.3,5,8);b([.5,.6,.8],.35,0,3,14,30,8,.3);b([.1,.12,.17],1,0,-9,0,40,.3,40);b([.12,.14,.2],1,0,6,-14,40,18,.3)},.03);
 FL=canvasTex(1024,1024,(g,w,h)=>{const d=g.createImageData(w,h);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const x=i/w*8,y=j/h*8,wr=(v,p)=>v; // tile by blending
   const f=(x,y)=>fbm(x*1.3+3,y*1.3,5)+.35*Math.pow(1-Math.abs(fbm(x*.8+9,y*.8+4,4)*2-1),14);const u=i/w,v=j/h;const a=f(x,y),b=f(x-8,y),c=f(x,y-8),e=f(x-8,y-8);const q=(a*(1-u)+b*u)*(1-v)+(c*(1-u)+e*u)*v;const n=q*70+noise(i*.7,j*.7)*9;d.data.set([30+n*.62,34+n*.68,42+n*.8,255],(j*w+i)*4)}g.putImageData(d,0,0)});FL.wrapS=FL.wrapT=T.RepeatWrapping;
 M.ivory=new T.MeshPhysicalMaterial({color:0xe9dfca,roughness:.32,clearcoat:.6,clearcoatRoughness:.15});
 M.ebony=new T.MeshPhysicalMaterial({color:0x23211f,roughness:.3,clearcoat:.7,clearcoatRoughness:.12});
 M.brass=std(0xd8a860,.28,1);M.silver=new T.MeshPhysicalMaterial({color:0xeceef0,roughness:.38,metalness:.15,clearcoat:.5,emissive:0x30343a});M.slab=new T.MeshPhysicalMaterial({color:0x596273,roughness:.35,clearcoat:.4});
}
// polished stone floor that reflects the scene above it
export class Stage{constructor(o={}){const s=this.sc=new T.Scene();s.environment=ENV;s.environmentIntensity=o.env??.5;s.background=new T.Color(...(o.bg||[.006,.009,.016]));if(o.fog)s.fog=new T.FogExp2(s.background,o.fog);
  this.up=new T.Group();s.add(this.up);this.rt=new T.WebGLRenderTarget(R0.domElement.width>>1,R0.domElement.height>>1,{type:T.HalfFloatType,samples:2});
  const t=FL.clone();t.repeat.set((o.size||60)/9,(o.size||60)/9);const m=this.fm=new T.MeshStandardMaterial({map:t,roughness:.55,color:new T.Color(1,1,1).multiplyScalar(o.fl??.8)});const U={rf:{value:this.rt.texture},res:{value:new T.Vector2(R0.domElement.width,R0.domElement.height)},rk:{value:o.refl??.5}};
  m.onBeforeCompile=q=>{Object.assign(q.uniforms,U);q.fragmentShader='uniform sampler2D rf;uniform vec2 res;uniform float rk;\n'+q.fragmentShader.replace('#include <opaque_fragment>',`{vec2 u=gl_FragCoord.xy/res;float n=diffuseColor.g;vec3 r=vec3(0.);float w=0.;for(int i=-3;i<=3;i++){float f=float(i),g=exp(-f*f*.16);vec2 o=vec2(f*.0011,f*.0052)*(.5+3.*n);r+=min(texture2D(rf,u+o).rgb,vec3(3.))*g;w+=g;}
   float fr=.16+.84*pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),4.);outgoingLight+=r/w*rk*fr*(1.15-1.6*n);}
   #include <opaque_fragment>`)};
  this.fl=new T.Mesh(new T.PlaneGeometry(o.size||60,o.size||60),m);this.fl.rotation.x=-Math.PI/2;this.fl.receiveShadow=true;s.add(this.fl);
  this.flat=new T.Group();s.add(this.flat);// things lying on the floor (not reflected)
  const k=this.key=new T.SpotLight(0xffe2bd,o.key??160,40,.62,.75,2);k.position.set(...(o.kp||[-3.5,8,4]));k.target.position.set(...(o.kt||[0,0,0]));k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0004;k.shadow.normalBias=.02;k.shadow.radius=5;k.shadow.camera.near=1;k.shadow.camera.far=30;this.up.add(k);s.add(k.target);
  const r=this.rim=new T.DirectionalLight(0x7fa4ff,o.rim??.7);r.position.set(6,5,-8);this.up.add(r)}
 pre(cam){cam.aspect=16/9;cam.updateProjectionMatrix();this.fl.visible=this.flat.visible=false;this.up.scale.y=-1;this.key.castShadow=false;R0.setRenderTarget(this.rt);R0.render(this.sc,cam);R0.setRenderTarget(null);this.up.scale.y=1;this.fl.visible=this.flat.visible=true;this.key.castShadow=true;this.up.updateMatrixWorld(true)}}
// glowing orbs and lamps (instanced); colour is set per item
export function orbMat(){return new T.ShaderMaterial({uniforms:{k:{value:1}},vertexShader:`varying vec3 n,v,c;void main(){vec4 p=vec4(position,1.);vec3 q=normal;
 #ifdef USE_INSTANCING
 p=instanceMatrix*p;q=mat3(instanceMatrix)*q;
 #endif
 c=vec3(1.);
 #ifdef USE_INSTANCING_COLOR
 c=instanceColor;
 #endif
 vec4 m=modelViewMatrix*p;n=normalize(normalMatrix*q);v=-m.xyz;gl_Position=projectionMatrix*m;}`,fragmentShader:`varying vec3 n,v,c;uniform float k;void main(){float d=abs(dot(normalize(n),normalize(v)));float l=dot(c,vec3(.3,.5,.2));vec3 o=c*(.35+1.5*pow(d,1.6))+l*vec3(1.,.96,.9)*.9*pow(d,7.)+vec3(.05,.06,.08)*pow(1.-d,2.5);gl_FragColor=vec4(o*k,1.);}`})}
export class Inst{constructor(p,g,m,n,o={}){const i=this.m=new T.InstancedMesh(g,m,n);i.frustumCulled=false;i.castShadow=o.cs??false;i.receiveShadow=o.rs??false;if(o.col!==false){for(let k=0;k<n;k++)i.setColorAt(k,new T.Color(0,0,0))}p.add(i);this.n=n;this.d=new T.Object3D();this.c=new T.Color();this.clear()}
 clear(){this.d.scale.set(0,0,0);this.d.position.set(0,-50,0);this.d.rotation.set(0,0,0);this.d.updateMatrix();for(let k=0;k<this.n;k++)this.m.setMatrixAt(k,this.d.matrix);this.m.instanceMatrix.needsUpdate=true}
 set(k,x,y,z,sx,sy,sz,c,ry=0){const d=this.d;d.position.set(x,y,z);d.scale.set(sx,sy??sx,sz??sx);d.rotation.set(0,ry,0);d.updateMatrix();this.m.setMatrixAt(k,d.matrix);if(c)this.col(k,c);this.m.instanceMatrix.needsUpdate=true}
 col(k,c,g=1){this.c.setRGB(c[0]*g,c[1]*g,c[2]*g,T.LinearSRGBColorSpace);this.m.setColorAt(k,this.c);this.m.instanceColor.needsUpdate=true}}
// soft pools of light on the floor
const poolG=new T.PlaneGeometry(1,1);poolG.rotateX(-Math.PI/2);
export const pools=(st,n)=>{const p=new Inst(st.flat,poolG,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:'varying vec2 u;varying vec3 c;void main(){u=uv*2.-1.;c=instanceColor;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;varying vec3 c;void main(){float d=dot(u,u);float a=max(0.,1./(1.+9.*d)-.1)/.9;gl_FragColor=vec4(c*a,1.);}'}),n);p.m.renderOrder=2;return p};
const PROF={pawn:[[.36,0],[.37,.05],[.35,.1],[.29,.13],[.28,.17],[.22,.22],[.15,.36],[.115,.52],[.105,.64],[.17,.69],[.18,.72],[.12,.755],[.1,.79]]};
export const lathe=(p,n=48)=>new T.LatheGeometry(p.map(q=>new T.Vector2(...q)),n);
export function pawn(st,mat,o={}){const g=new T.Group(),pf=o.prof||PROF.pawn;const top=pf[pf.length-1][1],r=o.r||.2;mesh(g,lathe(pf),mat);const om=orbMat();const im=new Inst(g,new T.SphereGeometry(r,40,28),om,1);im.set(0,0,top+r*.86,0,1);mesh(g,new T.TorusGeometry(pf[2][0]+.012,.014,10,64),M.brass,0,.1,0,{r:[Math.PI/2,0,0]});
 const pl=pools(st,1);let L=null;if(o.light){L=new T.PointLight(0xffffff,0,7,2);L.position.set(0,top+r*.86,0);g.add(L)}g.oy=top+r*.86;
 g.set=(c,k=1)=>{im.col(0,c,k*1.5);g.c=c;g.k=k;if(L){L.color.setRGB(...c,T.LinearSRGBColorSpace);L.intensity=k*5}};g.up2=()=>{const s=g.scale.x;pl.set(0,g.position.x,.006,g.position.z,4.6*s,1,4.6*s,g.c.map(v=>v*g.k*.34*(g.pk??1)))};(o.p||st.up).add(g);g.set(OFF);return g}
export function profs(n){const r=rng(41),a=[];for(let i=0;i<n;i++){const h=.75+r()*.75,p=[[.34+r()*.08,0],[.37+r()*.06,.05],[.35,.11]];let y=.14;p.push([.26,y]);const k=2+(r()*4|0);for(let j=0;j<k;j++){const y1=y+(h-y)*(.5/(k-j)),y2=y+(h-y)/(k-j)*.98;const w=.1+r()*.16;p.push([.09+r()*.05,lerp(y,y1,.45)],[w,y1-.03],[w+.03,y1],[w,y1+.03],[.09+r()*.04,lerp(y1,y2,.6)]);y=y2}p.push([.16,h],[.17,h+.03],[.1,h+.06]);a.push(p)}return a}
// stacks of silver points
export const coins=(st,n)=>{const g=new T.CylinderGeometry(.155,.155,.05,40);const c=new Inst(st.up,g,M.silver,n,{cs:true,rs:true,col:false});c.stack=(i0,x,z,k,t,o={})=>{for(let i=0;i<k;i++){const u=clamp((t-i*(o.dt??.1))/.34),e=u*u,b=u>=1?Math.exp(-(t-i*.1-.34)*9)*Math.abs(Math.sin((t-i*.1-.34)*16))*.05:0;const s=(u>0?1:0)*(o.s??1);c.set(i0+i,x+(noise(i*3.3,x*7)-.5)*.02,(.028+i*.053)*(o.s??1)+(1-e)*1.6+b-(o.sink||0),z+(noise(i*5.1,z*7)-.5)*.02,s,s,s)}};return c};
export const frame=(p,w,d,m,t=.02,y=.004)=>{const g=new T.Group();for(const[x,z,a,b]of[[0,-d/2,w+t,t],[0,d/2,w+t,t],[-w/2,0,t,d],[w/2,0,t,d]])mesh(g,new T.BoxGeometry(a,.008,b),m,x,y,z,{cs:false});p.add(g);return g};
