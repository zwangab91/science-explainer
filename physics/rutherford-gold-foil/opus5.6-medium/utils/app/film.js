import {T,ss,lin,clamp,lerp,win,V,hash,rng,gauss,C,ctex,pixtex,fbm,noise,Streaks,Dots,kepler,thetaOf,ballPath,noise3D,pack} from './kit.js';
import {macro} from './film2.js';
const Dfm=29.597,Ratom=144000,Rn=6.98; // fm: head-on distance, gold atom radius, gold nucleus radius
const tmp=new T.Color();
export async function build(A,L,dur,only){
 const {FX}=A,want=n=>!only.length||only.some(o=>n.startsWith(o));
 const S=[];const shot=(n,t,f,o={})=>S.push({n,t,f,...o});
 const t0=i=>L[i].t0,t1=i=>L[i].t1;
 const n3=noise3D(64);
 const newS=(N=3000,M=2000)=>{const s=new T.Scene(),st=new Streaks(N),d=new Dots(M);s.add(st.mesh,d.mesh);return{s,st,d,b(){st.begin();d.begin()},e(){st.end();d.end()}}};
 const cam=(f=40,n=.05,fa=400)=>new T.PerspectiveCamera(f,16/9,n,fa);
 const look=(c,x,y,z,a,b,d)=>{c.position.set(x,y,z);c.lookAt(a,b,d)};

 // ---------- the cloud ----------
 {const half=[A.W>>1,A.H>>1];const crt=new T.WebGLRenderTarget(half[0],half[1],{type:T.HalfFloatType,depthBuffer:false});
  const lights=[...Array(10)].map(()=>new T.Vector4(0,0,0,0)),lc=[...Array(10)].map(()=>new T.Vector3());
  const cm=new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{n3:{value:n3},iv:{value:new T.Matrix4()},ip:{value:new T.Matrix4()},cp:{value:V(0,0,0)},t:{value:0},L:{value:lights},C:{value:lc},den:{value:1},core:{value:0}},
   vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:`precision highp sampler3D;uniform sampler3D n3;uniform mat4 iv,ip;uniform vec3 cp;uniform float t,den,core;uniform vec4 L[10];uniform vec3 C[10];varying vec2 u;
   float D(vec3 p){float r=length(p);float n=texture(n3,p*.16+vec3(t*.006+.37,t*.004+.61,.23)).r;float m=texture(n3,p*.47-vec3(0.,t*.012,t*.006)).r;float s=1.95-r+(n-.5)*2.6+(m-.5)*1.0;return clamp(s*1.25,0.,1.);}
   void main(){vec4 q=ip*vec4(u*2.-1.,1.,1.);vec3 d=normalize((iv*vec4(q.xyz/q.w,0.)).xyz),o=cp;float b=dot(o,d),c=dot(o,o)-8.4,h=b*b-c;if(h<0.){gl_FragColor=vec4(0.);return;}h=sqrt(h);float a=max(0.,-b-h),e=-b+h;if(e<0.){gl_FragColor=vec4(0.);return;}
   const int N=38;float dt=(e-a)/float(N);float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453);vec3 col=vec3(0.);float T=1.;vec3 ld=normalize(vec3(-.35,.9,-.45));
   for(int i=0;i<N;i++){vec3 p=o+d*(a+(float(i)+j)*dt);float s=D(p)*den;if(s>.01){float sh=D(p+ld*.45);float lit=exp(-sh*1.9);vec3 li=vec3(.30,.40,.62)*lit*.95+vec3(.016,.022,.04);
     for(int k=0;k<10;k++){vec3 w=p-L[k].xyz;li+=C[k]*L[k].w*.05/(.03+dot(w,w)*1.6);}
     li+=vec3(1.,.55,.2)*core*.03/(.02+dot(p,p));
     float al=1.-exp(-s*dt*2.3);col+=T*al*li;T*=1.-al;if(T<.02)break;}}
   gl_FragColor=vec4(col,1.-T);}`});
  const comp=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,uniforms:{t:{value:crt.texture}},blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'uniform sampler2D t;varying vec2 u;void main(){gl_FragColor=texture2D(t,u);}'}));comp.frustumCulled=false;comp.renderOrder=7;
  const w=newS(900,900);const fr=new Streaks(400),fd=new Dots(400);fr.mesh.renderOrder=9;fd.mesh.renderOrder=10;w.s.add(comp,fr.mesh,fd.mesh);
  const c=cam(38);
  const tBack=t0(3)+.75; // moment it leaves the cloud, coming back
  const dust=(t)=>{for(let i=0;i<160;i++)w.d.add((hash(i)-.5)*22,(hash(i+500)-.5)*12+Math.sin(t*.1+i)*.2,-9+hash(i+900)*14,.03+.03*hash(i+3),C.white,.10*hash(i+77))};
  const cloud=(t,mode)=>{w.b();fr.begin();fd.begin();let nl=0;for(const l of lights)l.w=0;
   const mv=mode=='end'?t-S0.end:t;
   if(mode=='end'){const k=ss(0,9,mv);look(c,lerp(.9,.2,k),lerp(.7,.25,k),lerp(8.6,6.6,k),0,0,0)}else{const k=ss(0,16,t);look(c,lerp(-2.6,1.1,k),lerp(1.5,.55,k),lerp(10.5,7.6,k),0,0,0)}
   c.updateMatrixWorld();const toCam=c.position.clone().normalize();
   // the shots travel away from the viewer, along -z, spread over a disc
   const v=7.5;const st0=mode=='end'?-99:t0(1)+.75;const rate=mode=='end'?7:lerp(2.5,26,ss(st0,st0+4,t));
   const draw=(x,y,z0,z1,col,al)=>{// split at cloud centre
     const len=Math.abs(z1-z0);const front=z1>0;const S1=front?fr:w.st,D1=front?fd:w.d;S1.add(x,y,z0,x,y,z1,col,al,.026,0);D1.add(x,y,z1,.17,col,al*1.5)};
   const T0=mode=='end'?mv:t;const N=260;
   for(let i=0;i<N;i++){const r=mode=='end'?7:15;const te=mode=='end'?i/r-3:st0+(i<6?i*.42:2.5+(i-6)/r)+hash(i)*.05;const a=T0-te;if(a<0||a>4)continue;if(mode!='end'&&t>tBack-1.0&&te>tBack-1.9)continue;
    const an=hash(i*3+1)*6.283,rr=.35+2.0*Math.sqrt(hash(i*3+2)),x=rr*Math.cos(an),y=rr*Math.sin(an)*.85,z=7-v*a;const al=ss(0,.15,a)*(1-ss(3.2,4,a))*(z<0?1:1);
    draw(x,y,z+1.5,z,C.al,al*.9);if(Math.abs(z)<2.4&&nl<9){lights[nl].set(x,y,z,.85*(1-ss(1.6,2.4,Math.abs(z))));lc[nl].set(.2,1,.6);nl++}}
   // the one that comes back
   const tb=mode=='end'?t1(32)-2.2:tBack;const a=t-tb;const vb=mode=='end'?2.6:7.5;
   if(a>-1.2&&a<0){const z=.1-(-a)*-vb;const zz=-a*vb; draw(.02,.02,zz+1.5,zz,C.al,ss(-1.2,-1,a));if(zz<2.4){lights[9].set(0,0,zz,1.2);lc[9].set(.2,1,.6)}}
   if(a>=0){const slow=mode=='end'?a*vb:a<.55?a*7.5:4.1+(a-.55)*.33;const k=clamp(slow/c.position.length(),0,mode=='end'?.95:.97);const p=c.position.clone().multiplyScalar(k*.985);const p0=c.position.clone().multiplyScalar(Math.max(0,k-.2)*.985);p.y-=.5*k*(1-k);p.x+=1.0*k*(1-k);
     const nr=Math.max(.12,1-k);fr.add(p0.x,p0.y,p0.z,p.x,p.y,p.z,C.back,1.3,.035*nr,0);fd.add(p.x,p.y,p.z,.30*nr+.03,C.back,2.4);fd.add(p.x,p.y,p.z,.9*nr+.05,C.back,.35);
     const fl=Math.exp(-a*2.2);lights[9].set(0,0,Math.min(2.2,slow),4.5*fl+(slow<2.4?1:0));lc[9].set(1,.28,.08);if(a<.5)w.d.add(0,0,0,2.2*fl,C.back,2*fl)}
   dust(t);
   const U=cm.uniforms;U.t.value=t+(mode=='end'?-222:0);U.cp.value.copy(c.position);U.iv.value.copy(c.matrixWorld);c.updateProjectionMatrix();U.ip.value.copy(c.projectionMatrixInverse);
   const cl=mode=='end'?ss(t0(32)+3.4,t1(32)+1.2,t):0;U.den.value=1-cl*.985;U.core.value=mode=='end'?cl*2+.4:0;
   if(mode=='end'){const k=.35+.65*cl;w.d.add(0,0,0,.55*k,C.core,1.8*k);fd.add(0,0,0,.16,C.core,3*cl);}
   A.fsq(cm,crt);w.e();fr.end();fd.end();FX.bloom=.55;FX.exp=1.25;return[w.s,c]};
  if(want('cloud'))shot('cloud',0,t=>cloud(t,'a'),{fi:1.4,fo:.25});
  var S0={end:t0(32)-.25};if(want('end'))shot('end',S0.end,t=>{const r=cloud(t,'end');return r},{fi:.7,fo:2.0});
 }
 // ---------- title ----------
 if(want('title')){const w=newS(1200,800),c=cam(40);
  shot('title',t0(4)-.2,(t,a)=>{w.b();look(c,0,0,10,0,0,0);
   for(let i=0;i<260;i++){const te=i*.045-2,ag=a-te;if(ag<0||ag>5)continue;const y=(hash(i*3)-.5)*7.4,z=-3+hash(i*3+1)*4,sp=6+3*hash(i*3+2),x=-11+sp*ag;w.st.add(x-1.6,y,z,x,y,z,C.al,.38*(.4+.6*hash(i+9)),.016,0);w.d.add(x,y,z,.09,C.al,.7)}
   const tb=t1(4)+.5-(t0(4)-.2),x0=-.0;const q=a-tb;if(q>-2.2&&q<3){const x=q<0?q*7:-q*7;w.st.add(q<0?x-1.6:x+1.6,-1.55,1,x,-1.55,1,q<0?C.al:C.back,1.2,.022,0);w.d.add(x,-1.55,1,.16,q<0?C.al:C.back,1.8);if(q>=0)w.d.add(0,-1.55,1,.3+q*2,C.back,1.6*Math.exp(-q*4))}
   w.e();FX.over=()=>{const k=ss(.3,1.5,a);const g=A.g;const gr=g.createLinearGradient(0,440,0,600);gr.addColorStop(0,'#fff1c4');gr.addColorStop(.5,'#f1c25a');gr.addColorStop(1,'#b57a1e');A.text("Rutherford’s Gold Foil",960,505,{s:128,w:600,f:'Fr',c:gr,a:k,ls:lerp(6,0,ss(.3,4,a)),sh:30});A.text('How we found out what’s inside an atom',960,625,{s:38,w:400,c:'#e9e4d8',a:ss(1.6,2.6,a)})};return[w.s,c]},{fi:.4,fo:.5})}

 // ---------- soft "pudding" atoms ----------
 const pud=(op=.62)=>new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{n3:{value:n3},t:{value:0},op:{value:op},hot:{value:0},k:{value:1},tint:{value:new T.Color(1,1,1)}},vertexShader:`varying vec3 n,p,o;void main(){vec4 q=vec4(position,1.);
   #ifdef USE_INSTANCING
   q=instanceMatrix*q;
   #endif
   o=position+q.xyz*.31;n=normalize(normalMatrix*normal);vec4 m=modelViewMatrix*q;p=m.xyz;gl_Position=projectionMatrix*m;}`,
  fragmentShader:`precision highp sampler3D;uniform sampler3D n3;uniform float t,op,hot,k;uniform vec3 tint;varying vec3 n,p,o;void main(){vec3 v=normalize(-p),N=normalize(n);float c=max(dot(N,v),0.);float m=texture(n3,o*.22+vec3(0.,t*.01,0.)).r;m=.7*m+.3*texture(n3,o*.6).r;
   vec3 L=normalize(vec3(-.5,.8,.55));float df=.5+.5*dot(N,L);float sp=pow(max(dot(reflect(-L,N),v),0.),40.);vec3 A=mix(vec3(.85,.26,.05),vec3(1.,.68,.26),smoothstep(.3,.7,m))*tint;vec3 col=A*(.16+1.05*df*df)+vec3(1.,.76,.45)*tint*pow(1.-c,2.6)*1.1+vec3(1.,.9,.75)*sp*.35;col=mix(col,vec3(1.55,.72,.2)*(.35+.8*c),hot);
   float a=op*(1.-exp(-c*2.4))*(.75+.5*m)+pow(1.-c,3.)*.25*op*2.*smoothstep(0.,.12,c);gl_FragColor=vec4(col*k,clamp(a+hot*.3,0.,1.));}`});
 {const w=newS(800,400),c=cam(36);const mb=pud(.72),mf=pud(.5);const G=new T.SphereGeometry(2,96,64);mb.side=T.BackSide;const back=new T.Mesh(G,mb),front=new T.Mesh(G,mf);back.renderOrder=1;front.renderOrder=4;
  const eg=new T.InstancedMesh(new T.SphereGeometry(.085,24,16),new T.MeshStandardMaterial({color:0x2f7dff,roughness:.25,metalness:.0,emissive:0x0a3cc0,emissiveIntensity:1.1}),79);const P=pack(79,.40).map(p=>p.map(x=>x*1.72));const M=new T.Matrix4();const grp=new T.Group();grp.add(back,eg,front);
  const dl=new T.DirectionalLight(0xffffff,3);dl.position.set(-3,5,4);w.s.add(grp,dl,new T.AmbientLight(0x8090c0,1));
  const at=(t)=>{P.forEach((p,i)=>{M.makeTranslation(p[0]+.03*Math.sin(t*1.7+i),p[1]+.03*Math.cos(t*1.3+i*2),p[2]);eg.setMatrixAt(i,M)});eg.instanceMatrix.needsUpdate=true;grp.rotation.y=t*.16;mb.uniforms.t.value=mf.uniforms.t.value=t};
  if(want('pud')){shot('pud',t0(8)-.25,(t,a,d)=>{w.b();at(t);const k=ss(0,d,a);look(c,lerp(-2.2,.8,k),lerp(1.4,.5,k),lerp(10.5,7.6,k),0,0,0);w.e();FX.exp=1.2;
    FX.over=()=>{const e=t0(8);A.text('positive charge,',330,330,{s:36,a:win(t,e+4.3,e+10.2),c:'#ffc987'});A.text('spread out',330,378,{s:36,a:win(t,e+4.3,e+10.2),c:'#ffc987',al:'center'});A.text('electrons',1590,760,{s:36,a:win(t,e+7.4,e+10.2),c:'#9dbdff'});A.note('The pre-1911 idea, often called the “plum pudding” model',win(t,e+1,e+10.2))};return[w.s,c]},{fi:.6});
   shot('pud2',t0(9)-.2,(t,a,d)=>{w.b();at(t);const k=ss(0,d,a);look(c,lerp(-1.6,1.4,k),lerp(1.0,.5,k),9.4,0,0,0);
    for(let i=0;i<14;i++){const ag=a-.5-i*.42;if(ag<0)continue;const y=[.15,-.6,.8,-1.2,.4,-.25,1.1,-.9,.0,.6,-1.5,1.4,-.4,.9][i],z=(hash(i+40)-.5)*1.4,x=-9+ag*7;w.st.add(Math.max(-9,x-7),y,z,x,y,z,C.al,.8,.022,0);w.d.add(x,y,z,.2,C.al,2)}
    w.e();FX.exp=1.2;FX.over=()=>A.note('One atom bends the path by about a hundredth of a degree at most (calculated)',win(t,t0(9)+3.2,t1(9)+.2));return[w.s,c]})}
 }
 // ---------- through the foil ----------
 if(want('foilin')){const w=newS(1500,600),c=cam(46,.05,200);const m=pud(.55);const im=new T.InstancedMesh(new T.SphereGeometry(.40,28,20),m,2600);const M=new T.Matrix4();const e1=.707;im.renderOrder=2;im.frustumCulled=false;w.s.add(im);
  const cells=[];for(let i=0;i<64;i++)for(let j=-3;j<=3;j++)for(let k=-5;k<=2;k++){if((i+j+k+80)%2)continue;cells.push([i*e1,j*e1,k*e1])}
  shot('foilin',t0(10)-.2,(t,a,d)=>{w.b();m.uniforms.t.value=t;const X=a*5.2-2;const off=0;const vis=[];for(const p of cells){const x=p[0];if(x<X-9||x>X+30)continue;vis.push([x,p[1],p[2]])}
    const cx=X-3.2,cy=.55,cz=2.6;vis.sort((a,b)=>((b[0]-cx)**2+(b[1]-cy)**2+(b[2]-cz)**2)-((a[0]-cx)**2+(a[1]-cy)**2+(a[2]-cz)**2));
    let n=0;for(const p of vis){if(p[2]>1.4||Math.hypot(p[0]-cx,p[1]-cy,p[2]-cz)<1.1)continue;M.makeTranslation(...p);im.setMatrixAt(n++,M)}im.count=n;im.instanceMatrix.needsUpdate=true;
    const path=x=>[.05*Math.sin(x*.9)+.03*Math.sin(x*2.3+1)+.004*x,.04*Math.sin(x*1.1+2)];let px=X-14,pp=path(px);for(let i=1;i<=70;i++){const x=X-14+i*.2,q=path(x);w.st.add(px,pp[0]+.2,pp[1]+.35,x,q[0]+.2,q[1]+.35,C.al,.9*i/70,.016);px=x;pp=q}w.d.add(px,pp[0]+.2,pp[1]+.35,.13,C.al,3);
    look(c,cx,cy,cz,X+3.5,.1,-.4);w.e();FX.exp=1.1;FX.bloom=.45;
    const e=t0(10);FX.over=()=>{const u=ss(e+2.5,e+3.2,t);const g=A.g;if(u>0){const x=1310,y=905,l=520,an=.0152*1.0;g.save();g.globalAlpha=u;g.strokeStyle='rgba(255,255,255,.45)';g.lineWidth=2;g.setLineDash([8,8]);g.beginPath();g.moveTo(x,y);g.lineTo(x+l,y);g.stroke();g.setLineDash([]);g.strokeStyle='#5dffa8';g.lineWidth=4;g.beginPath();g.moveTo(x,y);g.lineTo(x+l*lerp(0,1,u),y-l*an*u*1.15);g.stroke();g.restore();A.text('about 1°, drawn to scale',x+l/2,y-48,{s:32,a:u,c:'#a8ffd0'})}A.note('Wobble exaggerated. Foil about 1,700 atomic layers thick.',win(t,e+.3,t1(10)+.4))};
    return[w.s,c]},{fi:.3,fo:.3})}

 // ---------- the view down the microscope ----------
 {const w=newS(10,500),c=new T.OrthographicCamera(-16/9,16/9,1,-1,-5,5);c.position.z=1;const bg=new T.Mesh(new T.PlaneGeometry(4,2.2),new T.ShaderMaterial({depthWrite:false,uniforms:{n3:{value:n3},k:{value:1}},vertexShader:'varying vec2 p;void main(){p=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`precision highp sampler3D;uniform sampler3D n3;uniform float k;varying vec2 p;void main(){float r=length(p);float m=texture(n3,vec3(p*1.7,.3)).r*.6+texture(n3,vec3(p*7.,.7)).r*.4;float in_=1.-smoothstep(.84,.86,r);float e=exp(-abs(r-.855)*60.)*.05;gl_FragColor=vec4((vec3(.012,.035,.024)*(.4+1.3*m)*in_+vec3(.5,.45,.35)*e)*k,1.);}`}));bg.renderOrder=0;w.s.add(bg);
  const flash=(x,y,a,col,b=1)=>{if(a<0||a>.8)return;const e=Math.exp(-a*7)*ss(-.01,.03,a);for(let j=0;j<3;j++)w.d.add(x+.004*(j-1),y+.003*(j%2),0,.085*b,col,1.6*e);w.d.add(x,y,0,.3*b,col,.25*e)};
  const field=(t,rate,seed)=>{for(let i=Math.floor((t-1)*rate);i<=t*rate;i++){if(i<0)continue;const te=(i+hash(i+seed))/rate;const a=hash(i*2+seed)*6.283,r=.8*Math.sqrt(hash(i*2+1+seed));flash(r*Math.cos(a),r*Math.sin(a),t-te,C.al)}};
  const z=k=>{c.zoom=k};
  if(want('scope')){shot('scope',t0(7)+2.9,(t,a,d)=>{w.b();const tc=t1(7);field(a,lerp(2,8,ss(0,d,a)),11);w.e();z(lerp(1,1.06,a/d));FX.bloom=.7;FX.over=()=>A.note('Simulated flashes, sped up',win(t,t0(7)+3.6,S[S.findIndex(s=>s.n=='pud')]?.t||t+9));return[w.s,c]},{fi:.5,fo:.4});
   shot('scope2',t0(11)-.2,(t,a)=>{w.b();field(a+5,22,71);w.e();z(1.03);FX.bloom=.7;FX.over=()=>A.text('straight ahead: flash after flash',960,1000,{s:34,a:ss(.2,.7,a),c:'#c9ffe2'});return[w.s,c]},{fi:.3,fo:.4});}
  if(want('dark'))shot('dark',t0(13)-.35,(t,a,d)=>{w.b();const e=t1(13);[[.22,.18,.45],[-.38,-.12,1.35],[.1,-.42,2.05]].forEach(([x,y,q])=>flash(x,y,t-e-q,C.al,1.25));w.e();z(lerp(1,1.12,a/d));bg.material.uniforms.k.value=1;FX.bloom=.8;FX.over=()=>A.text('the wrong side',960,1000,{s:34,a:win(t,t0(13)-.1,e+.35),c:'#cfcfcf'});return[w.s,c]},{fi:.4,fo:.2});}
 // ---------- one in 8,000 ----------
 if(want('one')){const w=newS(10,8200),c=cam(40,.02,300);const N=8000,nx=125,ny=64,sel=31*nx+61;
  shot('one',t0(14)-.2,(t,a,d)=>{w.b();const k=ss(.2,2.7,a);const X=i=>(i%nx-62)*.3+.05*(hash(i)-.5),Y=i=>((i/nx|0)-31.5)*.3+.05*(hash(i+9e4)-.5);const sx=X(sel),sy=Y(sel);
   for(let i=0;i<N;i++){if(i==sel)continue;const tw=.6+.4*Math.sin(a*3+hash(i)*6.28);w.d.add(X(i),Y(i),0,.12+.03*k,C.al,.75*tw*(1+.7*k))}
   w.d.add(sx,sy,.01,lerp(.2,1.0,k),C.back,3.2);w.d.add(sx,sy,.01,lerp(.1,.3,k),C.white,1.5);
   const z=Math.exp(lerp(Math.log(1.6),Math.log(34),k));look(c,lerp(sx,0,k),lerp(sy,-1.6,k),z,lerp(sx,0,k),lerp(sy,-1.6,k),0);w.e();FX.bloom=.5;
   FX.over=()=>{A.text('1 in 8,000',960,958,{s:76,w:600,f:'Fr',a:ss(1.4,2.1,a),c:'#ffb79c'});A.note('Measured with a platinum plate. Thick gold gave almost the same count.',ss(1.9,2.5,a))};return[w.s,c]},{fi:.2,fo:.3})}
 // ---------- many little nudges ----------
 if(want('walk')){const w=newS(16000,700),c=cam(38,.05,200);const NW=230,NS=60,P=[];for(let i=0;i<NW;i++){let y=0,z=0,v=0,q=0;const p=[[ -7,0,0]];for(let j=0;j<NS;j++){v+=gauss(i*1000+j,i*777+j+5e5)*.026;q+=gauss(i*313+j+9e5,i*91+j+3e5)*.026;y+=v*.21;z+=q*.21;p.push([-7+(j+1)*.21,y,z])}P.push(p)}
  const at=[];for(let i=0;i<360;i++)at.push([-6.8+hash(i)*12.4,(hash(i+1e3)-.5)*8,(hash(i+2e3)-.5)*7]);
  const zeros=[...Array(33)].map(()=>'0'.repeat(110));
  shot('walk',t0(17)-.25,(t,a,d)=>{w.b();const e=t0(17);const k=a/d;look(c,lerp(-3.5,1.5,ss(0,10,a)),lerp(2.2,1.2,k),lerp(10.5,12.5,k),-.4,0,0);const dim=1-.9*ss(e+6.0,e+6.8,t);
   for(const q of at)w.d.add(q[0],q[1],q[2],.55,C.gold,.13*dim);
   const head=a*17;for(let i=0;i<NW;i++){const h=clamp((head-i*.55),0,NS);const n=Math.floor(h);const p=P[i];for(let j=Math.max(0,0);j<n;j++)w.st.add(...p[j],...p[j+1],C.al,.20*dim,.013);if(n<NS&&h>0)w.d.add(...p[n],.14,C.al,1.4*dim)}
   w.e();FX.bloom=.45;FX.over=()=>{const u=ss(e+6.2,e+6.9,t);if(u>0){const g=A.g;const n=Math.floor(3630*ss(e+6.4,e+9.6,t));for(let r=0;r<33;r++){const m=clamp(n-r*110,0,110);if(m>0)A.text('0'.repeat(m),96,44+r*28.5,{s:26.6,w:400,al:'left',c:'rgba(255,255,255,.26)',a:u,sh:0,ls:-.35})}
     A.text('one in a number with about 3,600 zeros',960,540,{s:62,w:600,f:'Fr',a:ss(e+7.4,e+8.1,t),c:'#fff',sh:60})}
    A.note('Nudges exaggerated',win(t,e+.6,e+6));A.note('Our estimate of the odds of being turned right around by a pile-up of tiny nudges in the foil',ss(e+7.6,e+8.3,t))};return[w.s,c]},{fi:.4,fo:.2});
  shot('hit',t0(18)-.3,(t,a,d)=>{w.b();const hit=t0(18)+1.72;look(c,3.6,1.5,7.6,-.4,0,0);const q=t-hit;const x=q<0?q*9:-q*7;if(q<0||1){w.st.add(x+(q<0?-2:2),0,0,x,0,0,q<0?C.al:C.back,1.5,.035,0);w.d.add(x,0,0,.32,q<0?C.al:C.back,2.4)}
   if(q>=0){for(let r=0;r<3;r++){const R=q*(5-r*1.3),al=.9*Math.exp(-q*3.2);for(let j=0;j<72;j++){const A0=j/72*6.283,A1=(j+1)/72*6.283;w.st.add(.1*R,R*Math.cos(A0),R*Math.sin(A0),.1*R,R*Math.cos(A1),R*Math.sin(A1),C.back,al*.5,.03)}}w.d.add(.1,0,0,3*Math.exp(-q*3)+.2,C.core,2.5*Math.exp(-q*3)+.4);FX.wh=.25*Math.exp(-q*14)}
   w.e();FX.bloom=.7;return[w.s,c]},{fi:.2,fo:.3})}

 // ---------- squeeze the charge ----------
 const e19=t0(19);
 // log10 of how many times smaller the ball is
 const sqz=t=>{const e=t0(20);let f=0;f+=.55*ss(e19+2.2,e19+9.8,t)+.0*0;f+=.45*ss(e-.3,e+.7,t);f+=1*ss(e+.95,e+1.85,t);f+=1*ss(e+1.95,e+2.8,t);const q=t0(21);f+=(Math.log10(3243.55)-3+.02)*ss(q+.1,q+1.5,t);f+=(Math.log10(Ratom/Rn)-Math.log10(3243.55)-.02)*ss(q+1.7,q+3.1,t);return f};
 const zoomL=t=>{let s=0;for(let i=0;i<16;i++)s+=sqz(t-.1-i*.075);const f=sqz(t);const z=s/16;const lag=Math.max(z,f-.75);const q=t0(21)+1.7;return Math.min(lag,Math.log10(3243.55)+.02+0*q)};
 if(want('sq')||want('nuc')){const w=newS(9000,900),c=cam(34,.05,400);const mb=pud(.75);const ball=new T.Mesh(new T.SphereGeometry(1,96,64),mb);ball.renderOrder=2;w.s.add(ball);const R0=2.15;
  const nuc=new T.Group();const NP=pack(197,.33);let ext=0;NP.forEach(p=>ext=Math.max(ext,Math.hypot(...p)));const nm=new T.MeshPhysicalMaterial({color:0xffffff,roughness:.35,clearcoat:.6,clearcoatRoughness:.3});const ni=new T.InstancedMesh(new T.SphereGeometry(.185/ext,20,14),nm,197);const M=new T.Matrix4();NP.forEach((p,i)=>{M.makeTranslation(p[0]/ext*.9,p[1]/ext*.9,p[2]/ext*.9);ni.setMatrixAt(i,M);ni.setColorAt(i,hash(i+5)<.401?tmp.setRGB(1,.30,.07):tmp.setRGB(.42,.45,.55))});nuc.add(ni);const kl=new T.DirectionalLight(0xfff0dd,4.2);kl.position.set(-4,5,5);const rl=new T.DirectionalLight(0x6fa0ff,2.2);rl.position.set(4,-1,-4);w.s.add(nuc,kl,rl,new T.AmbientLight(0x554433,1.2));
  const ys=[];for(let i=-9;i<=9;i++)ys.push(i*.27);
  if(want('sq'))shot('sq',e19-.3,(t,a,d)=>{w.b();nuc.visible=false;ball.visible=true;const f=sqz(t),z=zoomL(t);const r=R0*Math.pow(10,z-f);const Dd=Dfm/Ratom*R0*Math.pow(10,z);// head-on distance in display units
    look(c,lerp(-.9,.7,a/d),lerp(.9,.35,a/d),lerp(13.4,11.8,ss(0,5,a)),0,0,0);ball.scale.setScalar(r);ball.rotation.y=t*.12;const hot=ss(.2,3.6,f);mb.uniforms.hot.value=hot;mb.uniforms.t.value=t;mb.uniforms.op.value=lerp(.6,1,ss(0,3,f));w.d.add(0,0,-.2,r*2.2,C.gold,.16*hot);
    // ghost outlines of the earlier, bigger sizes
    for(let k=0;k<4;k++){const rk=R0*Math.pow(10,z-k);if(rk>9||rk<r*1.05)continue;const al=.55*(1-ss(4,8,rk))*ss(1.05,1.4,rk/r);for(let j=0;j<120;j+=2){const A0=j/120*6.283,A1=(j+1)/120*6.283;w.st.add(rk*Math.cos(A0),rk*Math.sin(A0),0,rk*Math.cos(A1),rk*Math.sin(A1),0,C.gold,al*.5,.016)}}
    const fade=ss(e19+.6,e19+1.6,t);let any=0;
    ys.forEach((y,i)=>{const o=ballPath(y,r,Dd),p=o.p,n=p.length/2-1;const bk=ss(1.2,1.75,o.ang);if(bk>.5)any++;const step=4;for(let j=0;j<n;j+=step){const q=Math.min(n,j+step);const u=j/n;tmp.copy(C.al).lerp(C.back,bk);w.st.add(p[2*j],p[2*j+1],0,p[2*q],p[2*q+1],0,tmp,(.20+.25*bk)*fade,.016)}
     for(let m=0;m<3;m++){const per=n+20;const j=((t*2.6/.04+hash(i+3)*per+m*per/3)%per);if(j<n){const b=Math.floor(j),u=j-b;const x=lerp(p[2*b],p[2*b+2]??p[2*b],u),yy=lerp(p[2*b+1],p[2*b+3]??p[2*b+1],u);w.d.add(x,yy,.02,.15,bk>.5?C.back:C.al,2*fade)}}});
    w.e();FX.bloom=.55;FX.exp=1.15;
    FX.over=()=>{const n=Math.pow(10,f);const e=t0(20),q=t0(21);const lab=n<1.5?'full-size atom':n>16000?'20,000× smaller':`${n<20?n.toFixed(0):n<200?Math.round(n/5)*5:n<2000?Math.round(n/50)*50:Math.round(n/100)*100}`.replace(/\B(?=(\d{3})+$)/g,',')+'× smaller';
      A.text(lab,960,955,{s:58,w:600,f:'Fr',a:fade,c:n>3243?'#ffb79c':'#ffe2ae'});A.note('Same total charge throughout. Paths calculated from the electric push. The view zooms in as the ball shrinks.',fade)};
    return[w.s,c]},{fi:.5});
  if(want('nuc')){const w2=w;shot('nuc',t0(22)-.35,(t,a,d)=>{w.b();ball.visible=false;nuc.visible=true;const k=ss(0,d,a);nuc.rotation.set(.3,t*.25,0);nuc.scale.setScalar(1);look(c,lerp(-1.5,.9,k),lerp(.8,.2,k),lerp(9.5,5.4,k),0,0,0);w.d.add(0,0,-1.2,3.4,C.core,.28);w.d.add(0,0,-1.5,6,C.back,.10);
    // alpha particles rebound from the push well before they touch it (closest approach is about 4 nuclear radii)
    for(let i=0;i<6;i++){const y=[.1,-.35,.6,-.15,.3,-.5][i],D=Dfm/Rn,tt=(a-1.2-i*.95)*7;if(tt<-30||tt>40)continue;const u=(tt)/D;const p=kepler(Math.abs(y)*1.6/D,u),p0=kepler(Math.abs(y)*1.6/D,u-.28);const sg=Math.sign(y),z=(hash(i)-.5);const cc=u<0?C.al:C.back;w.st.add(p0[0]*D,p0[1]*D*sg,z,p[0]*D,p[1]*D*sg,z,cc,1.1,.03,0);w.d.add(p[0]*D,p[1]*D*sg,z,.2,cc,2)}
    w.e();FX.bloom=.4;FX.exp=1.1;const e=t0(22);FX.over=()=>{A.text('the nucleus',960,930,{s:74,w:600,f:'Fr',a:ss(t1(22)-.9,t1(22)-.1,t),c:'#ffe2ae'});A.note('Modern picture of a gold nucleus: 79 protons, 118 neutrons',win(t,e+.8,t1(22)-1.1))};return[w.s,c]},{fi:.4,fo:.25})}
 }
 // ---------- most miss, a few swerve, one returns ----------
 if(want('nz')||want('nuc2')){const w=newS(16000,2600),c=cam(34,.0005,4000);const atom=pud(.2);
  const atomR=Ratom/Dfm; // atom radius in units of D
  const N=900,B=[];for(let i=0;i<N;i++){B.push([Math.sqrt(hash(i*5+1)),hash(i*5+2)*6.283,hash(i*5+3)])}
  shot('nuc2',t0(23)-.3,(t,a,d)=>{w.b();const e3=t0(24);const zl=ss(e3-1.7,e3+.9,t); // log zoom from whole atom to the core
   const scale=Math.exp(lerp(Math.log(2.3/atomR),Math.log(.5),zl)); // display units per D
   const an=lerp(-.25,.3,a/d);look(c,Math.sin(an)*11,lerp(1.2,.7,a/d),Math.cos(an)*11,0,0,0);
   // electron haze of the atom
   const ra=atomR*scale;const ha=1-ss(3,9,ra);if(ha>.01){for(let i=0;i<700;i++){const r=ra*Math.min(1.25,-Math.log(1-hash(i*7)*.97)*.33+.05),u=hash(i*7+1)*2-1,p=hash(i*7+2)*6.283+t*.1,q=Math.sqrt(1-u*u);w.d.add(r*q*Math.cos(p),r*u,r*q*Math.sin(p),.28,C.el,.05*ha)}for(let j=0;j<120;j++){const A0=j/120*6.283,A1=(j+1)/120*6.283;const cx=Math.cos(an),sx=-Math.sin(an);w.st.add(ra*Math.cos(A0)*cx,ra*Math.sin(A0),ra*Math.cos(A0)*sx,ra*Math.cos(A1)*cx,ra*Math.sin(A1),ra*Math.cos(A1)*sx,C.el,.16*ha,.014)}}
   // the core: true size once zoomed in
   const rn=Rn/Dfm*scale;w.d.add(0,0,0,Math.max(.10,rn*3.2),C.core,1.8);w.d.add(0,0,0,Math.max(.05,rn*2.2),C.white,2.5);
   // shots. In display units they arrive over a disc of radius 2.6; what differs is how much atom that covers
   const v=5.2;
   for(let i=0;i<N;i++){const te=i*.05-3,tt=(a-te-1.9)*v;if(tt<-9||tt>11)continue;const r=2.6*B[i][0],ph=B[i][1];let b=r/scale;const u=tt/scale;
     const P=x=>{const p=b>400?[x,b]:kepler(b,x);return[p[0]*scale,p[1]*scale*Math.cos(ph),p[1]*scale*Math.sin(ph)]};
     const th=b>400?0:thetaOf(b);tmp.copy(C.al).lerp(C.back,ss(.9,1.7,th)*ss(-.4,.5,u));const segs=b>400?1:7,len=1.5/scale;let q=P(u-len);for(let s=1;s<=segs;s++){const p=P(u-len+len*s/segs);w.st.add(...q,...p,tmp,.75*s/segs*ss(-9,-7,tt)*(1-ss(8,11,tt)),.018,segs==1?0:(s-1)/s);q=p}w.d.add(...q,.11,tmp,1.2*ss(-9,-7,tt)*(1-ss(8,11,tt)))}
   // the near head-on one, timed to the words "comes back": impact parameter 0.035 D
   {const hit=t1(24)-.75,tt=(t-hit)*4.2;if(tt>-9&&tt<9&&zl>.98){let q=null;for(let s=0;s<=60;s++){const x=-9+(tt+9)*s/60;const p=kepler(.035,x/scale).map(k=>k*scale);const cc=x>0?C.back:C.al;if(q)w.st.add(q[0],q[1],0,p[0],p[1],0,cc,.95,.026);q=p}w.d.add(q[0],q[1],0,.26,tt>0?C.back:C.al,2.6);if(tt>0)w.d.add(-.1,0,0,1.4*Math.exp(-tt*.5),C.back,1.1*Math.exp(-tt*.5))}}
   w.e();FX.bloom=.55;
   FX.over=()=>{A.text('the core',0,0,{a:0});A.note('Core drawn far larger than life, so you can see it',win(t,t0(23)+.8,e3-1.6));const f=ss(e3+.8,e3+1.4,t);const wd=2*11*Math.tan(17*Math.PI/180)*16/9/scale*Dfm;A.note(`Zoomed in about ${Math.round(2*Ratom/wd/100)*100} times. Paths and core drawn to scale.`,f)};return[w.s,c]},{fi:.35,fo:.35})}

 // ---------- odds ----------
 if(want('odds')){const w=newS(4000,4000),c=cam(40,.05,300);
  shot('odds',t0(26)-.3,(t,a,d)=>{w.b();const e=t0(26),g=t0(27);const k=a/d;const out=ss(g-.6,g+.5,t);look(c,lerp(-2.5,-1.5,k),lerp(1.4,.9,k),6,7,0,-6);
   if(out<1)for(let i=0;i<240;i++){const x=-8+i*.75;for(let j=-1;j<=1;j++){const al=.20*(1-out)*(j==0?1.6:.55);w.d.add(x+(j?.37:0),j*.8,-1.5-(j==1?.1:0),.62,C.gold,al*(1-i/260));w.d.add(x+(j?.37:0),j*.8,-1.5,.05,C.core,al*3)}}
   for(let i=0;i<26;i++){const x=-20+((a*22+i*9.3)%190);w.st.add(x-5,.17+.12*Math.sin(i),-1.5,x,.17+.12*Math.sin(i),-1.5,C.al,.8*(1-out),.018,0)}
   w.e();FX.bloom=.5;FX.over=()=>{const o=1-out;const x=1330;A.text('1 in 20,000 bounce back',x,170,{s:50,a:win(t,e+2.0,g-.1,.6,.5),c:'#ffb79c'});A.text('1,700 layers of atoms on the way',x,245,{s:50,a:win(t,e+4.6,g-.1,.6,.5),c:'#ffe2ae'});A.text('1 in 34,000,000',x,360,{s:92,w:600,f:'Fr',a:win(t,e+8.4,g-.1,.6,.5)});A.text('at any one atom',x,435,{s:38,a:win(t,e+8.6,g-.1,.6,.5),c:'#ddd'});
     if(out>0){const G=A.g,u=ss(g-.1,g+1,t);G.save();G.globalAlpha=u;const gr=G.createRadialGradient(560,520,20,560,520,360);gr.addColorStop(0,'rgba(255,190,90,.30)');gr.addColorStop(.8,'rgba(220,130,40,.20)');gr.addColorStop(1,'rgba(200,110,30,.05)');G.fillStyle=gr;G.strokeStyle='rgba(255,200,120,.7)';G.lineWidth=2;G.beginPath();G.arc(560,520,360,0,7);G.fill();G.stroke();const p=ss(g+.6,g+1.2,t);G.fillStyle='#ff5a28';G.globalAlpha=p;G.beginPath();G.arc(560,520,3,0,7);G.fill();const rr=lerp(120,26,p);G.strokeStyle='#ff8a60';G.lineWidth=2.5;G.beginPath();G.arc(560,520,rr,0,7);G.stroke();G.restore();A.text('5,800× narrower',1370,480,{s:88,w:600,f:'Fr',a:ss(g+.5,g+1.2,t),c:'#ffb79c'});A.text('√34,000,000 ≈ 5,800',1370,580,{s:38,a:ss(g+1.2,g+1.8,t),c:'#ddd'})}
     A.note(t<g-.1?'Rutherford’s 1911 figure for foil 0.0004 mm thick':'A target 1/34,000,000 of the area is 1/5,800 of the width. Even this dot is drawn too big.',Math.max(win(t,e+1.5,g-.2),ss(g+1.3,g+1.9,t)))};return[w.s,c]},{fi:.35,fo:.3})}
 // ---------- the data ----------
 if(want('data')){const w=newS(2500,400),c=new T.OrthographicCamera(0,1920,0,-1080,-5,5);c.position.z=1;const D=[[150,33.1],[135,43],[120,51.9],[105,69.5],[75,211],[60,477],[45,1435],[37.5,3300],[30,7800],[22.5,27300],[15,132000]].reverse();const K=32;
  const X=a=>330+a/160*1180,Y=n=>820-(Math.log10(n)-1.2)/(5.4-1.2)*650,F=a=>K/Math.sin(a*Math.PI/360)**4;
  shot('data',t0(28)-.3,(t,a,d)=>{w.b();const e=t0(28);const cv=ss(e+1.4,e+5.2,t);const n=240;
   D.forEach(([an,N],i)=>{const q=t-(e+6.2+i*.4);if(q<0)return;const x=X(an),y=-Y(N);w.d.add(x,y,.1,30,C.al,2.2);w.d.add(x,y,.1,30+80*Math.min(1,q*2),C.al,1.5*Math.exp(-q*5))});
   w.e();FX.bloom=.45;FX.vig=.4;FX.over=()=>{const G=A.g,u=ss(e-.1,e+.8,t)*(1-ss(t1(28)+.6,t1(28)+1,t));G.save();G.globalAlpha=u;G.strokeStyle='rgba(255,255,255,.35)';G.lineWidth=2;G.beginPath();G.moveTo(330,160);G.lineTo(330,840);G.lineTo(1560,840);G.stroke();G.save();G.strokeStyle='#ffc862';G.lineWidth=5;G.shadowColor='#ff9a20';G.shadowBlur=18;G.beginPath();for(let i=0;i<=n*cv;i++){const an=13.2+(158-13.2)*i/n;G.lineTo(X(an),Y(F(an)))}if(cv>0)G.stroke();G.restore();G.strokeStyle='rgba(255,255,255,.08)';for(const n of[100,1000,1e4,1e5]){G.beginPath();G.moveTo(330,Y(n));G.lineTo(1560,Y(n));G.stroke()}G.restore();
     for(const n of[100,1000,1e4,1e5])A.text(n.toLocaleString('en-US'),305,Y(n),{s:28,w:400,al:'right',c:'#bbb',a:u});for(const n of[30,60,90,120,150])A.text(n+'°',X(n),875,{s:28,w:400,c:'#bbb',a:u});
     A.text('relative number of flashes',345,125,{s:32,al:'left',c:'#ddd',a:u});A.text('how far the particle was turned',X(80),930,{s:32,c:'#ddd',a:u});
     A.text('Rutherford’s formula',X(38),Y(9000),{s:36,al:'left',c:'#ffd27a',a:ss(e+3.4,e+4.2,t)*u});A.text('measured, gold foil',X(62),Y(1300),{s:36,al:'left',c:'#8dffc0',a:ss(e+7.6,e+8.3,t)*u});
     A.note('Data: Geiger & Marsden, 1913, adjusted by them to a common scale. Each step up is ten times more.',u);
     // little picture of the swinging detector
     const cx=1450,cy=330,R=120,i=clamp(Math.floor((t-e-6.2)/.4),0,10),fr=clamp((t-e-6.2)/.4-i),an=lerp(D[i][0],D[Math.min(10,i+1)][0],ss(.3,1,fr))*Math.PI/180;G.save();G.globalAlpha=u*ss(e+5,e+5.8,t);G.strokeStyle='rgba(255,255,255,.25)';G.lineWidth=2;G.beginPath();G.arc(cx,cy,R,0,-Math.PI,true);G.stroke();G.strokeStyle='#5dffa8';G.lineWidth=4;G.beginPath();G.moveTo(cx-190,cy);G.lineTo(cx,cy);G.lineTo(cx+R*Math.cos(an),cy-R*Math.sin(an));G.stroke();G.strokeStyle='#ffc64d';G.lineWidth=6;G.beginPath();G.moveTo(cx,cy-34);G.lineTo(cx,cy+34);G.stroke();G.translate(cx+R*Math.cos(an),cy-R*Math.sin(an));G.rotate(-an);G.fillStyle='#e8e8e8';G.fillRect(2,-20,7,40);G.fillStyle='#999';G.fillRect(9,-8,34,16);G.restore()};return[w.s,c]},{fi:.3,fo:.3})}
 // ---------- quarks ----------
 if(want('quark')){const w=newS(3000,900),c=cam(36);const pm=pud(.55);pm.uniforms.tint.value.setRGB(1,.62,.85);const ball=new T.Mesh(new T.SphereGeometry(1.7,96,64),pm);ball.renderOrder=2;w.s.add(ball);const qp=(i,t)=>{const a=t*(1.1+.13*i)+i*2.1,b=t*.8+i*1.7;return[.85*Math.cos(a)*Math.cos(b*.6),.75*Math.sin(a*1.1),.8*Math.sin(b)*Math.cos(a*.5)]};
  shot('quark',t0(31)-.3,(t,a,d)=>{w.b();const e=t0(31),q=t1(31)-1.6;const k=a/d;look(c,lerp(-2,1.6,ss(0,d,a)),lerp(1.2,.4,k),lerp(10.5,8.2,k),0,0,0);const op=ss(q-.6,q+.8,t);pm.uniforms.op.value=lerp(.95,.28,op);pm.uniforms.t.value=t;ball.rotation.y=t*.2;
   for(let i=0;i<3;i++){const p=qp(i,t),al=.12+op;w.d.add(...p,.42,i==2?C.el:C.back,2.2*al);w.d.add(...p,.13,C.white,2.5*al);const r=qp((i+1)%3,t);w.st.add(...p,...r,C.gold,.35*op,.05)}
   for(let i=0;i<140;i++){const te=e+.5-t0(31)+.3+i*.1,tt=(a-te-1)*8;if(tt<-9||tt>10)continue;const y=(hash(i*3)-.5)*3.2,z=(hash(i*3+1)-.5)*1.8;const hard=i%6==3;const col=C.el;const xh=-.2+.6*hash(i);if(!hard||tt<xh){w.st.add(tt-1.5,y,z,tt,y,z,col,.9,.018,0);w.d.add(tt,y,z,.13,col,1.5)}else{const s=tt-xh,an=(1.0+1.3*hash(i*7))*(hash(i*9)<.5?-1:1),l=Math.min(1.5,s);w.st.add(xh+Math.cos(an)*(s-l),y+Math.sin(an)*(s-l),z,xh+Math.cos(an)*s,y+Math.sin(an)*s,z,C.back,1.2,.024,0);w.d.add(xh+Math.cos(an)*s,y+Math.sin(an)*s,z,.18,C.back,2);w.d.add(xh,y,z,.8,C.white,1.2*Math.exp(-s*1.2))}}
   w.e();FX.exp=1.1;FX.over=()=>{A.text('proton',960,170,{s:40,a:win(t,e+4.2,q-.6),c:'#ffd2a0'});A.text('quarks',960,900,{s:66,w:600,f:'Fr',a:ss(q+.9,q+1.5,t),c:'#ffc2a8'});A.note('Stanford Linear Accelerator, from 1967. Illustration, not to scale.',win(t,e+1.5,q+3))};return[w.s,c]},{fi:.35,fo:.3})}
 await macro(A,{shot,want,t0,t1,L,newS,cam,look,S});
 S.sort((a,b)=>a.t-b.t);return S}
