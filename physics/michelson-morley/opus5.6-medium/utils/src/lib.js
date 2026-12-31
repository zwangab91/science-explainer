import * as THREE from 'three';
export const C={gold:new THREE.Color(1.0,.66,.24),teal:new THREE.Color(.10,.85,.78),coral:new THREE.Color(1.0,.30,.17),ether:new THREE.Color(.30,.48,1.0),white:new THREE.Color(1,1,1)};
export const CSS={gold:'#ffcf7a',teal:'#4fe3d3',coral:'#ff7d5c',ether:'#8fa9ff',ink:'#f3efe6',dim:'rgba(243,239,230,.8)'};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const lerp=(a,b,k)=>a+(b-a)*k;
export const io=(a,b,x)=>{x=cl((x-a)/(b-a));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const NOISE=`
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+17.1;a*=.5;}return s;}
float h31(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}
float vn3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm3(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn3(p);p=p*2.03+7.1;a*=.5;}return s;}
`;
// glowing polyline that always faces the camera
export class Ribbon{
  constructor(n,color,width=.05,intensity=1){
    this.n=n;const g=new THREE.BufferGeometry();
    this.p=new Float32Array(n*6);this.nx=new Float32Array(n*6);this.a=new Float32Array(n*4);
    for(let i=0;i<n;i++){this.a.set([i/(n-1),-1,i/(n-1),1],i*4)}
    const idx=[];for(let i=0;i<n-1;i++){const k=i*2;idx.push(k,k+1,k+2,k+1,k+3,k+2)}
    g.setIndex(idx);
    g.setAttribute('position',new THREE.BufferAttribute(this.p,3));g.setAttribute('nxt',new THREE.BufferAttribute(this.nx,3));g.setAttribute('sd',new THREE.BufferAttribute(this.a,2));
    this.u={col:{value:color.clone()},w:{value:width},I:{value:intensity},a0:{value:0},a1:{value:1},soft:{value:.0},core:{value:.35}};
    const m=new THREE.ShaderMaterial({uniforms:this.u,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,
      vertexShader:`attribute vec3 nxt;attribute vec2 sd;uniform float w;varying vec2 v;void main(){vec4 a=modelViewMatrix*vec4(position,1.),b=modelViewMatrix*vec4(nxt,1.);vec3 d=normalize(b.xyz-a.xyz+vec3(1e-7));vec3 s=normalize(cross(d,normalize(a.xyz)));a.xyz+=s*sd.y*w;v=sd;gl_Position=projectionMatrix*a;}`,
      fragmentShader:`uniform vec3 col;uniform float I,a0,a1,soft,core;varying vec2 v;void main(){if(v.x<a0||v.x>a1)discard;float d=abs(v.y);float g=exp(-d*d*5.)*(1.-d)*.45+smoothstep(core,core*.4,d);float e=soft>0.?smoothstep(a0,a0+soft,v.x)*smoothstep(a1,a1-soft*.15,v.x):1.;gl_FragColor=vec4((col*g+vec3(.25)*smoothstep(core*.6,0.,d))*I*e,1.);}`});
    this.mesh=new THREE.Mesh(g,m);this.mesh.frustumCulled=false;this.mesh.renderOrder=5;
  }
  fn(f){const P=[];for(let i=0;i<this.n;i++)P.push(f(i/(this.n-1)));
    for(let i=0;i<this.n;i++){const p=P[i];let q=P[Math.min(i+1,this.n-1)];if(i==this.n-1){const o=P[i-1];q=[2*p[0]-o[0],2*p[1]-o[1],2*p[2]-o[2]]}
      this.p.set(p,i*6);this.p.set(p,i*6+3);this.nx.set(q,i*6);this.nx.set(q,i*6+3)}
    this.mesh.geometry.attributes.position.needsUpdate=true;this.mesh.geometry.attributes.nxt.needsUpdate=true;return this}
  line(a,b){return this.fn(s=>[lerp(a[0],b[0],s),lerp(a[1],b[1],s),lerp(a[2],b[2],s)])}
}
export const makeRibbon=(sc,...a)=>{const r=new Ribbon(...a);sc.add(r.mesh);return r};
// drifting soft streaks filling a box
export class Streaks{
  constructor(n,box,color,{len=.5,w=.01,seed=1,I=1}={}){
    const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array([0,-1,0,1,-1,0,0,1,0,1,1,0]),3));g.setIndex([0,1,2,1,3,2]);
    const r=rng(seed),b=new Float32Array(n*4);for(let i=0;i<n;i++)b.set([r()*box[0],r()*box[1],r()*box[2],r()],i*4);
    g.setAttribute('b',new THREE.InstancedBufferAttribute(b,4));g.instanceCount=n;
    this.u={box:{value:new THREE.Vector3(...box)},off:{value:new THREE.Vector3()},dir:{value:new THREE.Vector3(1,0,0)},len:{value:len},w:{value:w},col:{value:color.clone()},I:{value:I},near:{value:.5},T:{value:0}};
    this.mesh=new THREE.Mesh(g,new THREE.ShaderMaterial({uniforms:this.u,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,
      vertexShader:`attribute vec4 b;uniform vec3 box,off,dir;uniform float len,w,near,T;varying vec2 v;varying float f;void main(){vec3 p=mod(b.xyz+off*(.85+.3*b.w),box)-.5*box;vec3 e=abs(p)/(.5*box);f=(1.-smoothstep(.75,1.,max(e.x,max(e.y,e.z))))*(.35+.65*fract(b.w*7.3));f*=.75+.25*sin(T*1.7+b.w*60.);
       vec4 a=modelViewMatrix*vec4(p,1.),c=modelViewMatrix*vec4(p-dir*len*(.6+.8*b.w),1.);vec3 d=normalize(c.xyz-a.xyz+vec3(1e-7,0,0));vec3 s=normalize(cross(d,normalize(a.xyz)));vec4 q=mix(a,c,position.x);q.xyz+=s*position.y*w+ (position.x-.5)*d*w*2.;f*=smoothstep(near*.4,near,-a.z);v=vec2(position.x,position.y);gl_Position=projectionMatrix*q;}`,
      fragmentShader:`uniform vec3 col;uniform float I;varying vec2 v;varying float f;void main(){float g=exp(-v.y*v.y*4.)*(1.-abs(v.y));g*=smoothstep(0.,.12,v.x)*(1.-smoothstep(.2,1.,v.x));gl_FragColor=vec4(col*g*f*I*2.,1.);}`}));
    this.mesh.frustumCulled=false;this.mesh.renderOrder=4;
  }
}
let gt;export function glowTex(){if(gt)return gt;const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');const im=x.createImageData(256,256);for(let j=0;j<256;j++)for(let i=0;i<256;i++){const d=Math.hypot(i-127.5,j-127.5)/127.5;const v=Math.max(0,Math.exp(-d*d*9)*.75+Math.exp(-d*d*90)*.6-.0002)*(d<1?1-d*d*d:0);const k=(j*256+i)*4;im.data[k]=im.data[k+1]=im.data[k+2]=Math.min(255,v*255);im.data[k+3]=255}x.putImageData(im,0,0);gt=new THREE.CanvasTexture(c);return gt}
export function glow(sc,color,size,I=1){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex(),color:color.clone().multiplyScalar(I),blending:THREE.AdditiveBlending,depthWrite:false,transparent:true}));s.scale.setScalar(size);s.renderOrder=6;sc.add(s);s.setI=v=>s.material.color.copy(color).multiplyScalar(v);return s}
// star sky
export function sky(sc,R=900,I=1,seed=5){
  const m=new THREE.Mesh(new THREE.SphereGeometry(R,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{I:{value:I}},vertexShader:`varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
   fragmentShader:NOISE+`varying vec3 d;uniform float I;void main(){vec3 n=normalize(d);float b=dot(n,normalize(vec3(.35,.8,-.45)));float band=exp(-b*b*14.);float f=fbm3(n*3.+3.);float g=fbm3(n*7.+9.);vec3 c=mix(vec3(.010,.014,.030),vec3(.050,.042,.066),band*f*1.3)*(.4+g*1.2);c-=band*smoothstep(.48,.7,g)*.03;c+=(h21(gl_FragCoord.xy)-.5)*.003;gl_FragColor=vec4(max(c,0.)*I,1.);}`}));
  sc.add(m);
  const r=rng(seed),n=5200,p=[],c=[],s=[];for(let i=0;i<n;i++){let z=r()*2-1,a=r()*6.283,q=Math.sqrt(1-z*z);const R2=R*.95;p.push(R2*q*Math.cos(a),R2*z,R2*q*Math.sin(a));const m=Math.pow(r(),7)*3.2+.12,t=r();c.push(m*(.8+.4*t),m*(.88+.1*t),m*(1.15-.4*t));s.push(1.3+Math.pow(r(),10)*3.4)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));g.setAttribute('sz',new THREE.Float32BufferAttribute(s,1));
  const pts=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{I:{value:I}},vertexShader:`attribute float sz;attribute vec3 color;varying vec3 c;void main(){c=color;gl_PointSize=sz*1.6;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec3 c;uniform float I;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c*I*exp(-d*d*4.)*(1.-smoothstep(.8,1.,d)),1.);}`}));
  pts.frustumCulled=false;sc.add(pts);return{m,pts}}
export function quad(frag,uniforms){const sc=new THREE.Scene(),cam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);const m=new THREE.ShaderMaterial({uniforms,depthTest:false,vertexShader:`varying vec2 uv0;void main(){uv0=vec2(position.x*16./9.,position.y);gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:NOISE+'varying vec2 uv0;'+frag});const q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m);q.frustumCulled=false;sc.add(q);return{sc,cam,u:uniforms}}
