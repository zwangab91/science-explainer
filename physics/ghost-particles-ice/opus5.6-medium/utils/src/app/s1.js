import {T,V,ss,lin,lerp,win,clamp,rng,hash,fbm,noise,ctex,pixtex,Streaks,Dots} from './kit.js';
import * as A from './a.js';const {K,NU,BLUE,CR,GOLD,PALE,cam,look,SKY,Bg}=A;
export const GROUND=SKY+`uniform vec3 cp;uniform float lab;varying vec2 u;
void main(){vec3 d=ray(u);vec4 a=aur(d);vec3 hz=vec3(.016,.045,.05)*exp(-abs(d.y)*9.)+vec3(.004,.008,.018);vec3 c=hz+a.rgb*1.5;
 if(d.y<0.){float s=cp.y/-d.y;vec2 p=cp.xz+d.xz*s;float e=.05+s*.004;
  vec2 q=vec2(p.x*.55+p.y*.12,p.y*1.7-p.x*.3);
  #define HT(z) (fb((z)*.22)*1.1+n1((z)*vec2(.9,1.6))*.28+n1((z)*vec2(3.1,6.))*.09+n1((z)*vec2(11.,19.))*.025)
  float h0=HT(q);float hx=HT(q+vec2(e*2.,0.))-h0,hz2=HT(q+vec2(0.,e*2.))-h0;vec3 n=normalize(vec3(-hx/e*.35,1.,-hz2/e*.42));
  float l=max(0.,dot(n,normalize(vec3(-.55,.5,-.65))));float l2=max(0.,dot(n,normalize(vec3(.7,.35,-.4))));
  float sp=pow(n1(p*41.)*n1(p*23.+7.),9.)*60./(1.+s*.5)*smoothstep(1.5,9.,s);
  vec3 sn=vec3(.05,.21,.17)*(.18+.95*l*l)+vec3(.05,.07,.15)*(.35+.6*l2)+vec3(.5,.9,.8)*sp*.25;sn*=.75;
  vec2 lp=p-vec2(0.,-26.);sn+=vec3(1.,.5,.2)*lab*.55*exp(-dot(lp*vec2(.13,.10),lp*vec2(.13,.10))*1.1)*(.4+l+l2);
  c=mix(hz*1.7,sn,exp(-s*.0065));}
 gl_FragColor=vec4(c,1.);}`;
const STARF=SKY+'varying vec2 u;void main(){vec3 d=ray(u);gl_FragColor=vec4(stars(d),1.);}';
export function starQuad(){const U={nt:{value:A.NT},tm:{value:0},au:{value:0},ic:{value:new T.Matrix4()},iv:{value:new T.Matrix4()}};const m=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({uniforms:U,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,1.,1.);}',fragmentShader:STARF,depthTest:false,depthWrite:false,blending:T.AdditiveBlending}));m.frustumCulled=false;m.renderOrder=-90;m.up=c=>{c.updateProjectionMatrix();c.updateMatrixWorld();U.ic.value.copy(c.projectionMatrixInverse);U.iv.value.copy(c.matrixWorld)};return m}
// the IceCube Laboratory: raised building between two cable towers (simplified)
export function lab(){const g=new T.Group();const metal=pixtex(256,256,(u,v)=>{const r=.5+.5*Math.sin(u*160);const k=70+22*r+18*noise(u*30,v*8);return[k*.86,k*.95,k*1.06]});metal.repeat.set(3,1);const M=new T.MeshStandardMaterial({map:metal,roughness:.55,metalness:.35}),Dk=new T.MeshStandardMaterial({color:0x15181d,roughness:.8}),Sn=new T.MeshStandardMaterial({color:0xbfd4e6,roughness:1});
 const b=(w,h,d,x,y,z,m)=>{const q=new T.Mesh(new T.BoxGeometry(w,h,d),m);q.position.set(x,y,z);g.add(q);return q};
 b(15,6.2,9,0,6.3,0,M);b(15.4,.5,9.4,0,9.6,0,Dk);b(15.2,.4,9.2,0,3.0,0,Dk);b(13,.35,7,0,9.95,0,Sn);
 for(const s of[-1,1]){const c=new T.Mesh(new T.CylinderGeometry(2.1,2.1,12.6,40),M);c.position.set(s*9.4,6.3,0);g.add(c);const t=new T.Mesh(new T.CylinderGeometry(2.25,2.25,.4,40),Dk);t.position.set(s*9.4,12.7,0);g.add(t);const r=new T.Mesh(new T.CylinderGeometry(.05,.05,3.4),Dk);r.position.set(s*9.4,14.5,0);g.add(r)}
 for(const x of[-6,-2,2,6])for(const z of[-3.4,3.4])b(.5,3.2,.5,x,1.5,z,Dk);
 for(let i=0;i<12;i++)b(2,.12,.5,3.4+i*.42-2.5,2.9-i*.25,5.0+i*.0+.4,Dk);
 const win_=new T.MeshBasicMaterial({color:K(3.2,1.7,.65)});for(let i=0;i<4;i++)b(1.2,.9,.06,-5+i*2.3,7.2,4.53,win_);b(1.1,2.1,.06,4.9,4.3,4.53,new T.MeshBasicMaterial({color:K(1.6,.8,.3)}));
 const red=new T.MeshBasicMaterial({color:K(5,.25,.15)});for(const s of[-1,1]){const q=new T.Mesh(new T.SphereGeometry(.16,12,8),red);q.position.set(s*9.4,16.2,0);g.add(q)}
 const Dn=new T.MeshStandardMaterial({color:0x222a31});const dome=new T.Mesh(new T.SphereGeometry(1.1,24,16),Sn);dome.position.set(-3,10.9,0);g.add(dome);
 // flags along the route
 for(let i=0;i<9;i++){const x=(i%2?2.4:-2.4)+Math.sin(i)*.3,z=9+i*4.5;const p=new T.Mesh(new T.CylinderGeometry(.025,.025,1.9,6),Dk);p.position.set(x,.95,z);g.add(p);const f=new T.Mesh(new T.PlaneGeometry(.55,.34,6,1),new T.MeshStandardMaterial({color:i%2?0xb53a22:0x1f8a55,side:2}));f.position.set(x+.28,1.7,z);g.add(f);g.userData[i]=f}
 g.add(new T.HemisphereLight(0x4fd7a8,0x1a2a44,.75));const l=new T.DirectionalLight(0x7fffd0,.7);l.position.set(-20,30,25);g.add(l);const w=new T.PointLight(0xffa050,60,30);w.position.set(0,5,9);g.add(w);return g}
export async function build(X,want){const{api,L,t0,t1,at}=X,S=[];
 if(want('pole')){const sc=new T.Scene(),c=cam(42,.1,3000);const bg=new Bg(api,GROUND,{lab:{value:1}},.6),st=starQuad(),lb=lab();lb.position.set(0,-.2,-34);lb.rotation.y=.0;sc.add(bg.mesh,st,lb);const D=new Dots(700);sc.add(D.mesh);const E0=t0(1)-.55;
  S.push({n:'pole',t:0,fi:1.4,f(t,u,E){const k=ss(0,E,u),z=ss(E-1.5,E,u);const y=lerp(1.9,.05,Math.pow(z,1.6));const p=V(lerp(-13,-6.5,k),y,lerp(24,13,k)-z*5);look(c,p,V(lerp(-1,1.,k),lerp(13.5,8.5,ss(3,E,u))*(1-z)+(-3*z),-34),44);bg.draw(c,t+20);st.up(c);
   D.begin();for(let i=0;i<420;i++){const x=((hash(i*3)*40+t*(3+2*hash(i)))%40)-20+p.x,zz=p.z-1.5-hash(i*3+1)*24,yy=.05+hash(i*3+2)*.9*(1+.3*Math.sin(t*2+i));D.add(x,yy,zz,.03,K(.5,.9,.85),.35)}D.end();
   api.FX.bloom=.32;api.FX.thr=.75;api.FX.exp=1.15;api.FX.fade=1-ss(E-.28,E,u);
   api.FX.over=()=>{const a=win(t,t1(0)-.1,E0-.35,.9,.6);api.text('Ghost Particles',960,215,{s:128,f:'Fr',w:600,a,ls:-1});api.text('in Antarctic Ice',960,335,{s:76,f:'Fr',w:400,a,c:'#d8fff0'});api.text('IceCube Laboratory, South Pole',960,1010,{s:28,w:400,c:'rgba(255,255,255,.72)',a:win(u,2.2,6.4,.6,.6)})}
   return[sc,c]}})}
 // ---- down through the ice to one sensor. Units: metres.
 if(want('dive')||want('dom')){const sc=new T.Scene(),c=cam(46,.02,400);
  const bg=new Bg(api,N2_(`uniform float dep,fl;varying vec2 u;void main(){vec2 p=u-.5;float g=exp(-dep/26.);float g2=exp(-dep/230.);vec3 c=vec3(.55,.80,.98)*g*(.55+.5*fb(vec2(p.x*9.,p.y*5.+dep*.22)))+vec3(.02,.10,.22)*g2*(.75+.6*u.y)+vec3(.002,.006,.014);c+=fl*vec3(.02,.12,.42)*exp(-dot(p-vec2(-.42,-.1),p-vec2(-.42,-.1))*2.2);gl_FragColor=vec4(c,1.);}`),{dep:{value:0},fl:{value:0}},.4);sc.add(bg.mesh);
  const St=new Streaks(2600),D=new Dots(1500);sc.add(St.mesh,D.mesh);
  const Y=-1450;const dm=await dom(api);sc.add(dm.g);const cab=new T.Mesh(new T.CylinderGeometry(.023,.023,2000,14),new T.MeshStandardMaterial({color:0x5a6472,roughness:.38,metalness:.3}));cab.position.set(.23,-1000,-.02);sc.add(cab);
  const tS=t0(1)-.55,tE=t1(1)+.25,fl=at(1,.88);const yAt=t=>{const k=clamp((t-tS)/(tE-tS-.2));const e=k<.0?0:(k*k*(3-2*k));return Math.min(-.0,Y*(e)+.35*(1-e))};
  const flash=t=>{let s=0;for(const f of[fl,at(2,.05),at(3,.62)]){const d=t-f;if(d>0)s+=Math.exp(-d/.5)*ss(0,.06,d)}return s};
  const f=n=>(t,u,E)=>{const y=yAt(t),v=(yAt(t+.02)-yAt(t-.02))/.04,dep=Math.max(0,-y),F=flash(t);const q=ss(tE-1.6,tE+.6,t),k=lin(tE-1,t1(3)+.6,t);
   const p=V(lerp(-.25,lerp(-.62,.42,k),q),y+lerp(.0,-.13,q),lerp(1.6,lerp(1.18,1.02,k),q));look(c,p,V(lerp(.0,.03,q),p.y+lerp(-.25,.13,q),0),lerp(52,36,q));
   bg.U.dep.value=dep;bg.U.fl.value=F;bg.draw(null,t);
   dm.g.visible=dep>1380;dm.g.position.set(0,Y,0);dm.set(F,t);
   St.begin();D.begin();const ln=Math.min(9,Math.abs(v)*.022);const bub=1-ss(900,1350,dep);const vis=ss(.0,4,dep);
   for(let i=0;i<1000;i++){const R=7;const x=(hash(i*3)-.5)*2*R,z=-hash(i*3+1)*10+1.0;let yy=((hash(i*3+2)*2*R-y+1e5*2*R)%(2*R))-R+y;if(Math.hypot(x,z-1.6)<.55)continue;const a=(.55*bub+.05)*vis*(.35+.65*Math.exp(-dep/500))*(.4+hash(i));const s=.008+.022*hash(i+9)*hash(i+5);if(ln<.05)D.add(x,yy,z,s*2,PALE,a*1.2);else St.add(x,yy-ln/2,z,x,yy+ln/2,z,PALE,a*.55,s*.6,1)}
   // ghosts crossing, never touching
   if(t>t0(2)-.3)for(let i=0;i<110;i++){const T0=t0(2)-.2+i*.085,d=t-T0;if(d<0||d>1.3)continue;const dr=V(.55+.3*hash(i*5),.75,-.15+.3*hash(i*5+1)).normalize();const o=i%3==0?V(-.02+.16*(hash(i*7)-.5),Y+.0+.18*(hash(i*7+1)-.5),0):V((hash(i*7)-.5)*2.6,Y+(hash(i*7+1)-.5)*1.4,-.9+1.2*hash(i*7+2));const s=(d-.65)*5;St.add(o.x+dr.x*(s-.9),o.y+dr.y*(s-.9),o.z+dr.z*(s-.9),o.x+dr.x*s,o.y+dr.y*s,o.z+dr.z*s,NU,1.3,.0065,0)}
   St.end();D.end();api.FX.bloom=.4;api.FX.thr=.8;api.FX.exp=1.1;if(n=='dive')api.FX.fade=ss(0,.35,u);
   api.FX.over=()=>{const a=win(t,tS+.5,tE+.2,.4,.5);api.text(Math.round(dep).toLocaleString('en-US')+' m',1700,500,{s:84,f:'Fr',w:600,al:'right',a});api.text('below the snow',1700,566,{s:30,w:400,al:'right',a,c:'rgba(255,255,255,.75)'});api.text('one light sensor, 33 cm wide',1240,850,{s:32,w:400,c:'rgba(255,255,255,.8)',a:win(t,t0(2)+.9,t1(2)-.4,.5,.5)});api.note('Neutrinos can’t be seen. The streaks are drawn so you can follow them.',win(t,t0(2)+.4,t1(3)-.1,.5,.4))};return[sc,c]};
  S.push({n:'dive',t:tS,f:f('dive')});S.push({n:'dom',t:tE,fo:.45,f:f('dom')})}
 // ---- why ghosts: three messengers
 if(want('cosmos')){const sc=new T.Scene(),c=cam(38,.05,900);
  const SX=V(-9,1.4,-4),EX=V(9.2,-1.0,2),CX=V(.4,.25,-1);
  const bg=new Bg(api,SKY+`varying vec2 u;uniform vec2 sp;uniform float asp,pw;void main(){vec3 d=ray(u);vec2 q=(u-sp)*vec2(asp,1.);float r=length(q);vec3 c=vec3(.0018,.003,.007)+vec3(.02,.016,.045)*pow(fb(d.xy*4.+d.z*3.+5.),3.)*2.;
   float ca=cos(.42),sa=sin(.42);vec2 e=vec2(ca*q.x+sa*q.y,-sa*q.x+ca*q.y);float rr=length(vec2(e.x,e.y*3.4));float an=atan(e.y*3.4,e.x);
   c+=pw*vec3(1.,.55,.22)*(exp(-rr*16.)*1.7+exp(-rr*6.)*.22)*(.7+.6*n1(vec2(an*2.+20.-tm*1.2+1./(rr+.06),rr*34.)));c+=pw*vec3(1.,.93,.8)*exp(-r*70.)*5.;
   float j=exp(-pow(e.x/(.004+abs(e.y)*.055),2.))*exp(-abs(e.y)*5.5)*(.65+.6*n1(vec2(e.x*30.,abs(e.y)*22.-tm*3.)));c+=pw*vec3(.35,.55,1.3)*j*1.5*smoothstep(0.,.02,abs(e.y));gl_FragColor=vec4(c,1.);}`,{sp:{value:new T.Vector2(.2,.6)},asp:{value:16/9},pw:{value:1}},.6);const st=starQuad();st.material.fragmentShader=st.material.fragmentShader.replace('stars(d)','stars(vec3(d.x,abs(d.y)+.13,d.z))');sc.add(bg.mesh,st);
  const er=new T.Mesh(new T.SphereGeometry(1.25,96,64),new T.ShaderMaterial({uniforms:{m:{value:await A.tex('earth-blue-marble.jpg')},cl:{value:await A.tex('clouds.png')}},vertexShader:'varying vec2 u;varying vec3 n,w;void main(){u=uv;n=normalize(mat3(modelMatrix)*normal);vec4 q=modelMatrix*vec4(position,1.);w=normalize(cameraPosition-q.xyz);gl_Position=projectionMatrix*viewMatrix*q;}',fragmentShader:'uniform sampler2D m,cl;varying vec2 u;varying vec3 n,w;void main(){vec3 s=normalize(vec3(-.8,.45,.55));float l=dot(n,s);vec3 c=pow(texture2D(m,u).rgb,vec3(2.2));float k=texture2D(cl,u).a;c=mix(c,vec3(.85),k*.8);c*=max(0.,l)*1.5+.01;float f=pow(max(0.,1.-dot(n,w)),3.);c+=vec3(.12,.35,.9)*f*smoothstep(-.2,.6,l)*1.2;gl_FragColor=vec4(c,1.);}'}));er.position.copy(EX);er.rotation.set(-.5,2.3,.1);sc.add(er);
  // dark dust cloud, drawn as many soft sheets
  const cl=[];for(let i=0;i<16;i++){const m=new T.Mesh(new T.PlaneGeometry(6.2,5.6),new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{nt:{value:A.NT},s:{value:i*3.7},a:{value:0},tm:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:A.N2+'uniform float s,a,tm;varying vec2 u;void main(){vec2 p=u-.5;float n=fb(p*5.+s+tm*.03)+.5*fb(p*13.-s);float d=smoothstep(.52,1.05,n+.55-length(p)*1.75);vec3 c=mix(vec3(.02,.010,.008),vec3(.24,.105,.045),smoothstep(.45,1.1,n)*smoothstep(.55,-.4,p.x+.2));c+=vec3(.5,.2,.07)*smoothstep(.0,-.5,p.x)*d*(1.-d)*1.0;gl_FragColor=vec4(c,d*.42*a);}'}));m.position.set(CX.x+(hash(i)-.5)*1.7,CX.y+(hash(i+40)-.5)*1.2,CX.z-1.4+i*.19);m.renderOrder=2+i*.01;sc.add(m);cl.push(m)}
  const St=new Streaks(9000),D=new Dots(800);sc.add(St.mesh,D.mesh);St.mesh.renderOrder=4;D.mesh.renderOrder=5;
  // charged particles: exact turning in a frozen, tangled magnetic field (sum of random waves)
  const r=rng(77),M=[];for(let i=0;i<26;i++){const k=V(r()-.5,r()-.5,r()-.5).normalize(),q=V(r()-.5,r()-.5,r()-.5).cross(k).normalize();M.push([k.multiplyScalar(.35+1.5*r()),q,r()*6.28])}const B=p=>{const b=V(0,0,0);for(const[k,q,f]of M)b.addScaledVector(q,Math.cos(k.dot(p)+f));return b};
  const paths=[];for(let n=0;n<60;n++){let p=SX.clone(),v=V(1,(r()-.5)*1.5-.05,(r()-.5)*1.3).normalize();const P=[p.clone()];const g=.30+.25*r();for(let i=0;i<620;i++){const b=B(p),a=b.length()*g*.05;v.applyAxisAngle(b.normalize(),a).normalize();p=p.clone().addScaledVector(v,.05);P.push(p.clone())}paths.push(P)}
  // choose particles that happen to end on Earth: run them backwards from it (same law of motion, charge reversed)
  const hitP=[];for(let n=0;n<7;n++){let v=V(-.5-.3*r(),(r()-.4)*1.6,(r()-.3)*1.2).normalize(),p=EX.clone().addScaledVector(v,1.25);const P=[p.clone()];const g=.38;for(let i=0;i<560;i++){const b=B(p),a=-b.length()*g*.05;v.applyAxisAngle(b.normalize(),-a).normalize();p=p.clone().addScaledVector(v,.05);P.push(p.clone())}hitP.push(P.reverse())}
  const draw=(P,h,len,col,a,w)=>{const e=Math.min(P.length-1,h|0),s=Math.max(0,h-len|0);for(let i=s;i<e;i+=3){const j=Math.min(e,i+3);St.add(P[i].x,P[i].y,P[i].z,P[j].x,P[j].y,P[j].z,col,a*Math.pow((i-s)/len+.02,1.2),w,1)}if(h<P.length)D.add(P[e].x,P[e].y,P[e].z,w*6,col,a)};
  const s0=t0(4)-.4;S.push({n:'cosmos',t:s0,fi:.6,fo:.5,f(t,u,E){const k=ss(0,E,u);const z=ss(0,at(4,.75)-s0,u);look(c,V(lerp(-7.5,.6,z)+k*.8,lerp(2.2,1.6,z),lerp(8,19.5,z)-k*1.2),V(lerp(-8,.3,z),lerp(1.2,.05,z),lerp(-3,-1,z)),38);
    c.updateProjectionMatrix();c.updateMatrixWorld();const q=SX.clone().project(c);bg.U.sp.value.set(q.x*.5+.5,q.y*.5+.5);bg.draw(c,t);st.up(c);er.rotation.y=2.3+u*.012;
    const ph=t<t0(6)-.2?0:t<t0(7)-.1?1:2;const dustA=ss(t0(6)-.1,at(6,.45),t)*(1);cl.forEach(m=>{m.material.uniforms.a.value=dustA;m.material.uniforms.tm.value=t;m.visible=dustA>.01;m.quaternion.copy(c.quaternion)});
    St.begin();D.begin();const crA=1-ss(t0(6)-.3,t0(6)+.6,t)*.93;
    paths.forEach((P,i)=>{const T=s0+.3+(i%30)*.36+(i/30|0)*7;let d=t-T;if(d>0){d=d%11;draw(P,d*85,190,CR,.55*crA*(1-ss(6,7.2,d)),.022)}});
    hitP.forEach((P,i)=>{const T=t0(5)+.2+i*.62;const d=t-T;if(d>0)draw(P,Math.min(d*150,P.length+0),420,CR,1.15*crA,.03)});
    // apparent arrival directions: arrows back along the last stretch
    if(ph==0){const a=ss(at(5,.72),at(5,.82),t);if(a>0)hitP.forEach((P,i)=>{const n=P.length-1,b=P[n],v=P[n-14].clone().sub(b).normalize();for(let j=0;j<14;j++){const s=j*.32+.1;St.add(b.x+v.x*s,b.y+v.y*s,b.z+v.z*s,b.x+v.x*(s+.17),b.y+v.y*(s+.17),b.z+v.z*(s+.17),K(1,1,1),a*.75*(1-j/14),.022,1)}})}
    const dir=EX.clone().sub(SX),len=dir.length();dir.normalize();const side=V(0,1,0).cross(dir).normalize(),up=dir.clone().cross(side);
    if(ph>=1){const T=t0(6);for(let i=0;i<60;i++){const d=t-T-i*.09;if(d<0)continue;const o=side.clone().multiplyScalar((hash(i*3)-.5)*.9).addScaledVector(up,(hash(i*3+1)-.5)*.9);const stop=8.2+hash(i*3+2)*1.7;const s=Math.min(d*9,stop),b=Math.max(0,s-1.2);if(d*9>stop+1.2)continue;const e=SX.clone().addScaledVector(dir,s).addScaledVector(o,s/len),g=SX.clone().addScaledVector(dir,b).addScaledVector(o,b/len);St.add(g.x,g.y,g.z,e.x,e.y,e.z,GOLD,1.1*(1-ss(t0(7)+.5,t0(7)+2,t)),.026,0)}}
    if(ph==2){for(let i=0;i<220;i++){const T=t0(7)+.35+i*.045,d=t-T;if(d<0)continue;const o=side.clone().multiplyScalar((hash(i*3)-.5)*2.6).addScaledVector(up,(hash(i*3+1)-.5)*2.6);const s=d*11,b=Math.max(0,s-1.6);if(b>30)continue;const e=SX.clone().addScaledVector(dir,s).addScaledVector(o,Math.min(1.4,s/len)),g=SX.clone().addScaledVector(dir,b).addScaledVector(o,Math.min(1.4,b/len));St.add(g.x,g.y,g.z,e.x,e.y,e.z,NU,1.35,.036,0)}}
    St.end();D.end();api.FX.bloom=.5;api.FX.thr=.8;
    api.FX.over=()=>{const a=(x,y,s,col,al)=>api.text(s,x,y,{s:46,f:'Fr',w:600,c:col,a:al});a(960,930,'cosmic rays: charged, so they swerve','#ff9d84',win(t,at(5,.12),t1(5)+.1,.5,.4));a(960,930,'light: straight, but it can be blocked','#ffdc93',win(t,t0(6)+.2,t1(6)+.2,.4,.3));a(960,930,'neutrinos: straight through','#cdf7ff',win(t,at(7,.32),t1(7)+.3,.5,.4));api.note('Illustration, not to scale. Most neutrinos also cross the Earth.',win(t,at(7,.5),t1(7)+.3,.5,.4));api.note('Illustration, not to scale',win(t,at(4,.5),t1(6),.5,.4))};return[sc,c]}})}
 return S}
function N2_(s){return A.N2+'uniform float tm;'+s}
// one digital optical module, pointing down: glass ball, light-sensitive tube below, electronics above
async function dom(api){const g=new T.Group();const env=(()=>{const s=new T.Scene();s.background=K(.012,.02,.035);const q=(w,h,p,c)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:c,side:2}));m.position.copy(p);m.lookAt(0,0,0);s.add(m)};q(2,7,V(-6,1,2),K(1.2,2.6,4.6));q(1.2,6,V(5,2,4),K(1.0,1.5,2.2));q(5,2,V(0,7,0),K(1.6,2.4,3.4));q(6,.8,V(1,-6,3),K(.4,.8,1.6));return api.pm.fromScene(s,.03).texture})();
 const R=.165;const st=(c,r,m)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,envMap:env,envMapIntensity:2.4});
 // photomultiplier bulb (lathe): wide photocathode face down
 const pr=[];for(let i=0;i<=40;i++){const a=i/40*Math.PI*.62;pr.push(new T.Vector2(.127*Math.sin(a),-.055-.085*Math.cos(a)))}pr.push(new T.Vector2(.045,.012),new T.Vector2(.042,.06));const bulb=new T.Mesh(new T.LatheGeometry(pr,96),new T.MeshStandardMaterial({color:0xb5651d,roughness:.13,metalness:.82,envMap:env,envMapIntensity:4.2,side:2}));g.add(bulb);
 const gel=new T.Mesh(new T.SphereGeometry(R*.955,64,32,0,6.284,Math.PI*.53,Math.PI*.47),new T.MeshBasicMaterial({color:K(.06,.12,.2),transparent:true,opacity:.05,depthWrite:false}));g.add(gel);
 const pcb=new T.Mesh(new T.CylinderGeometry(.128,.128,.006,64),st(0x0b5a37,.5,.2));pcb.position.y=.062;g.add(pcb);const pc2=pcb.clone();pc2.scale.set(.86,1,.86);pc2.position.y=.092;g.add(pc2);const r=rng(4);for(let i=0;i<70;i++){const a=r()*6.283,q=.03+r()*.085;const b=new T.Mesh(new T.BoxGeometry(.008+r()*.018,.006+r()*.012,.008+r()*.014),st([0x15171a,0x8a8f96,0x1c1c20,0xc79b45][r()*4|0],.4,.5));b.position.set(q*Math.cos(a),(i%2?.070:.100),q*Math.sin(a));b.rotation.y=a;b.scale.multiplyScalar(i%2?1:.85);g.add(b)}
 const band=new T.Mesh(new T.TorusGeometry(R*1.012,.007,16,120),st(0x9aa2ab,.3,1));band.rotation.x=Math.PI/2;g.add(band);const bnd=new T.Mesh(new T.CylinderGeometry(R*1.012,R*1.012,.022,96,1,true),st(0x30343a,.4,.8));g.add(bnd);
 for(const a of[0,2.09,4.19]){const p=new T.CatmullRomCurve3([V(Math.cos(a)*R*1.03,0,Math.sin(a)*R*1.03),V(Math.cos(a)*R*.9,.17,Math.sin(a)*R*.9),V(.16,.42,-.01),V(.23,.55,-.02)]);g.add(new T.Mesh(new T.TubeGeometry(p,40,.0028,8),st(0xb9c0c8,.35,1)))}
 const gl=new T.Mesh(new T.SphereGeometry(R,96,64),new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{fl:{value:0}},vertexShader:'varying vec3 n,v,w;void main(){n=normalize(normalMatrix*normal);w=normal;vec4 q=modelViewMatrix*vec4(position,1.);v=normalize(-q.xyz);gl_Position=projectionMatrix*q;}',fragmentShader:`uniform float fl;varying vec3 n,v,w;float bx(vec2 p,vec2 c,vec2 s){vec2 d=smoothstep(s,s*.8,abs(p-c));return d.x*d.y;}void main(){vec3 N=normalize(n);float m=max(0.,dot(N,v));float f=.035+.96*pow(max(0.,1.-m),4.);vec3 r=reflect(-v,N);vec2 p=r.xy;vec3 c=vec3(.16,.34,.62)*f*.9;c+=vec3(.55,.8,1.1)*bx(p,vec2(-.62,.42),vec2(.10,.30))*.5+vec3(.4,.6,.9)*bx(p,vec2(.70,.25),vec2(.05,.34))*.35;c+=fl*vec3(.12,.5,1.5)*(f*1.6+.22*smoothstep(.2,1.,dot(r,normalize(vec3(-.8,-.25,.35)))));gl_FragColor=vec4(c,1.);}`}));gl.renderOrder=3;g.add(gl);
 const a=new T.HemisphereLight(0x7fa8d8,0x14263c,1.5),fl=new T.PointLight(0x3f8cff,0,6,1.2);fl.position.set(-.75,-.25,.55);g.add(a,fl);const l=new T.DirectionalLight(0xb8d6ff,2.2);l.position.set(-1,1.4,1.6);g.add(l);
 return{g,set(F){fl.intensity=F*16;gl.material.uniforms.fl.value=F}}}
