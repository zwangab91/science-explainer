// Every shot, its timing and its lettering. All times come from the recorded narration (timeline.json).
import * as THREE from 'three';import {World,U,BEAT,ground} from './world.js';import {Side} from './side.js';import {V,cl,sm,ss,mix,win} from './kit.js';
const PI=Math.PI,E=Math.E,AM=[1,.33,.02],CY=[.03,.42,1.05];
export async function film(C){const {R,X,W:PW,H:PH,K:k,cam,ren}=C;const L={};C.TL.lines.forEach(l=>L[l.i]=l);const T=(i,n=0)=>n<0?L[i].t1:L[i].s[n],DUR=C.TL.dur;
 const W=await World(R),S=Side(R);
 // ---------- light drawn on the snow
 const FX=new THREE.Group();W.S.add(FX);
 const gm=(c,o={})=>new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,uniforms:{c:{value:new THREE.Vector3(...c)},o:{value:1},cut:{value:1},from:{value:0},dash:{value:o.dash||0}},vertexShader:'attribute vec2 uv2;varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'varying vec2 u;uniform vec3 c;uniform float o,cut,dash,from;void main(){if(u.x>cut||u.x<from)discard;if(dash>0.&&fract(u.x*dash)>.55)discard;float d=abs(u.y-.5)*2.;float a=smoothstep(.62,.42,d)+.30*exp(-d*d*4.)*smoothstep(1.,.8,d);gl_FragColor=vec4(c*1.15,min(a,1.)*o);}'});
 // a flat ribbon through points [x,z,(y)], width w; u runs with length
 const ribbon=(pts,w,c,o={})=>{const n=pts.length,p=[],u=[],ix=[];let l=0;const cum=[0];for(let i=1;i<n;i++)cum.push(l+=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));for(let i=0;i<n;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+1)];let dx=b[0]-a[0],dz=b[1]-a[1];const q=Math.hypot(dx,dz)||1;dx/=q;dz/=q;for(const s of[-1,1]){p.push(pts[i][0]-dz*s*w,.035,pts[i][1]+dx*s*w);u.push(cum[i]/l,s*.5+.5)}if(i<n-1){const a=i*2;ix.push(a,a+1,a+2,a+1,a+3,a+2)}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));g.setIndex(ix);const m=new THREE.Mesh(g,gm(c,o));m.frustumCulled=false;m.visible=false;m.renderOrder=2;FX.add(m);return m};
 const P=(a,b)=>[a*U,-b*U];
 const show=(m,o,cut=1,from=0)=>{m.visible=o>.003;m.material.uniforms.o.value=o;m.material.uniforms.cut.value=cut;m.material.uniforms.from.value=from};
 const Arrow=(c)=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(7*3),3));g.setIndex([0,1,2,1,3,2,4,5,6]);const m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:2,uniforms:{c:{value:new THREE.Vector3(...c)},o:{value:1}},vertexShader:'void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform vec3 c;uniform float o;void main(){gl_FragColor=vec4(c*1.2,o);}'}));m.frustumCulled=false;m.visible=false;m.renderOrder=3;FX.add(m);
  m.set=(ax,az,bx,bz,o=1,w=.075,y=.05)=>{m.visible=o>.003;const dx=bx-ax,dz=bz-az,l=Math.hypot(dx,dz);if(l<.02){m.visible=false;return}const ux=dx/l,uz=dz/l,h=Math.min(.30*(w/.055),l*.5),hw=h*.52,sx=bx-ux*h,sz=bz-uz*h,p=g.attributes.position.array;[[ax-uz*w,az+ux*w],[ax+uz*w,az-ux*w],[sx-uz*w,sz+ux*w],[sx+uz*w,sz-ux*w],[sx-uz*hw,sz+ux*hw],[sx+uz*hw,sz-ux*hw],[bx,bz]].forEach((q,i)=>{p[i*3]=q[0];p[i*3+1]=y;p[i*3+2]=q[1]});g.attributes.position.needsUpdate=true;m.material.uniforms.o.value=o};return m};
 const posA=Arrow(AM),velA=Arrow(CY),a3=Arrow(CY),a4=Arrow(AM),a5=Arrow(CY);
 const lineP=ribbon([P(0,0),P(8.2,0)],.045,[.85,.92,1.05]),lineM=ribbon([P(0,0),P(-1.75,0)],.045,[.85,.92,1.05]),ticks=[];for(let i=-1;i<=8;i++)if(i)ticks.push([i,ribbon([[i*U,-.16],[i*U,.16]],.045,[.85,.92,1.05])]);
 const vert=ribbon([P(0,0),P(0,1.55)],.032,[.55,.75,1.0],{dash:14}),vertD=ribbon([P(0,0),P(0,-1.55)],.032,[.55,.75,1.0],{dash:14});
 const arcPts=(r,a,b,n=200)=>{const o=[];for(let i=0;i<=n;i++){const q=a+(b-a)*i/n;o.push(P(r*Math.cos(q),r*Math.sin(q)))}return o};
 const ringA=ribbon(arcPts(1,0,2*PI,360),.06,AM),ringW=ribbon(arcPts(1,0,2*PI,360),.03,[.7,.8,1]),wedA=ribbon(arcPts(.62,0,40*PI/180),.05,AM),wedB=ribbon(arcPts(.62,40*PI/180,110*PI/180),.05,CY),wedC=ribbon(arcPts(.80,0,110*PI/180),.05,[1,1,1]);
 const rays=[0,40,110].map(d=>ribbon([P(.16*Math.cos(d*PI/180),.16*Math.sin(d*PI/180)),P(Math.cos(d*PI/180),Math.sin(d*PI/180))],.032,[.9,.95,1.05]));
 const turnArc=ribbon(arcPts(.40,0,PI,120).map(q=>[q[0]+U,q[1]]),.045,CY);
 // walks with straight legs: (1 + i pi/n)^n, multiplied out
 const legs=n=>{let a=1,b=0;const o=[P(a,b)];for(let i=0;i<n;i++){const h=PI/n;[a,b]=[a-b*h,b+a*h];o.push(P(a,b))}o.end=Math.hypot(a,b);o.ang=Math.atan2(b,a);return o};
 const L10=legs(10),L100=legs(100),L1k=legs(1000);const r10=ribbon(L10,.06,[1,.07,.03]),r100=ribbon(L100,.05,[1,.42,.02]),r1k=ribbon(L1k,.05,[.01,.40,.05]);globalThis.LEG=[L10,L100,L1k].map(l=>[l.end,l.ang]);
 const step1=ribbon([P(1,0),P(1,.9)],.06,CY),hyp=ribbon([P(0,0),P(1,.9)],.045,[1,.07,.03]);
 const dashX=ribbon([[0,0],[0,1]],.05,AM),dashY=ribbon([[0,0],[0,1]],.05,CY);const setSeg=(m,a,b,w)=>{const p=m.geometry.attributes.position,dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz)||1;[[a,-1],[a,1],[b,-1],[b,1]].forEach(([q,s],i)=>p.setXYZ(i,q[0]-dz/l*s*w,.045,q[1]+dx/l*s*w));p.needsUpdate=true};
 // inward spiral e^{(-a+i)t}
 const SA=.17,spP=(()=>{const o=[];for(let i=0;i<=700;i++){const t=i/700*13.2,r=Math.exp(-SA*t);o.push(P(r*Math.cos(t),r*Math.sin(t)))}return o})(),spir=ribbon(spP,.05,AM);
 // the climbing path: tube in space, height = time
 const HZ=.42,Tube=(rf,t1)=>{class Q extends THREE.Curve{getPoint(s){const t=s*t1,r=rf(t)*U;return V(r*Math.cos(t),.06+t*HZ,-r*Math.sin(t))}}const g=new THREE.TubeGeometry(new Q,900,.055,8);const m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,uniforms:{cut:{value:1},o:{value:1},c:{value:V(1,.40,.05)}},vertexShader:'varying vec2 u;varying vec3 n,p;void main(){u=uv;vec4 q=modelViewMatrix*vec4(position,1.);p=q.xyz;n=normalMatrix*normal;gl_Position=projectionMatrix*q;}',fragmentShader:'varying vec2 u;varying vec3 n,p;uniform float cut,o;uniform vec3 c;void main(){if(u.x>cut)discard;float f=max(dot(normalize(n),normalize(-p)),0.);gl_FragColor=vec4(c*(.75+1.1*f)+vec3(1.4,1.1,.7)*exp(-(cut-u.x)*70.),o);}'}));m.frustumCulled=false;m.visible=false;W.S.add(m);m.t1=t1;return m};
 const hel=Tube(()=>1,6*PI),helS=Tube(t=>Math.exp(-SA*t),6*PI);
 const axis=new THREE.Mesh(new THREE.CylinderGeometry(.022,.022,8.4,8).translate(0,4.2,0),new THREE.MeshBasicMaterial({color:0x6f86b8,transparent:true,opacity:.6}));axis.visible=false;W.S.add(axis);
 const orb=new THREE.Mesh(new THREE.SphereGeometry(.13,24,16),new THREE.MeshBasicMaterial({color:new THREE.Color(9,5.5,2.2)}));orb.visible=false;W.S.add(orb);
 // a kitchen chair for the last scene
 const chair=new THREE.Group();{const m=new THREE.MeshStandardMaterial({color:0x7a3f1c,roughness:.55});const b=(x,y,z,w,h,d,rx=0)=>{const q=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);q.position.set(x,y,z);q.rotation.x=rx;q.castShadow=q.receiveShadow=true;chair.add(q)};b(0,.45,0,.44,.035,.42);for(const x of[-.19,.19]){b(x,.22,.17,.038,.45,.038);b(x,.47,-.19,.038,.95,.034,-.05);b(x,.17,0,.022,.03,.34)}b(0,.90,-.212,.40,.085,.022,-.05);b(0,.76,-.205,.40,.05,.018,-.05);b(0,.63,-.20,.40,.05,.018,-.05);b(0,.25,.17,.36,.03,.022);chair.rotation.y=.5;chair.position.y=-.03;chair.visible=false;W.S.add(chair)}
 // ---------- tracks of the walker: u is the clock t, v the true speed in metres a second
 const track=(f,u0,u1,beat)=>{const n=Math.ceil((u1-u0)/.004),ph=[0],s=[0];const at=u=>{const[a,b]=f(u);return P(a,b)};for(let i=1;i<=n;i++){const a=at(u0+(i-1)*.004),b=at(u0+i*.004),d=Math.hypot(b[0]-a[0],b[1]-a[1]);s.push(s[i-1]+d);ph.push(ph[i-1]+d/W.stride(d/(.004*beat)))}
  const o={u0,u1,at,phase:u=>{const q=cl((u-u0)/.004,0,n),i=Math.min(n-1,Math.floor(q));return .12+mix(ph[i],ph[i+1],q-i)},dir:u=>{const a=at(u-.002),b=at(u+.002);return Math.atan2(b[0]-a[0],b[1]-a[1])},v:u=>{const a=at(u-.002),b=at(u+.002);return Math.hypot(b[0]-a[0],b[1]-a[1])/(.004*beat)}};
  o.steps=[];let j=0;const last=o.phase(u1);for(let m=Math.ceil((o.phase(u0)-.0)*2)/2;m<last;m+=.5){const tg=m;while(j<n&&.12+ph[j+1]<tg)j++;const u=u0+j*.004,p=at(u),h=o.dir(u),L=(Math.round(m*2)%2==0)?1:-1;o.steps.push({u,x:p[0]+L*.095*Math.cos(h),z:p[1]-L*.095*Math.sin(h),h})}
  o.prints=(a,b)=>o.steps.filter(q=>q.u>=a&&q.u<=b+.02);return o};
 const cis=u=>[Math.cos(u),Math.sin(u)];
 const Tg=track(u=>[Math.exp(u),0],-.001,2.05,BEAT),Tb=track(u=>[Math.exp(-u),0],0,1.7,4.4),Tc=track(cis,-7,7,BEAT),Ts=track(u=>{const r=Math.exp(-SA*u);return[r*Math.cos(u),r*Math.sin(u)]},0,6,BEAT),Tz=track(cis,0,7,1.9),Ti=track(u=>[1.75-u,0],0,.75,2.4);
 const walk=(tr,u,tt)=>{const p=tr.at(u);W.pose(p[0],p[1],tr.dir(u),tr.v(u),tr.phase(u),tt);return p};
 const stand=(x,z,h,tt,sh=0,ph=0)=>W.pose(x,z,h,0,ph,tt,sh);
 // ---------- lettering
 const v2=p=>{const q=p.clone().project(cam);return[(q.x*.5+.5)*1920,(.5-q.y*.5)*1080,q.z]};
 const F={s:'Cor',i:'CorI',n:'Inter',b:'InterB',m:'KM',k:'KI'};const WH='255,255,255',AMs='255,190,96',CYs='120,214,255',GR='190,202,226',RD='255,140,110',GN='130,240,170';
 const shadow=a=>{X.shadowColor=`rgba(2,5,14,${.9*a})`;X.shadowBlur=16*k};
 const txt=(s,x,y,sz,f='n',a=1,col=WH,al='left',sp=0)=>{if(a<=.003)return;X.save();X.scale(k,k);X.font=`${sz}px ${F[f]}`;X.textAlign=al;X.textBaseline='alphabetic';X.letterSpacing=sp+'px';shadow(a);X.fillStyle=`rgba(${col},${a})`;X.fillText(s,x,y);X.shadowBlur=34*k;X.fillText(s,x,y);X.restore()};
 // formulas: ^{...} raises; letters in italics; colours per letter; alp(i) fades in the i-th sign
 const toks=s=>{const o=[];let up=0;for(let i=0;i<s.length;i++){const c=s[i];if(/^(cos|sin)/.test(s.slice(i))){for(let j=0;j<3;j++)o.push([s[i+j],up,1]);i+=2;continue}if(c=='^'&&s[i+1]=='{'){up++;i++;continue}if(c=='}'){up--;continue}o.push([c,up])}return o};
 const eq=(s,x,y,sz,a=1,{al='left',cols={},alp=null,base=WH}={})=>{if(a<=.003)return 0;const tk=toks(s);X.save();X.scale(k,k);X.textBaseline='alphabetic';let w=0;const g=tk.map(([c,up,rm],i)=>{const it=!rm&&/[a-zπψ]/i.test(c)&&!/[ħĤ]/.test(c),q=sz*(up?.66:1);X.font=`${q}px ${it?'KI':'KM'}`;const m=/[=×+]/.test(c)&&!up;const d=(c==' '?q*.22:X.measureText(c).width)+(m?q*.12:0)+(up&&it?q*.03:0);const r=[c,w+(m?q*.06:0),up?-sz*.40:0,X.font,rm];w+=d;return r});const x0=al=='center'?x-w/2:al=='right'?x-w:x;g.forEach(([c,dx,dy,f,rm],i)=>{const q=a*(alp?alp(i):1);if(q<=.003||c==' ')return;X.font=f;shadow(q);X.fillStyle=`rgba(${(!rm&&cols[c])||base},${q})`;X.fillText(c,x0+dx,y+dy);X.shadowBlur=36*k;X.fillText(c,x0+dx,y+dy)});X.restore();return w};
 const shade=(y0,y1,a,h=1080)=>{if(a<=.003)return;const g=X.createLinearGradient(0,y0*k,0,y1*k);g.addColorStop(0,`rgba(3,6,16,0)`);g.addColorStop(1,`rgba(3,6,16,${a})`);X.fillStyle=g;X.fillRect(0,Math.min(y0,y1)*k,PW,Math.abs(y1-y0)*k)};
 const at=(s,p,dx,dy,sz,f,a,c,al='center')=>{const q=v2(p);if(q[2]<1&&a>.003){if(f=='b'||f=='p'){X.save();X.scale(k,k);X.font=`${sz}px ${f=='p'?'KM':'InterB'}`;const w=X.measureText(s).width+sz*.9,x0=q[0]+dx-(al=='center'?w/2:sz*.45);X.fillStyle=`rgba(5,10,26,${.60*a})`;X.beginPath();X.roundRect(x0,q[1]+dy-sz*1.12,w,sz*1.55,sz*.5);X.fill();X.restore()}if(f=='p')f='m';}if(q[2]<1)txt(s,q[0]+dx,q[1]+dy,sz,f,a,c,al)};
 const cap=(s,y,a)=>{if(a<=.003)return;X.save();X.scale(k,k);X.font=`27px ${F.n}`;const w=X.measureText(s).width+36;X.fillStyle=`rgba(5,10,26,${.55*a})`;X.beginPath();X.roundRect(960-w/2,y-32,w,46,14);X.fill();X.restore();txt(s,960,y,27,'n',a,'232,238,250','center')};
 const eqAt=(s,p,dx,dy,sz,a,o={})=>{const q=v2(p);eq(s,q[0]+dx,q[1]+dy,sz,a,{al:'center',...o})};
 const n3=(x,d=3)=>x.toFixed(d).replace('-','−');
 // the clock: t, and what the power gives
 const clock=(t,f,val,a,col=AMs,note='')=>{if(a<=.003)return;shade(820,1080,.62*a);X.save();X.scale(k,k);X.translate(132,962);X.globalAlpha=a;X.lineWidth=5;X.strokeStyle='rgba(255,255,255,.28)';X.beginPath();X.arc(0,0,40,0,7);X.stroke();X.strokeStyle=`rgb(${col})`;X.lineWidth=6;X.beginPath();const fr=((t%1)+1)%1;X.arc(0,0,40,-PI/2,-PI/2+2*PI*(t>0&&fr<1e-6?1:fr));X.stroke();X.strokeStyle='#fff';X.lineWidth=4;X.lineCap='round';X.beginPath();X.moveTo(0,0);X.lineTo(29*Math.sin(2*PI*fr),-29*Math.cos(2*PI*fr));X.stroke();X.restore();
  eq('t = '+n3(t,2),204,978,46,a);const w=eq(f,452,978,60,a,{cols:{i:CYs}});eq('=  '+val,452+w+26,978,60,a,{base:col});if(note)txt(note,204,1026,24,'n',a*.85,GR)};
 const hide=()=>{W.S.fog.density=.010;FX.children.forEach(m=>m.visible=false);hel.visible=helS.visible=axis.visible=orb.visible=chair.visible=false;W.wk.visible=true;W.fireOn(true)};
 const camera=(p,l,f,up)=>{cam.position.set(...p);cam.fov=f;cam.up.set(...(up||[0,1,0]));cam.updateProjectionMatrix();cam.lookAt(...l);cam.updateMatrixWorld()};
 const lp=(a,b,t)=>a.map((x,i)=>mix(x,b[i],t));
 const world=(tt,o={},skip)=>{W.set(tt,o);W.cull(cam,false,skip);ren(W.S,{ex:o.ex??1.12,bloom:.42,thr:1.0,rad:.55});X.drawImage(R.domElement,0,0,PW,PH)};
 const tick=(i,o)=>{const q=ticks.find(e=>e[0]==i);show(q[1],o)};
 const nums=(a,list,sz=34)=>{for(const i of list)at(String(i).replace('-','−'),V(i*U,.02,.42),0,20,sz,'m',a,WH)};
 const TOP=(t,h=17.5,f=36,x=0,z=0)=>camera([x,h,z+.001],[x,0,z],f,[0,0,-1]);
 // key times
 const G0=T('a2',-1)+.35,G1=G0+BEAT,G2=T('a4')-1.65,G3=G2+BEAT,B0=T('b1',2)+.1,B1=T('b2')-.3,D0=T('d1',1)+2.75,E0=T('e1',3)+.42,E1=E0+PI*BEAT,Z0=T('z1',2)-.55;
 globalThis.KEY={G0,G1,G2,G3,B0,B1,D0,E0,E1,Z0};
 const cut={title:[T('h1',-1)+.05,T('h2')-.35]};
 const SH=[];const shot=(a,b,f)=>SH.push([a,b,f]);
 // ---------- 1. the clearing, title
 shot(0,T('h2')-.3,(t,a,b)=>{const q=t/7,ca=mix(1.15,.80,q),r=mix(19,14.5,q);const u=1.2+t/BEAT;walk(Tc,u,t);W.prints(Tc.prints(u-5.2,u));camera([r*Math.cos(ca),mix(12.5,8.2,q),r*Math.sin(ca)],[0,mix(2.6,3.6,q),0],mix(36,34,q));world(t);
  const o=win(cut.title[0],b-.05,t,.7,.5);shade(620,0,.55*o);txt('Euler’s Formula',960,250,140,'s',o,WH,'center',2);txt('What does an imaginary power mean?',960,330,48,'i',o*sm(.4,1.1,t-cut.title[0]),AMs,'center')});
 // ---------- 2. the riddle
 shot(T('h2')-.3,T('a1')-.6,(t,a,b)=>{const q=(t-a)/(b-a),u=-1.9+(t-a)/BEAT;const p=walk(Tc,((u+PI)%(2*PI))-PI,t);W.prints(Tc.steps.filter(s=>s.u>=0&&s.u<2*PI-.02));const an=mix(1.45,1.72,q);camera([9.6*Math.cos(an),1.35,9.6*Math.sin(an)],[0,2.55,0],36);world(t,{ex:.62});
  shade(640,0,.45);const c={i:CYs,'π':AMs};const h2=T('h2'),h21=T('h2',1),h22=T('h2',2),o=1-sm(T('h3')-.35,T('h3')+.05,t);
  const al=i=>i==0?sm(h2+.7,h2+1.2,t):i==2?sm(h21+1.0,h21+1.4,t):i==1?sm(h21+1.9,h21+2.4,t):sm(h22+.5,h22+.95,t);
  eq('e^{iπ} = −1',960,330,190,o,{al:'center',cols:c,alp:al});
  txt('2.718…',700,420,34,'n',o*al(0),GR,'center');txt('i = the square root of −1',960,470,34,'n',o*al(1),CYs,'center');txt('3.14159…',905,130,34,'n',o*al(2),AMs,'center');
  const h3=T('h3'),h32=T('h3',2),o3=win(h3-.05,T('h4')+.55,t,.35,.5);
  eq('e^{2} = e × e',960,250,120,o3,{al:'center'});const o4=o3*sm(h32+1.2,h32+1.8,t);eq('e^{i} = ?',960,430,120,o4,{al:'center',cols:c});
  const o5=win(T('h4',1)+.1,b,t,.5,.4);txt('Powers got a wider meaning.',960,300,64,'i',o5,WH,'center')});
 // ---------- 3. the rule
 const camA=(x,q)=>[[x+mix(-1.2,-2.4,q),mix(2.3,2.6,q),mix(9.2,9.6,q)],[x+.4,1.0,0]];
 shot(T('a1')-.6,T('a5')-.25,(t,a,b)=>{const tt=t<G1?t:t<G2?G1:t<G3?G1+t-G2:G1+BEAT;const u=t<G0?0:t<G1?(t-G0)/BEAT:t<G2?1:t<G3?1+(t-G2)/BEAT:2;const x=Math.exp(u)*U;
  if(u>0)walk(Tg,u,tt);else stand(U,0,PI/2,tt);W.prints(u>0?Tg.prints(0,u):[]);
  const o=sm(T('a1')+1.3,T('a1')+2.6,t);show(lineP,o,sm(T('a1')+1.0,T('a1')+3.2,t));for(let i=1;i<=8;i++)tick(i,o*sm(0,.2,t-T('a1')-1.2-i*.22));
  const rl=sm(T('a2',1)+.2,T('a2',1)+.8,t);posA.set(.55,.0,x-.28,0,sm(T('a2',1)+2.4,T('a2',1)+3,t)*.95);velA.set(x+.3,0,x+.3+Math.exp(u)*U*.9,0,rl*.95);
  const g2=win(T('a2',2)-.1,G0+.1,t,.4,.4);a4.set(.55,.75,2*U-.05,.75,g2);a5.set(2*U+.05,.75,3.8*U,.75,g2);
  const tr=x-U,follow=V(x,0,0);const q=sm(G1-.6,G2+.5,t);const cx=mix(2.1,x*.86-.9,sm(G0,G0+1.6,t));const z=mix(9.4,11.5,q);const pb=cl((t-G1)/(G2-G1)),pb2=cl((t-G3)/(b-G3));camera([cx-1.8+pb*.9+ pb2*1.2,2.3+.5*pb,z-pb*1.0-pb2*1.3],[cx,.75,0],mix(38,40,q));world(tt+ .0,{});
  nums(o,[1,2,3,4,5,6,7,8].filter(i=>t>T('a1')+1.2+i*.22));at('0',V(0,.02,.62),0,26,34,'m',o,WH);
  at('distance 1',V(U*.52,.05,0),0,-16,28,'b',win(T('a2',1)+2.6,G0,t),AMs);at('speed 1',V(U*1.55,.05,0),0,-16,28,'b',win(T('a2',1)+.4,G0,t),CYs);cap('speed 1: from one number to the next in one beat of the clock',1010,win(T('a2',1)+.6,T('a2',2)-.1,t));at('twice as far',V(U*1.3,.05,.75),0,56,28,'b',g2,AMs);at('twice as fast',V(U*2.75,.05,.75),0,56,28,'b',g2,CYs);
  clock(u,'e^{t}',n3(Math.exp(+u.toFixed(2))),sm(G0-.6,G0-.1,t),AMs,'speed is always equal to distance');
  if(t>G1&&t<G2){const o=win(T('a3',1)-.1,G2-.1,t,.35,.3);eqAt('e = 2.718…',V(x,1.95,0),0,-20,58,o,{base:AMs})}
  if(t>G3)eqAt('e × e = 7.389…',V(x,1.95,0),0,-20,54,sm(G3,G3+.4,t),{base:AMs})});
 // any number of beats: the clock is run back and forth
 shot(T('a5')-.25,T('b1')-.45,(t,a,b)=>{const ks=[[a,2],[a+.7,2],[a+2.6,.0],[a+3.6,.0],[a+5.0,.5],[a+6.2,.5],[a+7.6,1.5],[a+8.7,1.5],[b-.5,1.8],[b+.1,1.8]];let u=2;for(let i=0;i<ks.length-1;i++)if(t>=ks[i][0])u=mix(ks[i][1],ks[i+1][1],ss(ks[i][0],ks[i+1][0],t));const x=Math.exp(u)*U;walk(Tg,u,t*.35);W.prints(Tg.prints(0,2));const q=(t-a)/(b-a);camera([mix(-3.6,-2.2,q),mix(4.6,5.4,q),mix(7.6,8.4,q)],[mix(8.6,8.0,q),-1.9,-.6],46);show(lineP,1);for(let i=1;i<=8;i++)tick(i,1);posA.set(.55,0,x-.28,0,.95);velA.set(x+.3,0,x+.3+Math.exp(u)*U*.9,0,.5);world(t);nums(1,[1,2,3,4,5,6,7]);at('0',V(0,.02,.62),0,26,34,'m',1,WH);
  clock(u,'e^{t}',n3(Math.exp(+u.toFixed(2))),1,AMs,'t can be any number');txt('Other bases follow the same line, only slower or faster: 2 walks at 0.693 of the speed.',1840,1026,22,'n',.8*win(a+3.4,b,t),GR,'right')});
 // ---------- 4. minus
 shot(T('b1')-.45,T('c1')-.5,(t,a,b)=>{const u=cl((Math.min(t,B1)-B0)/4.4,0,9),x=Math.exp(-u)*U,tn=ss(T('b1',1)-.15,T('b1',1)+1.0,t),tt=t<B1?t:B1;if(t<B0)stand(U,0,PI/2+PI*tn,tt,win(T('b1',1)-.1,T('b1',1)+1.0,t,.2,.2),(t-T('b1',1))*.9);else walk(Tb,u,tt);W.prints(t<B0?[]:Tb.prints(0,u));
  const q=(t-a)/(b-a);camera([mix(3.9,1.0,q),mix(2.0,1.7,q),mix(8.4,6.6,q)],[mix(2.1,1.3,q),.85,0],36);show(lineP,1);for(let i=1;i<=4;i++)tick(i,1);const s=PI*tn,len=Math.exp(-u)*U*.88,o=1;posA.set(.5,0,x-.25,0,.9*sm(B0-.4,B0,t));const da=[Math.cos(s),-Math.sin(s)];velA.set(x+da[0]*.3,da[1]*.3,x+da[0]*(.3+len),da[1]*(.3+len),t<B0?.95:0);if(t>=B0)velA.set(x-.25,.32,x-.25-Math.max(0,len-.25),.32,.95);
  world(tt,{});nums(1,[1,2,3]);clock(u,'e^{−t}',n3(Math.exp(-u.toFixed(2))),win(B0-.5,T('b2')+.1,t,.4,.4),AMs,'speed is still equal to distance');
  const o1=sm(T('b2')-.1,T('b2')+.4,t);shade(560,0,.55*o1);[['e^{2t}','2: same way, twice the pace',.2],['e^{−t}','−1: turn around',1.3],['e^{it}','i: which way?',2.6]].forEach(([f,s,d],i)=>{const o=o1*sm(T('b2')+d,T('b2')+d+.4,t);eq(f,1040,150+i*105,78,o,{cols:{i:CYs}});txt(s,1220,146+i*105,40,'n',o,i==2?CYs:WH)})});
 // ---------- 5. the quarter turn
 shot(T('c1')-.5,T('d1')-.5,(t,a,b)=>{const t1=T('c1',2)+.2,tA=T('c1',3)-.1,tB=T('c2')-.1,qa=T('c3')+.05,qb=T('c3',1)+.15,qc=T('c4')-.35;let s=PI*ss(tA,tA+1.0,t);s=mix(s,0,ss(tB,tB+.8,t));if(t>qa)s=PI/2*ss(qa,qa+.75,t);if(t>qb)s=PI/2+PI/2*ss(qb,qb+.75,t);if(t>qc)s=PI-PI/2*ss(qc,qc+.8,t);
  const mv=[[tA,1],[tB,.8],[qa,.75],[qb,.75],[qc,.8]].reduce((m,[p,d])=>Math.max(m,win(p,p+d,t,.15,.15)),0);stand(U,0,PI/2+s,t,mv,t*.9);W.prints([]);const q=ss(T('c2')-1,T('c3')+.4,t),r=ss(T('c4')-.2,b,t);camera(lp(lp([U+.6,5.2,7.4],[U,9.4,4.6],q),[1.9,11.2,6.4],r),lp(lp([U+.6,.2,0],[U,0,-.3],q),[1.9,0,-1.1],r),36);
  const o=1;show(lineP,o);show(lineM,o);for(let i=-1;i<=4;i++)if(i)tick(i,o);const len=U*.86;velA.set(U+.32*Math.cos(s),-.32*Math.sin(s),U+len*Math.cos(s),-len*Math.sin(s),.98,.07);
  const lab=t>=tA-.1&&t<tB?1:0,ghost=(x,ang)=>{a3.set(U+.32*Math.cos(ang),-.32*Math.sin(ang),U+len*Math.cos(ang),-len*Math.sin(ang),x,.05)};ghost(.28*Math.max(win(tA,tB+.2,t),sm(qa,qa+.4,t)*(1-sm(qc,qc+.5,t))),0);
  if(t>tA&&t<tB)show(turnArc,.8,s/PI);else if(t>qa&&t<qc+1)show(turnArc,.9*(1-sm(qc+.3,qc+1,t)),s/PI);
  if(t>qc){show(vert,sm(T('c4')+.6,T('c4')+1.4,t),.80);}
  world(t,{moonI:1.15});nums(o,[-1,1,2,3]);
  at('× (−1)',V(U+1.7,.05,-1.5),20,0,44,'p',win(tA+.3,tB,t,.3,.3),CYs);
  const oe=win(T('c1',1)+.1,b,t,.4,.4);shade(330,0,.6*oe);eq('i × i = −1',960,130,96,oe,{al:'center',cols:{i:CYs}});
  at('× i',V(U+1.35,.05,-1.35),0,0,46,'p',win(qa+.35,qc+.2,t,.3,.3),CYs);at('× i',V(U-1.35,.05,-1.35),0,0,46,'p',win(qb+.35,qc+.2,t,.3,.3),CYs);
  const o4=sm(T('c4')+1.0,T('c4')+1.6,t);at('i : a quarter turn to the left',V(U+.35,.05,-U*.62),30,0,40,'b',o4,CYs,'left');at('off the number line',V(0,.05,-U*.80),34,0,30,'b',o4*sm(T('c4',2),T('c4',2)+.5,t),GR,'left');cap('A quarter turn to the right works too. That one is called −i.',1024,.9*win(T('c4',1)+.3,b,t,.5,.3))});
 // ---------- 6. walk with the fire at the left shoulder
 shot(T('d1')-.5,T('d2')-.5,(t,a,b)=>{const u=Math.max(0,(t-D0)/BEAT),tn=T('d1',1)+1.25,s=PI/2*ss(tn,tn+.9,t);if(t<D0)stand(U,0,PI/2+s,t,win(tn,tn+.95,t,.15,.15),t*.9);else walk(Tc,u,t);W.prints(t<D0?[]:Tc.prints(0,u));const[x,z]=P(Math.cos(u),Math.sin(u));
  const q=ss(D0+1.2,D0+4.6,t),an=mix(.42,.30,sm(D0,D0+4,t))-u*mix(1,.62,q)*1,r=mix(8.0,13.5,q);camera([r*Math.cos(an),mix(1.75,9.0,q),r*Math.sin(an)],[mix(x*.62,0,q),mix(1.0,.2,q),mix(z*.62,0,q)],mix(34,34,q));
  const sx=Math.cos(s+u),sy=Math.sin(s+u);show(ringA,.9*sm(D0,D0+.5,t),Math.min(1,u/(2*PI)));posA.set(.55*x/U,.55*z/U,x*.92,z*.92,.95*sm(D0-.4,D0+.2,t));const d=t<D0?s:u+PI/2;velA.set(x+.3*Math.cos(d),z-.3*Math.sin(d),x+.86*U*Math.cos(d),z-.86*U*Math.sin(d),.95);world(t);
  at('distance: always 1',V(x*.5,.05,z*.5),0,-18,28,'b',win(T('d1',3)-.2,b,t),AMs);at('step: always sideways',V(x+.6*U*Math.cos(d),.05,z-.6*U*Math.sin(d)),0,-22,28,'b',win(D0+.6,D0+4.2,t),CYs)});
 // ---------- 7. the objection
 shot(T('d2')-.5,T('e1')-.6,(t,a,b)=>{const q=(t-a)/(b-a);stand(U,0,PI,t);W.prints([]);TOP(t,mix(18.2,17.2,q),40,-1.0,-3.2);const s1=T('d2',1),s3=T('d2',3),s4=T('d2',4),s5=T('d2',5);
  show(ringW,.55,.5);const o=win(s1+.2,s3-.1,t,.4,.4);show(step1,o,sm(s1+.6,s1+2.0,t));show(hyp,o*sm(s1+2.0,s1+2.5,t));posA.set(.5,0,U-.3,0,.9*o);
  show(r10,sm(s3,s3+.3,t),ss(s3+.2,s3+3.2,t));show(r100,sm(s4,s4+.3,t),ss(s4+.1,s4+1.9,t));show(r1k,sm(s5,s5+.3,t),ss(s5+.1,s5+1.7,t));world(t,{moonI:1.1});
  at('1',V(U*.5,.05,0),0,52,32,'p',o,AMs);at('1.35',V(U*.5,.05,-U*.45),-56,-8,36,'p',o*sm(s1+2.3,s1+2.7,t),RD);at('one straight step',V(U,.05,-U*.5),22,0,28,'b',o*sm(s1+.9,s1+1.4,t),CYs,'left');
  const e=(l,s,c,d,dy)=>{const[x,z]=l.at(-1);const p=v2(V(x,.05,z));txt(s,1230,150+dy,34,'b',d,c);txt('ends '+n3(l.end,l.end>1.01?2:3)+' from the fire',1230,190+dy,26,'n',d,GR)};
  e(L10,'10 straight pieces',RD,sm(s3+1,s3+1.5,t),0);e(L100,'100 straight pieces',AMs,sm(s4+.4,s4+.9,t),100);e(L1k,'1,000 straight pieces',GN,sm(s5+.2,s5+.7,t),200);
  cap('More and more pieces, each one shorter: the path closes in on the circle.',1024,.9*sm(s5+.6,s5+1.2,t))});
 // ---------- 8. walk for pi
 shot(T('e1')-.6,T('e4')-.5,(t,a,b)=>{const u=cl((t-E0)/BEAT,0,PI),tt=t<E1?t:E1;if(u>0)walk(Tc,u,tt);else stand(U,0,PI,tt);W.prints(u>0?Tc.prints(0,u):[]);const[x,z]=P(Math.cos(u),Math.sin(u));
  const q=ss(E0-1,E1,t),e=ss(T('e2',1)+.6,T('e3')+1.2,t);const an=mix(1.25,1.95,q);const p0=[13.2*Math.cos(an),mix(9.6,4.6,q),mix(12,13.2,q)*Math.sin(an)],l0=[mix(.3,-.5,q),.35,mix(-.6,-.4,q)];camera(lp(p0,[.0,15.0,10.5],e),lp(l0,[0,0,-1.3],e),mix(34,35,e));
  show(lineP,1);show(lineM,1);for(const i of[-1,1,2])tick(i,1);show(ringW,.4*win(T('e1',2),E1,t,.5,.5));const pr=sm(T('e1',2)+.2,T('e1',2)+2.6,t)*(1-sm(E0-.3,E0,t));show(ringA,1,t<E0?pr*.5:Math.max(1e-4,u/(2*PI)));posA.set(.55*x/U,.55*z/U,x*.92,z*.92,.95*(1-.6*e));velA.set(x-.3*Math.sin(u),z-.3*Math.cos(u),x-.86*U*Math.sin(u),z-.86*U*Math.cos(u),.95*(1-sm(E1,E1+.5,t)));
  world(tt,{moonI:1+.15*e});nums(1,[1,2]);at('0',V(0,.02,.62),0,26,34,'m',1,WH);const hit=sm(T('e2',1)-.15,T('e2',1)+.15,t);at('−1',V(-U,.02,.5),0,hit*22+20,34+hit*44,'m',1,hit>.5?AMs:WH);
  eqAt('π = 3.14159…',V(0,.05,-U*1.0),0,-34,46,Math.max(win(T('e1',2)+1.6,E0+.2,t),e),{base:AMs});at('distance 1',V(x*.5,.05,z*.5),0,-18,28,'b',win(T('e1',1)-.1,T('e1',2),t),AMs);cap('speed 1: from one number to the next in one beat of the clock',1010,win(T('e1',1)+1.4,T('e1',3)-.3,t));at('speed 1',V(x-.6*U*Math.sin(u),.05,z-.6*U*Math.cos(u)),84,0,28,'b',win(T('e1',1)+1.2,T('e1',2),t),CYs);
  const re=Math.cos(+u.toFixed(2)),im=Math.sin(+u.toFixed(2));clock(u,'e^{it}',u>=PI?'−1':im<.0005?'1':n3(re,2)+' + '+n3(im,2)+'i',win(E0-.6,T('e3')-.2,t,.4,.4),AMs,u>=PI?'t = π':'on the line + off the line');
  const o=sm(T('e3')-.1,T('e3')+.5,t);shade(420,0,.62*o);eq('e^{iπ} = −1',960,190,150,o,{al:'center',cols:{i:CYs,'π':AMs}});txt('half a lap from 1',960,268,38,'i',sm(T('e3',2)-.1,T('e3',2)+.4,t),WH,'center')});
 // ---------- 9. it still behaves like a power
 shot(T('e4')-.5,T('f1')+1.3,(t,a,b)=>{const m1=T('e4',1),m2=T('e4',2);const f1=ss(m2+.2,m2+.9,t),f2=ss(m2+1.0,m2+1.8,t);const th=(40*f1+70*f2)*PI/180;const tt=t;stand(...P(Math.cos(th),Math.sin(th)),PI+th,tt,win(m2+.2,m2+1.8,t,.2,.2),t*1.5);W.prints([]);TOP(t,18,40,1.2,-1.6);show(ringW,.6);show(rays[0],1);show(rays[1],sm(m2+.5,m2+.9,t));show(rays[2],sm(m2+1.4,m2+1.8,t));show(wedA,1,f1);show(wedB,f2>0?1:0,f2);show(wedC,sm(m2+1.9,m2+2.3,t),1);world(t,{moonI:1.1});
  const o=sm(m1-.1,m1+.4,t);eq('e^{2} × e^{3} = e^{5}',1540,300,96,o,{al:'center'});txt('2 + 3 = 5',1540,372,36,'n',o*sm(m1+1.4,m1+1.9,t),GR,'center');
  at('40°',P3(1.26,20),0,12,38,'p',sm(m2+.7,m2+1.1,t),AMs);at('70°',P3(1.17,75),0,8,38,'p',sm(m2+1.5,m2+1.9,t),CYs);txt('40° + 70° = 110°',1540,560,60,'m',sm(m2+1.8,m2+2.3,t),WH,'center');txt('two turns, one after the other',1540,614,30,'n',sm(m2+1.8,m2+2.3,t),GR,'center')});
 // ---------- 10. cosine and sine
 shot(T('f1')+1.3,T('f2')-.5,(t,a,b)=>{a=T('f1')-.5;const u=mix(.55,1.05,ss(a,b,t)),q=(t-a)/(b-a);const dbl=(b-a)*0+1;const uu=.25+(t-a)*.075,[x,z]=P(Math.cos(uu),Math.sin(uu));W.pose(x,z,PI+uu,.26,(t-a)*.35,t);W.prints(Tc.prints(0,uu-.05));TOP(t,17.2,40,1.6,-1.4);show(ringW,.6);show(lineP,.8);show(lineM,.8);show(vert,.8);show(vertD,.8);const c=T('f1',1),o1=sm(c-.1,c+.4,t),o2=sm(c+1.1,c+1.6,t);setSeg(dashX,[0,0],[x,0],.06);setSeg(dashY,[x,0],[x,z],.06);show(dashX,o1);show(dashY,o2);posA.set(.5*x/U,.5*z/U,x*.9,z*.9,.75);world(t,{moonI:1.1});
  const c2=T('f1',2);at('how far across',V(x*.5,.05,0),0,64,30,'b',o1*(1-sm(c2-.2,c2+.1,t)),AMs);at('how far up',V(x,.05,z*.5),18,8,30,'b',o2*(1-sm(c2-.2,c2+.1,t)),CYs,'left');const oc=sm(c2-.05,c2+.3,t),os=sm(c2+.75,c2+1.1,t);at('cosine  '+n3(Math.cos(uu),2),V(x*.5,.05,0),0,68,34,'b',oc,AMs);at('sine  '+n3(Math.sin(uu),2),V(x,.05,z*.5),18,8,34,'b',os,CYs,'left');
  const o=sm(T('f1',3)-.1,T('f1',3)+.5,t);txt('Euler’s formula',1840,170,44,'s',o,WH,'right');const w=eq('e^{it} = cos t + i sin t',1840,270,72,o,{al:'right',cols:{i:CYs}});txt('Leonhard Euler, 1748',1840,330,30,'n',sm(T('f1',4)-.1,T('f1',4)+.4,t),GR,'right')});
 function P3(r,deg){const[a,b]=P(r*Math.cos(deg*PI/180),r*Math.sin(deg*PI/180));return V(a,.05,b)}
 // ---------- 11. a circle from above, a wave from the side
 const TELE=(q,o={})=>{const el=mix(PI/2-.0005,.035,q),d=mix(112,74,q);W.S.fog.density=.24/d;const y=mix(0,3.9,q);camera([0,y+d*Math.sin(el)*1,d*Math.cos(el)],[0,y,0],mix(7.4,8.6,q),[0,Math.cos(el),-Math.sin(el)])};const skip=(x,z)=>z>6;
 shot(T('f2')-.5,T('g1')-.6,(t,a,b)=>{W.wk.visible=false;W.prints(Tc.steps.filter(s=>s.u>=0&&s.u<2*PI-.02));stand(0,-30,0,t);W.wk.visible=false;const f1=T('f2',1),f2=T('f2',2);const q=ss(f1+1.3,f2+1.5,t);TELE(q);const n=ss(a+.6,f2+2.4,t);const uu=cl((t-a-.4)/(f2+2.6-a-.4))*6*PI;hel.visible=true;hel.material.uniforms.cut.value=uu/(6*PI);orb.visible=true;orb.position.set(U*Math.cos(uu),.06+uu*HZ,-U*Math.sin(uu));axis.visible=q>.3;axis.material.opacity=.6*sm(.4,1,q);world(t,{ex:mix(1,.62,q),moonI:1},skip);
  txt('from above: a circle',960,1010,42,'i',win(f1,f1+2.0,t,.35,.35),WH,'center');const o=sm(f2+.2,f2+.8,t);txt('from the side: a wave',960,1040,42,'i',o,WH,'center');at('time',V(0,8.4,0),0,-26,30,'b',o,GR);at('cos t',V(U,.06+4*PI*HZ,0),34,10,44,'k',0,AMs,'left')});
 // ---------- 12. inwards and around
 shot(T('g1')-.6,T('g1',2)-.25,(t,a,b)=>{const g1=T('g1',1),q=ss(g1-1.1,g1+.7,t),u=(t-a-.5)/BEAT;walk(Ts,Math.max(.001,u),t);W.prints(Ts.prints(0,u));
  if(q<=0){const s=sm(a,g1-1,t);camera([mix(4.5,1.2,s),mix(9.5,14,s),mix(11.5,8,s)],[0,0,-.2],36);show(spir,.95,ss(T('g1')+.5,g1-1.2,t));const[x,z]=Ts.at(Math.max(.001,u)),d=Ts.dir(Math.max(.001,u));velA.set(x+.3*Math.sin(d),z+.3*Math.cos(d),x+2.6*Math.sin(d),z+2.6*Math.cos(d),win(a+.4,g1-1.2,t));posA.set(.55*x/U,.55*z/U,x*.9,z*.9,win(a+.4,g1-1.2,t)*.8);world(t);const o=win(T('g1')+.3,g1-.9,t,.4,.3);shade(300,0,.5*o);eq('e^{(−0.17 + i)t}',960,140,84,o,{al:'center',cols:{i:CYs}});txt('a little inwards',830,205,30,'b',o*sm(T('g1')+1.4,T('g1')+1.8,t),AMs,'right');txt('mostly around',900,205,30,'b',o*sm(T('g1')+2.4,T('g1')+2.8,t),CYs)}
  else{const s=1.2,p0=V(1.2,14,8);const el=mix(1.05,.035,q),d=mix(16.2,74,q),y=mix(0,3.9,q);W.S.fog.density=.16/d;const az=.15*(1-q);camera([d*Math.cos(el)*Math.sin(az),y+d*Math.sin(el),d*Math.cos(el)*Math.cos(az)],[0,y,-.2*(1-q)],mix(36,8.6,Math.pow(q,.55)));show(spir,.95*(1-sm(.3,.9,q)));helS.visible=true;helS.material.uniforms.cut.value=ss(g1-1.2,g1+1.6,t);axis.visible=true;axis.material.opacity=.6*sm(.4,1,q);world(t,{ex:mix(1.12,.62,q)},skip);txt('a wave dying away',960,1040,42,'i',sm(g1+.6,g1+1.1,t),WH,'center')}});
 const G1T=T('g1',2);
 shot(G1T-.25,T('g2')-.3,(t,a,b)=>{const q=(t-a)/(b-a),p=G1T+.45,am=t<p?0:.062*Math.exp(-(t-p)*.95);const sc=S.guitar(am);camera([mix(-1.9,-1.55,q),mix(.86,.72,q),mix(1.75,1.45,q)],[mix(.05,.15,q),.10,-.05],34);ren(sc,{ex:1.15,bloom:.35,thr:1});X.drawImage(R.domElement,0,0,PW,PH);
  const o=sm(p,p+.4,t);X.save();X.scale(k,k);X.lineWidth=5;X.strokeStyle=`rgba(${AMs},${.95*o})`;X.shadowColor='rgba(0,0,0,.9)';X.shadowBlur=12*k;X.beginPath();const n=cl((t-p)/2.2);for(let i=0;i<=600*n;i++){const s=i/600*30,y=170-90*Math.exp(-SA*.6*s)*Math.cos(s);i?X.lineTo(1080+i*1.2,y):X.moveTo(1080,y)}X.stroke();X.restore();txt('one string, simplified to its lowest note',1840,320,24,'n',.85*o,GR,'right')});
 // ---------- 13. current and quantum waves
 const g2=T('g2'),gm_=g2+2.35;
 shot(g2-.3,gm_,(t,a,b)=>{const q=(t-a)/(b-a),w=(t-a)*2*PI*.55;const sc=S.bulb(.62+.38*(.5-.5*Math.cos(2*w)));camera([mix(-.55,-.35,q),mix(.36,.30,q),mix(3.9,3.5,q)],[.62,.10,0],34);ren(sc,{ex:1.1,bloom:.55,thr:1});X.drawImage(R.domElement,0,0,PW,PH);
  const cx=1210,cy=500,r=140;X.save();X.scale(k,k);X.lineWidth=4;X.strokeStyle='rgba(200,215,240,.45)';X.beginPath();X.arc(cx,cy,r,0,7);X.stroke();X.strokeStyle=`rgb(${AMs})`;X.lineWidth=7;X.lineCap='round';X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+r*Math.cos(w),cy-r*Math.sin(w));X.stroke();X.lineWidth=5;X.beginPath();for(let i=0;i<=260;i++){const y=cy-r*Math.sin(w-i*.024);i?X.lineTo(1400+i*1.75,y):X.moveTo(1400,y)}X.stroke();X.setLineDash([8,8]);X.lineWidth=3;X.strokeStyle='rgba(255,255,255,.5)';X.beginPath();X.moveTo(cx+r*Math.cos(w),cy-r*Math.sin(w));X.lineTo(1400,cy-r*Math.sin(w));X.stroke();X.restore();txt('mains current: 50 or 60 turns a second',1210-140,740,32,'b',sm(a+.2,a+.6,t),WH);txt('about a hundred times slower, flicker exaggerated',1210-140,784,24,'n',.85*sm(a+.2,a+.6,t),GR)});
 shot(gm_,T('z1')-.5,(t,a,b)=>{const q=(t-a)/(b-a);const tp=-.55+(t-a)*.42;const sc=S.quantum(tp);camera([mix(-5.2,-3.6,q),mix(2.2,1.7,q),mix(8.8,8.2,q)],[mix(-.6,.6,q),.30,0],36);ren(sc,{ex:1.1,bloom:.5,thr:.9});X.drawImage(R.domElement,0,0,PW,PH);
  const o=sm(a+.15,a+.55,t);eq('iħ ∂ψ/∂t = Ĥψ',960,200,92,o,{al:'center',cols:{i:CYs}});txt('Schrödinger’s equation, 1926',960,262,30,'n',o,GR,'center');txt('the wave of a free electron, calculated: a corkscrew of turns',960,1000,28,'n',.9*o,GR,'center')});
 // ---------- 14. morning: a chair instead of the fire
 const za=T('z1',1),zb=T('z1',2);
 shot(T('z1')-.5,T('z2')-1.0,(t,a,b)=>{W.fireOn(false);chair.visible=true;const u=Math.max(0,(t-Z0)/1.9);let mode=t<Z0-.0;
  if(t<za-.2)stand(1.75*U*.0+U*1.6,0,-PI/2,t);else{}
  const inn=ss(za+.2,za+1.45,t)-ss(za+1.75,Z0-.15,t)*.0;
  if(t<za-.2){}else if(t<Z0){const x=mix(1.6,1,ss(za-.2,Z0-.45,t))*U,v=.6*U*1.5/(Z0-.45-za+.2)*4*ss(za-.2,Z0-.45,t)*(1-ss(za-.2,Z0-.45,t))*1.0;const h=-PI/2-PI/2*ss(Z0-.75,Z0,t);W.pose(x,0,h,Math.max(0,v),(1.6*U-x)/1.0,t)}else walk(Tz,u,t);
  W.prints(t<Z0?[]:Tz.prints(0,u));const q=(t-a)/(b-a),e=ss(Z0-1.2,b,t);camera(lp(lp([4.6,1.7,9.8],[4.2,1.9,9.0],q),[9.5,4.4,8.6],e),lp([2.4,.75,0],[-.2,.5,-.4],e),36);
  const o1=win(za+.1,zb-.2,t,.4,.4);a4.set(U*1.55,.75,U*.45,.75,o1*sm(za+.1,za+.5,t));a5.set(U*1.65,.75,U*2.7,.75,o1*sm(za+1.5,za+1.9,t));a5.material.uniforms.c.value.set(...AM);show(ringA,.95*sm(zb-.3,zb,t),Math.max(ss(zb-.2,zb+.01,t)*0,u/(2*PI)));world(t,{dawn:.9,heat:0});a5.material.uniforms.c.value.set(...CY);
  at('real power',V(U*1.6,.05,.75),0,66,34,'b',o1,AMs);at('imaginary power',V(0,1.9,0),0,0,38,'b',sm(zb,zb+.5,t),CYs)});
 shot(T('z2')-1.0,DUR+1,(t,a,b)=>{W.fireOn(false);chair.visible=true;const u=Math.min(PI,(t-Z0)/1.9),tEnd=Z0+PI*1.9;if(u<PI)walk(Tz,u,t);else{const p=P(-1,0);stand(p[0],p[1],0,t-tEnd,0,0)}W.prints(Tz.prints(0,u));const q=ss(a,DUR,t);camera([mix(11.2,12.2,q),mix(3.7,4.3,q),mix(6.8,5.6,q)],[mix(-2,-3,q),mix(1.3,2.6,q),mix(-.6,-1.2,q)],36);show(ringA,.95,Math.max(1e-4,u/(2*PI)));show(lineP,.8);show(lineM,.8);tick(-1,.8);tick(1,.8);world(t,{dawn:1,heat:0});
  const fo=1-sm(DUR-1.6,DUR-.4,t);nums(fo,[1]);const h=sm(tEnd-.3,tEnd+.1,t);at('−1',V(-U,.02,.5),-60,30+h*14,34+34*h,'m',fo,h>.5?AMs:WH);const o=sm(tEnd+.3,tEnd+1.1,t)*fo;shade(420,0,.5*o);eq('e^{iπ} = −1',960,190,150,o,{al:'center',cols:{i:CYs,'π':AMs}});txt('An imaginary power is a turn.',960,275,46,'i',o*sm(tEnd+.9,tEnd+1.6,t),WH,'center');
  const bk=sm(DUR-1.3,DUR-.15,t);if(bk>0){X.fillStyle=`rgba(0,0,0,${bk})`;X.fillRect(0,0,PW,PH)}});
 const ST=[],put=(tr,ft,a,b,g=1)=>tr.steps.forEach(s=>{const t=ft(s.u);if(t>=a&&t<b)ST.push([+t.toFixed(3),+cl(s.x/12,-.7,.7).toFixed(2),g])});const s2=SH[1][0];
 put(Tc,u=>(u-1.2)*BEAT,0,SH[0][1],.6);put(Tc,u=>s2+(u+1.9)*BEAT,s2,SH[1][1],.5);put(Tg,u=>u<1?G0+u*BEAT:G2+(u-1)*BEAT,G0,G3+.02,1.2);put(Tb,u=>B0+u*4.4,B0,B1);put(Tc,u=>D0+u*BEAT,D0,T('d2')-.5);put(Tc,u=>E0+u*BEAT,E0,E1+.02,1.2);put(Ts,u=>T('g1')-.1+u*BEAT,T('g1')-.1,T('g1',1)-1,.8);put(Tz,u=>Z0+u*1.9,Z0,Z0+PI*1.9);for(const[a,d]of[[T('b1',1),1],[T('c1',3)-.1,1],[T('c2')-.1,.8],[T('c3')+.05,.75],[T('c3',1)+.15,.75],[T('d1',1)+1.25,.9],[za,.9],[za+.9,.9]])for(const q of[.2,.65])ST.push([+(a+q*d).toFixed(3),.2,.7]);globalThis.STEPS=ST.sort((a,b)=>a[0]-b[0]);
 window.SHOTS=SH.map(s=>[s[0],s[1]]);
 const draw=t=>{X.globalAlpha=1;hide();const s=SH.find(s=>t<s[1])||SH.at(-1);s[2](t,s[0],s[1]);if(t<.8){X.fillStyle=`rgba(0,0,0,${1-sm(0,.8,t)})`;X.fillRect(0,0,PW,PH)}};
 // short dissolves between shots
 const tmp=document.createElement('canvas');tmp.width=PW;tmp.height=PH;const tx=tmp.getContext('2d');
 return t=>{const i=SH.findIndex(s=>t<s[1]),s=SH[i]||SH.at(-1),D=.36;if(i>=0&&i<SH.length-1&&t>s[1]-D){draw(t);tx.drawImage(X.canvas,0,0);const n=SH[i+1];X.globalAlpha=1;hide();n[2](t,n[0],n[1]);X.globalAlpha=1-sm(s[1]-D,s[1],t);X.drawImage(tmp,0,0);X.globalAlpha=1}else draw(t)}}
