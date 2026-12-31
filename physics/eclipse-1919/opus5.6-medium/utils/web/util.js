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
export function apple(R=.12){
  const r=rng(5),g=new T.Group();
  const N=96,M=128,pos=[],uv=[],idx=[];
  for(let j=0;j<=N;j++){const p=j/N*Math.PI;for(let i=0;i<=M;i++){const a=i/M*2*Math.PI;
    let c=Math.cos(p),s=Math.sin(p);
    let rad=s*(1+.10*c)+0; let y=.92*c;
    const top=Math.exp(-s*s*9)*(c>0?1:0),bot=Math.exp(-s*s*12)*(c<0?1:0);
    y-=.42*top; y+=.22*bot; const lobe=1+.035*Math.cos(5*a)*(.5-.5*c)*s; rad*=lobe; y-=.045*Math.cos(5*a)*Math.exp(-Math.pow((p-2.65)/.28,2));
    pos.push(rad*Math.cos(a)*R,y*R,rad*Math.sin(a)*R);uv.push(i/M,1-j/N)}}
  for(let j=0;j<N;j++)for(let i=0;i<M;i++){const a=j*(M+1)+i,b=a+M+1;idx.push(a,a+1,b,b,a+1,b+1)}
  const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2));geo.setIndex(idx);geo.computeVertexNormals();
  const n=geo.attributes.normal;for(let j=0;j<=N;j++){const a=j*(M+1),b=a+M;const x=n.getX(a)+n.getX(b),y=n.getY(a)+n.getY(b),z=n.getZ(a)+n.getZ(b),l=Math.hypot(x,y,z);n.setXYZ(a,x/l,y/l,z/l);n.setXYZ(b,x/l,y/l,z/l)}
  const map=canvasTex(2048,1024,(c,w,h)=>{
    const gr=c.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#b98a2c');gr.addColorStop(.12,'#b5441c');gr.addColorStop(.3,'#a80f14');gr.addColorStop(.7,'#9c0a12');gr.addColorStop(.9,'#a8301a');gr.addColorStop(1,'#b98f3a');c.fillStyle=gr;c.fillRect(0,0,w,h);
    for(let i=0;i<2600;i++){const x=r()*w,y=r()*h*.9,l=40+r()*260;const warm=r()<.45*(.4+.6*Math.pow(Math.sin(x/w*6.283*1+1),2));c.strokeStyle=warm?`rgba(236,150,60,${.03+.13*r()})`:`rgba(90,0,10,${.05+.12*r()})`;c.lineWidth=1+r()*3;c.beginPath();c.moveTo(x,y);c.lineTo(x+(r()-.5)*14,y+l);c.stroke()}
    for(let i=0;i<1500;i++){c.fillStyle=`rgba(250,215,160,${.2+.4*r()})`;c.beginPath();c.arc(r()*w,h*(.12+.8*r()),.8+1.5*r(),0,7);c.fill()}});
  map.wrapS=T.RepeatWrapping;
  const m=new T.Mesh(geo,new T.MeshPhysicalMaterial({map,roughness:.38,clearcoat:.8,clearcoatRoughness:.16,envMapIntensity:1,shadowSide:T.DoubleSide}));m.castShadow=true;m.receiveShadow=true;g.add(m);
  const st=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([V(0,.42*R,0),V(.02*R,.75*R,0),V(.1*R,1.12*R,.02*R),V(.12*R,1.3*R,.02*R)]),20,.045*R,10),new T.MeshStandardMaterial({color:0x4a3018,roughness:.9}));st.castShadow=true;g.add(st);
  g.leaf=leafMesh(R*1.1);g.leaf.position.set(.06*R,1.0*R,0);g.leaf.rotation.set(-1.0,.2,-.5);g.add(g.leaf);
  g.R=R;g.bot=.70*R;return g}
export function leafGeo(L){const N=8,p=[],ix=[],u=[];for(let i=0;i<=N;i++){const t=i/N,w=L*.33*Math.pow(Math.sin(Math.PI*Math.pow(t,.8)),.9),z=-L*.18*t*t;p.push(-w,t*L,z+w*.35,0,t*L,z,w,t*L,z+w*.35);u.push(0,t,.5,t,1,t);if(i<N){const a=i*3;ix.push(a,a+1,a+3,a+3,a+1,a+4,a+1,a+2,a+4,a+4,a+2,a+5)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setIndex(ix);g.computeVertexNormals();return g}
function leafMesh(L){const m=new T.Mesh(leafGeo(L),new T.MeshStandardMaterial({color:0x3f6b1f,roughness:.55,side:T.DoubleSide}));m.castShadow=true;return m}
export function stars(n=5000,R=600,seed=3,size=1.6){const r=rng(seed),p=[],c=[],s=[];for(let i=0;i<n;i++){const u=2*r()-1,a=r()*6.283,q=Math.sqrt(1-u*u);p.push(R*q*Math.cos(a),R*u,R*q*Math.sin(a));const b=.12+1.6*Math.pow(r(),7),t=r();c.push(b*(t<.3?1.1:.85),b*.92,b*(t<.3?.8:1.15));s.push(size*(.7+1.6*Math.pow(r(),6)))}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('col',new T.Float32BufferAttribute(c,3));g.setAttribute('sz',new T.Float32BufferAttribute(s,1));
  return new T.Points(g,new T.ShaderMaterial({uniforms:{k:{value:1}},vertexShader:'attribute vec3 col;attribute float sz;varying vec3 c;void main(){c=col;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_PointSize=sz*2.2;}',fragmentShader:'varying vec3 c;uniform float k;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c*k*exp(-d*d*4.),1.);}',transparent:true,depthWrite:false,blending:T.AdditiveBlending}))}
export function tube(pts,r,mat,seg){const m=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts),seg||pts.length*2,r,8),mat);return m}
export function retube(m,pts,r){m.geometry.dispose();m.visible=pts.length>1;if(m.visible)m.geometry=new T.TubeGeometry(new T.CatmullRomCurve3(pts),Math.max(4,pts.length),r,8)}
export function arrow(color,k=1.6,L=1,w=.05){const g=new T.Group(),m=glow(color,k);m.transparent=true;const s=new T.Mesh(new T.CylinderGeometry(w,w,1,16),m),h=new T.Mesh(new T.ConeGeometry(w*2.8,w*6,24),m);g.add(s,h);g.mat=m;g.set=(l,o=1)=>{const b=Math.max(.001,l-w*6);s.scale.y=b;s.position.y=b/2;h.position.y=b+w*3;g.visible=l>.02&&o>.01;m.opacity=o};g.set(L);return g}
const atmoV='varying vec3 n,p;void main(){n=normalize(normalMatrix*normal);vec4 q=modelViewMatrix*vec4(position,1.);p=q.xyz;gl_Position=projectionMatrix*q;}';
export async function earth(R,sun){const g=new T.Group();const [d,nt,cl,w,tp]=await Promise.all([tex('earth-blue-marble.jpg'),tex('earth-night.jpg'),tex('clouds.png'),tex('earth-water.png',false),tex('earth-topology.png',false)]);
  cl.wrapS=T.RepeatWrapping;cl.needsUpdate=true;
  const U={d:{value:d},nt:{value:nt},w:{value:w},cl:{value:cl},sun:{value:sun.clone().normalize()},dim:{value:1},co:{value:0},spec:{value:.3},shd:{value:V(0,0,0)}};
  const m=new T.Mesh(new T.SphereGeometry(R,160,100),new T.ShaderMaterial({uniforms:U,vertexShader:'varying vec3 wn,wp;varying vec2 u;void main(){u=uv;wn=normalize(mat3(modelMatrix)*normal);vec4 q=modelMatrix*vec4(position,1.);wp=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',
   fragmentShader:`uniform vec3 shd;uniform sampler2D d,nt,w,cl;uniform vec3 sun;uniform float dim,co,spec;varying vec3 wn,wp;varying vec2 u;void main(){vec3 n=normalize(wn),v=normalize(cameraPosition-wp);float l=dot(n,sun);vec3 c=pow(texture2D(d,u).rgb,vec3(1.05));float wa=texture2D(w,u).r;
   float day=smoothstep(-.12,.25,l);float sh=texture2D(cl,u+vec2(co+.002,.001)).a;vec3 col=c*(max(l,0.)*1.9)*(1.-.45*sh);vec3 h=normalize(sun+v);col+=wa*pow(max(dot(n,h),0.),60.)*vec3(1.,.85,.6)*spec*day;
   col+=(1.-day)*texture2D(nt,u).rgb*vec3(1.2,.95,.6)*.8;if(dot(shd,shd)>.5){float q=acos(clamp(dot(n,shd),-1.,1.));col*=.015+.985*smoothstep(.0,.50,q-.012);}float f=pow(1.-max(dot(n,v),0.),3.);col+=f*vec3(.25,.5,1.)*(.08+.9*day);gl_FragColor=vec4(col*dim,1.);}`}));
  const c=new T.Mesh(new T.SphereGeometry(R*1.008,120,80),new T.ShaderMaterial({uniforms:U,transparent:true,depthWrite:false,vertexShader:m.material.vertexShader,fragmentShader:`uniform vec3 shd;uniform sampler2D cl;uniform vec3 sun;uniform float dim,co;varying vec3 wn,wp;varying vec2 u;void main(){float a=texture2D(cl,u+vec2(co,0.)).a;float l=dot(normalize(wn),sun);if(dot(shd,shd)>.5)l*=.015+.985*smoothstep(.0,.50,acos(clamp(dot(normalize(wn),shd),-1.,1.))-.012);gl_FragColor=vec4(vec3(1.,.97,.93)*(max(l,0.)*1.7+.01)*dim,a*.85);}`}));
  const a=new T.Mesh(new T.SphereGeometry(R*1.09,96,64),new T.ShaderMaterial({uniforms:{sun:U.sun,dim:U.dim},side:T.BackSide,transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:'varying vec3 wn,wp;void main(){wn=normalize(mat3(modelMatrix)*normal);vec4 q=modelMatrix*vec4(position,1.);wp=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',fragmentShader:'uniform vec3 sun;uniform float dim;varying vec3 wn,wp;void main(){vec3 v=normalize(cameraPosition-wp);float f=max(-dot(normalize(wn),v),0.);float i=pow(smoothstep(0.,.42,f),2.6);float l=smoothstep(-.35,.6,dot(normalize(wn),sun));gl_FragColor=vec4(vec3(.22,.5,1.)*i*(.06+1.5*l)*dim,1.);}'}));
  g.add(m,c,a);g.U=U;g.surf=m;g.cloud=c;g.atmo=a;return g}
