import {THREE,clamp,lerp,ss,win,rng,AMB,CY,WH,RO,Glob,ADD,Lines,Beads,Dials,filmMat,metalMat,ENV} from './lib.js';
import {CR,crash,pendulum,xi,env as front,trace,LW} from './phys.js';
export function build(C,A){
const at=(id,f=0)=>C[id].s+f*((C[id].e??C[id].s)-C[id].s);
const V=THREE.Vector3,TAU=Math.PI*2;
function base(fov=35){const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(fov,16/9,.1,200);
  const dust=new THREE.BufferGeometry(),r=rng(7),n=260,p=new Float32Array(n*3),s=new Float32Array(n);for(let i=0;i<n;i++){p.set([(r()-.5)*26,(r()-.5)*15,(r()-.5)*20],i*3);s[i]=r()}
  dust.setAttribute('position',new THREE.BufferAttribute(p,3));dust.setAttribute('aR',new THREE.BufferAttribute(s,1));
  const D=new THREE.Points(dust,new THREE.ShaderMaterial({...ADD,uniforms:{...Glob},vertexShader:`attribute float aR;uniform float uT;uniform vec2 uRes;varying float vA;void main(){vec3 q=position+.5*sin(uT*.12+aR*40.+position.yzx);vec4 v=modelViewMatrix*vec4(q,1.);gl_Position=projectionMatrix*v;float d=-v.z;float c=abs(d-9.)*.5+1.2;gl_PointSize=min(c*(1.+aR)*uRes.y/1080.*2.,40.);vA=.10*(.4+aR)/(1.+c*c*.35)*smoothstep(1.,3.,d);}`,fragmentShader:`varying float vA;void main(){float r=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vec3(.55,.75,1.)*vA*smoothstep(1.,.5,r),1.);}`}));D.frustumCulled=false;sc.add(D);
  return{sc,cam}}
const look=(cam,x,y,z,a=0,b=0,c=0)=>{cam.position.set(x,y,z);cam.lookAt(a,b,c);cam.updateMatrixWorld()};
function makeBag(rf,det=22,tint){const g=new THREE.IcosahedronGeometry(1,det);const src=[];/* weld for smooth normals */const p=g.attributes.position,key={},idx=[],vs=[];for(let i=0;i<p.count;i++){const k=[p.getX(i),p.getY(i),p.getZ(i)].map(v=>v.toFixed(4)).join();if(!(k in key)){key[k]=vs.length/3;vs.push(p.getX(i),p.getY(i),p.getZ(i))}idx.push(key[k])}
  const G2=new THREE.BufferGeometry(),dir=new Float32Array(vs),P=new Float32Array(vs);G2.setAttribute('position',new THREE.BufferAttribute(P,3));G2.setIndex(idx);const m=filmMat(tint);const mesh=new THREE.Mesh(G2,m);mesh.frustumCulled=false;
  const R=(x,y,z,t)=>{const l=Math.hypot(x,y,z)||1;return rf(x/l,y/l,z/l,t)};
  return{mesh,mat:m,R,inside:(x,y,z,t,s=1)=>Math.hypot(x,y,z)-s*R(x,y,z,t),upd(t,s=1){for(let i=0;i<dir.length;i+=3){const r=s*rf(dir[i],dir[i+1],dir[i+2],t);P[i]=dir[i]*r;P[i+1]=dir[i+1]*r;P[i+2]=dir[i+2]*r}G2.attributes.position.needsUpdate=true;G2.computeVertexNormals()}}}
function makeFilm(R,hf,nr=26,na=72){const P=new Float32Array((nr+1)*na*3),ix=[];for(let i=0;i<nr;i++)for(let j=0;j<na;j++){const a=i*na+j,b=i*na+(j+1)%na,c=a+na,d=b+na;ix.push(a,c,b,b,c,d)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));g.setIndex(ix);const m=filmMat([.45,.75,1]);m.uniforms.uGrid.value=1/R;const mesh=new THREE.Mesh(g,m);mesh.frustumCulled=false;const grp=new THREE.Group();grp.add(mesh);
  const rim=new THREE.Mesh(new THREE.TorusGeometry(R,.045,14,120),metalMat({col:[1,.72,.35],e:.18}));rim.rotation.y=Math.PI/2;grp.add(rim);
  const h=(y,z,t)=>{const r=Math.hypot(y,z)/R;return r>=1?0:hf(r,Math.atan2(z,y),t)*(1-r*r)};
  return{grp,mat:m,rim,h,upd(t){for(let i=0;i<=nr;i++)for(let j=0;j<na;j++){const r=i/nr*R,a=j/na*TAU,y=r*Math.cos(a),z=r*Math.sin(a),k=(i*na+j)*3;P[k]=h(y,z,t);P[k+1]=y;P[k+2]=z}g.attributes.position.needsUpdate=true;g.computeVertexNormals();const n=g.attributes.normal.array;let a=[0,0,0];for(let j=0;j<na;j++)for(let c=0;c<3;c++)a[c]+=n[j*3+c];const q=Math.hypot(...a)||1;for(let j=0;j<na;j++)for(let c=0;c<3;c++)n[j*3+c]=a[c]/q}}}

/* ---------- snowflake ---------- */
const flake=(()=>{const S=base(30);const tex=A.flake;tex.anisotropy=8;tex.generateMipmaps=true;tex.minFilter=THREE.LinearMipmapLinearFilter;
  const u={uTex:{value:tex},uG:{value:2},uK:{value:1},uBack:{value:0}};
  const mesh=new THREE.Mesh(new THREE.PlaneGeometry(4.6,4.6),new THREE.ShaderMaterial({uniforms:u,transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,side:THREE.DoubleSide,
  vertexShader:`varying vec2 vU;varying vec3 vV,vX,vY,vZ,vW;void main(){vU=uv;vec4 p=modelMatrix*vec4(position,1.);vW=p.xyz;vV=normalize(cameraPosition-p.xyz);mat3 m=mat3(modelMatrix);vX=m[0];vY=m[1];vZ=m[2];gl_Position=projectionMatrix*viewMatrix*p;}`,
  fragmentShader:`uniform sampler2D uTex;uniform float uG,uK,uBack;varying vec2 vU;varying vec3 vV,vX,vY,vZ,vW;${ENV}
  void main(){vec3 s=texture2D(uTex,vU).rgb;float e=1.6/1536.;float a=smoothstep(.35,.65,s.r)*smoothstep(uG,uG-.03,s.b);if(a<.004)discard;
  vec2 g=vec2(texture2D(uTex,vU+vec2(e,0)).g-texture2D(uTex,vU-vec2(e,0)).g,texture2D(uTex,vU+vec2(0,e)).g-texture2D(uTex,vU-vec2(0,e)).g);
  vec3 n=normalize(-g.x*7.*vX-g.y*7.*vY+vZ);vec3 V=normalize(vV);float f=.06+.94*pow(1.-max(dot(n,V),0.),3.);
  vec3 rr=vec3(env(refract(-V,n,.74)).r,env(refract(-V,n,.76)).g,env(refract(-V,n,.79)).b);
  float edge=smoothstep(.75,.35,s.g);vec3 c=rr*vec3(.75,.9,1.)*.9+env(reflect(-V,n))*(.35+f)+vec3(.05,.115,.22)*(.35+s.g*.5)+vec3(.45,.75,1.)*edge*.22;
  float front=smoothstep(.05,0.,abs(s.b-uG))*step(uG,1.05);c+=vec3(.5,.8,1.)*front*1.6;
  c+=vec3(1.,.93,.8)*uBack*exp(-dot(vW.xy,vW.xy)*.35)*(1.2-s.g);
  float al=a*(.55+.35*s.g);gl_FragColor=vec4(c*a*uK,al*uK);}`}));S.sc.add(mesh);
  const mk=new Dials(2,1);S.sc.add(mk.mesh);
  S.update=t=>{const j3=at('j3');const end=t>200;let rot=0,g,mark=0,tilt=0,dist=9.6,mrot=0;
    const T1=at('a4')+.35,T2=T1+1.75;
    g=end?2:lerp(-.03,1.12,Math.pow(clamp((t-.15)/3.6),.8));
    if(!end){rot=t<6.4?0:Math.PI/3; if(t>at('a3',.75)){rot=ss(T1,T2,t)*Math.PI/3;mark=win(t,at('a3',.8),at('a4',.95),.4,.6);mrot=rot}
      tilt=ss(at('a5',-.05),at('a5',.35),t)*(1-ss(at('b1')-1.2,at('b1'),t));
      if(t>at('b1')-1){rot=0;for(let i=0;i<6;i++)rot+=ss(at('b1',.3)+i*.95,at('b1',.3)+i*.95+.6,t)*Math.PI/3}
      dist=10.6-.5*ss(0,11,t)+.4*ss(at('b1')-1,at('b1')+1,t)}
    else{dist=10.4-.5*ss(at('j1'),at('END'),t);if(t>j3+1.2){rot=Math.PI/3;mrot=rot;mark=ss(at('j4',1)+1.0,at('j4',1)+1.5,t)}tilt=(t<at('j2')+1)?.35*Math.sin((t-at('j1'))*.5+1):0;u.uBack.value=0}
    mesh.rotation.set(-.55*tilt,.6*tilt,rot,'YXZ');mesh.rotation.order='YXZ';u.uG.value=g;u.uBack.value=end?0:ss(at('a5',.7),at('a5',1),t)*0;
    const off=(!end&&t>at('b1')-.8)?-1.75:(end&&t<at('j2')+1?-2.0:0);
    look(S.cam,Math.sin(t*.12)*.0,0,dist,0,0,0);S.cam.setViewOffset(1920,1080,-off*170*1,0,1920,1080);
    const R=2.0, ang=Math.PI/3+mrot;
    mk.set(0,R*Math.cos(ang),R*Math.sin(ang),.05,.42,((t*.8)%1),[1,.45,.2],mark*1.5);
    mk.set(1,R*Math.cos(Math.PI/3),R*Math.sin(Math.PI/3),.04,.4,.99,[.5,.6,.8],mark*.5*(end?1:ss(T1,T1+.4,t)));mk.flush()};
  return S})();

/* ---------- ring ---------- */
const ring=(()=>{const S=base(30);const m=metalMat({col:[.55,.75,1],e:.05});const r=new THREE.Mesh(new THREE.TorusGeometry(1.75,.2,40,220),m);S.sc.add(r);const mk=new Dials(14,1);S.sc.add(mk.mesh);
  S.update=t=>{const a=at('b2',.33);const sp=ss(a,a+6,t)*9+ (t-a)*.4;look(S.cam,0,.0,9.6-.3*(t-a)*.3);r.rotation.set(0,0,sp);const al=win(t,a-.2,at('b2',.93),.5,1.0);
    for(let i=0;i<14;i++){const b=1.9+sp-i*.05*clamp((t-a)*.6);mk.set(i,1.75*Math.cos(b),1.75*Math.sin(b),.24,.62*(1-i*.045),.99,[1,.5,.2],al*(i?0.35*(1-i/14):1.4))}mk.flush();S.cam.setViewOffset(1920,1080,300,0,1920,1080)};return S})();

/* ---------- identical crashes ---------- */
const crashS=(()=>{const S=base(34);const sp=[[-4.1,1.2],[4.1,1.2],[0,-5.0]];const b=new Beads(12);const gl=new Dials(12,1);const L=new Lines(12,40,{w:.022,pulse:0,ap:.004});
  const fl=new THREE.Mesh(new THREE.PlaneGeometry(60,60),new THREE.ShaderMaterial({...ADD,uniforms:{uP:{value:[0,1,2].map(()=>new THREE.Vector4())},uB:{value:[0,1,2,3,4,5].map(()=>new THREE.Vector4())}},vertexShader:`varying vec3 vP;void main(){vec4 p=modelMatrix*vec4(position,1.);vP=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
   fragmentShader:`uniform vec4 uP[3];uniform vec4 uB[6];varying vec3 vP;void main(){vec2 q=vP.xz;vec2 g=abs(fract(q/1.1+.5)-.5)*1.1;vec2 w=fwidth(q)*1.1+.006;vec2 l=smoothstep(w,vec2(0.),g);float li=max(l.x,l.y);float a=.05*exp(-dot(q,q)*.004);for(int i=0;i<3;i++){float d=length(q-uP[i].xy);a+=uP[i].z*(.33*exp(-d*d*.16))+uP[i].w*.8*exp(-pow((d-uP[i].w*0.-(1.-uP[i].w)*4.)*1.6,2.));}
   vec3 c=vec3(.25,.55,1.)*li*a;for(int i=0;i<6;i++){float d=length(q-uB[i].xy);vec3 k=mod(float(i),2.)<.5?vec3(.28,.72,1.):vec3(1.,.5,.15);c+=k*uB[i].z*(exp(-d*d*3.)*.22+exp(-d*d*.7)*.05);}gl_FragColor=vec4(c*exp(-max(length(q)-9.,0.)*.25),1.);}`}));fl.rotation.x=-Math.PI/2;fl.position.y=-.36;S.sc.add(fl,b.mesh,gl.mesh,L.mesh);
  S.hits=[at('b4',.55),at('b5',.55),at('b6',.6)];S.all=at('b7',.62);
  S.update=t=>{const re=t>S.all-1.02;look(S.cam,Math.sin((t-46)*.1)*1.2,7.4,13.6-.1*(t-46),0,-.3,-.9);
    sp.forEach((p,i)=>{const h=re?S.all:S.hits[i];const tau=clamp(t-h,-1.55,3);const on=(re?ss(S.all-1.02,S.all-.72,t):ss(h-1.6,h-1.1,t)*(1-ss(S.all-1.32,S.all-1.03,t)))*(1-ss(1.5,2.3,tau));const T=tau,s2=crash(tau);const cA=CY.map(v=>v*on),cB=AMB.map(v=>v*on);const fl2=tau>0?Math.exp(-tau*2.2):0;
      b.set(i*2,p[0]+s2.A[0],0,p[1]+s2.A[1],on>.01?.36*on:.0001,cA,.15);b.set(i*2+1,p[0]+s2.B[0],0,p[1]+s2.B[1],on>.01?.36*on:.0001,cB,.15);
      fl.material.uniforms.uP.value[i].set(p[0],p[1],on,tau>0?Math.exp(-tau*1.6):0);
      fl.material.uniforms.uB.value[i*2].set(p[0]+s2.A[0],p[1]+s2.A[1],on,0);fl.material.uniforms.uB.value[i*2+1].set(p[0]+s2.B[0],p[1]+s2.B[1],on,0);
      gl.set(i,p[0]+.05,0.05,p[1]+.3,2.2,clamp(tau*1.2),[1,.85,.6],on*fl2*1.6);
      for(let j=0;j<40;j++){const q=crash(lerp(-1.55,Math.max(T,-1.55),j/39)),k=crash(lerp(0,Math.max(T,0),j/39));L.set(i*2,j,p[0]+q.A[0],-.3,p[1]+q.A[1]);L.color(i*2,j,CY,on*.55*(j/39));L.set(i*2+1,j,p[0]+k.B[0],-.3,p[1]+k.B[1]);L.color(i*2+1,j,AMB,on*(tau>0?.55:0)*(j/39))}});
    for(let i=6;i<12;i++){b.set(i,0,-50,0,.001,WH);gl.set(i,0,-50,0,.01,0,WH,0);for(let j=0;j<40;j++)L.set(i,j,0,-50,0)}
    L.u.uFoc.value=14;b.flush();gl.flush();L.flush()};
  S.screen=i=>{const v=new V(sp[i][0],-.36,sp[i][1]+2.1).project(S.cam);return[(v.x*.5+.5)*1920,(.5-v.y*.5)*1080]};return S})();

/* ---------- pendulum: energy ---------- */
const box=(col)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1,1,.3),metalMat({col,e:.45}));return m};
const pend=(()=>{const S=base(32);const b=new Beads(1),tr=new Dials(40,1);const L=new Lines(2,60,{w:.014,pulse:0,ap:.004});const k=box(CY.map(v=>v*.6)),p=box(AMB.map(v=>v*.6));S.sc.add(b.mesh,L.mesh,tr.mesh,k,p);
  const th0=.95,w=2.05;const fr=new Lines(1,60,{w:.012,pulse:0,ap:0});S.sc.add(fr.mesh);
  S.update=t=>{look(S.cam,0,.2,10.5,0,.0,0);const PT=at('c1')-.6,ps=pendulum(t-PT),th=ps.th,ke=ps.ke,pe=ps.pe;const l=3.1,ox=-2.35,oy=2.1;
    const px=ox+l*Math.sin(th),py=oy-l*Math.cos(th);b.set(0,px,py,0,.34,[.75,.85,1],.12);b.flush();
    for(let i=0;i<40;i++){const q=pendulum(t-PT-i*.02).th;tr.set(i,ox+l*Math.sin(q),oy-l*Math.cos(q),-.1,.6*(1-i/50),1,CY,.09*(1-i/40))}tr.flush();
    for(let j=0;j<60;j++){L.set(0,j,lerp(ox,px,j/59),lerp(oy,py,j/59),0);L.color(0,j,WH,.5);const a=lerp(-th0,th0,j/59);L.set(1,j,ox+l*Math.sin(a),oy-l*Math.cos(a),-.1);L.color(1,j,CY,.22)}L.u.uFoc.value=10.5;L.flush();
    const on=ss(at('c2',.0),at('c2',.35),t),H=3.2*on,x=2.9,y0=-1.6;k.scale.set(.75,Math.max(.001,H*ke),1);k.position.set(x,y0+H*ke/2,0);p.scale.set(.75,Math.max(.001,H*pe),1);p.position.set(x,y0+H*ke+H*pe/2,0);k.visible=p.visible=on>.01;
    for(let j=0;j<60;j++){const q=j/59*4;const c=[[0,0],[1,0],[1,1],[0,1],[0,0]],i=Math.min(3,Math.floor(q)),f=q-i;fr.set(0,j,x-.5+lerp(c[i][0],c[i+1][0],f),y0-.1+(3.4)*lerp(c[i][1],c[i+1][1],f),.2);fr.color(0,j,WH,.5*on)}fr.u.uFoc.value=10.5;fr.flush()};return S})();
/* ---------- momentum ---------- */
const mom=(()=>{const S=base(32);const b=new Beads(2),gl=new Dials(1,1);const L=new Lines(1,60,{w:.012,pulse:0,ap:0}),fr=new Lines(1,80,{w:.012,pulse:0,ap:0});const k=box(CY.map(v=>v*.6)),p=box(AMB.map(v=>v*.6));S.sc.add(b.mesh,L.mesh,gl.mesh,fr.mesh,k,p);S.hit=at('c3',.62);
  S.update=t=>{look(S.cam,0,.2,10.5,0,0,0);const u=t-S.hit,r1=.52,r2=.41;const v1=u<0?1.2:.6,v2=u<0?.3:1.5;const x1=-.6-r1+v1*u,x2=-.6+r2+v2*u;b.set(0,x1,1.1,0,r1,CY,.12);b.set(1,x2,1.1,0,r2,AMB,.12);b.flush();
    gl.set(0,-.6,1.05,.2,2.2,clamp(u*1.2),[1,.9,.7],u>0?1.4*Math.exp(-u*2.5):0);gl.flush();for(let j=0;j<60;j++){L.set(0,j,lerp(-6,6,j/59),.55,0);L.color(0,j,CY,.35*Math.sin(j/59*Math.PI))}L.u.uFoc.value=10.5;L.flush();
    const f=u<0?0:ss(0,.12,u);const p1=lerp(2.4,1.2,f)/2.7,p2=1-p1,W=6,x0=-3,y=-1.5;k.scale.set(W*p1,.7,1);k.position.set(x0+W*p1/2,y,0);p.scale.set(W*p2,.7,1);p.position.set(x0+W*p1+W*p2/2,y,0);
    for(let j=0;j<80;j++){const q=j/79*4,c=[[0,0],[1,0],[1,1],[0,1],[0,0]],i=Math.min(3,Math.floor(q)),g=q-i;fr.set(0,j,x0-.1+(W+.2)*lerp(c[i][0],c[i+1][0],g),y-.47+.94*lerp(c[i][1],c[i+1][1],g),.2);fr.color(0,j,WH,.5)}fr.u.uFoc.value=10.5;fr.flush()};return S})();

/* ---------- electrons, dials, bag ---------- */
const charges=(()=>{const S=base(34);const r=rng(11),pts=[];const ins=[[.2,.5,.3],[-.75,.1,.2],[.55,-.5,-.2],[-.3,-.75,.4],[.0,.05,-.7],[-.55,.75,-.3],[.9,.25,-.1]];ins.forEach(p=>pts.push(p));let guard=0;
  while(pts.length<46&&guard++<9999){const p=[(r()-.5)*15,(r()-.5)*8.4,(r()-.5)*6-1];if(Math.hypot(...p)<3.0||p[2]>2.2||(p[0]<-2.6&&Math.abs(p[1])<1.9)||(Math.abs(p[0])<2.6&&p[1]<-2.2))continue;if(pts.some(q=>Math.hypot(q[0]-p[0],q[1]-p[1],(q[2]-p[2])*.4)<1.15))continue;pts.push(p)}
  const N=pts.length,ph=pts.map(()=>r()*TAU);const b=new Beads(N),d=new Dials(N,0),gl=new Dials(2,1);
  const strT=[at('c6',.0),at('c6',.42)];
  const rf=(x,y,z,t)=>{const a=ss(at('c6')-.1,at('c6',.35),t)*(1-ss(at('c6',.38),at('c6',.6),t)),q=ss(at('c6',.4),at('c6',.62),t)*(1-ss(at('c7',.2),at('c7',.7),t));
    let k=1.55+.05*Math.sin(3*x+t*1.3)+.05*Math.sin(3.4*y-t*1.1+z*2)+.04*Math.sin(5*z+t);k+=a*(1.05*Math.pow(Math.abs(x*.94+y*.34),3)-.18+.12*Math.sin(5*x+t*2));k+=q*(.75*(1-y*y)*(.7+.3*Math.sin(3*Math.atan2(z,x)+t))-.32*y*y);return k};
  const bag=makeBag(rf,24);S.sc.add(b.mesh,d.mesh,bag.mesh,gl.mesh);S.count=7;const mover=pts.findIndex((p,i)=>i>=7&&p[0]>2.5&&p[0]<4.6&&Math.abs(p[1])<2.4&&p[2]>-2);const mv=mover<0?7:mover;const from=pts[mv].slice(),to=[1.0,-.1,.75];
  S.update=t=>{const o=(t-80)*.05;const z=lerp(14.5,9.4,ss(at('c4',.05),at('c5',.9),t))+ss(at('d1'),at('d2',.6),t)*7;look(S.cam,Math.sin(o)*z*.35,.6+Math.sin(o*.7)*.5,Math.cos(o)*z,0,0,0);
    const T=ss(at('c4',.38),at('c4',.68),t)*TAU*1.25;const da=win(t,at('c4',.1),at('c5',.7),.9,1.0);const bagK=win(t,at('c5',.5),at('d1',.5),1.1,1.2);const bs=.15+.85*ss(at('c5',.5),at('c5',1),t);
    bag.upd(t,bs);bag.mat.uniforms.uK.value=bagK*1.25;bag.mesh.visible=bagK>0;let c=0;const mvk=ss(at('c7',.0),at('c7',.95),t);let cross=0;
    for(let i=0;i<N;i++){let p=pts[i];if(i==mv)p=[0,1,2].map(j=>lerp(from[j],to[j],mvk));if(i<7){const e=lerp(1.9,1,ss(at('c4',.85),at('c5',.75),t));p=p.map(v=>v*e)}const w=.05;const q=[p[0]+w*Math.sin(t*.9+i),p[1]+w*Math.cos(t*.8+i*2),p[2]+w*Math.sin(t*.7+i*3)];const inn=bag.inside(...q,t,bs)<0;if(inn)c++;const f=(i<7||(i==mv&&inn))?bagK:0;
      const fi=(i==mv)?mvk*(1-mvk)*3:0;b.set(i,...q,.2,AMB.map(v=>v*lerp(1,i<7||i==mv?1:.35,bagK*(1))),.12+f*.25+fi*.4);d.set(i,...q,.44,ph[i]+T,[1,.72,.4],da*.8);if(i==mv){const g=Math.abs(bag.inside(...q,t,bs));gl.set(0,...q,1.7,clamp(1-g*1.5),[1,.8,.5],mvk>.02&&mvk<.98?Math.exp(-g*g*22)*.8:0)}}
    gl.set(1,0,-50,0,.1,0,WH,0);S.count=c;b.flush();d.flush();gl.flush()};return S})();

/* ---------- magnet ---------- */
const magnet=(()=>{const S=base(34);const M=A.mag,nl=M.frames[0].length,az=9,m=128;const L=new Lines(nl*az*2,m,{w:.016,freq:3,speed:.22,ap:.006,pulse:1.1,far:26});S.sc.add(L.mesh);
  const cyl=[];for(let i=0;i<4;i++){const c=new THREE.Mesh(new THREE.CylinderGeometry(M.a,M.a,M.L/2,48),metalMat({col:i%2?[.85,.12,.12]:[.12,.3,.85],e:.12}));c.rotation.z=-Math.PI/2;cyl.push(c);S.sc.add(c)}const gl=new Dials(1,1);S.sc.add(gl.mesh);
  const B=[.12,.3,.85],R=[.85,.12,.12];
  S.update=t=>{const cut=ss(at('d4',.12),at('d4',.62),t),f=cut*(M.frames.length-1),i0=Math.floor(f),i1=Math.min(i0+1,M.frames.length-1),k=f-i0,g=cut*M.gmax,c=M.L/2+g/2;
    const o=.35+(t-104)*.035;const z=10.4-1.0*ss(at('d3'),at('d4'),t);look(S.cam,Math.sin(o)*z*.75,2.2,Math.cos(o)*z,0,0,0);
    const flip=ss(0,.12,cut);const X=[-c-M.L/4,-c+M.L/4,c-M.L/4,c+M.L/4];cyl.forEach((q,i)=>{q.position.x=X[i];const fin=i%2?R:B,ini=i<2?B:R;q.material.uniforms.uCol.value.set(...fin.map((v,j)=>lerp(ini[j],v,flip)))});
    L.u.uGrow.value=lerp(-.1,1.4,ss(at('d3',-.05),at('d3',.42),t));L.u.uFoc.value=z;
    for(let l=0;l<nl;l++)for(let s=0;s<2;s++){const a=M.frames[i0][l][s],b=M.frames[i1][l][s];for(let q=0;q<az;q++){const id=(l*az+q)*2+s,an=(q+(l%2)*.5+ l*.13)/az*TAU+.12,ca=Math.cos(an),sa=Math.sin(an);for(let j=0;j<m;j++){const x=lerp(a[j][0],b[j][0],k),r=lerp(a[j][1],b[j][1],k);L.set(id,j,x,r*ca,r*sa);const ins=r<M.a*1.03&&Math.abs(Math.abs(x)-c)<M.L/2;L.color(id,j,CY,(ins?.12:.42)*lerp(1,.5,l/nl))}}}
    L.flush();gl.set(0,0,0,0,2,clamp((t-at('d4',.12))),[1,.8,.5],t>at('d4',.1)?.55*Math.exp(-(t-at('d4',.1))*2.5):0);gl.flush()};return S})();

/* ---------- bundle: bag fails, hoop works ---------- */
const bundle=(()=>{const S=base(34);const r=rng(5);const near=[],Rr=1.5;const cand=[[.15,1.05],[-.85,.62],[.95,.3],[-.1,.05],[-1.0,-.42],[.62,-.78],[-.3,-1.08]];cand.forEach(p=>near.push(p));let guard=0;
  near.push([1.36,-.77]);while(near.length<92&&guard++<20000){const p=[(r()-.5)*9,(r()-.5)*11-1.5];if(Math.hypot(...p)<1.76)continue;if(near.some(q=>Math.hypot(q[0]-p[0],q[1]-p[1])<.74))continue;near.push(p)}
  const N=near.length,m=150;const L=new Lines(N,m,{w:.02,freq:2.2,speed:.16,ap:.012,pulse:.9});
  const M=7,xs=Array.from({length:m},(_,j)=>(j/(m-1)-.5)*17);xs[m>>1]=.0001;
  const bagc=[0,0,0];const rf=(x,y,z,t)=>1.62+.07*Math.sin(3*x+t*1.2)+.07*Math.sin(3*y-t+2*z)+.05*Math.sin(4*z+t*1.4);const bag=makeBag(rf,24);
  const bl=t=>{const a=at('e3',.05),b=at('e3',.52);return .9*ss(a,a+.9,t)*(1-ss(b-.1,b+.7,t))+.0};
  const film=makeFilm(Rr,(q,a,t)=>{const w=ss(at('e3',.44),at('e3',.6),t)*(1-.7*ss(at('e4'),at('e4',1),t));return 1.55*bl(t)+.035*Math.sin(t*2+q*4)+w*(.75*q*q*Math.sin(q*5-t*4)*Math.cos(2*a+t*1.2)+.3*Math.sin(t*2.6))});
  const gl=new Dials(60,1),dl=new Dials(7,0);S.sc.add(L.mesh,bag.mesh,film.grp,gl.mesh,dl.mesh);S.count=0;S.in=0;S.out=0;
  S.update=t=>{const hoop=ss(at('e2',.05),at('e2',.3),t);const o=lerp(.55,.95,ss(at('e2'),at('e3'),t))+.04*Math.sin(t*.4)-.25*ss(at('e5'),at('e5',1),t);const z=lerp(9.8,8.6,ss(at('e1'),at('e2'),t))+ss(at('e5',.3),at('e5',1),t)*.9;look(S.cam,Math.sin(o)*z*-.55-2.2,1.5+.3*Math.sin(t*.3),Math.cos(o*.8)*z,0,0,0);
    const bk=win(t,at('e1',-.02),at('e2',.12),.9,.8),bs=.2+.8*ss(at('e1',-.02),at('e1',.2),t);bag.upd(t,bs);bag.mat.uniforms.uK.value=bk*1.2;bag.mesh.visible=bk>0;
    film.grp.visible=hoop>0;film.upd(t);film.mat.uniforms.uK.value=ss(at('e2',.35),at('e2',.62),t)*(1.5+.8*ss(at('e3'),at('e3',.2),t)*(1-ss(at('e4'),at('e4',1),t)));film.rim.material.uniforms.uK.value=hoop;film.rim.scale.setScalar(lerp(1.5,1,hoop));
    const mvk=ss(at('e4',.15),at('e4',.95),t);const dk=win(t,at('e5',.5),at('e5',1.2),1,.6);let ng=0,cnt=0,ci=0,co=0;const gg=(p,s,a,c,al)=>{if(ng<60)gl.set(ng++,...p,s,a,c,al)};let rimflash=0;
    for(let i=0;i<N;i++){const sq=1-.09*mvk;let[y,zz]=near[i];y*=sq;zz*=sq;const hot=i<7||i==M;let pin=null;
      trace(y,zz,t,xs,(j,x,Y,Z)=>L.set(i,j,x,Y,Z));for(let j=0;j<m;j++){const x=xs[j];const e=ss(-8.4,-5,x)*(1-ss(5,8.4,x));const pre=clamp(bk+hoop);L.color(i,j,i==M?CY.map((v,c)=>lerp(v,[1,.6,.25][c],ss(at('e4'),at('e4',.2),t))):CY,e*lerp(.55,hot?(i==M?lerp(.3,.95,mvk):.95):.26,pre))}
      let prev=null,pf=null;
      for(let j=0;j<m;j++){const p=L.get(i,j);const f=bag.inside(...p,t,bs);if(bk>.02&&prev!==null&&f*prev<0){const k=prev/(prev-f),q=L.get(i,j-1).map((v,c)=>lerp(v,p[c],k));if(f<0){ci++;gg(q,.42,.99,[.35,.9,1],bk*1.2)}else{co++;gg(q,.42,.99,[1,.5,.2],bk*1.2)}}prev=f;
        const h=p[0]-film.h(p[1],p[2],t);if(hoop>.3&&pf!==null&&pf<0&&h>=0){const k=pf/(pf-h),q=L.get(i,j-1).map((v,c)=>lerp(v,p[c],k));const rr=Math.hypot(q[1],q[2]);if(rr<Rr){cnt++;gg(q,.5,.99,[.6,.95,1],ss(at('e2',.55)+ (i%8)*.12,at('e2',.55)+(i%8)*.12+.3,t)*1.3)}if(i==M){rimflash=Math.exp(-Math.pow((rr-Rr)*10,2))*ss(0,.35,mvk)*(1-ss(.8,1,mvk));gg([0,q[1],q[2]],1.3,.5,[1,.75,.4],rimflash*1.3)}}pf=h}
      }
    while(ng<60)gl.set(ng++,0,-90,0,.01,0,WH,0);
    film.rim.material.uniforms.uE.value=.18+rimflash*.9;
    for(let i=0;i<7;i++){const id=i;for(let j=0;j<1;j++){const p=L.get(3,20+Math.floor((i+.5)*110/7));dl.set(i,...p,.5,t*0+ss(at('e5',.55),at('e5',1.05),t)*TAU*1.25+.5,[.6,.9,1],dk)}}
    if(dk>0)for(let i=0;i<N;i++)for(let j=0;j<m;j++){const v=(i*m+j)*8;const s=i==3?lerp(1,1.6,dk):lerp(1,.4,dk);L.col[v+3]*=s;L.col[v+7]*=s}
    film.mat.uniforms.uK.value*=1-.6*dk;
    S.count=cnt;S.in=ci;S.out=co;L.u.uFoc.value=S.cam.position.length();L.flush();gl.flush();dl.flush()};return S})();

/* ---------- ladder: bag / hoop / thread ---------- */
function ladder(two){const S=base(32);const X=two?[-2.7,2.7]:[-4.1,0,3.9];const G=X.map(x=>{const g=new THREE.Group();g.position.x=x;S.sc.add(g);return g});
  const b=new Beads(9),bag=makeBag((x,y,z,t)=>1.22+.07*Math.sin(3*x+t*1.3)+.06*Math.sin(3.3*y-t*1.1+z),18);G[0].add(b.mesh,bag.mesh);
  const dp=[[.1,.45,.2],[-.5,.1,.1],[.45,-.35,.1],[-.2,-.5,.3],[.05,0,-.4],[1.75,.9,-.3],[-1.6,-.9,-.2],[1.6,-1.1,.1],[-1.5,1.2,-.4]];
  const L=new Lines(9,70,{w:.016,ap:.0,freq:1.4,speed:.2}),film=makeFilm(1.12,(q,a,t)=>.45*Math.sin(t*1.1)+.2*q*q*Math.sin(q*5-t*3)*Math.cos(2*a)),gl=new Dials(12,1);G[1].add(L.mesh,film.grp,gl.mesh);film.grp.rotation.y=0;G[1].rotation.y=-.75;
  const lp=[[.1,.6],[-.55,.3],[.5,-.1],[-.1,-.2],[-.4,-.65],[1.5,.3],[-1.5,-.2],[.2,-1.6],[-.3,1.6]];
  let sh=[],th,g3;if(!two){for(let i=0;i<4;i++){const g=new THREE.PlaneGeometry(2.3,2.3,30,30);const q=new THREE.Mesh(g,filmMat([.6,.5,1]));q.frustumCulled=false;q.material.uniforms.uGrid.value=-1;q.userData.b=g.attributes.position.array.slice();sh.push(q);G[2].add(q)}th=new Lines(1,60,{w:.022,ap:0,pulse:0});g3=new Dials(6,1);G[2].add(th.mesh,g3.mesh);G[2].rotation.y=.55}
  S.update=t=>{const on=two?[ss(at('j2',0)-.3,at('j2',.12),t),ss(at('j2',.45),at('j2',.6),t)]:[ss(at('f2')-.2,at('f2',.1),t),ss(at('f2',.13),at('f2',.26),t),ss(at('f2',.32),at('f2',.45),t)];S.on=on;
    look(S.cam,.5*Math.sin(t*.25),.35,two?11:12.7,0,-.12,0);G.forEach((g,i)=>g.visible=on[i]>.003);
    bag.upd(t);bag.mat.uniforms.uK.value=on[0]*1.3;dp.forEach((p,i)=>b.set(i,p[0]+.05*Math.sin(t+i),p[1]+.05*Math.cos(t*.9+i*2),p[2],.15*Math.max(on[0],.001),AMB.map(v=>v*(i<5?1:.4)),i<5?.35:0));b.flush();
    film.upd(t);film.mat.uniforms.uK.value=on[1]*1.3;film.rim.material.uniforms.uK.value=on[1];let n=0;lp.forEach((p,i)=>{let pf=null;for(let j=0;j<70;j++){const x=(j/69-.5)*4.4,y=p[0]+.07*Math.sin(x*1.5+i+t*.6),z=p[1]+.07*Math.cos(x*1.3+i*2+t*.5);L.set(i,j,x,y,z);L.color(i,j,CY,on[1]*ss(-2.2,-1.2,x)*(1-ss(1.2,2.2,x))*(i<5?.95:.35));const h=x-film.h(y,z,t);if(pf!==null&&pf<0&&h>=0&&Math.hypot(y,z)<1.12)gl.set(n++,x,y,z,.42,.99,[.6,.95,1],on[1]);pf=h}});while(n<12)gl.set(n++,0,-90,0,.01,0,WH,0);L.u.uFoc.value=12;L.flush();gl.flush();
    if(!two){sh.forEach((q,i)=>{const a=q.geometry.attributes.position,s=q.userData.b;const x0=(i-1.5)*.72;for(let k=0;k<s.length;k+=3){const y=s[k],z=s[k+1];a.array[k]=x0+.12*Math.sin(y*1.8+t+i)+.1*Math.cos(z*2-t*.8);a.array[k+1]=y;a.array[k+2]=z}a.needsUpdate=true;q.geometry.computeVertexNormals();q.material.uniforms.uK.value=on[2]*1.0;q.material.uniforms.uPh.value=i;g3.set(i,x0+.12*Math.sin(t+i)+.1*Math.cos(-t*.8),0,0,.42,.99,[.8,.8,1],on[2])});g3.set(4,-1.9,0,0,.3,1,[1,.7,.4],on[2]);g3.set(5,1.9,0,0,.3,1,[1,.7,.4],on[2]);for(let j=0;j<60;j++){th.set(0,j,lerp(-1.9,1.9,j/59),0,0);th.color(0,j,[1,.7,.35],on[2]*.9)}th.flush();g3.flush()}};
  S.xy=i=>{const v=new V(X[i],-1.75,0).project(S.cam);return[(v.x*.5+.5)*1920,(.5-v.y*.5)*1080]};return S}
const lad3=ladder(false),lad2=ladder(true);

/* ---------- compass needles ---------- */
const needles=(()=>{const S=base(38);const NM=A.needM,ND=A.need,nx=46,nz=30,N=nx*nz,g=new THREE.OctahedronGeometry(1,0);g.scale(.10,.07,.42);const ng=g.toNonIndexed();ng.computeVertexNormals();const a=new THREE.InstancedBufferAttribute(new Float32Array(N),1);ng.setAttribute('aE',a);const u={uK:{value:1}};
  const I=new THREE.InstancedMesh(ng,new THREE.ShaderMaterial({uniforms:u,vertexShader:`attribute float aE;varying float vE,vL,vD;varying vec3 vN,vV;void main(){vec4 p=modelMatrix*instanceMatrix*vec4(position,1.);vN=normalize(mat3(instanceMatrix)*normal);vV=normalize(cameraPosition-p.xyz);vL=position.z;vE=aE;vec4 v=viewMatrix*p;vD=-v.z;gl_Position=projectionMatrix*v;}`,
   fragmentShader:`uniform float uK;varying float vE,vL,vD;varying vec3 vN,vV;${ENV}void main(){vec3 n=normalize(vN);vec3 b=vL>0.?vec3(1.,.36,.1):vec3(.35,.5,.7);vec3 c=b*(.12+.55*max(dot(n,normalize(vec3(-.4,.8,.3))),0.))+env(reflect(-vV,n))*.35+(vL>0.?vec3(1.,.5,.15):vec3(.3,.6,1.))*vE*1.3;c*=exp(-max(vD-9.,0.)*.09);gl_FragColor=vec4(c*uK,1.);}`}),N);I.frustumCulled=false;S.sc.add(I);const r=rng(3),R=[],W=[];for(let i=0;i<N;i++){R.push(r()*TAU);W.push(.5+r()*1.2)}
  const q=new THREE.Quaternion(),Y=new V(0,1,0),M=new THREE.Matrix4(),P=new V(),s=new V(1,1,1);
  S.update=t=>{const al0=at('g2',.46),k=ss(at('g3',.0),at('g3',.2),t);const z=lerp(9.5,11,ss(at('g2'),at('g3'),t));look(S.cam,Math.sin((t-170)*.05)*4,lerp(3.6,4.6,ss(at('g2',.5),at('g3',.4),t)),z,0,-.6,-2);
    for(let i=0;i<N;i++){const x=(i%nx-nx/2+.5)*.82,zz=(Math.floor(i/nx)-nz*.72)*.82;const ff=clamp((t-NM.t0)*30,0,NM.F-1.001),f0=Math.floor(ff),fk=ff-f0;const th=lerp(ND[f0*N+i],ND[(f0+1)*N+i],fk);const dv=k?(th-1.9)-TAU*Math.round((th-1.9)/TAU):0;q.setFromAxisAngle(Y,th);P.set(x,-1.2,zz);M.compose(P,q,s);I.setMatrixAt(i,M);a.array[i]=.05+.9*Math.abs(dv)*k}
    I.instanceMatrix.needsUpdate=true;a.needsUpdate=true};return S})();

/* ---------- ripple = light ---------- */
const ripple=(()=>{const S=base(40);const N=135,m=170;const r=rng(9),P=[];let gd=0;while(P.length<N&&gd++<20000){const p=[(r()-.5)*15,(r()-.5)*9.5];if(P.some(q=>Math.hypot(q[0]-p[0],q[1]-p[1])<.5)||Math.hypot(p[0]-.2,p[1]-.5)<.75)continue;P.push(p)}const n=P.length;const L=new Lines(n,m,{w:.018,freq:3,speed:.12,ap:.02,pulse:.35,far:13});S.sc.add(L.mesh);S.glow=0;
  S.update=t=>{const w0=at('h1',.66),fl=ss(at('h2'),at('h3',.3),t);const calm=ss(at('h4')-1,at('h4')+1.5,t);const k=ss(at('h1',.55),at('h2',.2),t);
    look(S.cam,lerp(3.2,.2,k)+.15*Math.sin(t*.5),lerp(2.4,.5,k),lerp(7,9.6,k),lerp(-2.2,.2,k),lerp(0,.35,k),lerp(-3.5,-14,k));L.u.uFoc.value=lerp(8,9,k);
    const br=lerp(1,2.1,fl)*lerp(1,.42,calm);
    for(let i=0;i<n;i++)for(let j=0;j<m;j++){const z=9-j/(m-1)*42,T=t-w0;const x=P[i][0],y=P[i][1]+xi(z,T),en=front(z,T)*lerp(1,.6,calm),ph=LW.k*(z-LW.c*T);L.set(i,j,x,y,z);const g=Math.pow(.5+.5*Math.cos(ph),4)*en;L.color(i,j,[lerp(CY[0],1,g),lerp(CY[1],.93,g),lerp(CY[2],.8,g*.8)],(.5+1.5*g)*br*.62)}
    S.glow=win(t,at('h3',-.1),at('h4')+.3,.9,2.0);L.flush()};return S})();

/* ---------- superconductor ---------- */
const sup=(()=>{const S=base(34);const hex=[];const d=1.28;for(let q=-2;q<=2;q++)for(let r=-2;r<=2;r++)if(Math.abs(q+r)<=2)hex.push([d*(q+r/2),d*r*.866]);hex.sort((a,b)=>Math.hypot(...a)-Math.hypot(...b)||Math.atan2(a[1],a[0])-Math.atan2(b[1],b[0]));S.n=hex.length;
  const r=rng(21),per=7,N=hex.length*per,zs=A.sup.zs,nz=zs.length,m=2*nz-1,L=new Lines(N,m,{w:.013,freq:1.5,speed:.15,ap:.006,pulse:.6});const u={uK:{value:1},uCold:{value:0},uH:{value:hex.map(h=>new THREE.Vector4(h[0],h[1],0,0))},uT:Glob.uT};const slab=new THREE.Mesh(new THREE.BoxGeometry(7.2,.9,6.4),new THREE.ShaderMaterial({uniforms:u,transparent:true,depthWrite:false,vertexShader:`varying vec3 vN,vV,vP;void main(){vec4 p=modelMatrix*vec4(position,1.);vN=normal;vV=normalize(cameraPosition-p.xyz);vP=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
   fragmentShader:`uniform vec4 uH[19];uniform float uK,uCold,uT;varying vec3 vN,vV,vP;${ENV}void main(){vec3 n=normalize(vN);float br=0.;vec3 q=normalize(n+vec3(br,0.,br));vec3 base=mix(vec3(.20,.12,.08),vec3(.015,.045,.11),uCold);vec3 c=base*.55+env(reflect(-vV,q))*mix(vec3(.8,.6,.5),vec3(.4,.7,1.),uCold)*.22;
   if(n.y>.5)for(int i=0;i<19;i++){vec2 e=vP.xz-uH[i].xy;float d=length(e);float a=atan(e.y,e.x);float sw=.5+.5*cos(a*3.+d*7.-uT*5.);c+=vec3(.35,.75,1.)*uH[i].z*(exp(-d*d*28.)*1.3+.30*sw*exp(-pow((d-.3)*7.,2.)));c+=vec3(1.,.7,.3)*uH[i].w*(exp(-d*d*70.)*1.3+.6*smoothstep(.03,.0,abs(d-.42)));}
   vec3 b=abs(vP)/vec3(3.6,.45,3.2);float ed=max(max(min(b.x,b.y),min(b.y,b.z)),min(b.x,b.z));c+=vec3(.4,.65,1.)*smoothstep(.985,1.,ed)*.35;gl_FragColor=vec4(c*uK,.80*uK);}`}));slab.renderOrder=-1;S.sc.add(slab,L.mesh);S.count=0;
  S.update=t=>{const cold=ss(at('i1',.22),at('i1',.45),t),sq=ss(at('i1',.5),at('i1',.76),t);const o=.5+(t-218)*.03,top=ss(at('i1',.9),at('i2',.5),t);const z=11.5-1.2*top,el=lerp(.42,.95,top);look(S.cam,Math.sin(o)*z*Math.cos(el),Math.sin(el)*z,Math.cos(o)*z*Math.cos(el),0,lerp(.1,0,top),0);
    u.uCold.value=cold;const c0=at('i2',.35);let c=0;hex.forEach((h,i)=>{const s=c0+i*.095;const k=ss(s,s+.12,t);if(k>.5)c++;u.uH.value[i].z=sq;u.uH.value[i].w=k});S.count=c;
    const fr=A.sup.fr,fq=sq*(fr.length-1.001),f0=Math.floor(fq),fk=fq-f0;for(let i=0;i<N;i++)for(let j=0;j<m;j++){const jj=j<nz?j:m-1-j,y=j<nz?zs[jj]:-zs[jj],h=hex[(i/7)|0],p=fr[f0][jj][i%7],q=fr[f0+1][jj][i%7];L.set(i,j,h[0]+lerp(p[0],q[0],fk),y,h[1]+lerp(p[1],q[1],fk));L.color(i,j,CY,.42*lerp(1,.75,sq)*ss(-4.5,-2.5,y)*(1-ss(2.2,4.5,y))*(1-.35*top))}
    L.u.uFoc.value=z;L.flush()};return S})();

/* ---------- timeline ---------- */
const X=[ // scene, start, fade-in length
 [flake,0,0],[charges,at('a5',.27),.8,t=>t-at('a5',.27)+at('c5',.75)],[ripple,at('a5',.62),.8,t=>t-at('a5',.62)+at('h1',.92)],[flake,at('b1')-.8,.8],[ring,at('b2',.3),.7],[crashS,at('b3',.62),.9],[pend,at('c1')-.5,.8],[mom,at('c3')-.45,.6],[charges,at('c4')-.5,.8],
 [magnet,at('d2',.3),1],[bundle,at('e1')-.6,1],[lad3,at('f1',.42),.9],[needles,at('g1')-.5,.9],[ripple,at('h1')-.5,1],[sup,at('i1')-.6,1],[flake,at('j1')-.6,.9],[lad2,at('j2')-.6,.8],[flake,at('j2',1)+.15,.7]];
return{at,X,S:{flake,ring,crashS,pend,mom,charges,magnet,bundle,lad3,lad2,needles,ripple,sup}}}
