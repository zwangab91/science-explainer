import * as THREE from 'three';
export const smooth=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};export const lin=(a,b,x)=>Math.min(1,Math.max(0,(x-a)/(b-a)));export const mix=(a,b,t)=>a+(b-a)*t;
export const win=(t,a,b,f=.4)=>smooth(a,a+f,t)*(1-smooth(b-f,b,t));
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const NOI=`float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}`;
export{NOI};
// glass marbles: dark = empty, amber ember = loaded
export function Orbs(n,seg=32){
  const g=new THREE.InstancedBufferGeometry(),s=new THREE.SphereGeometry(1,seg,seg/2);g.index=s.index;g.attributes.position=s.attributes.position;
  const P=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4),L=new THREE.InstancedBufferAttribute(new Float32Array(n*2),2);g.setAttribute('ip',P);g.setAttribute('il',L);
  const m=new THREE.ShaderMaterial({uniforms:{dim:{value:1},red:{value:0}},vertexShader:`attribute vec4 ip;attribute vec2 il;varying vec3 vN,vV;varying vec2 l;void main(){vec4 w=modelMatrix*vec4(position*ip.w+ip.xyz,1.);vN=normalize(mat3(modelMatrix)*position);vV=cameraPosition-w.xyz;l=il;gl_Position=projectionMatrix*viewMatrix*w;}`,
  fragmentShader:`varying vec3 vN,vV;varying vec2 l;uniform float dim,red;void main(){vec3 n=normalize(vN),v=normalize(vV);float d=max(dot(n,v),0.);float f=pow(1.-d,3.);vec3 r=reflect(-v,n);
   float sky=smoothstep(-.2,1.,r.y);vec3 c=vec3(.006,.010,.020)+f*mix(vec3(.05,.10,.22),vec3(.30,.45,.75),sky);
   c+=vec3(.9,1.,1.2)*(smoothstep(.93,.985,dot(r,normalize(vec3(-.5,.75,.45))))*.9+smoothstep(.96,.99,dot(r,normalize(vec3(.8,.25,.5))))*.25);
   vec3 rf=refract(-v,n,.75);float cd=length(cross(v,n));float core=exp(-cd*cd*7.);float body=pow(d,1.5);
   c+=vec3(.05,.09,.17)*core*.55*(1.-l.x);
   c+=l.x*(vec3(1.,.42,.07)*body*.55+vec3(1.,.62,.20)*core*2.3+vec3(1.,.5,.12)*f*.5);
   c+=l.y*vec3(1.,.06,.04)*(core*2.+f*1.4+.15);
   gl_FragColor=vec4(c*dim,1.);}`});
  const o=new THREE.Mesh(g,m);o.frustumCulled=false;g.instanceCount=n;o.set=(i,x,y,z,r,l,k=0)=>{P.setXYZW(i,x,y,z,r);L.setXY(i,l,k)};o.done=c=>{P.needsUpdate=L.needsUpdate=true;if(c!=null)g.instanceCount=c};return o}
// light packets: a ribbon following a real wave, crests set by the phase of the light itself
export function Packs(n,N=150){
  const g=new THREE.InstancedBufferGeometry(),v=[],ix=[];for(let i=0;i<=N;i++){v.push(i/N*2-1,-1,0,i/N*2-1,1,0);if(i<N){const k=i*2;ix.push(k,k+1,k+2,k+1,k+3,k+2)}}
  g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.setIndex(ix);const A=k=>new THREE.InstancedBufferAttribute(new Float32Array(n*k),k),P=A(4),D=A(4),C=A(4);g.setAttribute('ip',P);g.setAttribute('id',D);g.setAttribute('ic',C);
  // ip: centre, half length; id: direction, amplitude; ic: colour, phase
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:2,uniforms:{th:{value:.03},k:{value:14},px:{value:1}},vertexShader:`attribute vec4 ip,id,ic;uniform float th,k;varying float s,e;varying vec3 c;void main(){vec3 d=normalize(id.xyz);vec3 v=normalize(cameraPosition-ip.xyz);vec3 u=normalize(cross(v,d));float x=position.x;float L=ip.w;float en=exp(-x*x*4.5);float w=en*id.w*cos(k*x*L+ic.w);float dw=id.w*(-9.*x/L*en*cos(k*x*L+ic.w)-k*en*sin(k*x*L+ic.w));
    vec3 p=ip.xyz+d*x*L+u*w;vec3 t=normalize(d+u*dw);vec3 q=normalize(cross(v,t));float W=th*(.35+.65*en);p+=q*position.y*W;s=position.y;e=en;c=ic.xyz;gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(p,1.);}`,
  fragmentShader:`varying float s,e;varying vec3 c;void main(){float g=exp(-s*s*5.);float h=exp(-s*s*40.);float a=smoothstep(.01,.25,e);gl_FragColor=vec4((c*g*1.5+(c*.5+vec3(.45)*max(c.r,max(c.g,c.b)))*h*1.6)*a,1.);}`});
  const o=new THREE.Mesh(g,m);o.frustumCulled=false;o.renderOrder=5;o.set=(i,p,d,L,a,c,ph,b=1)=>{P.setXYZW(i,p[0],p[1],p[2],L);D.setXYZW(i,d[0],d[1],d[2],a);C.setXYZW(i,c[0]*b,c[1]*b,c[2]*b,ph)};o.done=c=>{P.needsUpdate=D.needsUpdate=C.needsUpdate=true;g.instanceCount=c};return o}
export function Glow(n){ // soft round lights
  const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);const P=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4),C=new THREE.InstancedBufferAttribute(new Float32Array(n*3),3);g.setAttribute('ip',P);g.setAttribute('ic',C);
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{hard:{value:4}},vertexShader:`attribute vec4 ip;attribute vec3 ic;varying vec2 q;varying vec3 c;void main(){q=position.xy;c=ic;vec4 v=viewMatrix*modelMatrix*vec4(ip.xyz,1.);v.xy+=q*ip.w;gl_Position=projectionMatrix*v;}`,fragmentShader:`uniform float hard;varying vec2 q;varying vec3 c;void main(){float r=dot(q,q);if(r>1.)discard;gl_FragColor=vec4(c*exp(-r*hard)*(1.-r),1.);}`});
  const o=new THREE.Mesh(g,m);o.frustumCulled=false;o.renderOrder=6;o.set=(i,x,y,z,r,c,b=1)=>{P.setXYZW(i,x,y,z,r);C.setXYZ(i,c[0]*b,c[1]*b,c[2]*b)};o.done=c=>{P.needsUpdate=C.needsUpdate=true;g.instanceCount=c};return o}
export function Back(){const m=new THREE.Mesh(new THREE.SphereGeometry(400,24,16),new THREE.ShaderMaterial({side:1,depthWrite:false,uniforms:{t:{value:0},a:{value:new THREE.Color(.012,.018,.036)},b:{value:new THREE.Color(.001,.0015,.004)}},vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);}`,fragmentShader:NOI+`varying vec3 d;uniform vec3 a,b;uniform float t;void main(){vec3 n=normalize(d);float k=exp(-n.y*n.y*5.);float q=ns(n.xy*3.+n.z*2.+t*.02)*.6+ns(n.xz*7.-t*.02)*.4;gl_FragColor=vec4(mix(b,a,k*(.45+.8*q)),1.);}`}));m.frustumCulled=false;m.renderOrder=-10;return m}
