import * as T from 'three';import {V,ss,lerp,lin,clamp,rng,noise,fbm,cam,look,apple,leafGeo,glow,arrow,tube} from './util.js';
export let sc,ap,c=cam(38),H=3.0,env,gArrows=[];const G={};
export const gy=(x,z)=>.5*(fbm(x*.12+5,z*.12+9)-.47)*Math.min(1,(x*x+z*z)/30)+ .0;
const SUN=V(-.62,.24,-.75).normalize();
export function skyMat(){return new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{sun:{value:SUN}},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 d;uniform vec3 sun;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<6;i++){s+=a*n(p);p=p*2.03+7.;a*=.5;}return s;}
void main(){vec3 v=normalize(d);float y=max(v.y,0.);float m=max(dot(v,sun),0.);vec3 c=mix(vec3(1.0,.50,.24),vec3(.24,.38,.66),smoothstep(0.,.42,y));c=mix(c,vec3(.06,.16,.42),smoothstep(.3,1.,y));c+=vec3(1.,.42,.12)*pow(m,6.)*.38+vec3(1.,.62,.25)*pow(m,60.)*.7+vec3(1.,.9,.7)*pow(m,2500.)*7.;
vec2 p=v.xz/(y+.12);float cl=smoothstep(.48,.85,fb(p*.9+3.));vec3 cc=mix(vec3(.55,.42,.45),vec3(1.5,.95,.6),pow(m,2.)*.8+.2);c=mix(c,cc,cl*.75*smoothstep(.02,.2,y));gl_FragColor=vec4(c,1.);}`})}
export async function init(api){
 sc=new T.Scene();sc.fog=new T.FogExp2(new T.Color(.80,.45,.26),.009);
 const sky=new T.Mesh(new T.SphereGeometry(900,48,32),skyMat());sky.material.fog=false;sc.add(sky);
 const es=new T.Scene();es.add(new T.Mesh(new T.SphereGeometry(50,32,16),skyMat()));const gd=new T.Mesh(new T.CircleGeometry(49,32),new T.MeshBasicMaterial({color:0x1c2a0c}));gd.rotation.x=-Math.PI/2;gd.position.y=-1;es.add(gd);
 env=new T.PMREMGenerator(api.R).fromScene(es,.02).texture;sc.environment=env;sc.environmentIntensity=1.15;
 const sun=new T.DirectionalLight(new T.Color(1,.72,.42),5.2);sun.position.copy(SUN).multiplyScalar(30);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-7,right:7,top:7,bottom:-5,near:5,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.02;sun.shadow.radius=4;sc.add(sun);
 const fill=new T.DirectionalLight(new T.Color(.85,.85,1),1.7);fill.position.set(4,7,8);sc.add(fill);
 // ground
 const gg=new T.PlaneGeometry(400,400,260,260);gg.rotateX(-Math.PI/2);const gp=gg.attributes.position;for(let i=0;i<gp.count;i++){let x=gp.getX(i),z=gp.getZ(i);const s=v=>Math.sign(v)*Math.pow(Math.abs(v)/200,2.2)*200;x=s(x);z=s(z);const far=Math.max(0,Math.hypot(x,z)-35);gp.setXYZ(i,x,gy(x,z)+far*.02*fbm(x*.02+1,z*.02+2)*2.4,z)}gg.computeVertexNormals();
 const gr=new T.Mesh(gg,new T.MeshStandardMaterial({color:0x3b5a18,roughness:1}));gr.receiveShadow=true;sc.add(gr);
 // hills
 for(let k=0;k<4;k++){const w=700,p=[],ix=[];const d=-(90+k*70);for(let i=0;i<=160;i++){const x=(i/160-.5)*w*1.6;const h=5+k*9+fbm(x*.009+k*7,k*3)*(20+k*13)-6;p.push(x,-8,d,x,h,d);if(i<160){const a=i*2;ix.push(a,a+2,a+1,a+1,a+2,a+3)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(ix);const f=.25+k*.2;const m=new T.Mesh(g,new T.MeshBasicMaterial({color:new T.Color(lerp(.05,.80,f),lerp(.09,.44,f),lerp(.08,.33,f)),fog:false,side:T.DoubleSide}));sc.add(m)}
 // grass
 const bl=new T.BufferGeometry();bl.setAttribute('position',new T.Float32BufferAttribute([-.5,0,0,.5,0,0,-.38,.4,0,.38,.4,0,-.2,.75,0,.2,.75,0,0,1,0],3));bl.setIndex([0,1,2,2,1,3,2,3,4,4,3,5,4,5,6]);
 const N=110000,r=rng(11),off=new Float32Array(N*4),pr=new Float32Array(N*4);for(let i=0;i<N;i++){const a=r()*6.283,rr=.0+34*Math.pow(r(),1.55);const x=Math.cos(a)*rr,z=Math.sin(a)*rr;off.set([x,gy(x,z)-.01,z,r()*6.283],i*4);const cl=noise(x*.8,z*.8);pr.set([(.10+.16*r()*(.5+cl))*(1+rr*.02),.010*(1+rr*.09),r(),cl],i*4)}
 bl.setAttribute('normal',new T.Float32BufferAttribute(new Array(7).fill([0,1,0]).flat(),3));
 const ig=new T.InstancedBufferGeometry();ig.index=bl.index;ig.attributes.position=bl.attributes.position;ig.attributes.normal=bl.attributes.normal;ig.setAttribute('off',new T.InstancedBufferAttribute(off,4));ig.setAttribute('pr',new T.InstancedBufferAttribute(pr,4));ig.instanceCount=N;
 G.gu={time:{value:0},ap:{value:V(0,-9,0)}};const gm=new T.MeshStandardMaterial({color:0xffffff,roughness:.75,side:T.DoubleSide});gm.onBeforeCompile=s=>{Object.assign(s.uniforms,G.gu);s.vertexShader='attribute vec4 off,pr;uniform float time;uniform vec3 ap;varying vec3 gc;\n'+s.vertexShader.replace('#include <begin_vertex>',`float c=cos(off.w),sn=sin(off.w);float y=position.y;float nr=length(off.xz);float px=pr.x*mix(.42,1.,smoothstep(.25,1.5,nr));float bend=(.35+.5*pr.z)*px*y*y;float wd=sin(time*1.7+off.x*.9+off.z*.6)*.5+sin(time*3.1+off.x*2.3)*.2;float w0=pr.y*mix(.55,1.,smoothstep(.25,1.5,nr))*2.;vec3 transformed=vec3(position.x*w0*c+(bend+wd*px*.3*y*y)*sn, y*px, position.x*w0*-sn+(bend)*c+wd*px*.15*y*y);transformed+=off.xyz;vec2 dd=transformed.xz-ap.xz;float ds=length(dd);float pu=smoothstep(.22,.05,ds)*smoothstep(.3,.05,ap.y);transformed.xz+=normalize(dd+1e-4)*pu*.09*y;transformed.y*=1.-.65*pu;
 gc=mix(vec3(.03,.075,.012),mix(vec3(.16,.40,.05),vec3(.46,.48,.10),pr.w*.8+.3*pr.z),y*y*.9+.05);`)};
 gm.onBeforeCompile=(f=>s=>{f(s);s.fragmentShader='varying vec3 gc;\n'+s.fragmentShader.replace('#include <color_fragment>','diffuseColor.rgb=gc;')})(gm.onBeforeCompile);
 const grass=new T.Mesh(ig,gm);grass.frustumCulled=false;grass.receiveShadow=true;sc.add(grass);G.grass=grass;
 // tree
 const bark=new T.MeshStandardMaterial({color:0x3b2a1c,roughness:.95});const leaves=[];const r2=rng(21);
 const br=(p,d,l,rad,lev)=>{const pts=[p.clone()];let q=p.clone(),dd=d.clone();for(let i=0;i<4;i++){dd.add(V((r2()-.5)*.28,(r2()-.3)*.16,(r2()-.5)*.28)).normalize();q=q.clone().addScaledVector(dd,l/4);pts.push(q)}
  const g=new T.TubeGeometry(new T.CatmullRomCurve3(pts),14,rad,8);const a=g.attributes.position,cv=new T.CatmullRomCurve3(pts);for(let i=0;i<=14;i++){const ct=cv.getPointAt(i/14),k=1-.45*i/14;for(let j=0;j<=8;j++){const id=i*9+j;a.setXYZ(id,ct.x+(a.getX(id)-ct.x)*k,ct.y+(a.getY(id)-ct.y)*k,ct.z+(a.getZ(id)-ct.z)*k)}}
  const m=new T.Mesh(g,bark);m.castShadow=true;m.receiveShadow=true;sc.add(m);
  if(lev>=2)for(let i=0;i<(lev==3?46:16);i++){const t=.25+.75*r2();const o=cv.getPointAt(t).add(V(r2()-.5,r2()-.5,r2()-.5).multiplyScalar(.42));leaves.push(o)}
  if(lev<3){const n=lev==0?7:4;for(let i=0;i<n;i++){const t=lev==0?.6+.4*i/(n-1):.35+.65*i/(n-1);const nd=dd.clone().multiplyScalar(.5).add(V(r2()-.5,.15+.35*r2(),r2()-.5).normalize()).normalize();if(lev==0){const an=i*2.4;nd.set(Math.cos(an),.45+.3*r2(),Math.sin(an)).normalize()}br(cv.getPointAt(t),nd,l*(.55+.2*r2())*(lev==0?1.15:1),rad*.5,lev+1)}}};
 const tp=V(-2.7,-.1,-1.5);br(tp,V(.05,1,0),3.0,.26,0);
 // hero branch
 const hb=[V(-2.6,2.7,-1.45),V(-1.8,3.35,-1.0),V(-.9,3.55,-.4),V(-.2,3.42,-.05),V(.45,3.5,.1)];const h=tube(hb,.045,bark,40);{const a=h.geometry.attributes.position,cv=new T.CatmullRomCurve3(hb);for(let i=0;i<=40;i++){const ct=cv.getPointAt(i/40),k=1-.93*Math.pow(i/40,2.2);for(let j=0;j<=8;j++){const d=i*9+j;a.setXYZ(d,ct.x+(a.getX(d)-ct.x)*k,ct.y+(a.getY(d)-ct.y)*k,ct.z+(a.getZ(d)-ct.z)*k)}}}h.castShadow=true;sc.add(h);const hc=new T.CatmullRomCurve3(hb);for(let i=0;i<150;i++){const t=.25+.75*r2();const o=hc.getPointAt(t).add(V((r2()-.5)*.5,(r2()-.05)*.42,(r2()-.5)*.5));if(Math.hypot(o.x,o.z)<.2&&o.y<3.42)continue;leaves.push(o)}
 const tw=tube([V(-.05,3.42,-.02),V(.0,3.32,0),V(.015,3.17,0)],.010,bark,12);sc.add(tw);
 const lg=leafGeo(.15),lm=new T.MeshStandardMaterial({color:0xffffff,roughness:.5,side:T.DoubleSide});lm.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=diffuseColor.rgb*vec3(.55,.5,.12)*.55;')};
 const im=new T.InstancedMesh(lg,lm,leaves.length),mt=new T.Matrix4(),qq=new T.Quaternion(),e=new T.Euler();leaves.forEach((o,i)=>{e.set(1.6+r2()*1.6,r2()*6.28,(r2()-.5)*1.2);qq.setFromEuler(e);const s=.7+.7*r2();mt.compose(o,qq,V(s,s,s));im.setMatrixAt(i,mt);im.setColorAt(i,new T.Color().setHSL(.22+.06*r2()-(r2()<.12?.1:0),.6,.16+.12*r2()))});im.castShadow=true;im.receiveShadow=true;sc.add(im);
 ap=apple(.13);sc.add(ap);
 // decorative apples
 for(let i=0;i<9;i++){const a=apple(.10);const o=leaves[Math.floor(r2()*leaves.length)];if(Math.hypot(o.x,o.z)<1)continue;a.position.copy(o);a.rotation.y=r2()*6;sc.add(a)}
 G.arr=[];for(let i=0;i<24;i++){const a=arrow('#ffc36b',1.8,.5,.018);const an=i*2.399,rr=.35+.42*Math.sqrt(i)*.9;a.position.set(Math.cos(an)*rr,0,Math.sin(an)*rr);a.set(0);sc.add(a);G.arr.push(a)}
 G.up=arrow('#ffc36b',2,.5,.022);G.up.set(0);sc.add(G.up);
 // dust motes
 const mp=[];for(let i=0;i<500;i++)mp.push((r()-.5)*12,r()*5,(r()-.5)*12);const mg=new T.BufferGeometry();mg.setAttribute('position',new T.Float32BufferAttribute(mp,3));G.m=new T.Points(mg,new T.PointsMaterial({color:new T.Color(1.6,1.1,.6),size:.012,transparent:true,opacity:.7,depthWrite:false}));sc.add(G.m)}
export const HANG=3.03,REST=.125;
export function pose(t,y,rot=0,tilt=0){ap.position.set(0,y,0);ap.rotation.set(tilt*.6,rot,tilt);G.gu.time.value=t;G.gu.ap.value.set(0,y,0);G.m.position.set(Math.sin(t*.2)*.3,Math.sin(t*.13)*.2,0);G.arr.forEach(a=>a.set(0));G.up.set(0)}
export function fallY(u){return Math.max(REST,HANG-(HANG-REST)*u*u)} // u 0..1
export const bounce=(dt,h=.10)=>{const T1=.42;if(dt<0||dt>T1)return 0;const x=dt/T1;return h*4*x*(1-x)};
export function arrows(l,o){G.arr.forEach((a,i)=>a.set(l*(1+.15*Math.sin(i*1.7)),o))}
export const upArrow=(p,l,o)=>{G.up.position.copy(p);G.up.set(l,o)};
export function shots(L,api){const S=[];const d=(...a)=>{api.FX.bloom=.16;api.FX.sat=1.18;api.FX.exp=1.12;api.draw(sc,...a)};
 S.push({t:0,n:'fall',mb:t=>t>2.35&&t<3.7,fi:.8,f(t,u){const t0=2.35,D=1.0,x=lin(t0,t0+D,t);const y=t<t0?HANG:fallY(x)+bounce(t-t0-D);const roll=t>t0+D?ss(0,.7,t-t0-D)*.35:0;pose(t,y,.4+roll,roll);
   look(c,V(1.5-.12*t*.5,1.25,5.4-.12*t),V(-.35,1.72,0));c.fov=40;d(c);const a=ss(.5,1.3,t)*(1-ss(3.3,3.95,t));api.over(()=>api.text('General Relativity',1125,430,{s:88,w:600,a,al:'left',ls:-2}))}});
 const r0=4.2;S.push({t:r0,n:'rewind',f(t,u){const k=ss(0,1.3,u);const y=lerp(REST,HANG,k);pose(t,y,.4+.35*(1-k),.35*(1-k));const m=ss(.7,4.0,u);look(c,V(lerp(1.23,.75,m),lerp(1.25,HANG+.28,m),lerp(4.9,1.55,m)),V(lerp(-.35,.0,m),lerp(1.72,HANG-.03,m),0));c.fov=lerp(40,44,m);d(c);if(k<1)api.over(()=>{api.g.fillStyle=`rgba(255,255,255,${.05*(1-k)})`;for(let i=0;i<14;i++)api.g.fillRect(0,(i*83+u*900)%1080,1920,3)})}});
 // locked to apple
 const f0=L[2].t0-.05,D=L[2].t1-f0+.05;S.push({t:f0,n:'locked',mb:()=>true,f(t,u){const x=lin(.35,D,u);const y=fallY(x);const hit=u>D;pose(t,y+bounce(u-D,.05),.4+(hit?ss(0,.6,u-D)*.3:0),0);const cy=fallY(x);look(c,V(.75,cy+.28,1.55),V(0,cy-.03,0));c.fov=44;arrows(.55*ss(.5,1.2,u)*(1-ss(D-.35,D,u)),.9);d(c)}});
 // from above
 const g0=L[3].t0-.35;S.push({t:g0,n:'above',mb:()=>true,f(t,u,E){const D=L[3].t1-g0;const x=lin(.2,D,u);const y=fallY(x);pose(t,y,1.2,0);const a=.95+u*.03;look(c,V(Math.sin(a)*.95,y+.78,Math.cos(a)*.95),V(0,y-.12,0));c.fov=50;arrows(.5*ss(.6,1.4,u)*(1-ss(D-.6,D-.1,u)),.9);d(c)}});
 const h0=L[4].t0-.1;S.push({t:h0,n:'title',fo:.45,f(t,u,E){pose(t,REST,1.0,.25);look(c,V(-.55+.03*u,.26+.02*u,1.25-.03*u),V(-.33,.22,0));c.fov=40;d(c);const a=ss(1.5,2.3,u)*(1-ss(E-.5,E-.1,u));api.over(()=>{api.text('Gravity is not a pull',1180,250,{s:92,w:600,a,al:'center',ls:-2})})}});
 // ending
 const e0=L[32].t0-.5;S.push({t:e0,n:'end-ask',fi:.5,f(t,u,E){pose(t,HANG,.4+u*.05,0);look(c,V(-.62+.04*u,HANG-.08,1.35-.05*u),V(.18,HANG+.05,0));c.fov=40;d(c)}});
 const w=L[33],p3=w.t0+(w.t1-w.t0)*.52;S.push({t:p3,n:'end-weight',f(t,u,E){pose(t,REST,1.0,.25);look(c,V(.62-.03*u,.30,1.45-.05*u),V(0,.22,0));c.fov=40;const k=ss(.9,1.7,u);upArrow(V(0,.0,-.17),.62*k,k*(.85+.15*Math.sin(t*5)));d(c);const a=ss(.9,1.5,u);api.over(()=>{api.text('the ground, pushing up',1430,330,{s:54,w:500,a})})}});
 S.push({t:L[34].t0-.35,n:'end',fo:2.2,f(t,u,E){pose(t,REST,1.0,.25);const m=ss(0,E+1,u);look(c,V(lerp(.8,3.2,m),lerp(.35,1.9,m),lerp(1.9,8.6,m)),V(lerp(0,-.9,m),lerp(.25,2.1,m),0));c.fov=40;d(c)}});
 return S}
