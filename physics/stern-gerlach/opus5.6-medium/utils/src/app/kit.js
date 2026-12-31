import * as T from 'three';
export {T};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*t*(t*(6*t-15)+10)};
export const lin=(a,b,x)=>clamp((x-a)/(b-a));
export const lerp=(a,b,t)=>a+(b-a)*t;
export const win=(t,a,b,i=.5,o=.5)=>ss(a,a+i,t)*(1-ss(b-o,b,t));
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export const hash=n=>{let x=Math.imul((n|0)^0x9E3779B9,0x85ebca6b);x^=x>>>13;x=Math.imul(x,0xc2b2ae35);x^=x>>>16;x=Math.imul(x,0x27d4eb2f);x^=x>>>15;return (x>>>0)/4294967296};
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const gauss=(a,b)=>Math.sqrt(-2*Math.log(hash(a)+1e-9))*Math.cos(6.2832*hash(b));
const C3=(r,g,b)=>new T.Color(r,g,b);
export const C={al:C3(.25,1,.62),back:C3(1,.24,.07),gold:C3(1,.66,.22),el:C3(.35,.6,1),white:C3(1,1,1),core:C3(1,.8,.5)};
const h2=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s)};
export function noise(x,y){const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return lerp(lerp(h2(i,j),h2(i+1,j),u),lerp(h2(i,j+1),h2(i+1,j+1),u),v)}
export const fbm=(x,y,o=4)=>{let a=.5,s=0;for(let i=0;i<o;i++){s+=a*noise(x,y);x*=2.03;y*=2.03;a*=.5}return s};
export function ctex(w,h,draw,srgb=true){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw(g,w,h);const t=new T.CanvasTexture(c);if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.wrapS=t.wrapT=T.RepeatWrapping;return t}
export function pixtex(w,h,f,srgb=true){return ctex(w,h,g=>{const d=g.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const c=f(x/w,y/h),i=4*(y*w+x);d.data[i]=c[0];d.data[i+1]=c[1];d.data[i+2]=c[2];d.data[i+3]=255}g.putImageData(d,0,0)},srgb)}
export const DU={dt:{value:null},ud:{value:0},rs:{value:new T.Vector2(1920,1080)}};
const DH='uniform highp sampler2D dt;uniform float ud;uniform vec2 rs;',DT='if(ud>.5&&gl_FragCoord.z>texture2D(dt,gl_FragCoord.xy/rs).r+1e-6)discard;';
export class Streaks{
 constructor(N){this.N=N;const g=new T.InstancedBufferGeometry();
  g.setAttribute('position',new T.Float32BufferAttribute([0,-1,0,1,-1,0,1,1,0,0,1,0],3));g.setIndex([0,1,2,0,2,3]);
  const mk=(n,s)=>{const a=new T.InstancedBufferAttribute(new Float32Array(N*s),s);a.setUsage(T.DynamicDrawUsage);g.setAttribute(n,a);return a};
  this.a=mk('pa',3);this.b=mk('pb',3);this.c=mk('col',4);this.w=mk('wd',2);
  this.mesh=new T.Mesh(g,new T.ShaderMaterial({uniforms:DU,transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,
   vertexShader:`attribute vec3 pa,pb;attribute vec4 col;attribute vec2 wd;varying vec4 vc;varying vec2 u;
   void main(){vec4 A=modelViewMatrix*vec4(pa,1.),B=modelViewMatrix*vec4(pb,1.);float N=-.05;if(A.z>N&&B.z<N)A=mix(B,A,(N-B.z)/(A.z-B.z));if(B.z>N&&A.z<N)B=mix(A,B,(N-A.z)/(B.z-A.z));vec4 P=mix(A,B,position.x);
   vec3 d=B.xyz-A.xyz;vec3 s=cross(d,P.xyz);float l=length(s);s=l>1e-9?s/l:vec3(1,0,0);
   P.xyz+=s*position.y*wd.x;
   u=vec2(position.x,position.y);vc=vec4(col.rgb,col.a*mix(wd.y,1.,position.x));gl_Position=projectionMatrix*P;}`,
   fragmentShader:DH+`varying vec4 vc;varying vec2 u;void main(){${DT}float g=exp(-u.y*u.y*5.)-.0067;gl_FragColor=vec4(vc.rgb*vc.a*g,1.);}`}));
  this.mesh.frustumCulled=false;this.mesh.layers.set(1);this.mesh.renderOrder=5;this.g=g;this.k=0}
 begin(){this.k=0}
 add(ax,ay,az,bx,by,bz,col,al,w,tail=1){if(this.k>=this.N||!(al>.002))return;const k=this.k++;
  this.a.setXYZ(k,ax,ay,az);this.b.setXYZ(k,bx,by,bz);this.c.setXYZW(k,col.r,col.g,col.b,al);this.w.setXY(k,w,tail)}
 end(){this.g.instanceCount=this.k;for(const x of[this.a,this.b,this.c,this.w])x.needsUpdate=true}
}
export class Dots{
 constructor(N){this.N=N;const g=new T.InstancedBufferGeometry();
  g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);
  const mk=(n,s)=>{const a=new T.InstancedBufferAttribute(new Float32Array(N*s),s);a.setUsage(T.DynamicDrawUsage);g.setAttribute(n,a);return a};
  this.p=mk('pp',4);this.c=mk('col',4);
  this.mesh=new T.Mesh(g,new T.ShaderMaterial({uniforms:DU,transparent:true,depthWrite:false,blending:T.AdditiveBlending,
   vertexShader:`attribute vec4 pp,col;varying vec4 vc;varying vec2 u;void main(){vec4 P=modelViewMatrix*vec4(pp.xyz,1.);P.xy+=position.xy*pp.w;u=position.xy;vc=col;gl_Position=projectionMatrix*P;}`,
   fragmentShader:DH+`varying vec4 vc;varying vec2 u;void main(){${DT}float r=dot(u,u);if(r>1.)discard;float g=(exp(-r*16.)*1.6+exp(-r*4.)*.22)*(1.-r);gl_FragColor=vec4(vc.rgb*vc.a*g,1.);}`}));
  this.mesh.frustumCulled=false;this.mesh.layers.set(1);this.mesh.renderOrder=6;this.g=g;this.k=0}
 begin(){this.k=0}
 add(x,y,z,s,col,al){if(this.k>=this.N||!(al>.002))return;const k=this.k++;this.p.setXYZW(k,x,y,z,s);this.c.setXYZW(k,col.r,col.g,col.b,al)}
 end(){this.g.instanceCount=this.k;this.p.needsUpdate=this.c.needsUpdate=true}
}
// EXACT motion past a point nucleus (repulsive hyperbola). Lengths in units of D, the head-on closest approach; speed 1 far away.
// returns [x,y] at time t, coming along +x at height b; t=0 is closest approach.
export function kepler(b,t){const a=.5,e=Math.sqrt(1+(b/a)**2),M=t/a;let u=Math.asinh(M/e);for(let i=0;i<14;i++){const du=(e*Math.sinh(u)+u-M)/(e*Math.cosh(u)+1);u-=du;if(Math.abs(du)<1e-10)break}
 const X=a*(e+Math.cosh(u)),Y=b*Math.sinh(u),ph=-(Math.PI-Math.atan2(b,a)),c=Math.cos(ph),s=Math.sin(ph);return[X*c-Y*s,-(X*s+Y*c)]}
export const thetaOf=b=>2*Math.atan(.5/b);
// path through a uniformly charged ball, radius R, head-on distance D (same length unit), RK4. returns flat [x,y,...] every dt
export function ballPath(b,R,D,x0=-7,T1=24,dt=.04){const f=(x,y)=>{const r=Math.max(Math.hypot(x,y),R),k=D/2/(r*r*r);return[k*x,k*y]};
 let x=x0,y=b;const s=Math.min(1,R*.25/dt)>=1?1:Math.ceil(dt/(R*.25));const h=dt/s;
 const r0=Math.hypot(x0,b);let vx=Math.sqrt(Math.max(.01,1-D/r0)),vy=0;const o=[x,y];
 for(let i=0;i<T1/dt;i++){for(let j=0;j<s;j++){const a1=f(x,y),x2=x+h/2*vx,y2=y+h/2*vy,vx2=vx+h/2*a1[0],vy2=vy+h/2*a1[1],a2=f(x2,y2),x3=x+h/2*vx2,y3=y+h/2*vy2,vx3=vx+h/2*a2[0],vy3=vy+h/2*a2[1],a3=f(x3,y3),x4=x+h*vx3,y4=y+h*vy3,vx4=vx+h*a3[0],vy4=vy+h*a3[1],a4=f(x4,y4);
   x+=h/6*(vx+2*vx2+2*vx3+vx4);y+=h/6*(vy+2*vy2+2*vy3+vy4);vx+=h/6*(a1[0]+2*a2[0]+2*a3[0]+a4[0]);vy+=h/6*(a1[1]+2*a2[1]+2*a3[1]+a4[1])}
  o.push(x,y);if(Math.hypot(x,y)>8.5)break}
 return{p:o,ang:Math.abs(Math.atan2(vy,vx))}}
export function noise3D(N=64){const d=new Uint8Array(N*N*N);const G=[];const oct=[4,8,16,32];const r=rng(9);
 for(const o of oct){const g=new Float32Array(o*o*o);for(let i=0;i<g.length;i++)g[i]=r();G.push(g)}
 const S=(g,o,x,y,z)=>{const i=Math.floor(x),j=Math.floor(y),k=Math.floor(z);const f=q=>q*q*(3-2*q),u=f(x-i),v=f(y-j),w=f(z-k);const q=(a,b,c)=>g[((a+o)%o)+o*(((b+o)%o)+o*((c+o)%o))];
  return lerp(lerp(lerp(q(i,j,k),q(i+1,j,k),u),lerp(q(i,j+1,k),q(i+1,j+1,k),u),v),lerp(lerp(q(i,j,k+1),q(i+1,j,k+1),u),lerp(q(i,j+1,k+1),q(i+1,j+1,k+1),u),v),w)};
 for(let z=0;z<N;z++)for(let y=0;y<N;y++)for(let x=0;x<N;x++){let s=0,a=.53;oct.forEach((o,i)=>{s+=a*S(G[i],o,x/N*o,y/N*o,z/N*o);a*=.5});d[x+N*(y+N*z)]=clamp(s)*255}
 const t=new T.Data3DTexture(d,N,N,N);t.format=T.RedFormat;t.minFilter=t.magFilter=T.LinearFilter;t.wrapS=t.wrapT=t.wrapR=T.RepeatWrapping;t.unpackAlignment=1;t.needsUpdate=true;return t}
export function pack(n,d0){const P=[];for(let i=0;i<n;i++){const u=hash(i*3+7)*2-1,a=hash(i*3+8)*6.283,r=Math.cbrt(hash(i*3+9)),q=Math.sqrt(1-u*u);P.push([q*Math.cos(a)*r,u*r,q*Math.sin(a)*r])}
 for(let k=0;k<260;k++)for(let i=0;i<n;i++){const p=P[i];p[0]*=.99;p[1]*=.99;p[2]*=.99;for(let j=0;j<i;j++){const q=P[j],x=p[0]-q[0],y=p[1]-q[1],z=p[2]-q[2],l=Math.sqrt(x*x+y*y+z*z)+1e-4;if(l<d0){const s=(d0-l)/l*.5;p[0]+=x*s;p[1]+=y*s;p[2]+=z*s;q[0]-=x*s;q[1]-=y*s;q[2]-=z*s}}}return P}
