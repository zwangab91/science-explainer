import * as T from 'three';import * as U from './u.js';import {ss,win,lerp,lin,clamp,rng} from './u.js';
const V=U.V;
// ---- Sun
export function sunScene(X){const {L}=X,a=L[19].t0,b=L[20].t0;const scene=new T.Scene(),cam=new T.PerspectiveCamera(30,16/9,.1,300);scene.background=new T.Color('#020207');
  const un={t:{value:0},R:{value:.6},C:{value:new T.Vector2()},k:{value:1},w:{value:0}};
  scene.add(U.full(`uniform float t,R,k,w;uniform vec2 C;
   void main(){vec2 q=(p-C)/R;float r=length(q);vec3 c=vec3(0.);float an=atan(q.y,q.x);
    if(r<1.){float z=sqrt(1.-r*r);vec3 n=vec3(q,z);float ca=cos(t*.03),sa=sin(t*.03);n=vec3(ca*n.x+sa*n.z,n.y,-sa*n.x+ca*n.z);vec3 wv=vec3(fb(n*3.+t*.03),fb(n*3.+9.),fb(n*3.+17.))-.47;float g1=fb(n*9.+wv*2.2+vec3(0,0,t*.06));float g2=fb(n*34.+wv*3.+t*.12);float f=.55*g1+.45*g2;float ar=smoothstep(.56,.70,fb(n*2.6+4.));
      float mu=pow(z,.55);c=mix(vec3(.75,.12,.01),vec3(1.45,.56,.09),smoothstep(.26,.70,f))*(.22+.72*mu);c+=vec3(1.6,1.0,.4)*ar*smoothstep(.45,.75,f)*.5;c*=1.-.55*smoothstep(.70,.78,fb(n*4.3+30.))*1.;}
    float e=max(r-1.,0.);float ray=fb(vec3(cos(an)*3.,sin(an)*3.,t*.06+r*.4))*1.6;float st=fb(vec3(cos(an)*9.,sin(an)*9.,r*1.2-t*.12));
    vec3 cor=vec3(1.,.46,.12)*(exp(-e*6.5)*.75+exp(-e*1.7)*.22*(.35+ray*st*2.6));c+=cor*smoothstep(.96,1.03,r);
    // shells of light leaving, one a second
    float s=fract(r*.55-t+.0);float sh=pow(max(0.,1.-abs(s-.5)*2.),14.);c+=vec3(1.,.72,.35)*sh*w*.20*exp(-e*.55)*smoothstep(1.,1.12,r);
    float stf=n3(vec3(p*170.,2.));c+=vec3(.7,.8,1.)*smoothstep(.986,1.,stf)*smoothstep(1.02,1.3,r)*.8;
    gl_FragColor=vec4(c*k,1.);}`,un));
  return{scene,cam,env:0,bloom:[.35,.7,.85],vig:.35,upd(t){un.t.value=t;const first=t<a-1;if(first){const u=t-(L[18].t0-.4),z=Math.pow(lin(.9,2.3,u),2.2);un.R.value=lerp(.52,.60,lin(0,2.3,u))*(1+6*z);un.C.value.set(0,0);un.k.value=1+.5*z;un.w.value=0}
     else{un.R.value=lerp(.60,.50,ss(a,a+7,t));un.C.value.set(lerp(-.35,-.72,ss(a-.2,a+2,t)),0);un.k.value=1;un.w.value=ss(a,a+1,t)*(1-ss(b,b+1,t)*.6)}},
  hud(G,t){if(t<a-1)return;const T_=X.txt,o=1-ss(b-.5,b-.05,t),u=t-(a+2.0),n=Math.max(0,Math.floor(u)+1);
    T_(G,'light shone away',1120,400,34,{al:'left',a:ss(a+1.4,a+1.9,t)*o,c:U.DIM});T_(G,(n*4.26).toFixed(1)+' million tons',1120,495,88,{al:'left',f:'Fr',a:ss(a+1.4,a+1.9,t)*o,c:U.AMB});T_(G,n+(n==1?' second':' seconds'),1120,560,38,{al:'left',a:ss(a+1.4,a+1.9,t)*o});
    // share lost: 0.03% by light. bar drawn to scale
    const q=ss(b+.3,b+1.1,t),x=1080,w=700,y=470;T_(G,'the Sun, 4.5 billion years on',x,y-46,34,{al:'left',a:q,c:U.DIM});G.save();G.globalAlpha=q;G.fillStyle='#ffb04a';G.beginPath();G.roundRect(x,y,w,54,8);G.fill();G.fillStyle='#0a0508';const lw=Math.max(1,w*.001);G.fillRect(x+w-8-lw,y,lw,54);G.restore();
    const z=ss(b+2.3,b+3,t);T_(G,'shone away so far:',x,y+130,34,{al:'left',a:z,c:U.DIM});T_(G,'about 0.03%',x,y+205,74,{al:'left',a:z,f:'Fr'})}}}
// ---- nucleons
const PR='#ff5a48',NE='#7f93b8';
function ball(c,r){const g=new T.Group();const m=new T.Mesh(new T.SphereGeometry(r,48,32),new T.MeshPhysicalMaterial({color:c,roughness:.3,clearcoat:.8,clearcoatRoughness:.2,emissive:c,emissiveIntensity:.18}));g.add(m);g.m=m;return g}
function lights(s){const k=new T.DirectionalLight('#fff0dc',2.6);k.position.set(-4,6,6);s.add(k);const b=new T.DirectionalLight('#6d95ff',2.2);b.position.set(5,-2,-5);s.add(b)}
export function fuseScene(X){const {L}=X,t0=L[18].t0+1.75;const scene=new T.Scene();const cam=new T.PerspectiveCamera(32,16/9,.1,80);lights(scene);
  const un={t:{value:0},f:{value:0}};scene.add(U.full(`uniform float t,f;void main(){float n=fb(vec3(p*1.7,t*.22)+.8*vec3(fb(vec3(p*2.,t*.1)),0.,0.));vec3 c=mix(vec3(.09,.018,.004),vec3(.62,.21,.035),n*n*1.9)*(1.-.35*length(p));c*=.62;c+=vec3(1.4,1.,.6)*f*exp(-length(p)*1.4);gl_FragColor=vec4(c,1.);}`,un));
  const b=[0,1,2,3].map(()=>{const m=ball(PR,.62);scene.add(m);return m});const st=[[-4.6,1.5],[-4.2,-1.7],[4.5,1.8],[4.7,-1.4]].map(v=>V(v[0],v[1],0)),en=[V(-.42,.40,.30),V(.42,-.40,.30),V(.42,.40,-.30),V(-.42,-.40,-.30)];
  const fl=U.halo('#fff0d0',10,0);scene.add(fl);const rays=[...Array(14)].map((_,i)=>{const h=U.halo('#ffe2a0',1.1,0);h.a=i/14*6.283+.2;scene.add(h);return h});const r=rng(3);const tf=2.55;// fusion moment, after "fuses into helium"
  const hist=b.map((m,i)=>i);
  return{scene,cam,env:.3,bloom:[.45,.7,.9],upd(t){const u=t-t0;un.t.value=t;const k=Math.pow(lin(0,tf,u),2.6);b.forEach((m,i)=>{const w=u<tf;const j=.10*(1-k);m.position.copy(st[i]).lerp(en[i],k);m.position.x+=j*Math.sin(9*u+i*2);m.position.y+=j*Math.sin(11*u+i*3);if(!w){m.position.applyAxisAngle(V(.3,1,.1).normalize(),-.35+(u-tf)*.22)}
      const ne=i<2?ss(tf-.05,tf+.35,u):0;m.m.material.color.set(PR).lerp(new T.Color(NE),ne);m.m.material.emissive.copy(m.m.material.color)});
     const e=u-tf,f=e>0?Math.exp(-e*2.6):0;un.f.value=f;fl.material.color.set('#fff0d0').multiplyScalar(2.2*f);rays.forEach((h,i)=>{const d=.6+Math.max(0,e)*5.2;h.position.set(Math.cos(h.a)*d,Math.sin(h.a)*d,.2);h.material.color.set('#ffd890').multiplyScalar(e>0?1.6*Math.exp(-e*1.0):0)});
     cam.position.set(0,0,lerp(13.5,9.5,ss(0,tf+1,u)));cam.lookAt(0,0,0)},
  hud(G,t){const u=t-t0,T_=X.txt;T_(G,'4 hydrogen',960,930,44,{a:win(.1,tf-.1,u,.4),w:500});const a=ss(tf+.4,tf+.9,u);T_(G,'helium',960,820,44,{a,w:500});T_(G,'0.7% lighter than the hydrogen',960,925,66,{f:'Fr',a:ss(tf+1.0,tf+1.6,u),c:U.AMB})}}}
// ---- neutron capture: 28Si + n -> 29Si + gamma
export function trapScene(X){const {L}=X,t0=L[21].t0-.45,c1=L[22].t0;const scene=new T.Scene(),cam=new T.PerspectiveCamera(32,16/9,.1,80);lights(scene);scene.add(U.full(`void main(){float d=length(p*vec2(.7,1.)-vec2(-.1,.0));gl_FragColor=vec4(mix(vec3(.045,.055,.12),vec3(.008,.009,.02),smoothstep(0.,1.2,d)),1.);}`,{}));
  const N=29,r=rng(8),P=[];for(let i=0;i<N;i++)P.push(V(r()-.5,r()-.5,r()-.5).multiplyScalar(4));for(let k=0;k<900;k++){for(const v of P)v.multiplyScalar(.985);for(let i=0;i<N;i++)for(let j=0;j<i;j++){const d=P[i].clone().sub(P[j]),l=d.length();if(l<.92){d.multiplyScalar((.92-l)/l*.5);P[i].add(d);P[j].sub(d)}}}
  // the neutron joins at the outermost place
  let o=0;P.forEach((v,i)=>{if(v.x+.4*v.y<P[o].x+.4*P[o].y)o=i});[P[o],P[28]]=[P[28],P[o]];const G0=new T.Group();scene.add(G0);const ty=[...Array(28)].map((_,i)=>i%2).sort(()=>r()-.5);const B=P.map((v,i)=>{const m=ball(i==28?NE:ty[i]?PR:NE,.5);m.position.copy(v);G0.add(m);return m});const n=B[28];
  const tc=6.0,wp=V(0,0,0);const gm=[...Array(80)].map(()=>{const h=U.halo('#b79bff',1,0);scene.add(h);return h});const fl=U.halo('#c9b4ff',9,0);scene.add(fl);const o_={scene,cam,env:.3,bloom:[.4,.7,.9],
  upd(t){const u=t-t0,k=Math.pow(lin(3.2,tc,u),1.5);const sh=ss(9.0,10.2,u);G0.position.x=lerp(0,-3.3,sh);G0.rotation.y=.18*u;G0.rotation.x=.25*Math.sin(.3*u);const ex=u>tc?.10*Math.exp(-(u-tc)*.5)*Math.sin(34*(u-tc))*(u<9.6?1:0):0;G0.scale.setScalar(1+ex);
    n.visible=u>2.2;n.scale.setScalar(ss(2.2,2.9,u));const far=V(-5.6,2.7,1.5);G0.updateMatrixWorld();const inv=G0.worldToLocal(far.clone());n.position.copy(inv).lerp(P[28],k);
    // gamma leaves on "a flash of gamma rays"
    const tg=o_.tg-t0,e=u-tg;const f=e>0?Math.exp(-e*3):0;fl.position.copy(G0.position);fl.material.color.set('#c9b4ff').multiplyScalar(1.7*f);
    gm.forEach((h,i)=>{const s=e*5.2-i*.045;const on=e>0&&s>0?1:0;h.position.set(G0.position.x+1.4+s,.55*Math.sin(s*5.2),.5);h.scale.setScalar(.55);h.material.color.set('#b79bff').multiplyScalar(on*.75*Math.exp(-Math.max(0,s-5)*.35))});
    cam.position.set(0,0,lerp(15,13.4,ss(0,8,u)));cam.lookAt(0,0,0)},
  hud(G,t){const T_=X.txt,u=t-t0,a=win(2.6,o_.tg-t0+1.2,u,.5);T_(G,'silicon-28',960,930,40,{a:win(1.6,tc,u,.4),w:500});n.getWorldPosition(wp).project(cam);T_(G,'neutron',960+960*wp.x,540-540*wp.y-98,34,{a:win(2.5,5.6,u,.4),c:'#b9c7e6',w:500});T_(G,'silicon-29',960,930,40,{a:win(tc+.2,9.2,u,.4),w:500});
    const b=ss(o_.tg+1.7,o_.tg+2.4,t);T_(G,'mass that went missing, × c²',1080,400,32,{al:'left',a:b,c:U.DIM});T_(G,'energy of the gamma rays',1080,620,32,{al:'left',a:b,c:U.DIM});G.save();G.globalAlpha=b;const w=640*ss(o_.tg+1.9,o_.tg+3.2,t);G.fillStyle=U.AMB;G.beginPath();G.roundRect(1080,425,w,50,6);G.fill();G.fillStyle='#b79bff';G.beginPath();G.roundRect(1080,645,w,50,6);G.fill();G.restore();
    T_(G,'8.47 MeV',1080,528,36,{al:'left',a:b*ss(o_.tg+2.6,o_.tg+3.2,t),w:500});T_(G,'8.47 MeV',1080,748,36,{al:'left',a:b*ss(o_.tg+2.6,o_.tg+3.2,t),w:500});
    T_(G,'match to better than 1 part in a million',1080,850,38,{al:'left',a:ss(c1+2.2,c1+2.9,t),f:'Fr'});T_(G,'Rainville et al., Nature, 2005',1080,895,24,{al:'left',a:ss(c1+2.2,c1+2.9,t)*.9,c:U.DIM})}};
  o_.tg=L[21].t1-2.75;window.TG=o_.tg;return o_}
// ---- a person made of points, on a scale
const smin=(a,b,k)=>{const h=clamp(.5+.5*(b-a)/k);return lerp(b,a,h)-k*h*(1-h)};
const cap=(p,a,b,r1,r2)=>{const ba=b.map((v,i)=>v-a[i]),pa=p.map((v,i)=>v-a[i]);const h=clamp((pa[0]*ba[0]+pa[1]*ba[1]+pa[2]*ba[2])/(ba[0]**2+ba[1]**2+ba[2]**2));return Math.hypot(pa[0]-ba[0]*h,pa[1]-ba[1]*h,(pa[2]-ba[2]*h))-lerp(r1,r2,h)};
function human(p){const q=[Math.abs(p[0]),p[1],p[2]];let d=Math.hypot(q[0]/.078,(q[1]-1.63)/.112,(q[2]-.01)/.096)*.085-.085;d=smin(d,cap(q,[0,1.44,0],[0,1.56,0],.052,.048),.03);
  const el=(c,r)=>{const k=Math.hypot((q[0]-c[0])/r[0],(q[1]-c[1])/r[1],(q[2]-c[2])/r[2]);return(k-1)*Math.min(...r)};
  d=smin(d,el([0,1.27,0],[.165,.19,.105]),.05);d=smin(d,el([0,1.08,0],[.135,.18,.092]),.06);d=smin(d,el([0,.93,-.01],[.165,.12,.108]),.06);d=smin(d,cap(q,[.06,1.41,0],[.17,1.385,0],.045,.052),.04);
  d=smin(d,cap(q,[.185,1.37,0],[.245,1.09,-.01],.050,.038),.03);d=smin(d,cap(q,[.245,1.09,-.01],[.275,.84,.03],.037,.025),.02);d=smin(d,el([.285,.765,.04],[.024,.075,.038]),.02);
  d=smin(d,cap(q,[.088,.88,0],[.095,.50,.005],.082,.052),.04);d=smin(d,cap(q,[.095,.50,.0],[.10,.09,-.015],.052,.034),.025);d=smin(d,cap(q,[.10,.045,-.03],[.115,.03,.13],.034,.030),.03);return d}
export function bodyScene(X){const {L}=X,t0=L[23].t0-.5,t1=L[23].t1-1.1,b0=L[25].t0-.3;const scene=new T.Scene(),cam=new T.PerspectiveCamera(28,16/9,.02,60);scene.background=new T.Color('#05060e');const r=rng(2);
  const N=60000,P=new Float32Array(3*N),nr=new Float32Array(3*N),ph=new Float32Array(N),dp=new Float32Array(N);let i=0;while(i<N){const p=[(r()-.5)*.68,r()*1.78,(r()-.5)*.36];const d=human(p);if(d>0)continue;const inn=r()<.10;if(!inn&&d<-.012)continue;const e=.004,g=[0,1,2].map(k=>{const a=[...p],b=[...p];a[k]+=e;b[k]-=e;return human(a)-human(b)});const l=Math.hypot(...g)||1;P.set(p,3*i);nr.set(g.map(v=>v/l),3*i);ph[i]=r();dp[i]=inn?1:0;i++}
  const geo=new T.BufferGeometry();geo.setAttribute('position',new T.BufferAttribute(P,3));geo.setAttribute('nn',new T.BufferAttribute(nr,3));geo.setAttribute('ph',new T.BufferAttribute(ph,1));geo.setAttribute('ins',new T.BufferAttribute(dp,1));
  const un={t:{value:0},g:{value:0},px:{value:innerWidth}};const pts=new T.Points(geo,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:un,vertexShader:`attribute vec3 nn;attribute float ph,ins;uniform float t,g,px;varying vec3 c;void main(){vec3 q=position;vec3 h=vec3(ph*91.7,ph*57.3,ph*33.1);vec3 j=vec3(sin(t*(5.+4.*fract(h.x))+h.x),sin(t*(5.+4.*fract(h.y))+h.y),sin(t*(5.+4.*fract(h.z))+h.z));q+=j*(.0015+.004*g*(.3+ins));vec4 m=modelViewMatrix*vec4(q,1.);gl_Position=projectionMatrix*m;vec3 n=normalize(normalMatrix*nn);vec3 v=normalize(-m.xyz);float f=1.-abs(dot(n,v));float key=max(0.,dot(n,normalize(vec3(-.6,.6,.5))));float bk=max(0.,dot(n,normalize(vec3(.8,.1,-.5))));
     vec3 cold=vec3(.30,.48,.95)*(.05+.40*key+.55*f*f+.35*bk);vec3 hot=vec3(1.,.56,.20)*(.10+.32*key+.50*f*f);c=mix(cold,hot,g*.85)*(1.-ins);float tw=pow(.5+.5*sin(t*(3.+6.*fract(ph*17.))+ph*80.),6.);c+=ins*vec3(1.,.66,.28)*(.10+2.0*g*tw);gl_PointSize=px*(.0036+.0020*ins*g)/-m.z*2.3*(ins>.5?1.4:1.);}`,fragmentShader:'varying vec3 c;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c*exp(-d*d*3.5)*(1.-d*step(d,1.)),1.);}'}));pts.frustumCulled=false;scene.add(pts);
  // scale
  const st=new T.MeshStandardMaterial({color:'#aeb8cc',roughness:.3,metalness:.9}),dk=new T.MeshPhysicalMaterial({color:'#10141f',roughness:.15,clearcoat:1});const bs=new T.Mesh(new T.CylinderGeometry(.34,.36,.05,96),st);bs.position.y=-.035;const tp=new T.Mesh(new T.CylinderGeometry(.32,.32,.012,96),dk);tp.position.y=-.006;scene.add(bs,tp);const fl=new T.Mesh(new T.CircleGeometry(12,64),new T.MeshStandardMaterial({color:'#0a0d18',roughness:.5,metalness:.4}));fl.rotation.x=-Math.PI/2;fl.position.y=-.06;scene.add(fl);scene.fog=new T.Fog('#05060e',4,9);
  const k=new T.SpotLight('#a9c2ff',26,12,.5,.8);k.position.set(-1.8,4,2.2);k.target.position.set(0,0,0);scene.add(k,k.target);
  return{scene,cam,env:.25,bloom:[.45,.6,.75],upd(t){const last=t>b0-1;un.t.value=t;un.px.value=X.W||1920;un.g.value=last?ss(b0+.6,b0+2.6,t):0;pts.rotation.y=last?-.35+.09*(t-b0):-.45+.09*(t-t0);
     if(!last){const u=t-t0,e=Math.pow(lin(3.2,t1-t0+.1,u),2.2);cam.position.set(lerp(.0,.02,e),lerp(1.12,1.24,e),lerp(4.7,.42,e));cam.lookAt(0,lerp(.86,1.24,e),0)}else{const z=ss(b0,b0+5,t);cam.position.set(0,lerp(1.25,1.1,z),lerp(2.4,4.5,z));cam.lookAt(0,lerp(1.18,.86,z),0)}cam.updateProjectionMatrix()},
  hud(G,t){}}}
// ---- inside a proton: three quarks in a restless field (an impression, not a photograph)
export function protonScene(X){const {L}=X,t0=L[23].t1-1.1,a=L[24].t0;const scene=new T.Scene(),cam=new T.PerspectiveCamera();const un={t:{value:0},g:{value:0},z:{value:1},C:{value:new T.Vector2(0,0)},q:{value:[V(0,0,0),V(0,0,0),V(0,0,0)]}};
  scene.add(U.full(`uniform float t,g,z;uniform vec2 C;uniform vec3 q[3];float seg(vec3 x,vec3 a,vec3 b){vec3 d=b-a,e=x-a;float h=clamp(dot(e,d)/dot(d,d),0.,1.);return length(e-d*h);}
   void main(){vec2 s=(p-C)*z;vec3 c=vec3(.007,.008,.018)+vec3(.02,.025,.06)*exp(-dot(p,p)*.6);float rr=dot(s,s);const float R=.82;
    if(rr<R*R*1.25){float zz=sqrt(max(0.,R*R*1.25-rr));vec3 m=(q[0]+q[1]+q[2])/3.;float dz=2.*zz/22.;float jt=h3(vec3(p*913.,1.))*dz;for(int i=0;i<22;i++){vec3 x=vec3(s,zz-jt-float(i)*dz);float r=length(x)/R;float ed=1.-smoothstep(.80,1.08,r);if(ed<=0.)continue;
       vec3 y=x*4.2+vec3(0.,0.,t*.9)+1.3*vec3(n3(x*3.+t*.7),n3(x*3.+5.-t*.6),n3(x*3.+9.));float f=n3(y)*.6+n3(y*2.3-t*1.3)*.4;f=smoothstep(.52,.80,f);
       float tb=min(seg(x,m,q[0]),min(seg(x,m,q[1]),seg(x,m,q[2])));float tu=exp(-tb*tb*170.)*(.65+.7*n3(x*14.-t*3.));
       c+=dz*ed*(vec3(1.,.42,.10)*f*1.7*(.5+.8*g)+vec3(1.,.72,.34)*tu*3.4);
       c+=dz*ed*(vec3(1.,.10,.06)*exp(-dot(x-q[0],x-q[0])*300.)+vec3(.08,.9,.2)*exp(-dot(x-q[1],x-q[1])*300.)+vec3(.10,.25,1.)*exp(-dot(x-q[2],x-q[2])*300.))*95.;}
      float rim=smoothstep(.75,1.,sqrt(rr)/R)*(1.-smoothstep(1.,1.08,sqrt(rr)/R));c+=vec3(.45,.55,1.)*rim*.16;}
    gl_FragColor=vec4(c,1.);}`,un));
  const pos=(i,t)=>{const w=5.4,h=i*2.094;return V(.40*Math.sin(w*t*.83+h)+.10*Math.sin(w*t*1.9+h*2),.40*Math.sin(w*t*.71+h*1.7+1)+.10*Math.cos(w*t*2.1+h),.36*Math.cos(w*t*.77+h*1.3))};
  return{scene,cam,env:0,bloom:[.4,.7,.85],upd(t){const u=t-t0;un.t.value=t*.8;const Q=[0,1,2].map(i=>pos(i,t*.62)),m=Q[0].clone().add(Q[1]).add(Q[2]).divideScalar(3);Q.forEach((v,i)=>un.q.value[i].copy(v.sub(m).multiplyScalar(.92)));un.z.value=lerp(3.2,1.02,ss(-.2,1.5,u));un.C.value.set(lerp(0,-.72,ss(a-.2,a+1.2,t)),0);un.g.value=ss(a+3.4,a+4.6,t)},
  hud(G,t){const T_=X.txt;T_(G,'inside a proton (artist’s impression)',550,1030,28,{a:ss(a-.3,a+.3,t)*.9,c:U.DIM});const b1=ss(a+1.7,a+2.3,t),b2=ss(a+3.6,a+4.4,t),x=1150,y=300,h=470;G.save();G.globalAlpha=b1;G.strokeStyle='rgba(246,239,228,.35)';G.lineWidth=2;G.strokeRect(x,y,90,h);G.fillStyle='#e9f0ff';G.fillRect(x,y+h-h*.01,90,h*.01);G.globalAlpha=b2;G.fillStyle=U.AMB;const e=ss(a+3.6,a+5.0,t);G.fillRect(x,y+h-h*.01-(h*.99)*e,90,h*.99*e);G.restore();
    T_(G,'1%  the quarks’ own mass',x+125,y+h+6,38,{al:'left',a:b1,w:500});T_(G,'99%',x+125,y+190,92,{al:'left',a:b2,f:'Fr',c:U.AMB});T_(G,'energy',x+125,y+250,44,{al:'left',a:b2,w:500,c:U.AMB});}}}
