import * as T from 'three';
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*t*(t*(6*t-15)+10)};
export const lerp=(a,b,t)=>a+(b-a)*t;
export const lin=(a,b,x)=>clamp((x-a)/(b-a));
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const V=(x,y,z)=>new T.Vector3(x,y,z);
const hash=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s)};
export function noise(x,y){const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return lerp(lerp(hash(i,j),hash(i+1,j),u),lerp(hash(i,j+1),hash(i+1,j+1),u),v)}
export const fbm=(x,y,o=4)=>{let a=.5,s=0;for(let i=0;i<o;i++){s+=a*noise(x,y);x*=2.03;y*=2.03;a*=.5}return s};
const TL=new T.TextureLoader();
export const tex=(n,srgb=true)=>new Promise(r=>TL.load('/tex/'+n,t=>{if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;r(t)}));
export function canvasTex(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw(g,w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.ctx=g;return t}
export function cam(fov=40){return new T.PerspectiveCamera(fov,16/9,.02,2000)}
export function look(c,p,q,roll=0){c.position.copy(p);c.up.set(Math.sin(roll),Math.cos(roll),0);c.lookAt(q)}
export function glow(color,k=1){return new T.MeshBasicMaterial({color:new T.Color(color).multiplyScalar(k),toneMapped:false})}
export function stars(n=5000,R=600,seed=3,size=1.6){const r=rng(seed),p=[],c=[],s=[];for(let i=0;i<n;i++){const u=2*r()-1,a=r()*6.283,q=Math.sqrt(1-u*u);p.push(R*q*Math.cos(a),R*u,R*q*Math.sin(a));const b=.12+1.6*Math.pow(r(),7),t=r();c.push(b*(t<.3?1.1:.85),b*.92,b*(t<.3?.8:1.15));s.push(size*(.7+1.6*Math.pow(r(),6)))}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('col',new T.Float32BufferAttribute(c,3));g.setAttribute('sz',new T.Float32BufferAttribute(s,1));
  return new T.Points(g,new T.ShaderMaterial({uniforms:{k:{value:1}},vertexShader:'attribute vec3 col;attribute float sz;varying vec3 c;void main(){c=col;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_PointSize=sz*2.2;}',fragmentShader:'varying vec3 c;uniform float k;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c*k*exp(-d*d*4.),1.);}',transparent:true,depthWrite:false,blending:T.AdditiveBlending}))}
export function tube(pts,r,mat,seg){const m=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts),seg||pts.length*2,r,8),mat);return m}
export function retube(m,pts,r){m.geometry.dispose();m.visible=pts.length>1;if(m.visible)m.geometry=new T.TubeGeometry(new T.CatmullRomCurve3(pts),Math.max(4,pts.length),r,8)}
export function arrow(color,k=1.6,L=1,w=.05){const g=new T.Group(),m=glow(color,k);m.transparent=true;const s=new T.Mesh(new T.CylinderGeometry(w,w,1,16),m),h=new T.Mesh(new T.ConeGeometry(w*2.8,w*6,24),m);g.add(s,h);g.mat=m;g.set=(l,o=1)=>{const b=Math.max(.001,l-w*6);s.scale.y=b;s.position.y=b/2;h.position.y=b+w*3;g.visible=l>.02&&o>.01;m.opacity=o};g.set(L);return g}
export function mesh(p,g,m,x=0,y=0,z=0,o={}){const b=new T.Mesh(g,m);b.position.set(x,y,z);b.castShadow=o.cs??true;b.receiveShadow=o.rs??true;if(o.r)b.rotation.set(...o.r);if(o.s)b.scale.set(...o.s);p.add(b);return b}
export const std=(c,r=.6,m=0,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
export function envFrom(R,build,blur=.02){const s=new T.Scene();build(s,(c,k,x,y,z,w,h,d)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshBasicMaterial({color:new T.Color(...c).multiplyScalar(k)}));m.position.set(x,y,z);s.add(m)});const p=new T.PMREMGenerator(R),t=p.fromScene(s,blur,.01,900).texture;p.dispose();return t}
