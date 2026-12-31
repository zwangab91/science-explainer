import {THREE,W,H,cl,ss,lin,mix,win,spring,seed,rnd,gauss,V,col,C,NOISE,setOp,setT,points,orb,halo,shell,cord,dust} from './lib.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import ph from './phys.json';
import cues from './cues.json';
const s=k=>cues[k][0],e=k=>cues[k][1];
const at=(k,w)=>{const [a,b,t]=cues[k];const i=t.indexOf(w);if(i<0)throw new Error(k+w);return a+(b-a)*i/t.length};
const tab=(A,k)=>{const x=cl(k)*(A.length-1),i=Math.min(A.length-2,Math.floor(x));return mix(A[i],A[i+1],x-i)};
const qF=r=>(ph.A/(r*r)+ph.sig)*ph.tperGeVfm; // tonnes, r in fm
const cam=(f=35)=>new THREE.PerspectiveCamera(f,W/H,.05,400);
const dir=()=>{const z=rnd()*2-1,a=rnd()*6.28318,r=Math.sqrt(1-z*z);return[r*Math.cos(a),r*Math.sin(a),z]};
const drift=(c,t,a=.15)=>{c.position.x+=a*Math.sin(t*.21);c.position.y+=a*.6*Math.cos(t*.17)};
// ---------- 2D
export function txt(x,str,px,py,o={}){const {size=34,w=400,a=1,tr=0,al='center',c='#fff',glow=0}=o;if(a<=.003)return;x.save();x.globalAlpha=a;x.font=`${w} ${size}px Jost`;x.letterSpacing=tr+'px';x.textAlign=al;x.textBaseline='middle';x.fillStyle=c;if(glow){x.shadowColor=c;x.shadowBlur=glow}else{x.shadowColor='rgba(0,0,0,.75)';x.shadowBlur=14}x.fillText(str,px+(al==='center'?tr/2:0),py);x.restore()}
const lab=(x,str,px,py,a,o={})=>txt(x,str,px,py,{w:400,tr:1,a,...o,size:(o.size??36)*1.22});
const proj=(v,c)=>{const p=v.clone().project(c);return[(p.x*.5+.5)*W,(-p.y*.5+.5)*H]};
function scrim(x,cx,cy,w,a){if(a<.003)return;x.save();x.globalAlpha=a*.8;x.translate(cx,cy);x.scale(1,.22);const g=x.createRadialGradient(0,0,w*.2,0,0,w*.72);g.addColorStop(0,'rgba(4,5,12,.85)');g.addColorStop(1,'rgba(4,5,12,0)');x.fillStyle=g;x.fillRect(-w,-w,w*2,w*2);x.restore()}
function gauge(x,label,v,a,c,px=130,py=900,wd=520){if(a<.003)return;x.save();x.globalAlpha=a*.8;x.save();x.translate(px+wd/2,py-14);x.scale(1,.24);const sg=x.createRadialGradient(0,0,wd*.2,0,0,wd*.72);sg.addColorStop(0,'rgba(4,5,12,.8)');sg.addColorStop(1,'rgba(4,5,12,0)');x.fillStyle=sg;x.fillRect(-wd,-wd,wd*2,wd*2);x.restore();x.globalAlpha=a;lab(x,label,px,py-46,a,{al:'left',size:32});x.fillStyle='rgba(255,255,255,.14)';x.beginPath();x.roundRect(px,py-5,wd,12,6);x.fill();x.shadowColor=c;x.shadowBlur=26;x.fillStyle=c;x.beginPath();x.roundRect(px,py-5,Math.max(12,wd*v),12,6);x.fill();x.restore()}
function ring(x,c3,center,r,a,ang=-.62){if(a<.003)return;const [cx,cy]=proj(center,c3);const rt=V(1,0,0).applyQuaternion(c3.quaternion);const [ex,ey]=proj(center.clone().addScaledVector(rt,r),c3);const R=Math.hypot(ex-cx,ey-cy);x.save();x.globalAlpha=a*.85;x.strokeStyle='#fff';x.lineWidth=2.5;x.setLineDash([3,11]);x.lineCap='round';x.beginPath();x.arc(cx,cy,R,0,6.2832);x.stroke();x.setLineDash([]);const px=cx+R*Math.cos(ang),py=cy+R*Math.sin(ang);x.globalAlpha=a;x.shadowColor='#fff';x.shadowBlur=22;x.fillStyle='#fff';x.beginPath();x.arc(px,py,9,0,7);x.fill();x.restore();lab(x,'you',px+26,py-4,a,{al:'left',size:34,w:500})}
// ---------- body made of points
function bodyParts(){const p=[];const cap=(a,b,r,q=r)=>p.push([a,b,r,q]);
 cap([0,1.62,0],[0,1.72,.02],.185,.2);cap([0,1.3,0],[0,1.5,0],.085,.08);cap([-.27,1.2,0],[.27,1.2,0],.13,.13);cap([-.12,1.08,0],[-.1,.45,0],.2,.17);cap([.12,1.08,0],[.1,.45,0],.2,.17);cap([0,1.08,0],[0,.45,0],.21,.185);cap([-.11,.3,0],[.11,.3,0],.2,.2);
 for(const s of[-1,1]){cap([s*.38,1.18,0],[s*.52,.72,-.02],.095,.075);cap([s*.52,.72,-.02],[s*.6,.28,.06],.072,.048);cap([s*.6,.24,.06],[s*.61,.1,.09],.055,.03);cap([s*.15,.22,0],[s*.19,-.5,.02],.15,.098);cap([s*.19,-.5,.02],[s*.21,-1.2,-.03],.095,.055);cap([s*.21,-1.25,0],[s*.24,-1.28,.17],.055,.045)}return p}
const BP=bodyParts();
function sdf(P,skip){let m=9;BP.forEach(([a,b,r,q],i)=>{if(i===skip)return;const ab=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],ap=[P[0]-a[0],P[1]-a[1],P[2]-a[2]];const h=cl((ap[0]*ab[0]+ap[1]*ab[1]+ap[2]*ab[2])/(ab[0]**2+ab[1]**2+ab[2]**2));const d=Math.hypot(ap[0]-ab[0]*h,ap[1]-ab[1]*h,ap[2]-ab[2]*h)-mix(r,q,h);m=Math.min(m,d)});return m}
function sm(P){let q=0;const K=26;BP.forEach(([a,b,r,w])=>{const ab=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],ap=[P[0]-a[0],P[1]-a[1],P[2]-a[2]];const h=cl((ap[0]*ab[0]+ap[1]*ab[1]+ap[2]*ab[2])/(ab[0]**2+ab[1]**2+ab[2]**2));q+=Math.exp(-K*(Math.hypot(ap[0]-ab[0]*h,ap[1]-ab[1]*h,ap[2]-ab[2]*h)-mix(r,w,h)))});return -Math.log(q)/K}
let BC=null;function body(n){if(BC)return points(n,...BC);seed(77);const wts=BP.map(([a,b,r,q])=>(r+q)*(Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2])+r+q));const tot=wts.reduce((a,b)=>a+b);
 const pick=()=>{for(;;){let u=rnd()*tot,i=0;while((u-=wts[i])>0)i++;const [a,b,r,q]=BP[i];const h=cl(rnd()*1.5-.25),d=dir(),R=mix(r,q,h);const P=[0,1,2].map(j=>mix(a[j],b[j],h)+d[j]*R);for(let k=0;k<9;k++){const d0=sm(P);const e_=.004;const g=[0,1,2].map(j=>{const Q=[...P];Q[j]+=e_;return(sm(Q)-d0)/e_});const l=Math.hypot(...g)||1;for(let j=0;j<3;j++)P[j]-=g[j]/l*d0*.9}if(Math.abs(sm(P))>.01)continue;return P}};
 const pts=Array.from({length:n},pick),sv=pts.map(()=>[rnd(),rnd()]);BC=[{aP:[3,i=>pts[i]],aS:[2,i=>sv[i]]},`p=aP;p+=.012*curlish(aP*6.+uT*.5);float w=ns(aP*3.+vec3(0,-uT*.7,0));size=.0085*(.5+1.3*aS.x);c=mix(vec3(.2,.45,1.),vec3(1.,.55,.25),smoothstep(.5,.85,w));a=(.25+1.3*w*w)*(.4+aS.y);`];return points(n,...BC)}
// ---------- proton
function proton(o={}){const g=new THREE.Group();const sh=shell(col(.55,.5,.9),1.5,o.i??.75,2.2);sh.u.uW.value=.07;g.add(sh);
 const mist=points(3600,{aD:[3,()=>dir()],aS:[3,()=>[rnd(),rnd(),rnd()]]},`float r=1.38*pow(aS.x,.5);vec3 d=aD;p=d*r+.35*curlish(d*2.+uT*.25+aS.y*3.);size=.03*(.4+aS.y);c=mix(vec3(.6,.3,1.),vec3(1.,.4,.35),aS.z);a=.3*(.4+.6*sin(uT*1.5+aS.y*70.)*.5+.3);`);g.add(mist);
 g.q=[C.red,C.green,C.blue].map(c=>{const q=orb(c,.24,{h:4});g.add(q);return q});
 g.pos=(t,sc=.62)=>{g.q.forEach((q,i)=>{const a=i*2.0944+t*.55;q.position.set(Math.cos(a)*sc*(1+.16*Math.sin(t*1.3+i*2)),Math.sin(a)*sc*(1+.22*Math.cos(t*1.1+i)),.4*Math.sin(t*.9+i*2.1))})};return g}
const scenes=[];const add=(a,b,f=.6,mk)=>scenes.push({a,b,f,mk});

// ===== 1a magnets with iron filings
add(-3.4,s('h2')+1.15,.5,()=>{seed(1);const S=new THREE.Scene(),c=cam(32);
 const lights=new THREE.Group();S.add(lights);const k=new THREE.DirectionalLight(0xffe2c4,3.2);k.position.set(-3,5,4);const r=new THREE.DirectionalLight(0x5a8cff,3.5);r.position.set(4,3,-5);S.add(k,r,new THREE.AmbientLight(0x223044,1.2));
 const mag=()=>{const g=new THREE.Group();const geo=new RoundedBoxGeometry(1.1,.5,.62,4,.05);const m=c=>new THREE.MeshStandardMaterial({color:c,roughness:.42,metalness:.35});const a=new THREE.Mesh(geo,m(0xc01c18)),b=new THREE.Mesh(geo,m(0x9aa6b8));a.position.x=-.55;b.position.x=.55;g.add(a,b);return g};
 const m1=mag(),m2=mag();S.add(m1,m2);const X={value:1.5};
 // filings
 const n=26000,g=new THREE.InstancedBufferGeometry();const bg=new THREE.BoxGeometry(1,1,1);g.index=bg.index;g.setAttribute('position',bg.attributes.position);g.setAttribute('normal',bg.attributes.normal);const P=new Float32Array(n*4);for(let i=0;i<n;i++){P[i*4]=(rnd()-.5)*13;P[i*4+1]=(rnd()-.5)*8;P[i*4+2]=rnd();P[i*4+3]=rnd()}g.setAttribute('aP',new THREE.InstancedBufferAttribute(P,4));g.instanceCount=n;
 const U={uX:X,uT:{value:0}};const fm=new THREE.ShaderMaterial({uniforms:U,vertexShader:`attribute vec4 aP;uniform float uX,uT;varying vec3 vC;
 vec2 pole(vec2 p,vec2 q,float s){vec2 d=p-q;float r=length(d)+.12;return s*d/(r*r*r);}
 void main(){vec2 q=aP.xy;vec2 B=pole(q,vec2(-uX-1.,0),1.)+pole(q,vec2(-uX+1.,0),-1.)+pole(q,vec2(uX-1.,0),1.)+pole(q,vec2(uX+1.,0),-1.);
 float m=length(B);float st=smoothstep(.02,.55,m);vec2 d=normalize(B+1e-5);float ja=(aP.z-.5)*mix(3.,.25,st);d=mat2(cos(ja),sin(ja),-sin(ja),cos(ja))*d;
 float L=mix(.045,.13,st)*(.6+.8*aP.w);vec3 p=position*vec3(L,.012,.012);float lift=st*.35*aP.w;vec3 w=vec3(q.x+p.x*d.x-p.y*d.y,p.z+.02+position.x*L*lift-.25,q.y+p.x*d.y+p.y*d.x);
 float in1=step(abs(q.x+uX),1.14)*step(abs(q.y),.35)+step(abs(q.x-uX),1.14)*step(abs(q.y),.35);if(in1>.5)w.y=-9.;
 vec3 N=normalize(vec3(-d.y,1.2,d.x)*(1.+0.*normal.x));float gl=pow(abs(dot(N,normalize(vec3(-.5,.8,.35)))),24.);
 vC=mix(vec3(.028,.03,.036),mix(vec3(.5,.55,.65),vec3(1.5,1.,.55),smoothstep(.3,1.6,m)),st)*(.3+1.5*gl)+vec3(1.,.5,.2)*smoothstep(1.2,5.,m)*.5;
 gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,fragmentShader:'varying vec3 vC;void main(){gl_FragColor=vec4(vC,1.);}'});
 const F=new THREE.Mesh(g,fm);F.frustumCulled=false;S.add(F);
 return{scene:S,camera:c,up(t){const k=ss(2.5,5.6,t);X.value=1.32+k*1.75+.02*Math.sin(t*9)*(1-k);m1.position.x=-X.value;m2.position.x=X.value;c.position.set(mix(-1.9,.5,ss(-5,7,t)),mix(2.1,4.2,ss(0,6.5,t)),mix(4.6,7.3,ss(0,6.5,t)));c.lookAt(0,-.15,.1);return{ex:mix(.055,1,ss(-.7,.9,t))}},
 d2(x,t){txt(x,'ASYMPTOTIC FREEDOM',W/2,H/2,{size:118,w:300,tr:mix(24,34,lin(-3.2,.4,t)),a:ss(-2.9,-2.1,t)*(1-ss(-.25,.5,t)),glow:12})}}});

// ===== 1b planets
add(s('h2')+1.0,s('h3')+.1,.45,()=>{seed(2);const S=new THREE.Scene(),c=cam(30);
 const pl=(a,b,at,sd,r)=>{const m=new THREE.ShaderMaterial({uniforms:{uT:{value:0}},vertexShader:'varying vec3 n,o,v;void main(){o=position;n=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);v=normalize(cameraPosition-w.xyz);gl_Position=projectionMatrix*viewMatrix*w;}',
 fragmentShader:`uniform float uT;varying vec3 n,o,v;${NOISE}void main(){vec3 L=normalize(vec3(-.8,.45,.35));float d=smoothstep(-.12,.9,dot(n,L));vec3 q=o*vec3(1.6,4.,1.6)+${sd.toFixed(1)};q+=1.3*curlish(o*2.3+${sd.toFixed(1)});float s=fbm(q);float f=fbm(o*9.+3.);vec3 c=mix(${a},${b},smoothstep(.3,.7,s))*(.75+.5*f);float fr=pow(1.-max(dot(n,v),0.),3.);gl_FragColor=vec4(c*d*1.25+${at}*fr*(.08+1.6*d),1.);}`});const o=new THREE.Mesh(new THREE.SphereGeometry(r,96,64),m);S.add(o);return o};
 const A=pl('vec3(.75,.38,.16)','vec3(.95,.72,.45)','vec3(1.,.6,.3)',1.7,1.5),B=pl('vec3(.05,.16,.32)','vec3(.35,.6,.75)','vec3(.35,.65,1.)',8.3,.62);
 const st=points(2600,{aD:[3,()=>dir()],aS:[2,()=>[rnd(),rnd()]]},`p=aD*90.;size=.16*(.3+2.2*pow(aS.x,8.));c=mix(vec3(.7,.8,1.),vec3(1.,.8,.6),aS.y);a=.35+aS.x*.6;`);S.add(st);
 // field strands
 const fs=points(5200,{aU:[4,()=>[rnd(),rnd(),rnd(),rnd()]]},`float u=fract(aU.x+uT*.12);float h=sin(u*3.14159)*(aU.y-.5)*2.4;vec3 A=vec3(uA,0,0),B=vec3(uB,0,0);p=mix(A,B,u)+vec3(0,h*cos(aU.z*6.28),h*sin(aU.z*6.28));size=.022;c=vec3(.7,.8,1.);a=uK*(.2+.6*aU.w)*exp(-abs(h)*.8);`,{uA:0,uB:0,uK:1});S.add(fs);
 const t0=s('h2')+1;return{scene:S,camera:c,up(t){const k=ss(t0+.1,t0+3.6,t);A.position.x=-1.5-1.7*k;B.position.x=1.15+3.3*k;A.rotation.y=t*.12;B.rotation.y=t*.2;fs.u.uA.value=A.position.x;fs.u.uB.value=B.position.x;fs.u.uK.value=.9*Math.pow(2.65/(B.position.x-A.position.x),2);setT(S,t);A.material.uniforms.uT.value=t;c.position.set(.6,.7,mix(9,11.5,k));c.lookAt(.1,0,0)}}});

// ===== 1c body
add(s('h3')-.35,s('h4')+.15,.6,()=>{const S=new THREE.Scene(),c=cam(32);const b=body(42000);S.add(b);seed(3);S.add(dust(500,5,col(.35,.45,.8),.018,.35));const h=halo(col(1,.45,.2),.5,.5);h.position.set(.05,1.0,0);S.add(h);const t0=s('h3');
 return{scene:S,camera:c,up(t){setT(S,t);const k=ss(t0+1.6,t0+5.3,t);b.rotation.y=-.45+.09*(t-t0);h.u.uI.value=.15+1.3*k;c.position.set(mix(.5,.05,k),mix(.35,1.0,k),mix(6.4,.28,Math.pow(k,.8)));c.lookAt(.05*k,mix(.25,1.0,k),0)}}});

// ===== 1d-e escape attempt + title
add(s('h4')-.35,s('z1')+.1,.6,()=>{seed(4);const S=new THREE.Scene(),c=cam(35);const q=orb(C.red,.42),p=orb(C.cyan,.42);const cd=cord(C.red,C.cyan);S.add(q,p,cd,dust(700,9,col(.5,.35,.7),.03,.35));const run=s('h4')+.95,tb=at('h4b','loosen')-1.3,tT=e('h5')-.05;
 return{scene:S,camera:c,up(t){setT(S,t);const loose=1-ss(run,run+.5,t);const back=ss(tb,tb+2.2,t);const out=spring(t-run,1.6,3.2)*(1-back);const L=mix(.72,3.5,out);const w=(1-out);const a=t*1.15;
  q.position.set(-L+w*.22*Math.sin(t*1.9),w*.42*Math.sin(a),w*.3*Math.cos(a));p.position.set(L+w*.22*Math.cos(t*1.6),-w*.42*Math.sin(a+.3),-w*.3*Math.cos(a));
  const y=mix(0,.95,ss(tT-.7,tT+.4,t));q.position.y+=y;p.position.y+=y;
  const u=cd.u;u.uA.value.copy(q.position);u.uB.value.copy(p.position);u.uSag.value=0;u.uR.value=mix(.1,.13,out);u.uI.value=mix(.04,1.25,cl(out));u.uVib.value=.05*cl(out)*(0.5+.8*Math.exp(-(t-run-.35)*(t-run-.35)*4));
  const sh=t>run?Math.exp(-(t-run-.2)*2.6)*.09:0;c.position.set(Math.sin(t*47)*sh,Math.cos(t*41)*sh+.2,mix(6.2,10.4,cl(out)));c.position.z=mix(c.position.z,8.5,back);c.lookAt(0,0,0);return{ex:1+.25*Math.exp(-Math.pow((t-run-.25)*5,2))}},
  d2(x,t){const a=win(t,at('h4','eighteen'),tb+.3,.35,.4);txt(x,'18 tonnes',W/2,H/2-190,{size:96,w:300,tr:6,a});const b=ss(tT+.15,tT+1.1,t)*(1-ss(s('z1')-.55,s('z1')-.05,t));txt(x,'ASYMPTOTIC FREEDOM',W/2,H/2+130,{size:92,w:300,tr:mix(22,30,lin(tT,s('z1'),t)),a:b,glow:10})}}});

// ===== 2 zoom + SLAC
add(s('z1')-.4,s('z3')-.1,.6,()=>{seed(5);const S=new THREE.Scene(),c=cam(35);const L=[];
 const cell=new THREE.Group();{const m=shell(col(.25,.75,.7),2.3,1.1,1.9);m.u.uW.value=.1;const n=orb(col(.3,.35,.95),.62,{h:2.6,hi:.25});cell.add(m,n);cell.n=n;cell.add(points(5200,{aD:[3,()=>dir()],aS:[3,()=>[rnd(),rnd(),rnd()]]},`p=aD*(.75+1.35*aS.x)+.3*curlish(aD*2.+uT*.3);float k=step(.93,aS.y);size=mix(.03,.13,k)*(.5+aS.z);c=mix(vec3(.2,.75,.65),vec3(1.,.5,.3),k);a=mix(.35,.5,k);`))}
 const atom=new THREE.Group();atom.add(points(15000,{aD:[3,()=>dir()],aS:[3,()=>[rnd(),rnd(),rnd()]]},`float th=uT*(.3+aS.y*.5);vec3 d=aD;d.xz=mat2(cos(th),sin(th),-sin(th),cos(th))*d.xz;float lobe=mix(1.,pow(abs(d.y),1.2)*1.5,step(.45,aS.z));float r=mix(.75,2.05,sqrt(aS.x))*lobe+.12;p=d*r;size=.024*(.5+aS.y);c=mix(vec3(.25,.5,1.),vec3(.5,.85,1.),aS.z);a=.34;`),halo(col(1,.6,.3),.35,1.6));
 const nuc=new THREE.Group();const spots=[[0,0,0]];const gold=Math.PI*(3-Math.sqrt(5));for(let i=0;i<11;i++){const y=1-2*(i+.5)/11,r=Math.sqrt(1-y*y);spots.push([Math.cos(gold*i)*r*1.02,y*1.02,Math.sin(gold*i)*r*1.02])}spots.forEach((p,i)=>{const o=orb(i%2?col(.45,.5,.62):col(1,.36,.2),.56,{h:2.2,hi:.12,e:.8});o.position.set(...p);o.p0=V(...p);nuc.add(o)});
 const pr=proton();S.add(cell,atom,nuc,pr,dust(400,8,col(.3,.4,.7),.02,.3));L.push(cell,atom,nuc,pr);
 const t0=s('z1'),ks=[t0+1.6,t0+3.05,t0+4.5,t0+6.0];const g=1.95;
 return{scene:S,camera:c,up(t){setT(S,t);L.forEach((o,i)=>{const x=(t-ks[i]);let z=i<3?g*x:g*Math.min(x,.35)+(x>.35?.3*(1-Math.exp(-(x-.35)*2.2)):0);if(i===0&&x<0)z*=.45;const sc=Math.exp(z);o.scale.setScalar(sc);setOp(o,ss(.03,.3,sc)*(i<3?1-ss(3,13,sc):1));o.rotation.set(.2,t*.16+i,0)});
   setOp(cell.n,1?ss(.03,.3,cell.scale.x)*(1-ss(1.8,5,cell.scale.x)):0);{const o=nuc.children[0],v=ss(.03,.3,nuc.scale.x)*(1-ss(1.6,4.5,nuc.scale.x));setOp(o,v)}nuc.children.forEach((o,i)=>o.position.copy(o.p0).multiplyScalar(1+.03*Math.sin(t*5+i*2)+(i?.9*ss(.9,6,nuc.scale.x):0)));
   pr.pos(t);c.position.set(0,0,8.2);drift(c,t,.1);c.lookAt(0,0,0)},
  d2(x,t){[['a living cell',''],['an atom','tens of thousands of times smaller'],['its nucleus','tens of thousands of times smaller again'],['one proton','']].forEach(([a,b],i)=>{const st=i?ks[i]-.35:t0+1.0;const en=i<3?ks[i+1]-.4:s('z2')+.1;const o=win(t,st,en,.3,.25);lab(x,a,130,900,o,{al:'left',size:52,w:400});lab(x,b,132,964,o*.75,{al:'left',size:30})});
   const o=win(t,s('z2')+1.6,s('z3')-.2,.4);if(o>0){lab(x,'quarks',130,900,o,{al:'left',size:52})}}}});

// ===== 2b SLAC scattering
add(s('z3')-.5,s('e1')-.15,.6,()=>{seed(6);const S=new THREE.Scene(),c=cam(35);const pr=proton({i:.9});S.add(pr,dust(500,9,col(.3,.4,.7),.025,.3));
 const t3=s('z3'),t4=s('z4');
 // probes: [launch, y, deflect angle, target?]
 const P=[[t3+2.9,.95,.03],[t3+3.9,-1.05,-.05],[t3+4.9,.25,.08],[t3+5.7,-.45,-.04],[t4+.55,.12,2.35],[t4+2.35,-.2,.05]].map(([t0,y,an])=>({t0,y,an}));
 const E=P.map(()=>{const g=points(700,{aU:[3,()=>[rnd(),gauss(),gauss()]]},`float k=uH-aU.x*3.2;vec3 A=mix(vec3(-9.,uP.x,0.),vec3(uP.y,uP.x,uP.w),clamp((k+9.)/9.,0.,1.));vec3 D=vec3(cos(uP.z),sin(uP.z),0.);p=k<0.?A:vec3(uP.y,uP.x,uP.w)+D*k;p+=vec3(0,aU.y,aU.z)*.018*(1.+aU.x*2.);size=.05*(1.-.7*aU.x);c=mix(vec3(.75,.92,1.),vec3(.15,.45,1.),aU.x);a=(1.-aU.x)*.75;`,{uH:-9,uP:new THREE.Vector4()});const h=halo(col(.5,.8,1),.35,1.3);S.add(g,h);g.h=h;return g});
 const fl=halo(C.white,2.2,0);S.add(fl);const kick=t4+1.2,slow=(t)=>t; const leave=s('z5')-.3;
 const cd=cord(C.red,col(.8,.5,.6));S.add(cd);
 return{scene:S,camera:c,up(t){setT(S,t);pr.rotation.set(0,0,0);pr.pos(t*.8,.6);
   const q=pr.q[0];const hit=V(-.35,.12,.25);
   const kIn=ss(t4-.6,kick,t);if(t<kick)q.position.lerp(hit,kIn);
   if(t>=kick){const u=t-kick;// free glide, straight
     const gl=u=>V(.98*Math.sin(1.05*u-.365),.62*Math.sin(.8*u+.195),.25);const free=gl(u);q.position.copy(free);
     if(t>leave){const v=t-leave;const far=gl(Math.min(u,leave-kick+.6*(1-Math.exp(-v/.6))));const k=ss(0,1.5,v)*(1-ss(1.7,2.6,v));const home=V(.35*Math.cos(t*.8),.35*Math.sin(t*.8),.2);far.lerp(home,ss(1.7,3.2,v));q.position.copy(far).add(V(1.18*k,.1*k,0));q.position.clampLength(0,1.24);}}
   const v=t-leave,k=v>0?ss(.1,1.5,v)*(1-ss(1.8,2.7,v)):0;cd.u.uA.value.copy(q.position);cd.u.uB.value.copy(pr.q[1].position).add(pr.q[2].position).multiplyScalar(.5);cd.u.uI.value=1.2*k;cd.u.uR.value=.1;cd.u.uVib.value=.035*k;setOp(cd,k);cd.u.uOp.value=k;
   E.forEach((g,i)=>{const o=P[i];const h=(t-o.t0)*13-9;g.visible=g.h.visible=h>-9&&h<14;g.u.uH.value=h;const cx=i===4?-.72:0;g.u.uP.value.set(o.y,cx,o.an,i===4?.25:0);const D=[Math.cos(o.an),Math.sin(o.an)];if(h<0)g.h.position.set(mix(-9,cx,(h+9)/9),o.y,g.u.uP.value.w);else g.h.position.set(cx+D[0]*h,o.y+D[1]*h,g.u.uP.value.w)});
   const ht=P[4].t0+9/13;const f=t>ht?Math.exp(-(t-ht)*5):0;fl.position.set(-.6,.12,.3);fl.u.uI.value=f*.9;
   const z=ss(t4-.8,t4+1.1,t),z2=ss(leave-.4,leave+1.4,t);c.position.set(mix(mix(-1.2,-.1,z),0,z2),mix(.5,.15,z),mix(mix(9.5,5.6,z),8.2,z2));drift(c,t,.1);const sh=f*.05;c.position.x+=sh*Math.sin(t*60);c.lookAt(mix(mix(-.6,.1,z),.2,z2),0,0)},
  d2(x,t){lab(x,'Stanford, late 1960s',130,900,win(t,t3+.4,t4-.3,.5),{al:'left',size:44});const z6=s('z6');txt(x,'free',W/2-470,H/2,{size:92,w:300,tr:6,a:win(t,z6,s('e1')-.3,.3,.4)});txt(x,'trapped',W/2+500,H/2,{size:92,w:300,tr:6,a:win(t,z6+.62,s('e1')-.3,.3,.4)})}}});

// ===== 3 electron screening
const GLY=`if(vX.x>1.5){gl_FragColor=vec4(vC*vA*.55*exp(-r*3.)*(1.-r),1.);return;}float d=.42*smoothstep(1.,.86,r)*smoothstep(.55,.95,r)*1.6+.16*(1.-r);float w=.12;float hb=step(abs(q.y),w)*step(abs(q.x),.5),vb=step(abs(q.x),w)*step(abs(q.y),.5);float g=vX.x>0.?max(hb,vb):hb;gl_FragColor=vec4((vC*d+mix(vC,vec3(1.),.6)*g*1.5)*vA,1.);`;
function dipoles(n){return points(n*7,{aI:[4,i=>{const k=i%7;if(k===0){const d=dir();const r=.85+2.9*Math.pow(rnd(),.75);dipoles.c=[d[0]*r,d[1]*r,d[2]*r*.42,rnd()*20];dipoles.d=[...dir(),1.6+rnd()*1.8]}return dipoles.c}],aD:[4,i=>dipoles.d],aK:[1,i=>i%7]},`
 float per=aD.w,ph=(uT+aI.w)/per;float life=fract(ph);float id=floor(ph);vec3 c0=aI.xyz;float sw=h31(vec3(id,aI.w,2.))*6.28;c0.xy=mat2(cos(sw),sin(sw),-sin(sw),cos(sw))*c0.xy;
 float r=length(c0);vec3 rd=normalize(c0);vec3 rn=normalize(aD.xyz+.3*vec3(sin(uT*.8+aI.w),cos(uT*.9+aI.w),0));rn.z*=.4;
 float al=uPol*mix(1.,.55,smoothstep(1.,3.8,r));vec3 ax=normalize(mix(rn,-rd,al)+1e-4);float env=smoothstep(0.,.22,life)*smoothstep(1.,.78,life);
 float sep=.15*env+.02;float f=aK<.5?1.:aK<1.5?-1.:(aK-2.)/4.*1.2-.6;vec3 cc=c0-rd*uPol*.12*env;p=cc+ax*sep*f;
 bool pl=aK<.5,mi=aK>.5&&aK<1.5;size=pl||mi?.092:.03;vX.x=pl?1.:mi?-1.:2.;c=pl?vec3(1.,.5,.12):mi?vec3(.22,.55,1.):vec3(.8);
 float R=length(p.xy);float inn=1.-smoothstep(uProbe-.12,uProbe+.12,R);a=env*uK*mix(1.,mix(.16,1.,inn),uDim);`,{uPol:0,uK:0,uProbe:9,uDim:0},GLY)}
function electronRig(n=430){const g=new THREE.Group();const o=orb(C.elec,.4,{h:4.6,hi:.5});const d=dipoles(n);const ck=points(6500,{aD:[3,()=>dir()],aS:[3,()=>[rnd(),rnd(),gauss()]]},`vec3 d=normalize(aD+.6*curlish(aD*2.+uT*.2));float r=uRad*(1.+.13*aS.z);p=d*r;size=.05*(.4+aS.x);c=vec3(1.,.5,.13);a=.1*uK*(.4+aS.y);`,{uRad:.82,uK:0});g.add(o,d,ck);
 const minus=points(1,{aZ:[1,()=>0]},`p=vec3(0,0,.42);size=.2;c=vec3(1.);a=uK;`,{uK:1},`float h=step(abs(q.y),.13)*step(abs(q.x),.62);gl_FragColor=vec4(vec3(h*1.6*vA),1.);`);g.add(minus);minus.material.depthTest=false;minus.renderOrder=9;g.o=o;g.d=d;g.ck=ck;return g}
add(s('e1')-.55,s('g1')-.1,.6,()=>{seed(8);const S=new THREE.Scene(),c=cam(35);const r=electronRig();S.add(r,dust(500,9,col(.3,.4,.8),.022,.3));const e5=s('e5');
 const e7=s('e7');const kk=t=>.4*ss(e5+2.5,e5+5.0,t)+.6*ss(e7+.3,e7+5,t);const probe=t=>mix(mix(3.35,.85,ss(e5+2.5,e5+5.0,t)),.56,ss(e7+.3,e7+5,t));const gain=t=>tab(ph.ae,kk(t))/ph.ae[0];
 return{scene:S,camera:c,probe,up(t){setT(S,t);r.d.u.uK.value=ss(s('e2')+1.6,s('e2')+4,t);r.d.u.uPol.value=ss(s('e3')+1.6,s('e3')+4.3,t);r.ck.u.uK.value=ss(s('e4')+.2,s('e4')+1.6,t)*1.2;const kd=ss(e5+2.3,e5+2.9,t);r.d.u.uDim.value=kd;r.d.u.uProbe.value=probe(t);r.ck.u.uK.value*=1-.75*ss(e5+3.8,e5+5,t);
   const seen=t<e5?1:1;r.o.orb.material.uniforms.uE.value=mix(1,mix(.8,1.05,ss(e5+3,e5+5,t)),ss(s('e4'),s('e4')+2,t));r.o.halo.u.uI.value=mix(.5,mix(.28,.42,ss(e5+3,e5+5,t)),ss(s('e4'),s('e4')+2,t));
   const z=mix(mix(5.2,9.3,ss(s('e1'),s('e2')+3,t)),6.4,ss(e5+2.6,e5+6,t));c.position.set(0,0,z);drift(c,t,.12);c.lookAt(0,0,0)},
  d2(x,t){lab(x,'one electron',130,900,win(t,s('e1')+1.8,s('e2')+.6,.4),{al:'left',size:44});const a=win(t,e5,s('g1')-.45,.4,.35);ring(x,c,V(),probe(t),a);gauge(x,'strength you feel:  +'+((gain(t)-1)*100).toFixed(1)+'%',gain(t)/1.0628,a,'#5aa8ff');scrim(x,W-390,900,640,win(t,at('e7','But it'),s('g1')-.4,.35,.3));lab(x,'measured at particle colliders',W-130,900,win(t,at('e7','But it'),s('e6')-.1,.35,.3),{al:'right',size:34});const o=win(t,s('e6')+.9,s('g1')-.4,.3,.35);txt(x,'closer = stronger',W-130,900,{size:52,w:400,al:'right',a:o})}}});

// ===== 4a quark intro
add(s('g1')-.5,s('g2')-.05,.6,()=>{seed(9);const S=new THREE.Scene(),c=cam(35);const el=orb(C.elec,.62,{h:4.6,hi:.5});const q=[C.red,C.green,C.blue].map(k=>orb(k,.62,{h:4.4}));S.add(el,...q,dust(600,9,col(.5,.35,.7),.025,.35));const t0=s('g1');
 return{scene:S,camera:c,up(t){setT(S,t);const k=ss(t0+.3,t0+1.5,t);el.position.set(-7.5*k,0,-1*k);const sp=ss(t0+4.6,t0+6.2,t);q[0].position.set(mix(7.5,0,k)-2.1*sp,.12*Math.sin(t),0);q[1].position.set(0,.12*Math.sin(t+2),0);q[2].position.set(2.1*sp,.12*Math.sin(t+4),0);setOp(q[1],sp);setOp(q[2],sp);c.position.set(0,.1,mix(6.5,8.3,sp));drift(c,t,.12);c.lookAt(0,0,0)},
  d2(x,t){lab(x,'one quark',130,900,win(t,t0+1.2,t0+3.6,.4),{al:'left',size:44});const o=win(t,t0+5.1,s('g2')-.3,.4);lab(x,'\u201ccolor\u201d charge',130,900,o,{al:'left',size:52});lab(x,'just a name, in three kinds',132,964,o*.75*ss(t0+6.4,t0+7,t),{al:'left',size:30})}}});

// ===== 4b photons / gluons
const BEAM=(glu)=>`float hd=uH;float u=aU.x*15.-7.5;float s=uS;float str=${glu?'smoothstep(-2.6,.4,u)':'0.'};
 float f=${glu?'mix(-u*.42*s, s*.3*cos(u*2.1-uT*1.6), smoothstep(-1.6,.2,u))':'-u*.42*s'};float fz=${glu?'mix(0., s*.3*sin(u*2.1-uT*1.6), smoothstep(-1.6,.2,u))':'0.'};
 float ph=u*${glu?'11.':'6.5'}-uT*${glu?'7.':'11.'};vec3 b=vec3(u,f,fz);
 ${glu?'p=b+vec3(.13*cos(ph),.15*sin(ph),.1*cos(ph))':'p=b+vec3(.0,.17*sin(ph),0.)'};p+=aD*.012;size=.05+.03*aU.y;
 float fr=smoothstep(hd,hd-1.2,u);a=fr*.62*(.5+.5*aU.y);`;
add(s('g2')-.45,s('g5')-.1,.6,()=>{seed(10);const S=new THREE.Scene(),c=cam(35);
 const mk=(glu,sg,body)=>points(7000,{aU:[2,()=>[rnd(),rnd()]],aD:[3,()=>[gauss(),gauss(),gauss()]]},BEAM(glu)+body,{uH:-8,uS:sg});
 const ph=[mk(0,1,'c=vec3(1.,.86,.55);'),mk(0,-1,'c=vec3(1.,.93,.75);')];
 const gl=[mk(1,1,'c=mix(vec3(1.,.18,.2),vec3(.2,.9,1.),step(0.,sin(ph*.5+aU.y)));'),mk(1,-1,'c=mix(vec3(.25,1.,.45),vec3(1.,.25,.8),step(0.,sin(ph*.5+aU.y)));')];
 S.add(...ph,...gl,dust(600,9,col(.45,.4,.7),.022,.3));
 const strands=points(3600,{aU:[3,()=>[rnd(),rnd(),rnd()]]},`float u=-3.4+aU.x*3.2;float h=-u*.42;p=vec3(u,mix(-h,h,aU.y)+.04*sin(uT*4.+aU.z*30.),.05*sin(aU.y*12.+uT*3.));size=.03;c=vec3(1.,.55,.6);a=uK*.22*smoothstep(-3.4,-.4,u)*(.3+.7*sin(aU.y*30.-uT*6.+aU.z*3.)*.5+.5);`,{uK:0});S.add(strands);
 const t2=s('g2'),t3=s('g3');return{fog:[.05,.03,.045],scene:S,camera:c,up(t){setT(S,t);const o=ss(t2+.2,t2+.8,t)*(1-ss(t3-.35,t3+.35,t));ph.forEach(p=>{setOp(p,o);p.u.uH.value=-8+(t-t2-.3)*4.6});const g=ss(t3-.1,t3+.5,t);gl.forEach(p=>{setOp(p,g);p.u.uH.value=-8+(t-t3)*3.6});const k=ss(t3+3.4,t3+4.6,t);strands.u.uK.value=k;const z=ss(s('g4'),s('g5'),t);c.position.set(mix(0,1.2,z),0,mix(9.4,6.2,z));drift(c,t,.15);c.lookAt(mix(0,1.2,z),0,0);return{ex:1-.0*z}},
  d2(x,t){const a=win(t,t2+.8,t3-.25,.4);lab(x,'light',W/2,870,a,{al:'center',size:52});lab(x,'carries no charge',W/2,930,a*ss(t2+3,t2+3.5,t)*.8,{al:'center',size:36});const b=win(t,t3+1.2,s('g5')-.35,.4);lab(x,'gluons',W/2,870,b,{al:'center',size:52});lab(x,'carry charge themselves',W/2,930,b*ss(t3+2.8,t3+3.3,t)*.8,{al:'center',size:32})}}});

// ===== 4c quark cloud
function quarkRig(n=20000,Rm=3.5){const g=new THREE.Group();const o=orb(C.red,.3,{h:4.6,hi:.4});
 const cl_=points(n,{aD:[3,()=>dir()],aX:[3,()=>dir()],aS:[4,()=>[rnd(),rnd(),rnd(),rnd()]]},`
  float r=(.3+${Rm.toFixed(2)}*aS.x)*mix(.12,1.,smoothstep(aS.x*.75,aS.x*.75+.25,uG));float w=uT*(.5/(.4+aS.x*1.4))*(.6+.8*aS.y);vec3 k=normalize(cross(aD,aX)+1e-4);vec3 d=aD*cos(w)+cross(k,aD)*sin(w)+k*dot(k,aD)*(1.-cos(w));
  p=d*r+.5*r*.55*curlish(d*2.2+uT*.13+aS.x*2.);float R=length(p);size=mix(.022,.055,aS.x)*(.5+aS.z);
  float n=ns(p*1.1+vec3(0,uT*.2,9.));c=mix(vec3(1.,.2,.16),vec3(1.,.28,.6),smoothstep(.3,.6,n));c=mix(c,vec3(.6,.3,1.),smoothstep(.5,.8,n)*.8);c=mix(c,vec3(1.,.7,.35),step(.93,aS.w));
  float tw=.6+.4*sin(uT*2.+aS.z*60.);float inn=1.-smoothstep(uProbe-.08,uProbe+.08,R);a=uG*tw*mix(.62,.4,aS.x)*mix(1.,mix(.075,1.6,inn),uDim);`,{uG:0,uProbe:9,uDim:0});
 const gl=halo(col(.9,.2,.4),4.6,0);g.add(o,cl_,gl);g.o=o;g.c=cl_;g.gl=gl;return g}
add(s('g5')-.5,s('p1')-.1,.6,()=>{seed(11);const S=new THREE.Scene(),c=cam(35);const r=quarkRig();S.add(r,dust(500,10,col(.5,.35,.7),.022,.3));const t6=s('g6'),t7=s('g7'),t8=s('g8');
 const probe=t=>mix(mix(3.7,1.45,ss(t7+.3,t7+5.2,t)),.52,ss(t8-.4,t8+2.2,t));const kq=t=>.55*ss(t7+.3,t7+5.2,t)+.45*ss(t8-.4,t8+2.2,t);const Qt=t=>tab(ph.aq,kq(t))/ph.aq[0];
 return{fog:[.055,.018,.05],scene:S,camera:c,up(t){setT(S,t);const G=ss(s('g5')+1.2,s('g5')+6.3,t);r.c.u.uG.value=G;const d=ss(t7,t7+.7,t);r.c.u.uDim.value=d;r.c.u.uProbe.value=probe(t);const q=Qt(t);r.gl.u.uI.value=.22*G*mix(1,q,d);r.o.orb.material.uniforms.uE.value=mix(1.25,.75,ss(t8,t8+2,t));r.o.halo.u.uI.value=mix(.45,.12,ss(t7,t8+2,t));
   let z=mix(4.6,10.6,ss(s('g5')+.8,t6+1,t));z=mix(z,5.0,ss(t7+.2,t7+5.5,t));z=mix(z,2.9,ss(t8-.3,t8+2.6,t));c.position.set(0,0,z);drift(c,t,.08*z/8);c.lookAt(0,0,0)},
  d2(x,t){const a=win(t,t6+.1,s('p1')-.5,.4,.4);ring(x,c,V(),probe(t),a);gauge(x,'strength you feel',Qt(t),a,'#ff5a66');scrim(x,W-320,900,560,win(t,t8+2.4,s('p1')-.45,.35,.4));txt(x,'closer = weaker',W-130,900,{size:52,al:'right',a:win(t,t8+2.4,s('p1')-.45,.35,.4)})}}});

// ===== 5 pair, cord, snap
add(s('p1')-.5,s('n1')-.1,.6,()=>{seed(12);const S=new THREE.Scene(),c=cam(35);const pb=s('p1b'),pbe=e('p1b'),p3=s('p3'),p4=s('p4'),p4e=e('p4'),p5=s('p5'),p6=s('p6'),p7=s('p7');
 const A=orb(C.red,.34),B=orb(C.cyan,.34),A2=orb(C.cyan,.34),B2=orb(C.red,.34);const c0=cord(C.red,C.cyan),c1=cord(C.red,C.cyan),c2=cord(C.red,C.cyan);
 const mist=points(15000,{aD:[3,()=>dir()],aX:[3,()=>dir()],aS:[4,()=>[rnd(),rnd(),rnd(),rnd()]]},`
  float w=uT*(.25+.3*aS.y);vec3 k=normalize(cross(aD,aX)+1e-4);vec3 d=aD*cos(w)+cross(k,aD)*sin(w)+k*dot(k,aD)*(1.-cos(w));float side=aS.w<.5?-1.:1.;vec3 h=vec3(side*uL,0,0);
  vec3 cloud=vec3(side*min(uL,.6),0,0)+d*(.3+2.7*aS.x);float u=aS.x*2.-1.;float th=aS.y*6.28+uT*(1.+aS.z)+u*uL*2.;float rr=.24*(.3+aS.z)*(1.-.5*u*u);vec3 tube=vec3(u*uL,cos(th)*rr,sin(th)*rr);
  float g=smoothstep(aS.z*.45,aS.z*.45+.55,uG);p=mix(cloud,tube,g);size=mix(.05,.034,g)*(.4+aS.z);c=mix(vec3(1.,.22,.3),vec3(.2,.7,1.),smoothstep(-1.4,1.4,p.x+.9*(aS.y-.5)));c=mix(c,vec3(.7,.35,1.),.4*aS.z);a=uK*mix(.2,.36,g)*(.6+.4*sin(uT*2.+aS.z*50.));`,{uL:.5,uG:0,uK:1});
 const f1=halo(col(1,.8,.6),3.6,0);const sparks=points(1600,{aD:[3,()=>dir()],aS:[2,()=>[rnd(),rnd()]]},`float q=uS;p=aD*(1.-exp(-q*(1.+3.*aS.x)))*(1.+3.2*aS.y);size=.045*(1.-aS.x*.5);c=mix(vec3(1.,.85,.6),vec3(1.,.4,.3),aS.y);a=q<=0.?0.:exp(-q*2.4)*1.2;`,{uS:0});
 S.add(A,B,A2,B2,c0,c1,c2,mist,f1,sparks,dust(700,12,col(.45,.35,.7),.028,.32));
 const Lf=t=>{let L=mix(.66,.42,ss(s('p1'),pbe,t));L=mix(L,1.7,ss(p3-.1,p4+.3,t));L=mix(L,5.0,ss(p4+.2,p4e-1.2,t));L=mix(L,6.2,ss(p5,p6,t));return L};
 return{scene:S,camera:c,up(t){setT(S,t);const L=Lf(t),u=t-p6;const free=1-ss(p3,p3+1.2,t);const jit=.012*ss(p5,p6,t);
   const a=t*.9;A.position.set(-L-free*.12*Math.sin(a*1.3),free*.32*Math.sin(a)+jit*Math.sin(t*60),free*.25*Math.cos(a));B.position.set(L+free*.12*Math.cos(a),-free*.32*Math.sin(a)+jit*Math.cos(t*57),-free*.25*Math.cos(a));
   const G=ss(p3+.2,at('p4','gather')+1,t);mist.u.uL.value=L;mist.u.uG.value=G;mist.u.uK.value=u>0?Math.exp(-u*9):1-.5*win(t,s('p2')+.2,p3,.6,.5);
   const c_=c0.u;c_.uA.value.copy(A.position);c_.uB.value.copy(B.position);c_.uI.value=mix(.0,1.05,G)+.7*ss(p5,p6,t);c_.uR.value=mix(.16,.11,ss(p5,p6,t));c_.uVib.value=.012*G+.05*ss(p5+1,p6,t);c0.visible=u<0&&G>.01;
   const br=u>0;[A2,B2,c1,c2].forEach(o=>o.visible=br);
   if(br){const k=spring(u,.55,1.7);const d=Math.min(1,u*8);const s1=mix(5.9,.62,k);const mv=mix(6.2,3.0,1-Math.exp(-u*.9));const wob=ss(.8,2.4,u);
     A.position.set(-mv-.62*0,.22*wob*Math.sin(t*1.2),.2*wob*Math.cos(t*1.2));A2.position.set(Math.min(-.18,-mv+s1*1.7),-.22*wob*Math.sin(t*1.2),-.2*wob*Math.cos(t*1.2));B.position.set(mv,-.22*wob*Math.sin(t*1.1+1),.2*wob*Math.cos(t*1.1));B2.position.set(Math.max(.18,mv-s1*1.7),.22*wob*Math.sin(t*1.1+1),-.2*wob*Math.cos(t*1.1));
     const gw=ss(0,.35,u);A2.scale.setScalar(.2+.8*gw);B2.scale.setScalar(.2+.8*gw);
     [[c1,A,A2],[c2,B2,B]].forEach(([q,m,n])=>{q.u.uA.value.copy(m.position);q.u.uB.value.copy(n.position);q.u.uI.value=mix(1.3,.4,ss(0,1.6,u));q.u.uR.value=.12;q.u.uVib.value=.09*Math.exp(-u*2.5)})}
   f1.u.uI.value=br?1.6*Math.exp(-u*4.):0;sparks.u.uS.value=br?u:0;
   let z=mix(7.2,5.6,ss(s('p1'),s('p2')+3,t));z=mix(z,10.2,ss(p3-.2,p4+.6,t));z=mix(z,13.2,ss(p4+.2,p4e-1.5,t));z=mix(z,14.6,ss(p5,p6,t));z=mix(z,12.6,ss(p6+.4,p7+2,t));const sh=(br?Math.exp(-u*3)*.22:0)+.012*ss(p5,p6,t);c.position.set(sh*Math.sin(t*53),sh*Math.cos(t*47),z);drift(c,t,.15);c.lookAt(0,0,0);return{fl:br?.025*Math.exp(-u*9):0,ex:1}},
  d2(x,t){txt(x,'asymptotic freedom',W/2,H/2-300,{size:96,w:400,tr:4,a:win(t,s('p2')+.5,p3-.35,.5,.4)});
   const gb=win(t,pb+.1,p3-.4,.4);{const v=4/3*tab(ph.aq,ss(pb+.6,pbe-.2,t));gauge(x,'pull, compared with their energy:  '+Math.round(v*100)+'%',v,gb,'#ff9b52')}
   const a=win(t,p4+.1,p6-.02,.4,.05);const r=Lf(t)/6.2*1.224,r1=1.7/6.2*1.224,F0=qF(r1);gauge(x,'distance',r/1.68,a,'#ffffff',130,880,560);lab(x,'one proton width',690,925,a*.8,{al:'right',size:26});
   gauge(x,'an ordinary force',(r1*r1)/(r*r),a,'#8fa3c4',W-690,770,560);gauge(x,'quark pull:  '+Math.round(qF(r))+' tonnes',qF(r)/F0,a,'#ff9b52',W-690,890,560);{const tx=W-690+560*18.1/F0;x.save();x.globalAlpha=a;x.fillStyle='#fff';x.fillRect(tx-1.5,876,3,30);x.restore();lab(x,'levels off at 18',tx,930,a*.8,{size:26})}
   const o=win(t,at('p7','You got')-.1,s('n1')-.4,.4);if(o>0){lab(x,'a pair',W/2-560*.72,H/2+190,o,{size:44});lab(x,'a pair',W/2+560*.72,H/2+190,o,{size:44})}}}});

// ===== 6 equations + graph + nobel
const H1=[[7.4,.1829,.0119],[10.1,.1705,.0096],[13.3,.16,.0091],[17.2,.1486,.0065],[20.1,.1454,.0062],[24.5,.146,.0053],[29.3,.1358,.0064],[36,.1328,.006],[49,.129,.0037],[77.5,.1139,.0061]];
const CMS=[[103.06,.116,.0013],[266.63,.1019,.0009],[464.31,.0947,.0009],[753.66,.0898,.0008],[1600.5,.0821,.0009]];
const curve=ph.Q.map((q,i)=>[q,ph.as5[i]]);
add(s('n1')-.5,s('c1')-.05,.6,()=>{seed(13);const S=new THREE.Scene(),c=cam(35);const d=dust(1500,10,col(.55,.45,.8),.03,.45);const rg=points(9000,{aS:[4,()=>[rnd(),gauss(),gauss(),rnd()]]},`float th=aS.x*6.28318+uT*(.12+.1*aS.w);float r=3.05+.10*aS.y+.25*(1.-uK);p=vec3(cos(th)*r,sin(th)*r,.12*aS.z);size=.045*(.4+aS.w);c=mix(vec3(1.,.6,.2),vec3(1.,.85,.5),aS.w);a=uK*.55*(.5+.5*sin(uT*2.+aS.w*50.));`,{uK:0});S.add(d,rg,halo(col(.35,.2,.6),7,.004));const n1=s('n1'),n2=s('n2'),n3=s('n3');
 return{fog:[.05,.03,.09],scene:S,camera:c,up(t){setT(S,t);rg.u.uK.value=ss(n3,n3+1.4,t);c.position.set(0,0,9);drift(c,t,.25);c.lookAt(0,0,0)},
  d2(x,t){const eq=win(t,n1-.3,n2-.25,.8,.4);
   txt(x,'1973',W/2,215,{size:64,w:300,tr:14,a:eq});
   // equation (simplified one-loop)
   const ey=465;txt(x,'33',W/2-245,ey,{size:150,w:300,a:eq*ss(n1+.2,n1+.9,t),c:'#ff7d88',glow:26});txt(x,'\u2212',W/2-70,ey,{size:130,w:300,a:eq*ss(n1+.8,n1+1.6,t)});txt(x,'2 \u00d7 6',W/2+165,ey,{size:150,w:300,a:eq*ss(n1+1,n1+1.8,t),c:'#7db8ff',glow:26});
   lab(x,'gluons build it up',W/2-265,ey+135,eq*ss(n1+1.8,n1+2.6,t),{size:32,al:'center',c:'#ffb3ba'});lab(x,'six quarks hide it',W/2+215,ey+135,eq*ss(n1+2.4,n1+3.2,t),{size:32,c:'#b5d5ff'});
   lab(x,'33 beats 12, so the gluons win',W/2,ey+210,eq*ss(n1+3.6,n1+4.4,t),{size:36,w:500});
   [['David Gross',-520,at('n1','David Gross')],['Frank Wilczek',0,at('n1','Frank')],['David Politzer',520,at('n1','David Politzer')]].forEach(([n,dx,ts])=>txt(x,n,W/2+dx,850,{size:46,w:400,tr:2,a:eq*ss(ts,ts+.5,t)}));
   // graph
   const g=win(t,n2-.1,n3-.05,.5,.4);if(g>0){x.save();x.globalAlpha=g;const X0=330,X1=1640,Y0=800,Y1=210;const px=q=>mix(X0,X1,Math.log(q/5)/Math.log(2200/5)),py=a=>mix(Y0,Y1,a/.23);
    x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=2;x.beginPath();x.moveTo(X0,Y1-20);x.lineTo(X0,Y0);x.lineTo(X1+30,Y0);x.stroke();
    const k=ss(n2+1.4,e('n2')-1.2,t);const n=Math.floor(k*160);const gr=x.createLinearGradient(X0,0,X1,0);gr.addColorStop(0,'#ff4d5e');gr.addColorStop(1,'#ffc27a');x.strokeStyle=gr;x.lineWidth=6;x.lineCap='round';x.shadowColor='#ff5a66';x.shadowBlur=30;x.beginPath();for(let i=0;i<=n;i++){const [q,a]=curve[i];i?x.lineTo(px(q),py(a)):x.moveTo(px(q),py(a))}x.stroke();
    const head=curve[n][0];x.shadowBlur=12;for(const [arr,cc] of[[H1,'#9fd0ff'],[CMS,'#ffffff']])for(const [q,a,er] of arr){const o=ss(0,.35,Math.log(head/q)+.15);if(o<=0)continue;x.globalAlpha=g*o;x.strokeStyle=cc;x.fillStyle=cc;x.shadowColor=cc;x.lineWidth=2.5;x.beginPath();x.moveTo(px(q),py(a-er));x.lineTo(px(q),py(a+er));x.stroke();x.beginPath();x.arc(px(q),py(a),8*(1+.8*(1-o)),0,7);x.fill()}
    x.restore();lab(x,'strength of the strong force',X0+28,Y1-22,g,{al:'left',size:34});lab(x,'gentle, far view',X0,Y0+48,g*.8,{al:'left',size:32});lab(x,'hard hit, close view',X1+30,Y0+48,g*.8,{al:'right',size:32});
    x.save();x.globalAlpha=g;x.fillStyle='#9fd0ff';x.beginPath();x.arc(1290,300,8,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(1290,350,8,0,7);x.fill();x.restore();lab(x,'H1 experiment, 2017',1315,300,g*.85,{al:'left',size:28});lab(x,'CMS experiment, 2024',1315,350,g*.85,{al:'left',size:28})
   }
   const o=win(t,n3+.2,s('c1')-.35,.6,.4);txt(x,'2004',W/2,H/2-40,{size:150,w:300,tr:8,a:o,c:'#ffdca0',glow:26});txt(x,'Nobel Prize in Physics',W/2,H/2+75,{size:42,tr:2,a:o*ss(n3+.8,n3+1.6,t),c:'#ffe9c8'})}}});

// ===== 7a recap split
add(s('c1')-.5,s('c4')-.1,.6,()=>{seed(14);const S=new THREE.Scene(),c=cam(35);const eR=electronRig(230),q=quarkRig(12000,2.4);const gE=new THREE.Group(),gQ=new THREE.Group();gE.add(eR);gQ.add(q);S.add(gE,gQ,dust(600,10,col(.4,.4,.75),.025,.3));const c2=s('c2'),c3=s('c3');
 const pe=t=>mix(2.6,.62,ss(c2+2.6,c2+4.9,t)),pq=t=>mix(2.75,.5,ss(c3+2.6,c3+5.3,t));let pE=V(),pQ=V();
 return{scene:S,camera:c,up(t){setT(S,t);const f=ss(c3-.4,c3+.6,t);pE.set(-3.1,.5,0);pQ.set(3.1,.5,0);gE.position.copy(pE);gQ.position.copy(pQ);gE.scale.setScalar(.72);gQ.scale.setScalar(.72);
   eR.d.u.uK.value=1;eR.d.u.uPol.value=1;eR.d.u.uDim.value=ss(c2+2.4,c2+3,t);eR.d.u.uProbe.value=pe(t);const cl0=ss(c2+3,c2+4.9,t);eR.ck.u.uK.value=1.1*(1-.75*cl0);eR.o.orb.material.uniforms.uE.value=mix(.8,1.1,cl0);eR.o.halo.u.uI.value=mix(.25,.42,cl0);
   q.c.u.uG.value=1;q.c.u.uDim.value=ss(c3+2.4,c3+3,t);q.c.u.uProbe.value=pq(t);const cq=ss(c3+2.6,c3+5.3,t);q.gl.u.uI.value=mix(.26,.02,cq);q.o.halo.u.uI.value=mix(.4,.12,cq);q.o.orb.material.uniforms.uE.value=mix(1.2,.75,cq);
   {const c1=s('c1'),i=ss(c1-.4,c1+.5,t),m=ss(c2-.4,c2+.5,t);setOp(gE,i*mix(mix(.85,1,m),.25,f));setOp(gQ,i*mix(mix(.85,.2,m),1,f))}c.position.set(mix(-1.6,1.6,ss(c3-.8,c3+.8,t))*ss(c2-.8,c2+.4,t),0,10.6);drift(c,t,.12);c.lookAt(c.position.x*.9,0,0)},
  d2(x,t){const a=win(t,c2+.1,c3-.1,.4),b=win(t,c3+.3,s('c4')-.35,.4);const Qe=tab(ph.ae,ss(c2+2.6,c2+4.9,t))/tab(ph.ae,1),Qq=tab(ph.aq,ss(c3+2.6,c3+5.3,t))/ph.aq[0];ring(x,c,pE,pe(t)*.72,a);ring(x,c,pQ,pq(t)*.72,b);
   const [ex]=proj(pE,c),[qx]=proj(pQ,c);gauge(x,'electron: strength you feel',Qe,a,'#5aa8ff',ex-230,945,460);gauge(x,'quark: strength you feel',Qq,b,'#ff5a66',qx-230,945,460)}}});

// ===== 7b leash
add(s('c4')-.5,s('c5')+.1,.6,()=>{seed(15);const S=new THREE.Scene(),c=cam(35);const A=orb(C.red,.42),B=orb(C.cyan,.42),cd=cord(C.red,C.cyan);S.add(A,B,cd,dust(600,9,col(.5,.35,.7),.028,.35));const t0=s('c4'),run=at('c4','Pull away')+.15;
 return{scene:S,camera:c,up(t){setT(S,t);const o=spring(t-run,1.7,4);const L=mix(.78,3.3,o)+.1*Math.sin(t*1.4)*(1-cl(o));{const w=1-cl(o);A.position.set(-L,w*.42*Math.sin(t*1.2),w*.3*Math.cos(t*1.2));B.position.set(L,-w*.42*Math.sin(t*1.2+.3),-w*.3*Math.cos(t*1.2))}const u=cd.u;u.uA.value.copy(A.position);u.uB.value.copy(B.position);u.uSag.value=0;u.uR.value=.1;u.uI.value=mix(.06,1.3,cl(o));u.uVib.value=t>run?.02+.09*Math.exp(-(t-run-.15)*3):0;const sh=t>run?.06*Math.exp(-(t-run)*3):0;c.position.set(sh*Math.sin(t*50),sh*Math.cos(t*44),mix(8,9.4,cl(o)));c.lookAt(0,0,0)},
 d2(){}}});

// ===== 7c proton -> body
add(s('c5')-.5,s('END')+2,.7,()=>{seed(16);const S=new THREE.Scene(),c=cam(32);const pr=proton({i:1});const b=body(42000);const sp=points(9000,{aD:[3,()=>dir()],aS:[3,()=>[rnd(),rnd(),rnd()]]},`p=aD*(1.8+26.*aS.x);size=.16*(.4+aS.y);float k=aS.z;c=k<.33?vec3(1.,.2,.16):k<.66?vec3(.2,1.,.45):vec3(.25,.45,1.);a=.3;`);S.add(pr,b,sp,dust(500,6,col(.35,.45,.8),.018,.35));const t0=s('c5'),T=s('END');const ctr=V(.05,1.0,0);
 return{scene:S,camera:c,up(t){setT(S,t);const z=ss(t0+1.6,t0+6.6,t);const sc=Math.exp(mix(0,-6.2,z));pr.position.copy(ctr);pr.scale.setScalar(sc);pr.pos(t*.9,.68);pr.rotation.y=.3*Math.sin(t*.4);setOp(pr,1-ss(.55,.75,z));sp.position.copy(ctr);sp.scale.setScalar(sc*1.0);setOp(sp,ss(.05,.25,z)*(1-ss(.7,.9,z)));setOp(b,ss(.35,.7,z));b.rotation.y=-.3+.05*(t-t0);
   c.position.set(mix(.05,.3,z),mix(1.0,.35,ss(.4,1,z)),7.4);c.lookAt(.05,mix(1.0,.22,ss(.4,1,z)),0);return{ex:1-ss(T-1.3,T-.15,t)}},
 d2(x,t){const o=ss(e('c5')-.1,e('c5')+.9,t)*(1-ss(T-1.2,T-.3,t));txt(x,'Free to move.',430,H/2-40,{size:58,w:300,tr:2,a:o});txt(x,'Never free to leave.',430,H/2+40,{size:58,w:300,tr:2,a:o*ss(e('c5')+.3,e('c5')+1.2,t)})}}});
body(42000); // made once before any scene, so that the random numbers of the last scene never depend on what was drawn earlier
export {scenes};export const DUR=s('END');
