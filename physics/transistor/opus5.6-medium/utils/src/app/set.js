import {T,ss,lin,clamp,lerp,win,V,hash,rng,C,ctex,pixtex,fbm,noise,Streaks,Dots} from './kit.js';
export const BLUE=new T.Color(.16,.42,1),AMB=new T.Color(1,.55,.14);
export function mkEnv(A){const s=new T.Scene();const box=(x,y,z,w,h,c,k)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);s.add(m)};s.background=new T.Color(.014,.016,.022);box(-6,6,4,6,3,0xffd2a0,7);box(7,3,-4,3,6,0x7fa8ff,4);box(0,9,-1,8,2,0xfff0dd,4);box(5,2,7,3,3,0xffd0a0,2.5);box(-8,1,-5,1.4,6,0xaaccff,3);const f=new T.Mesh(new T.PlaneGeometry(40,40),new T.MeshBasicMaterial({color:0x0b0906}));f.rotation.x=-Math.PI/2;f.position.y=-3;s.add(f);return A.pm.fromScene(s,.03).texture}
export async function data(){const meta=await(await fetch('/d/meta.json')).json();for(const k in meta){const m=meta[k];m.p=new Int16Array(await(await fetch(`/d/${k}.p`)).arrayBuffer());m.h=new Int16Array(await(await fetch(`/d/${k}.h`)).arrayBuffer())}return meta}
export function kitS(env){
 const std=(c,r=.4,m=0,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,envMap:env,...o});
 const mesh=(g,m,x=0,y=0,z=0)=>{const q=new T.Mesh(g,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;return q};
 const lights=(s,k=1)=>{const l=new T.DirectionalLight(0xffdcb4,2.6*k);l.position.set(-6,9,6);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-13,right:13,top:9,bottom:-9,near:.5,far:40});l.shadow.radius=3;l.shadow.bias=-.0006;l.shadow.normalBias=.03;s.add(l,l.target);const b=new T.DirectionalLight(0x6f9cff,1.0*k);b.position.set(8,4,-7);s.add(b);s.add(new T.HemisphereLight(0x8aa4d8,0x1a120a,.35*k));return l};
 return{std,mesh,lights}}
const sandN=pixtex(256,256,(x,y)=>{const v=hash(Math.floor(x*256)+Math.floor(y*256)*256)*.55+hash(Math.floor(x*128)*7+Math.floor(y*128)*9001+3)*.45;const q=255*(.55+.45*v);return[q,q*.97,q*.92]},false);
// energy landscape: a slab whose top surface is the calculated energy of an electron at the silicon surface
export class Land{
 constructor(env,M,{gates=[[-2.5,2.5]],base=-3.1,wall=null,N}={}){this.M=M;this.W=M.W;this.X=M.X;this.g=new T.Group();this.base=base;this.gates=gates;this.wall=wall;const nx=M.nx,X=M.X,W=M.W;this.nx=nx;
  this.zs=wall?[-W,-wall[1]-.001,-wall[1],wall[1],wall[1]+.001,W]:[-W,W];const nz=this.zs.length;const nv=nx*nz+nx*2*2+nx*2+4*2;
  const pos=new Float32Array(nv*3),nor=new Float32Array(nv*3),uv=new Float32Array(nv*2),top=new Float32Array(nv);this.pos=pos;this.nor=nor;const idx=[];
  const xs=[...Array(nx).keys()].map(i=>-X+2*X*i/(nx-1));this.xs=xs;
  for(let k=0;k<nz-1;k++)for(let i=0;i<nx-1;i++){const a=k*nx+i,b=a+nx;idx.push(a,b,a+1,a+1,b,b+1)}
  let o=nx*nz;this.oF=o;for(let i=0;i<nx;i++)for(let k=0;k<2;k++){const j=o+i*2+k;pos[j*3]=xs[i];pos[j*3+2]=W;nor[j*3+2]=1;if(i<nx-1&&k==0)idx.push(j,j+1,j+2,j+2,j+1,j+3)}
  o+=nx*2;this.oB=o;for(let i=0;i<nx;i++)for(let k=0;k<2;k++){const j=o+i*2+k;pos[j*3]=xs[i];pos[j*3+2]=-W;nor[j*3+2]=-1;if(i<nx-1&&k==0)idx.push(j,j+2,j+1,j+2,j+3,j+1)}
  o+=nx*2;this.oE=o;for(let e=0;e<2;e++)for(let q=0;q<2;q++)for(let k=0;k<2;k++){const j=o+e*4+q*2+k;pos[j*3]=e?X:-X;pos[j*3+2]=q?W:-W;nor[j*3]=e?1:-1;if(q==0&&k==0){if(e)idx.push(j,j+2,j+1,j+2,j+3,j+1);else idx.push(j,j+1,j+2,j+2,j+1,j+3)}}
  for(let i=0;i<nx*nz;i++)top[i]=1;
  const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('normal',new T.BufferAttribute(nor,3));g.setAttribute('uv',new T.BufferAttribute(uv,2));g.setAttribute('atop',new T.BufferAttribute(top,1));g.setIndex(idx);this.geo=g;
  this.U={m:{value:1},lake:{value:1},gs:{value:gates.flat().concat([99,99,99,99]).slice(0,4)},sn:{value:sandN},dope:{value:1},wl:{value:wall?new T.Vector2(wall[0],wall[1]):new T.Vector2(-1,-1)}};
  const mt=new T.MeshStandardMaterial({color:0xffffff,roughness:.8,metalness:0,envMap:env,envMapIntensity:.55});mt.onBeforeCompile=s=>{Object.assign(s.uniforms,this.U);
   s.vertexShader='attribute float atop;varying vec3 vP;varying float vT;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvP=position;vT=atop;');
   s.fragmentShader='uniform float m,lake,dope,gs[4];uniform sampler2D sn;uniform vec2 wl;varying vec3 vP;varying float vT;float inS;\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
    float a=smoothstep(gs[0]-.12,gs[0]+.12,vP.x)*(1.-smoothstep(gs[1]-.12,gs[1]+.12,vP.x))+smoothstep(gs[2]-.12,gs[2]+.12,vP.x)*(1.-smoothstep(gs[3]-.12,gs[3]+.12,vP.x));
    vec2 q=vT>.5?vP.xz:vP.xy+vP.z*.3;vec3 n=texture2D(sn,q*.8).rgb*texture2D(sn,q*.31+.4).rgb*1.35;vec3 sand=vec3(.60,.37,.17)*n;vec3 lk=mix(vec3(.05,.055,.065),vec3(.016,.055,.16),lake)*(.85+.3*n.r);
    float dd=vT>.5?1.:1.-smoothstep(1.1,2.0,m>.5?0.:-vP.y);
    vec3 bulk=mix(vec3(.05,.052,.06),sand,dope*(vT>.5?1.:.55));inS=mix(1.,a,dope*0.+1.);diffuseColor.rgb=mix(lk,mix(vec3(.05,.055,.065)*(.85+.3*n.r),sand,dope),a);
    float hh=vP.y/.46;float fw=fwidth(hh)+1e-4;float ln=1.-smoothstep(0.,fw*1.4,abs(fract(hh+.5)-.5));if(vT>.5)diffuseColor.rgb*=1.-.35*ln*m*step(fw,.45);else{float lay=.86+.14*sin(vP.y*9.+1.3*sin(vP.x*.9)+n.r*2.);diffuseColor.rgb*=lay*mix(.06,.62,smoothstep(-3.6,1.6,vP.y));}
    if(abs(vP.x)<wl.x&&abs(vP.z)<wl.y+.002&&vT>.5)diffuseColor.rgb=vec3(.10,.11,.13);`).replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(.33,.92,inS);')};
  this.mat=mt;this.mesh=new T.Mesh(g,mt);this.mesh.frustumCulled=false;this.mesh.castShadow=this.mesh.receiveShadow=true;this.g.add(this.mesh);
  const eg=new T.SphereGeometry(1,12,9);this.em=new T.MeshStandardMaterial({color:0x3a78ff,roughness:.28,envMap:env,envMapIntensity:1.0,emissive:0x1c58ff,emissiveIntensity:.75});this.el=new T.InstancedMesh(eg,this.em,M.N);this.el.frustumCulled=false;this.el.castShadow=true;this.g.add(this.el);this.mx=new T.Matrix4()}
 h(f,l,x){const M=this.M,u=clamp((x+this.X)/(2*this.X))*(this.nx-1),i=Math.min(this.nx-2,Math.floor(u)),o=(f*M.lanes+l)*this.nx,w=u-i;return((1-w)*M.h[o+i]+w*M.h[o+i+1])/4000}
 set(t,m=1,sc=null,wallH=2.3){const M=this.M,ff=clamp((t-M.t0)*24,0,M.n-1),f=Math.round(ff);this.f=f;const{pos,nor,nx,xs,W}=this;this.U.m.value=m;const dx=xs[1]-xs[0];
  const put=(j,y)=>{pos[j*3+1]=y};const nz=this.zs.length;
  for(let i=0;i<nx;i++){for(let k=0;k<nz;k++){const l=M.lanes>1&&this.zs[k]<0?1:0,j=k*nx+i;pos[j*3]=xs[i];pos[j*3+2]=this.zs[k];let y=this.h(f,l,xs[i])*m;const s=(this.h(f,l,xs[i]+dx)-this.h(f,l,xs[i]-dx))*m/(2*dx),n=Math.hypot(1,s);if(this.wall&&(k==2||k==3)&&Math.abs(xs[i])<this.wall[0])y=Math.max(y,wallH);nor[j*3]=-s/n;nor[j*3+1]=1/n;nor[j*3+2]=0;put(j,y)}
   const yf=pos[((nz-1)*nx+i)*3+1],yb=pos[i*3+1];put(this.oF+i*2,yf);put(this.oF+i*2+1,this.base);put(this.oB+i*2,yb);put(this.oB+i*2+1,this.base)}
  for(let e=0;e<2;e++)for(let q=0;q<2;q++){const i=e?nx-1:0;put(this.oE+e*4+q*2,pos[((q?nz-1:0)*nx+i)*3+1]);put(this.oE+e*4+q*2+1,this.base)}
  const g=this.geo.attributes;g.position.needsUpdate=g.normal.needsUpdate=true;
  const o=f*M.N*2,r=.068;for(let i=0;i<M.N;i++){const x=M.p[o+i*2]/2000,z=M.p[o+i*2+1]/2000,l=M.lanes>1&&z<0?1:0;let s=r*(.85+.3*hash(i));if(sc)s*=sc(x,z,i);if(z>10)s=1e-6;this.mx.makeScale(s,s,s);this.mx.setPosition(x,this.h(f,l,x)*m+r*.95,clamp(z,-W+.07,W-.07));this.el.setMatrixAt(i,this.mx)}this.el.instanceMatrix.needsUpdate=true;return f}
}
const plusT=ctex(128,128,(g,w)=>{g.clearRect(0,0,w,w);g.strokeStyle='#fff';g.lineWidth=17;g.lineCap='round';g.beginPath();g.moveTo(64,24);g.lineTo(64,104);g.moveTo(24,64);g.lineTo(104,64);g.stroke()});
// glass sheet + metal plate; q=charge 0..1
export class Gate{
 constructor(env,w,W,{n=[4,3],op=1}={}){this.g=new T.Group();this.w=w;this.W=W;this.glass=new T.Mesh(new T.BoxGeometry(w+.25,.13,W*2+.25),new T.MeshStandardMaterial({color:0xbfe4ff,roughness:.05,metalness:0,envMap:env,envMapIntensity:1.6,transparent:true,opacity:.30,depthWrite:false}));this.glass.renderOrder=3;const ed=new T.LineSegments(new T.EdgesGeometry(this.glass.geometry),new T.LineBasicMaterial({color:0xbfe4ff,transparent:true,opacity:.5}));this.glass.add(ed);this.ed=ed;
  this.pm=new T.MeshStandardMaterial({color:0xd3d8e0,roughness:.38,metalness:.75,envMap:env,envMapIntensity:1.5,emissive:0xff7a18,emissiveIntensity:0});this.plate=new T.Mesh(new T.BoxGeometry(w,.24,W*2),this.pm);this.plate.castShadow=false;this.g.add(this.glass,this.plate);
  this.pl=[];const pg=new T.PlaneGeometry(.55,.55);for(let j=0;j<n[1];j++)for(let i=0;i<n[0];i++)for(const face of[0,1]){if(face&&j)continue;const m=new T.Mesh(pg,new T.MeshBasicMaterial({map:plusT,color:new T.Color(1,.62,.2).multiplyScalar(1.7),transparent:true,opacity:0,depthWrite:false}));const x=(i-(n[0]-1)/2)*w/n[0];if(face){m.scale.setScalar(.36);m.position.set(x,0,W+.012)}else{m.rotation.x=-Math.PI/2;m.position.set(x,.13,(j-(n[1]-1)/2)*2*W/n[1])}m.renderOrder=4;this.plate.add(m);this.pl.push([m,(i*7+j*5)%(n[0]*n[1])/(n[0]*n[1])])}
  this.st=new Streaks(260);this.g.add(this.st.mesh);this.op=op}
 set(q,yg,yp,surf,t,X0=0){this.glass.position.y=yg;this.plate.position.y=yp+.19;this.pm.emissiveIntensity=.10*q;for(const[m,k]of this.pl)m.material.opacity=ss(k*.85,k*.85+.15,q);
  this.st.begin();if(surf&&q>.01)for(let i=0;i<70;i++){const x=(hash(i*3+1)-.5)*this.w*.92,z=(hash(i*3+2)-.5)*this.W*1.9,y0=yg-.07,y1=surf(X0+x,z)+.05,u=(hash(i*3+5)+t*.35)%1;const L=y0-y1;if(L<.05)continue;const a=y1+L*u,b=Math.min(y0,a+L*.3);this.st.add(x,a,z,x,b,z,AMB,.5*q*Math.sin(u*3.14),.022,.1)}this.st.end()}
}
// a camera sheet for pre-rendered stills: small camera moves use the depth picture for parallax
export function plateMat(){return new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{b:{value:null},gl:{value:null},z:{value:null},hz:{value:0},off:{value:new T.Vector2()},ctr:{value:new T.Vector2(.5,.5)},zoom:{value:1},foc:{value:.2},gk:{value:new T.Vector3()},wipe:{value:1},bk:{value:1},scr:{value:null},hs:{value:0},Hm:{value:new T.Matrix3()},sk:{value:0},scr2:{value:null},mixs:{value:0},rot:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`uniform sampler2D b,gl,z,scr,scr2;uniform float hz,zoom,foc,wipe,bk,hs,sk,mixs,rot;uniform vec2 off,ctr;uniform vec3 gk;uniform mat3 Hm;varying vec2 u;
 void main(){vec2 d=(u-ctr)*vec2(16./9.,1.);float c=cos(rot),s=sin(rot);d=mat2(c,-s,s,c)*d;vec2 p=ctr+d*vec2(9./16.,1.)/zoom;vec2 q=p;if(hz>.5)for(int i=0;i<6;i++){float D=texture2D(z,q).r;q=p+off*(foc*D-1.);}
 vec3 col=texture2D(b,q).rgb*bk;vec3 g=texture2D(gl,q).rgb;g*=g;col=col*col;vec3 base=col;
 float w=smoothstep(q.x-.10,q.x+.02,wipe*1.12-.05);col+=g*gk*w;
 if(hs>.5){vec3 h=Hm*vec3(q,1.);vec2 t=h.xy/h.z;vec2 e=smoothstep(vec2(0.),vec2(.004,.008),t)*smoothstep(vec2(0.),vec2(.004,.008),1.-t);float m=e.x*e.y*smoothstep(.15,.45,dot(texture2D(gl,q).rgb,vec3(.33)));vec2 v=vec2(t.x,(t.y-.5)*(16./9.)*(67.5/143.5)+.5);vec3 S=mix(texture2D(scr,v).rgb,texture2D(scr2,v).rgb,mixs);col=mix(col,S*S*1.05+base*.5,m*sk);}
 gl_FragColor=vec4(sqrt(max(col,0.)),1.);}`})}
// homography from picture coords (4 corners) to the unit square
export function homog(p){const[a,b,c,d]=p,x0=a[0],y0=a[1],x1=b[0],y1=b[1],x2=c[0],y2=c[1],x3=d[0],y3=d[1];const dx1=x1-x2,dx2=x3-x2,sx=x0-x1+x2-x3,dy1=y1-y2,dy2=y3-y2,sy=y0-y1+y2-y3,D=dx1*dy2-dx2*dy1,g=(sx*dy2-dx2*sy)/D,h=(dx1*sy-sx*dy1)/D;return new T.Matrix3().set(x1-x0+g*x1,x3-x0+h*x3,x0,y1-y0+g*y1,y3-y0+h*y3,y0,g,h,1).invert()}
