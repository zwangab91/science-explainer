import * as THREE from 'three';
export {THREE};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*x*(x*(x*6-15)+10)};
export const lerp=(a,b,k)=>a+(b-a)*k;
export const win=(t,a,b,i=.6,o=.6)=>ss(a,a+i,t)*(1-ss(b-o,b,t));
export const V=(x,y,z)=>new THREE.Vector3(x,y,z);
export const hash=n=>{let x=Math.imul((n|0)^0x9E3779B9,0x85ebca6b);x^=x>>>13;x=Math.imul(x,0xc2b2ae35);x^=x>>>16;x=Math.imul(x,0x27d4eb2f);x^=x>>>15;return (x>>>0)/4294967296};
export const C={spin:new THREE.Color(1,.56,.14),el:new THREE.Color(.25,.85,1),p:new THREE.Color(.8,.1,.03),n:new THREE.Color(.05,.11,.26),violet:new THREE.Color(.55,.3,1),white:new THREE.Color(1,1,1),gold:new THREE.Color(1,.68,.25),red:new THREE.Color(1,.16,.12)};
// glowing line segments and soft points, both additive and instanced
export class Streaks{
 constructor(N,add=true){this.N=N;const g=new THREE.InstancedBufferGeometry();
  g.setAttribute('position',new THREE.Float32BufferAttribute([0,-1,0,1,-1,0,1,1,0,0,1,0],3));g.setIndex([0,1,2,0,2,3]);
  const mk=(n,s)=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(N*s),s);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute(n,a);return a};
  this.a=mk('pa',3);this.b=mk('pb',3);this.c=mk('col',4);this.w=mk('wd',2);
  this.mesh=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,
   vertexShader:`attribute vec3 pa,pb;attribute vec4 col;attribute vec2 wd;varying vec4 vc;varying vec2 u;
   void main(){vec4 A=modelViewMatrix*vec4(pa,1.),B=modelViewMatrix*vec4(pb,1.);vec4 P=mix(A,B,position.x);
   vec3 d=B.xyz-A.xyz;vec3 s=cross(d,P.xyz);float l=length(s);float en=smoothstep(.0,.14,l/(length(d)*length(P.xyz)+1e-6));s=l>1e-6?s/l:vec3(1,0,0);
   P.xyz+=s*position.y*wd.x; P.xyz+=normalize(d+1e-6)*(position.x*2.-1.)*wd.x;
   u=vec2(position.x,position.y);vc=vec4(col.rgb,en*col.a*mix(wd.y,1.,position.x));gl_Position=projectionMatrix*P;}`,
   fragmentShader:`varying vec4 vc;varying vec2 u;void main(){float g=exp(-u.y*u.y*5.)-.0067;gl_FragColor=vec4(vc.rgb*vc.a*g,1.);}`}));
  this.mesh.frustumCulled=false;this.mesh.renderOrder=5;this.g=g;this.k=0}
 begin(){this.k=0}
 add(ax,ay,az,bx,by,bz,col,al,w,tail=1){if(this.k>=this.N||al<.003)return;const k=this.k++;
  this.a.setXYZ(k,ax,ay,az);this.b.setXYZ(k,bx,by,bz);this.c.setXYZW(k,col.r,col.g,col.b,al);this.w.setXY(k,w,tail)}
 poly(pts,col,al,w){for(let i=1;i<pts.length;i++){const a=pts[i-1],b=pts[i];this.add(a.x,a.y,a.z,b.x,b.y,b.z,col,typeof al=='function'?al(i/pts.length):al,w)}}
 end(){this.g.instanceCount=this.k;for(const x of[this.a,this.b,this.c,this.w])x.needsUpdate=true}
}
export class Dots{
 constructor(N){this.N=N;const g=new THREE.InstancedBufferGeometry();
  g.setAttribute('position',new THREE.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);
  const mk=(n,s)=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(N*s),s);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute(n,a);return a};
  this.p=mk('pp',4);this.c=mk('col',4);
  this.mesh=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
   vertexShader:`attribute vec4 pp,col;varying vec4 vc;varying vec2 u;void main(){vec4 P=modelViewMatrix*vec4(pp.xyz,1.);P.xy+=position.xy*pp.w;u=position.xy;vc=col;gl_Position=projectionMatrix*P;}`,
   fragmentShader:`varying vec4 vc;varying vec2 u;void main(){float r=dot(u,u);if(r>1.)discard;float g=exp(-r*7.)*1.2*(1.-r);gl_FragColor=vec4(vc.rgb*vc.a*g,1.);}`}));
  this.mesh.frustumCulled=false;this.mesh.renderOrder=6;this.g=g;this.k=0}
 begin(){this.k=0}
 add(x,y,z,s,col,al){if(this.k>=this.N||al<.003)return;const k=this.k++;this.p.setXYZW(k,x,y,z,s);this.c.setXYZW(k,col.r,col.g,col.b,al)}
 end(){this.g.instanceCount=this.k;this.p.needsUpdate=this.c.needsUpdate=true}
}
// 60 nucleons relaxed into a ball
let PACK;export function pack(n=60){if(PACK)return PACK;const P=[];for(let i=0;i<n;i++){const u=hash(i*3)*2-1,a=hash(i*3+1)*6.283,r=Math.cbrt(hash(i*3+2));P.push(V(Math.sqrt(1-u*u)*Math.cos(a)*r,u*r,Math.sqrt(1-u*u)*Math.sin(a)*r))}
 const d0=.435;for(let k=0;k<400;k++){for(let i=0;i<n;i++){P[i].multiplyScalar(.985);for(let j=0;j<i;j++){const d=P[i].clone().sub(P[j]),l=d.length()||.001;if(l<d0){d.multiplyScalar((d0-l)/l*.5);P[i].add(d);P[j].sub(d)}}}}
 return PACK=P}
export const std=(c,o={})=>new THREE.MeshPhysicalMaterial(Object.assign({color:c,roughness:.32,metalness:0,clearcoat:.6,clearcoatRoughness:.25},o));
export const glow=(c,k=1)=>new THREE.MeshBasicMaterial({color:c.clone().multiplyScalar(k),transparent:true});
export function arrow(len,r,mat){const g=new THREE.Group(),s=new THREE.Mesh(new THREE.CylinderGeometry(r,r,len-r*5,20),mat),h=new THREE.Mesh(new THREE.ConeGeometry(r*2.7,r*6.5,28),mat);
 s.position.y=(len-r*5)/2;h.position.y=len-r*3.2;g.add(s,h);return g}
export class Nucleus{
 // mirrored: the whole thing is reflected in x. The spin arrow is an axial vector, so its image is drawn pointing the other way.
 constructor(mirrored=false,{ring=true,axis=true}={}){this.m=mirrored;this.g=new THREE.Group();this.body=new THREE.Group();this.g.add(this.body);if(mirrored)this.g.scale.x=-1;
  const P=pack();const geo=new THREE.SphereGeometry(.232,28,20);this.mat=std(0xffffff,{roughness:.28});
  this.im=new THREE.InstancedMesh(geo,this.mat,60);const M=new THREE.Matrix4();const idx=[...Array(60).keys()].sort((a,b)=>hash(a+900)-hash(b+900));
  P.forEach((p,i)=>{M.makeTranslation(p.x,p.y,p.z);this.im.setMatrixAt(i,M);this.im.setColorAt(i,idx[i]<27?C.p:C.n)});this.body.add(this.im);
  this.rm=glow(C.spin,1.7);this.ring=new THREE.Group();
  if(ring){for(let k=0;k<3;k++){const a0=k*2.0944;const t=new THREE.Mesh(new THREE.TorusGeometry(1.42,.022,10,50,1.55),this.rm);t.rotation.x=Math.PI/2;const h=new THREE.Group();h.rotation.y=a0;h.add(t);
    // torus rotated about x by +90deg: angle a -> (cos a,0,sin a). Positive spin about y moves toward -z, so the head sits at a=0.
    const c=new THREE.Mesh(new THREE.ConeGeometry(.085,.26,20),this.rm);c.position.set(1.42,0,-.1);c.rotation.x=-Math.PI/2;h.add(c);this.ring.add(h)}this.g.add(this.ring)}
  this.am=glow(C.spin,1.7);this.ax=new THREE.Group();
  if(axis){const s=new THREE.Mesh(new THREE.CylinderGeometry(.035,.035,3.3,16),this.am),h=new THREE.Mesh(new THREE.ConeGeometry(.12,.34,28),this.am);h.position.y=1.8;this.ax.add(s,h);this.g.add(this.ax);if(mirrored)this.ax.rotation.z=Math.PI}
 }
 set(t,{speed=1.5,ring=1,axis=1,dim=1}={}){this.body.rotation.y=t*speed;this.ring.rotation.y=t*speed;this.rm.opacity=ring;this.am.opacity=axis;this.ring.visible=ring>.01;this.ax.visible=axis>.01;this.mat.color.setScalar(dim)}
}
// Electrons from 60Co, drawn with the real emission law.
// Each electron gets v/c from the computed beta spectrum (physics.py), moves on screen at a speed proportional to it,
// and leaves at an angle drawn from W = 1 + A P (v/c) cos(theta), with A = -1. pol(te) is P, signed along +y.
const BETA=await (await fetch('beta.json')).json();
const cosW=(a,u)=>Math.abs(a)<1e-4?2*u-1:(-1+Math.sqrt(Math.max(0,1-2*a*(1-a/2-2*u))))/a;
const draw1=(i,seed,P)=>{const q=hash(i*7+3+seed)*256,b=BETA[Math.min(255,q|0)];return[b,cosW(-P*b,hash(i*7+1+seed))]};
export const tally=(t0,t1,{rate=60,seed=0,pol=1}={})=>{let u=0,d=0;for(let i=Math.ceil(t0*rate);i<t1*rate;i++){const te=i/rate;draw1(i,seed,typeof pol=='function'?pol(te):pol)[1]>0?u++:d++}return[u,d]};
export function electrons(S,D,t,{o=[0,0,0],rate=60,pol=1,mirror=false,seed=0,v=5,life=5,R=4.6,r0=.95,al=1,col=C.el,w=.016,len=.34,tmin=-1e9,hit=null,size=.12,wall=0,ymin=-99}={}){
 const i1=Math.floor(t*rate),i0=Math.floor((t-life)*rate)-1;
 for(let i=i0;i<=i1;i++){const te=(i+hash(i*7+seed)*.99)/rate,a=t-te;if(a<0||a>life||te<tmin)continue;
  const[b,c]=draw1(i,seed,typeof pol=='function'?pol(te):pol);const f=hash(i*7+2+seed)*6.2832,s=Math.sqrt(1-c*c);
  const x=s*Math.cos(f)*(mirror?-1:1),y=c,z=s*Math.sin(f);let r=r0+v*b*a;if(r>R)continue;
  let e=ss(0,.12,a)*(1-ss(R*.62,R,r))*(1-ss(life*.7,life,a))*al;
  if(ymin>-50){const Y=o[1]+y*r;if(Y<ymin)continue;e*=ss(ymin,ymin+.7,Y)}
  if(wall){const X=(o[0]+x*r)*Math.sign(o[0]);e*=1-wall*(1-ss(.05,.5,X))}
  if(hit){const q=hit(x,y,z,o,r);if(q!==null){if(r>q+.6)continue;if(r>q){r=q;e*=.5}}}
  const q=Math.max(r0*.8,r-len*b*2);S.add(o[0]+x*q,o[1]+y*q,o[2]+z*q,o[0]+x*r,o[1]+y*r,o[2]+z*r,col,e*.9,w,0);D.add(o[0]+x*r,o[1]+y*r,o[2]+z*r,size,col,e*1.5)}
}
// orientation of one nucleus in an ensemble with polarisation P (Boltzmann weight exp(x cos), <cos>=P)
export const cosThermal=(P,u)=>{const s=P<0?-1:1;P=Math.abs(P);if(P<1e-3)return 2*u-1;let lo=1e-3,hi=60;for(let i=0;i<40;i++){const x=(lo+hi)/2;1/Math.tanh(x)-1/x<P?lo=x:hi=x}
 return s*(1+Math.log(u+(1-u)*Math.exp(-2*lo))/lo)};
export const wDir=(ax,P,h1,h2,h3)=>{const b=BETA[Math.min(255,(h3*256)|0)],c=cosW(-P*b,h1),s=Math.sqrt(1-c*c),f=h2*6.2832;const u=Math.abs(ax.y)<.9?V(0,1,0):V(1,0,0);const p=u.cross(ax).normalize(),q=ax.clone().cross(p);return ax.clone().multiplyScalar(c).addScaledVector(p,s*Math.cos(f)).addScaledVector(q,s*Math.sin(f))};
export function dust(D,t,{n=260,R=[9,5,8],c=[0,0,0],al=.25,col=C.white,seed=5,s=.022}={}){for(let i=0;i<n;i++){const h=k=>hash(i*5+k+seed*1000);
 const x=((h(0)+t*.004*(h(3)-.5)*4)%1+1)%1,y=((h(1)+t*.006*(h(4)))%1+1)%1;
 D.add(c[0]+(x-.5)*2*R[0],c[1]+(y-.5)*2*R[1],c[2]+(h(2)-.5)*2*R[2],s*(1+2*h(3)),col,al*(.3+.7*h(4))*Math.sin(Math.PI*x)*Math.sin(Math.PI*y))}}
export class Pane{ // mirror standing in the x=0 plane
 constructor(h=5,d=5){this.h=h;this.d=d;this.g=new THREE.Group();
  this.mat=new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{t:{value:0},a:{value:1}},
   vertexShader:`varying vec2 u;varying vec3 n,p;void main(){u=uv;vec4 P=modelViewMatrix*vec4(position,1.);p=P.xyz;n=normalMatrix*normal;gl_Position=projectionMatrix*P;}`,
   fragmentShader:`varying vec2 u;varying vec3 n,p;uniform float t,a;void main(){float f=1.-abs(dot(normalize(n),normalize(p)));vec2 e=clamp(min(u,1.-u),0.,1.);float ed=exp(-min(e.x,e.y)*60.);
    float sh=pow(.5+.5*sin((u.x*1.3+u.y)*5.-t*.5),14.);gl_FragColor=vec4((vec3(.35,.6,.85)*(.05+.10*f*f+sh*.10)+vec3(.6,.85,1.)*ed*.35)*a*smoothstep(0.,.07,1.-f),1.);}`});
  const m=new THREE.Mesh(new THREE.PlaneGeometry(d,h),this.mat);m.rotation.y=Math.PI/2;m.renderOrder=4;this.g.add(m)}
 set(t,a,S,y=0,z=0,cut=1){this.mat.uniforms.t.value=t;this.mat.uniforms.a.value=a;this.g.visible=a>.01;this.g.position.set(0,y-(1-cut)*this.h/2,z);this.g.scale.y=Math.max(.001,cut);
  const h=this.h/2,d=this.d/2,b=y-h,tp=b+this.h*cut,c=new THREE.Color(.6,.88,1);
  if(a>.01)for(const[p,q]of[[[b,-d],[tp,-d]],[[tp,-d],[tp,d]],[[tp,d],[b,d]],[[b,d],[b,-d]]])S.add(0,p[0],z+p[1],0,q[0],z+q[1],c,a*.75,.02)}
}
