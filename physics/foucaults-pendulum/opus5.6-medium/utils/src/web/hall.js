import * as THREE from 'three';import {V,cl,sm,mix,NOI} from './kit.js';
export const L=67,AMP=3,TP=16.423,W0=2*Math.PI/TP,RBALL=.085,Z0=.585,HOOK=Z0+L,PLAT=.35;
export const bob=(r,a)=>V(r*Math.cos(a),r*Math.sin(a),HOOK-Math.sqrt(L*L-r*r));
const SH=`uniform sampler2D shm;uniform mat4 shM;uniform vec3 sd,sc,bp;uniform float br,sb;
float lit(vec3 p,vec3 n,vec2 px){vec4 q=shM*vec4(p+n*.09,1.);vec3 c=q.xyz*.5+.5;if(c.x<0.||c.y<0.||c.x>1.||c.y>1.)return 1.;float a=fract(sin(dot(px,vec2(12.98,78.23)))*43758.5)*6.283,s=0.;for(int i=0;i<8;i++){float r=sqrt((float(i)+.5)/8.)*.00055;a+=2.39996;s+=step(c.z-.00028,texture2D(shm,c.xy+r*vec2(cos(a),sin(a))).r);}return s/8.;}
float sph(vec3 p){vec3 d=bp-p;float t=dot(d,sd);float h=length(d-sd*t);return t<0.?1.:smoothstep(br*(1.-.1)-.0047*t,br*(1.+.02)+.0047*t,h);}
float occ(vec3 p,vec3 n){vec3 d=bp-p;float l=length(d);return 1.-clamp(dot(n,d/l),0.,1.)*br*br/(l*l)*.95;}`;
const MARB=NOI+`
float ln(float x,float w){return 1.-smoothstep(w,w+.012,abs(x));}
vec3 marble(vec2 p,vec3 a,vec3 b,float s){float n=fbm(vec3(p*s,3.));float v=pow(1.-abs(2.*fbm(vec3(p*s*1.7+n*1.6,9.))-1.),7.);return mix(a,b,clamp(n*.65+v*.35,0.,1.));}
vec3 floorc(vec2 p,out float gl){float r=length(p),a=atan(p.y,p.x);vec3 W=marble(p,vec3(.63,.60,.54),vec3(.42,.40,.37),1.3),G=marble(p+9.,vec3(.24,.25,.26),vec3(.40,.41,.42),1.6),R=marble(p+4.,vec3(.42,.27,.17),vec3(.55,.40,.27),1.5);gl=1.;vec3 c;
 if(r<9.6){float s=abs(mod(a/6.2832*16.+.5,1.)-.5)*2.;float st=step(s,(1.-(r-4.2)/4.4)*.98);c=r<4.2?W:(r<8.6?mix(W,(mod(floor(a/6.2832*16.+.5),2.)<.5)?G:R,st*step(4.2,r)):W);c=mix(c,G,step(4.2,r)*step(r,4.5)+step(8.6,r)*step(r,8.85)+step(9.35,r));}
 else{vec2 q=p/1.5;vec2 f=abs(fract(q)-.5);float k=mod(floor(q.x)+floor(q.y),2.);c=mix(W,G,k);if(f.x+f.y<.26)c=mix(G,R,k);c*=1.-.45*max(ln(fract(q.x+.5)-.5,.004),ln(fract(q.y+.5)-.5,.004));}
 return c;}`;
export async function Hall(K,R){
 const S=new THREE.Scene();S.background=new THREE.Color(0,0,0);const J=await(await fetch('/m/hall.json')).json(),B=await(await fetch('/m/hall.bin')).arrayBuffer();
 const geo=new THREE.BufferGeometry(),n=J.n;geo.setAttribute('position',new THREE.BufferAttribute(new Float32Array(B,J.off[0],n*3),3));geo.setAttribute('normal',new THREE.BufferAttribute(new Int16Array(B,J.off[1],n*3),3,true));
 geo.setAttribute('sky',new THREE.Float16BufferAttribute(new Uint16Array(B,J.off[2],n*4),4));geo.setAttribute('ind',new THREE.Float16BufferAttribute(new Uint16Array(B,J.off[3],n*4),4));geo.setIndex(new THREE.BufferAttribute(new Uint32Array(B,J.off[4],J.f),1));
 geo.boundingSphere=new THREE.Sphere(V(0,0,30),60);
 const st=new THREE.WebGLRenderTarget(4096,4096,{depthTexture:new THREE.DepthTexture(4096,4096,THREE.UnsignedIntType)});st.depthTexture.format=THREE.DepthFormat;
 const U={shm:{value:st.depthTexture},shM:{value:new THREE.Matrix4()},sd:{value:V(0,-1,.5).normalize()},sc:{value:V(3,2.6,2)},gs:{value:V(1,1,1)},gi:{value:V(1,1,1)},gw:{value:V(2.2,2.5,2.9)},bp:{value:V(0,0,-99)},br:{value:RBALL},sb:{value:1},mr:{value:null},rs:{value:new THREE.Vector2(1920,1080)},mk:{value:0},uh:{value:0}};
 const mat=(id)=>new THREE.ShaderMaterial({uniforms:U,side:id==4||id==7?2:0,defines:{MID:id},vertexShader:`attribute vec4 sky,ind;varying vec3 p,n,a,b;void main(){p=(modelMatrix*vec4(position,1.)).xyz;n=normal;a=sky.rgb;b=ind.rgb;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader:SH+MARB+`varying vec3 p,n,a,b;uniform vec3 gs,gi,gw;uniform sampler2D mr;uniform vec2 rs;uniform float mk,uh;
  void main(){vec3 N=normalize(n);vec3 v=normalize(cameraPosition-p);if(uh>0.&&p.z>uh)discard;
  #if MID==5
   float y=clamp((p.z-4.)/40.,0.,1.);vec2 k=p.xy;gl_FragColor=vec4(gw*(.85+.15*y)*(.8+.2*max(dot(N,v),0.)),1.);return;
  #endif
   vec3 al;float gl=0.;vec3 M=N;float d=length(cameraPosition-p);
  #if MID==1
   al=floorc(p.xy,gl);
  #elif MID==3
   al=vec3(.62,.44,.17)*(.75+.5*fbm(p*7.));
  #elif MID==7
   al=vec3(.05,.045,.04);
  #elif MID==6
   vec3 q=p*vec3(.28,.28,.5);float f=fbm(q+fbm(q*2.)*1.4),g=fbm(q*2.3+7.);al=mix(vec3(.16,.13,.10),vec3(.52,.40,.27),smoothstep(.3,.7,f));al=mix(al,vec3(.22,.30,.40),smoothstep(.45,.75,g)*.75);al=mix(al,vec3(.78,.66,.46),smoothstep(.62,.8,fbm(q*4.+3.))*.7);if(p.z>45.)al=mix(al,vec3(.60,.55,.48),.45);
  #else
   float f=fbm(p*1.1),f2=fbm(p*9.);al=mix(vec3(.60,.53,.43),vec3(.75,.69,.59),f)*(.88+.22*f2);al*=1.-.18*smoothstep(.55,.8,fbm(p*vec3(1.4,1.4,.25)+5.));
   #if MID==0
   if(abs(N.z)<.3){float R0=length(p.xy);float u=(p.z>26.&&R0<13.)?atan(p.y,p.x)*10.8:dot(p.xy,normalize(vec2(-N.y,N.x)));float h=.62,r=floor(p.z/h);float x=u/1.3+.5*mod(r,2.);vec2 g=vec2(abs(fract(x+.5)-.5)*1.3,abs(fract(p.z/h+.5)-.5)*h);float w=max(.006,d*.0006);float j=1.-smoothstep(w*.5,w*1.8,min(g.x,g.y));al*=1.-.38*j*min(1.,.012/w*1.4);al*=.93+.14*h3(vec3(floor(x),r,2.));}
   #endif
   #if MID==2
   al=mix(al,vec3(.72,.66,.56),.35);
   #endif
  #endif
   vec3 e=a*gs+b*gi;e*=occ(p,N);float c=dot(N,sd);float mx=max(abs(p.x),abs(p.y));if((mx>35.2&&p.z>14.)||(mx>13.&&p.z>14.03&&p.z<15.1))c=0.;if(c>0.&&sb>0.)e+=sc*c*lit(p,N,gl_FragCoord.xy)*sph(p)*sb;
   vec3 o=al*e;
  #if MID==1
   float F=.035+.6*pow(1.-max(v.z,0.),5.);if(mk>0.){vec2 q=gl_FragCoord.xy/rs;q.x=1.-q.x;vec2 w=vec2(fbm(vec3(p.xy*2.5,1.))-.5,fbm(vec3(p.xy*2.5,5.))-.5)*.006;vec3 m=vec3(0.);for(int i=0;i<5;i++)m+=texture2D(mr,q+w+vec2(0.,(float(i)-2.)*.0035)).rgb*.2;o+=m*F*1.3*mk;}else o+=vec3(.7)*F*a*gs*.5;
  #endif
   gl_FragColor=vec4(o,1.);}`});
 const mats=[];J.groups.forEach(([m,s,c],i)=>{geo.addGroup(s,c,i);mats.push(mat(m))});const hall=new THREE.Mesh(geo,mats);hall.frustumCulled=false;const world=new THREE.Group();world.add(hall);S.add(world);
 // shadow of the building from the sun (no glass)
 const dm=new THREE.MeshBasicMaterial({side:2,colorWrite:false});const dms=J.groups.map(g=>{const m=dm.clone();m.visible=g[0]!=5;return m});const dg=geo.clone();dg.groups=geo.groups;const dmesh=new THREE.Mesh(geo,dms);dmesh.frustumCulled=false;const dsc=new THREE.Scene();dsc.add(dmesh);const sc=new THREE.OrthographicCamera(-52,52,52,-52,1,220);sc.up.set(0,0,1);let last='';
 // outer shell so that the sun comes only through the windows
 const sh=new THREE.Group();const wall=(g,x,y,z,rz=0)=>{const m=new THREE.Mesh(g,dm);m.position.set(x,y,z);m.rotation.z=rz;sh.add(m)};
 {const r=new THREE.Mesh(new THREE.PlaneGeometry(90,90),dm);const s=new THREE.Shape();s.absarc(0,0,60,0,7);const h=new THREE.Path();h.absarc(0,0,10.9,0,7);s.holes.push(h);const q=new THREE.Mesh(new THREE.ShapeGeometry(s,48),dm);q.position.z=25.4;sh.add(q)}
 {const t=new THREE.Mesh(new THREE.CircleGeometry(12,48),dm);t.position.z=68.5;sh.add(t);const c=new THREE.Mesh(new THREE.CylinderGeometry(9,11.2,27,48,1,true).rotateX(Math.PI/2),dm);c.position.z=55;sh.add(c);const d=new THREE.Mesh(new THREE.RingGeometry(10,13,48),dm);d.position.z=41;sh.add(d)}
 for(let k=0;k<4;k++)for(const g of[-1,1]){const a=k*Math.PI/2,m=new THREE.Mesh(new THREE.PlaneGeometry(26,26).rotateX(Math.PI/2),dm);const x=24.5,y=g*13.8;m.position.set(x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a),13);m.rotation.z=a;sh.add(m);const e=new THREE.Mesh(new THREE.PlaneGeometry(18,28).rotateX(Math.PI/2).rotateZ(Math.PI/2),dm);const yy=g*13.2;e.position.set(36.6*Math.cos(a)-yy*Math.sin(a),36.6*Math.sin(a)+yy*Math.cos(a),14);e.rotation.z=a;sh.add(e)}
 dsc.add(sh);
 const sun=(az,el,rgb=[1,.86,.66],I=3.2)=>{az*=Math.PI/180;el*=Math.PI/180;const d=U.sd.value.set(Math.sin(az)*Math.cos(el),Math.cos(az)*Math.cos(el),Math.sin(el));U.sc.value.set(...rgb).multiplyScalar(I);U.sb.value=el>.005?1:0;const key=az.toFixed(5)+el.toFixed(5);if(key==last||!U.sb.value)return;last=key;sc.position.copy(d).multiplyScalar(110).add(V(0,0,22));sc.lookAt(0,0,22);sc.updateMatrixWorld();const o=R.getRenderTarget();R.setRenderTarget(st);R.clear();R.render(dsc,sc);R.setRenderTarget(o);U.shM.value.multiplyMatrices(sc.projectionMatrix,sc.matrixWorldInverse)};
 // light in the dusty air: marched at low resolution against the same shadow map
 const pv=new THREE.WebGLRenderTarget(480,270,{depthTexture:new THREE.DepthTexture(480,270,THREE.UnsignedIntType)});const vt=new THREE.WebGLRenderTarget(480,270,{type:THREE.HalfFloatType});
 const VU={...U,dp:{value:pv.depthTexture},iv:{value:new THREE.Matrix4()},cp:{value:V(0,0,0)},den:{value:.012}};
 const vm=new THREE.ShaderMaterial({uniforms:VU,depthTest:false,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:NOI+`varying vec2 u;uniform sampler2D dp,shm;uniform mat4 iv,shM;uniform vec3 cp,sd,sc;uniform float den,sb;void main(){float z=texture2D(dp,u).r;vec4 q=iv*vec4(u*2.-1.,z*2.-1.,1.);vec3 e=q.xyz/q.w,d=e-cp;float l=min(length(d),70.);d=normalize(d);float j=fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))));float s=0.;const int N=56;float dt=l/float(N);for(int i=0;i<N;i++){vec3 p=cp+d*(float(i)+j)*dt;if(p.z>41.)continue;vec3 c=(shM*vec4(p,1.)).xyz*.5+.5;s+=step(c.z-.0006,texture2D(shm,c.xy).r)*(.6+.8*ns(p*.5));}float g=.5;float m=dot(d,sd);float ph=(1.-g*g)/pow(1.+g*g-2.*g*m,1.5);gl_FragColor=vec4(sc*s*dt*den*(.35+.65*ph)*sb,1.);}`});
 const bq=new THREE.Mesh(new THREE.PlaneGeometry(2,2),vm);bq.frustumCulled=false;const vs=new THREE.Scene();vs.add(bq);const blm=new THREE.ShaderMaterial({uniforms:{t:{value:vt.texture},d:{value:new THREE.Vector2(1/480,0)}},depthTest:false,vertexShader:vm.vertexShader,fragmentShader:'varying vec2 u;uniform sampler2D t;uniform vec2 d;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-4;i<=4;i++){float k=exp(-float(i*i)/7.);s+=texture2D(t,u+d*float(i)).rgb*k;w+=k;}gl_FragColor=vec4(s/w,1.);}'});const vt2=vt.clone();const oc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
 const fog=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:{t:{value:vt.texture}},transparent:true,depthTest:false,depthWrite:false,blending:THREE.AdditiveBlending,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 u;uniform sampler2D t;void main(){gl_FragColor=vec4(texture2D(t,u).rgb,1.);}'}));fog.frustumCulled=false;fog.renderOrder=50;S.add(fog);
 // mirror in the polished floor
 const mt=new THREE.WebGLRenderTarget(960,540,{type:THREE.HalfFloatType});const mc=new THREE.PerspectiveCamera();const vis=[];
 const prep=(cam,{shafts=.012,mirror=1}={})=>{cam.updateMatrixWorld();const o=R.getRenderTarget();fog.visible=false;U.mk.value=0;
  if(mirror){mc.copy(cam);const M=new THREE.Matrix4().makeScale(1,1,-1);mc.matrixAutoUpdate=false;mc.matrixWorld.multiplyMatrices(M,cam.matrixWorld).multiply(new THREE.Matrix4().makeScale(-1,1,1).multiply(new THREE.Matrix4().makeScale(1,1,1)));mc.matrixWorldInverse.copy(mc.matrixWorld).invert();mc.projectionMatrix.copy(cam.projectionMatrix);mc.projectionMatrixInverse.copy(cam.projectionMatrixInverse);mc.matrixWorldAutoUpdate=false;
   vis.forEach(m=>m.visible=false);const i=J.groups.findIndex(g=>g[0]==1);mats[i].visible=false;R.setRenderTarget(mt);R.clear();R.render(S,mc);mats[i].visible=true;vis.forEach(m=>m.visible=true);U.mr.value=mt.texture;U.mk.value=1}
  R.getDrawingBufferSize(U.rs.value);
  if(shafts&&U.sb.value){const ov=dsc.children.map(c=>c.visible);sh.visible=false;R.setRenderTarget(pv);R.clear();R.render(dsc,cam);sh.visible=true;VU.den.value=shafts;VU.cp.value.setFromMatrixPosition(cam.matrixWorld);VU.iv.value.multiplyMatrices(cam.matrixWorld,cam.projectionMatrixInverse);bq.material=vm;R.setRenderTarget(vt);R.render(vs,oc);bq.material=blm;blm.uniforms.t.value=vt.texture;blm.uniforms.d.value.set(1/480,0);R.setRenderTarget(vt2);R.render(vs,oc);blm.uniforms.t.value=vt2.texture;blm.uniforms.d.value.set(0,1/270);R.setRenderTarget(vt);R.render(vs,oc);fog.visible=true}
  R.setRenderTarget(o)};
 return{S,world,U,sun,prep,vis,hall,SH,MARB}}
