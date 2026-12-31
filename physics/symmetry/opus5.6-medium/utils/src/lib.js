import * as THREE from 'three';
export {THREE};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,k)=>a+(b-a)*k;
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*x*(x*(6*x-15)+10)};
export const win=(t,a,b,f=.5,g=f)=>ss(a,a+f,t)*(1-ss(b-g,b,t));
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const AMB=[1.0,.56,.18],CY=[.28,.72,1.0],WH=[.9,.95,1],RO=[1,.25,.3];
const G={uT:{value:0},uRes:{value:new THREE.Vector2(1920,1080)}}; export const Glob=G;
export const ADD={transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,blendEquation:THREE.AddEquation};

export class Lines{ // camera-facing glowing ribbons, positions rewritten each frame
  constructor(n,m,o={}){this.n=n;this.m=m;const V=n*m*2;this.P=new Float32Array(n*m*3);
    const g=this.g=new THREE.BufferGeometry();this.a={};
    for(const k of['position','aPrev','aNext'])g.setAttribute(k,this.a[k]=new THREE.BufferAttribute(new Float32Array(V*3),3).setUsage(THREE.DynamicDrawUsage));
    const S=new Float32Array(V*3);this.col=new Float32Array(V*4);const ix=[];
    for(let i=0;i<n;i++)for(let j=0;j<m;j++)for(let s=0;s<2;s++){const v=(i*m+j)*2+s;S.set([s*2-1,j/(m-1),(i*.61803)%1],v*3);if(s==0&&j<m-1)ix.push(v,v+1,v+2,v+1,v+3,v+2)}
    g.setAttribute('aS',new THREE.BufferAttribute(S,3));g.setAttribute('aC',this.cA=new THREE.BufferAttribute(this.col,4).setUsage(THREE.DynamicDrawUsage));g.setIndex(ix);
    this.u={...G,uW:{value:o.w||.02},uFoc:{value:o.focus||10},uAp:{value:o.ap??.012},uPulse:{value:o.pulse??1},uFreq:{value:o.freq||2},uSpeed:{value:o.speed||.25},uK:{value:1},uGrow:{value:2},uFar:{value:o.far||60}};
    this.mesh=new THREE.Mesh(g,new THREE.ShaderMaterial({...ADD,side:THREE.DoubleSide,uniforms:this.u,vertexShader:`
attribute vec3 aPrev,aNext,aS;attribute vec4 aC;uniform float uW,uFoc,uAp,uFar;uniform vec2 uRes;varying vec3 vS;varying vec4 vC;varying float vI;
void main(){vec4 v=modelViewMatrix*vec4(position,1.);vec4 a=modelViewMatrix*vec4(aPrev,1.),b=modelViewMatrix*vec4(aNext,1.);
vec3 T=b.xyz-a.xyz;vec3 N=cross(normalize(T+1e-6),normalize(v.xyz));float l=length(N);N/=max(l,.05);
float d=-v.z;float px=d*2./(projectionMatrix[1][1]*uRes.y);float coc=abs(d-uFoc)*uAp;float w=max(uW,px*1.3)+coc;
vI=(uW/w)*mix(1.,.45,smoothstep(0.,.3,coc))*exp(-d/uFar)*smoothstep(.3,1.6,d);vI=pow(vI,.8);
v.xyz+=N*aS.x*w*2.2;vS=aS;vC=aC;gl_Position=projectionMatrix*v;}`,fragmentShader:`
uniform float uT,uPulse,uFreq,uSpeed,uK,uGrow;varying vec3 vS;varying vec4 vC;varying float vI;
void main(){float x=vS.x*2.2;float g=exp(-x*x*2.2);float h=exp(-x*x*9.);float p=pow(.5+.5*cos(6.2832*(vS.y*uFreq-uT*uSpeed+vS.z)),10.);
float gr=smoothstep(uGrow,uGrow-.06,vS.y+vS.z*.25);
vec3 c=vC.rgb*g*.75+mix(vC.rgb,vec3(1.),.6)*h*(.45+1.8*p*uPulse);gl_FragColor=vec4(c*vI*vC.a*uK*gr,1.);}`}));this.mesh.frustumCulled=false}
  set(i,j,x,y,z){const k=(i*this.m+j)*3;this.P[k]=x;this.P[k+1]=y;this.P[k+2]=z}
  get(i,j){const k=(i*this.m+j)*3;return[this.P[k],this.P[k+1],this.P[k+2]]}
  color(i,j,c,a){const v=(i*this.m+j)*8;for(let s=0;s<8;s+=4){this.col[v+s]=c[0];this.col[v+s+1]=c[1];this.col[v+s+2]=c[2];this.col[v+s+3]=a}}
  colorAll(c,a){for(let i=0;i<this.n;i++)for(let j=0;j<this.m;j++)this.color(i,j,c,a)}
  flush(){const{n,m,P}=this,A=this.a.position.array,B=this.a.aPrev.array,D=this.a.aNext.array;
    for(let i=0;i<n;i++)for(let j=0;j<m;j++){const b=i*m,k=(b+j)*3,p=(b+Math.max(0,j-1))*3,q=(b+Math.min(m-1,j+1))*3;for(let s=0;s<2;s++){const o=k*2+s*3;for(let c=0;c<3;c++){A[o+c]=P[k+c];B[o+c]=P[p+c];D[o+c]=P[q+c]}}}
    for(const k in this.a)this.a[k].needsUpdate=true;this.cA.needsUpdate=true}
}
export class Beads{
  constructor(n){this.n=n;const g=new THREE.IcosahedronGeometry(1,6);this.c=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);g.setAttribute('aC',this.c);
    this.u={...G,uK:{value:1}};
    this.mesh=new THREE.InstancedMesh(g,new THREE.ShaderMaterial({uniforms:this.u,transparent:true,vertexShader:`attribute vec4 aC;varying vec4 vC;varying vec3 vN,vV;void main(){vec4 p=modelMatrix*instanceMatrix*vec4(position,1.);vN=normalize(mat3(modelMatrix)*mat3(instanceMatrix)*normal);vV=normalize(cameraPosition-p.xyz);vC=aC;gl_Position=projectionMatrix*viewMatrix*p;}`,
    fragmentShader:`varying vec4 vC;varying vec3 vN,vV;uniform float uK;void main(){vec3 n=normalize(vN);float f=pow(1.-max(dot(n,vV),0.),2.5);vec3 L=normalize(vec3(-.5,.8,.45));float d=.5+.5*dot(n,L);float s=pow(max(dot(reflect(-L,n),vV),0.),60.);float s2=pow(max(dot(reflect(-normalize(vec3(.8,-.1,.4)),n),vV),0.),18.);
vec3 c=vC.rgb*(.10+.75*d*d)+vC.rgb*f*1.1+vec3(1.)*s*1.6+vec3(.4,.6,1.)*s2*.25+vC.rgb*vC.a;gl_FragColor=vec4(c*uK,uK);}`}),n);this.mesh.frustumCulled=false;this.M=new THREE.Matrix4()}
  set(i,x,y,z,r,c,glow=0){this.M.makeScale(r,r,r).setPosition(x,y,z);this.mesh.setMatrixAt(i,this.M);this.c.setXYZW(i,...c,glow)}
  flush(){this.mesh.instanceMatrix.needsUpdate=true;this.c.needsUpdate=true}
}
export class Dials{ // billboard ring + hand + soft halo ; also used for glints (type 1)
  constructor(n,type=0){this.n=n;const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,1,-1,0,1,1,0,-1,1,0]),3));g.setIndex([0,1,2,0,2,3]);g.instanceCount=n;
    this.p=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);this.q=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);this.an=new THREE.InstancedBufferAttribute(new Float32Array(n),1);
    g.setAttribute('aP',this.p);g.setAttribute('aC',this.q);g.setAttribute('aA',this.an);this.u={...G,uK:{value:1}};
    this.mesh=new THREE.Mesh(g,new THREE.ShaderMaterial({...ADD,uniforms:this.u,depthTest:type==0,vertexShader:`attribute vec4 aP,aC;attribute float aA;varying vec2 vU;varying vec4 vC;varying float vA;void main(){vU=position.xy;vC=aC;vA=aA;vec4 v=modelViewMatrix*vec4(aP.xyz,1.);v.xy+=position.xy*aP.w;v.z+=.02;gl_Position=projectionMatrix*v;}`,
    fragmentShader:type==0?`varying vec2 vU;varying vec4 vC;varying float vA;uniform float uK;void main(){float r=length(vU);float w=fwidth(r)*1.2+.012;float ring=smoothstep(w*2.,0.,abs(r-.86));vec2 d=vec2(sin(vA),cos(vA));float al=dot(vU,d),pe=abs(vU.x*d.y-vU.y*d.x);float hand=smoothstep(.045+w,.02,pe)*step(.3,al)*step(al,.84);float dot_=smoothstep(.13,.07,length(vU-d*.86));
float tick=0.;float an=atan(vU.y,vU.x);tick=smoothstep(.10,.03,abs(fract(an/6.2832*12.+.5)-.5)/3.)*step(.74,r)*step(r,.84)*.35;
gl_FragColor=vec4((vC.rgb*(ring*.55+tick)+mix(vC.rgb,vec3(1.),.5)*(hand*1.3+dot_*1.8))*vC.a*uK,1.);}`:`varying vec2 vU;varying vec4 vC;varying float vA;uniform float uK;void main(){float r=length(vU);float c=exp(-r*r*40.)*2.5+exp(-r*r*7.)*.35;float rr=smoothstep(.05,0.,abs(r-.5-vA*.4))*.5*(1.-vA);gl_FragColor=vec4((mix(vC.rgb,vec3(1.),exp(-r*r*50.))*c+vC.rgb*rr)*vC.a*uK*smoothstep(1.,.7,r),1.);}`}));this.mesh.frustumCulled=false}
  set(i,x,y,z,s,a,c,al){this.p.setXYZW(i,x,y,z,s);this.an.setX(i,a);this.q.setXYZW(i,...c,al)}
  flush(){this.p.needsUpdate=this.q.needsUpdate=this.an.needsUpdate=true}
}
export function filmMat(tint=[.5,.8,1]){const u={...G,uK:{value:1},uTint:{value:new THREE.Vector3(...tint)},uPh:{value:0},uGrid:{value:0}};
  return new THREE.ShaderMaterial({...ADD,side:THREE.DoubleSide,uniforms:u,vertexShader:`varying vec3 vN,vV,vP;void main(){vec4 p=modelMatrix*vec4(position,1.);vN=normalize(mat3(modelMatrix)*normal);vV=normalize(cameraPosition-p.xyz);vP=position;gl_Position=projectionMatrix*viewMatrix*p;}`,
  fragmentShader:`uniform float uK,uT,uPh,uGrid;uniform vec3 uTint;varying vec3 vN,vV,vP;
void main(){vec3 n=normalize(vN);float c=abs(dot(n,vV));float f=pow(1.-c,3.);vec3 q=vP*1.3;for(int i=0;i<3;i++)q+=.45*sin(q.yzx*1.7+uT*.35+float(i)*2.+uPh);
float th=1.1+.5*q.x*.5+.4*vP.y;vec3 ir=.5+.5*cos(6.2832*(th*(.55+.45*c)*vec3(1.,1.22,1.5)+vec3(0.,.1,.25)));
vec3 R=reflect(-vV,n);float s=.7*pow(max(dot(R,normalize(vec3(-.5,.8,.4))),0.),60.)+.2*pow(max(dot(R,normalize(vec3(.7,.3,.5))),0.),14.)*.5;
vec3 col=mix(uTint,ir,.6)*(.045+.75*f)+vec3(1.,.97,.92)*s*.8;if(uGrid>0.){float r=length(vP.yz)*uGrid*6.;float a=atan(vP.z,vP.y)/6.2832*24.;float w=fwidth(r)*1.3;float g=smoothstep(w,0.,abs(fract(r+.5)-.5));float wa=min(fwidth(a),.4)*1.3;float ga=smoothstep(wa,0.,abs(fract(a+.5)-.5))*smoothstep(1.,2.5,r);col+=vec3(.45,.75,1.)*max(g,ga)*.13;}else if(uGrid<0.){vec2 q2=vP.yz/.46;vec2 w=fwidth(q2)*1.2;vec2 g=smoothstep(w,vec2(0.),abs(fract(q2+.5)-.5));vec2 ed=smoothstep(vec2(1.10),vec2(1.15),abs(vP.yz));col=col*.6+vec3(.6,.55,1.)*(max(g.x,g.y)*.14+max(ed.x,ed.y)*.7+.03);}
gl_FragColor=vec4(col*uK,1.);}`})}
export const ENV=`vec3 env(vec3 d){vec3 c=mix(vec3(.012,.02,.05),vec3(.06,.13,.26),smoothstep(-.6,1.,d.y));
c+=vec3(1.,1.02,1.1)*1.9*smoothstep(.72,.97,dot(d,normalize(vec3(-.55,.75,.5))));c+=vec3(1.,.55,.25)*.9*smoothstep(.75,1.,dot(d,normalize(vec3(.8,-.45,.35))));
c+=vec3(.3,.6,1.)*1.*smoothstep(.8,1.,dot(d,normalize(vec3(.7,.6,-.1))));c+=vec3(.5,.75,1.)*.8*smoothstep(.05,.0,abs(d.y-.15))*smoothstep(-.2,.6,d.z);return c;}`;
export function metalMat(o){const u={uCol:{value:new THREE.Vector3(...o.col)},uCol2:{value:new THREE.Vector3(...(o.col2||o.col))},uK:{value:1},uE:{value:o.e||0}};
  return new THREE.ShaderMaterial({uniforms:u,transparent:true,vertexShader:`varying vec3 vN,vV,vP;void main(){vec4 p=modelMatrix*vec4(position,1.);vN=normalize(mat3(modelMatrix)*normal);vV=normalize(cameraPosition-p.xyz);vP=position;gl_Position=projectionMatrix*viewMatrix*p;}`,
  fragmentShader:`uniform vec3 uCol,uCol2;uniform float uK,uE;varying vec3 vN,vV,vP;${ENV}void main(){vec3 n=normalize(vN);float f=pow(1.-max(dot(n,vV),0.),4.);vec3 c=uCol*(.25+env(n)*.6)+env(reflect(-vV,n))*mix(uCol,vec3(1.),.35+f*.6)*.75+uCol*uE;gl_FragColor=vec4(c*uK,uK);}`})}
