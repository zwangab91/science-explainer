import * as T from 'three';
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,lin=(a,b,x)=>clamp((x-a)/(b-a));
export const ss=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*t*(t*(6*t-15)+10)};
export const win=(a,b,x,f=.5)=>ss(a,a+f,x)*(1-ss(b-f,b,x));
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export const glow=(c,k=1,o={})=>new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k),toneMapped:false,...o});
export const AMB='#ffb45c',ICE='#8fc7ff',RED='#ff7a5c',INK='#f6efe4',DIM='rgba(246,239,228,.72)';
export const QUAD=new T.PlaneGeometry(2,2);
export const full=(fs,u)=>{const m=new T.Mesh(QUAD,new T.ShaderMaterial({uniforms:u,depthTest:false,depthWrite:false,vertexShader:'varying vec2 p;void main(){p=position.xy*vec2(16./9.,1.);gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:NOISE+fs}));m.frustumCulled=false;m.renderOrder=-10;return m};
export const NOISE=`varying vec2 p;
float h3(vec3 q){q=fract(q*.3183099+.1);q*=17.;return fract(q.x*q.y*q.z*(q.x+q.y+q.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 x){return .5*n3(x)+.25*n3(x*2.03+7.)+.125*n3(x*4.1+3.)+.0625*n3(x*8.3+1.);}
`;
// sprite glow
let gt;export function gtex(){if(gt)return gt;const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),r=g.createRadialGradient(128,128,0,128,128,128);for(let i=0;i<=20;i++){const x=i/20;r.addColorStop(x,`rgba(255,255,255,${Math.exp(-x*x*5.5)*(1-x)})`)}g.fillStyle=r;g.fillRect(0,0,256,256);return gt=new T.CanvasTexture(c)}
export function halo(c,s=1,k=1){const m=new T.Sprite(new T.SpriteMaterial({map:gtex(),color:new T.Color(c).multiplyScalar(k),blending:T.AdditiveBlending,depthWrite:false,transparent:true,toneMapped:false}));m.scale.setScalar(s);return m}
export function arrow(c,k=1.6,w=.05){const g=new T.Group(),m=glow(c,k,{transparent:true});const s=new T.Mesh(new T.CylinderGeometry(w,w,1,20),m),h=new T.Mesh(new T.ConeGeometry(w*2.6,w*5.5,28),m);g.add(s,h);g.mat=m;
  g.put=(x,y,z,dir,l,o=1)=>{g.position.set(x,y,z);g.rotation.z=dir>0?-Math.PI/2:Math.PI/2;const b=Math.max(.001,l-w*5.5);s.scale.y=b;s.position.y=b/2;h.position.y=b+w*2.75;g.visible=l>.03&&o>.01;m.opacity=o};return g}
