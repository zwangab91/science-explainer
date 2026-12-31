import * as T from 'three';import * as U from './u.js';import {ss,win,lerp,lin,clamp} from './u.js';
// Box half length 3. Light pulse of constant speed. Accelerating passages are drawn in the inertial frame
// that matches the box at the moment the light leaves a mirror, so the mirror visibly moves during the flight.
export function taps(L){ // list of flights: [tStart,tEnd,dir,lurch] dir -1 toward back (left), +1 toward front
  const F=[];const t0=i=>L[i].t0,t1=i=>L[i].t1;let t=t0(5)-1.6,dir=1;
  const run=(end,per,acc)=>{const n=Math.max(1,Math.round((end-t)/per));const p=(end-t)/n;for(let k=0;k<n;k++){F.push([t,t+p,dir,acc]);dir=-dir;t+=p}};
  run(t0(7)+.2,1.18,0);if(dir>0){const f=F.pop();dir=-dir;t=f[0];const g=F.pop();dir=-dir;t=g[0];const T_=t0(7)+.2-t;F.push([t,t+T_,dir,0]);dir=-dir;t+=T_}
  // slow flight to the back, then slow flight to the front
  const go=(end)=>{F.push([t,end,dir,1]);dir=-dir;t=end};
  if(dir>0){throw 'phase'}
  go(t1(7)-.55);go(t1(8)-.35);go(t0(9)+.9);go(t0(9)+2.3);go(t0(9)+3.7);go(t0(9)+5.1);
  return F}
export function boxScene(X){const {L}=X,scene=new T.Scene(),cam=new T.PerspectiveCamera(30,16/9,.1,200);scene.background=new T.Color('#05060c');scene.fog=new T.Fog('#05060c',16,42);
  const t0=i=>L[i].t0,t1=i=>L[i].t1;
  const key=new T.SpotLight('#bcd2ff',420,60,.6,.8);key.position.set(-7,12,8);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.radius=6;scene.add(key,key.target);const rim=new T.SpotLight('#ffb070',200,60,.7,.9);rim.position.set(-10,8,-9);scene.add(rim,rim.target);rim.intensity=0;
  // floor with ruler marks
  const fl=new T.Mesh(new T.PlaneGeometry(160,60),new T.MeshStandardMaterial({color:'#0b0f1c',roughness:.42,metalness:.5}));fl.rotation.x=-Math.PI/2;fl.position.y=-1.35;fl.receiveShadow=true;scene.add(fl);
  const tick=new T.InstancedMesh(new T.BoxGeometry(.03,.004,1),U.glow('#6f86c8',.55),160);const M=new T.Matrix4();scene.add(tick);
  const setTicks=(s)=>{for(let i=0;i<80;i++){const x=(((i-40)*.8-s)%64+96)%64-32;const big=(Math.round((x+s)/.8)%5+5)%5==0;M.makeScale(1,1,big?1.5:.7);M.setPosition(x,-1.345,3.1);tick.setMatrixAt(i,M);M.makeScale(1,1,big?1.5:.7);M.setPosition(x,-1.345,-3.1);tick.setMatrixAt(i+80,M)}tick.instanceMatrix.needsUpdate=true};
  function box(){const g=new T.Group();const steel=new T.MeshStandardMaterial({color:'#c9d2e2',roughness:.48,metalness:1}),mir=new T.MeshStandardMaterial({color:'#eef3ff',roughness:.34,metalness:1}),gl=new T.MeshPhysicalMaterial({color:'#9fc0ff',transparent:true,opacity:.07,roughness:.05,metalness:0,side:T.DoubleSide,depthWrite:false});
    g.fl=[];for(const s of[-1,1]){const m=new T.Mesh(new T.BoxGeometry(.16,2.3,2.3),mir);m.position.x=s*3.08;m.castShadow=true;g.add(m);const b=new T.Mesh(new T.BoxGeometry(.14,2.5,2.5),steel);b.position.x=s*3.2;b.castShadow=true;g.add(b);
      const f=U.halo('#ffffff',3,0);f.position.set(s*2.95,0,0);g.add(f);g.fl.push(f)}
    for(const y of[-1,1])for(const z of[-1,1]){const r=new T.Mesh(new T.CylinderGeometry(.035,.035,6.3,16),steel);r.rotation.z=Math.PI/2;r.position.set(0,y*1.12,z*1.12);r.castShadow=true;g.add(r)}
    const top=new T.Mesh(new T.BoxGeometry(6.2,2.2,2.2),gl);g.add(top);
    g.p=new T.Group();g.core=new T.Mesh(new T.SphereGeometry(.16,32,20),U.glow('#fff',3));g.core.scale.set(1.9,1,1);g.h1=U.halo('#ffdca0',1.7,1.2);g.h2=U.halo('#ffc070',4.4,.28);g.p.add(g.core,g.h1,g.h2);g.tr=[...Array(10)].map((_,i)=>{const h=U.halo('#ffd090',.9-.06*i,.5*(1-i/10));g.p.add(h);return h});g.lt=new T.PointLight('#ffd9a0',14,12);g.p.add(g.lt);g.add(g.p);
    g.show=(x,dir,col,k)=>{g.p.visible=k>.01;g.p.position.x=x;const c=new T.Color(col);g.core.material.color.copy(c).lerp(new T.Color('#fff'),.6).multiplyScalar(3*k);g.h1.material.color.copy(c).multiplyScalar(1.2*k);g.h2.material.color.copy(c).multiplyScalar(.28*k);g.tr.forEach((h,i)=>{h.position.x=-dir*(.2+.2*i);h.material.color.copy(c).multiplyScalar(.45*k*(1-i/10)*clamp((2.95-Math.abs(x+h.position.x))/.3))});g.lt.color.copy(c);g.lt.intensity=16*k*lerp(1,.05,ss(1.7,2.8,Math.abs(x)))};return g}
  const A=box();scene.add(A);const B=box();scene.add(B);B.visible=false;B.p.visible=false;
  const a1=U.arrow(U.AMB,1.5,.07),a2=U.arrow(U.AMB,1.5,.07),push=U.arrow('#e8eefc',1.0,.09),push2=U.arrow('#e8eefc',1.0,.09),left=U.arrow(U.RED,1.7,.085);scene.add(a1,a2,push,push2,left);
  const ghost=new T.Mesh(new T.BoxGeometry(.05,2.3,2.3),U.glow('#9db4ff',.55,{transparent:true,opacity:.25}));scene.add(ghost);
  const F=taps(L);window.TAPS=F.map((f,i)=>({t:f[1],dir:f[2],hard:f[3]?(f[2]<0?1.6:.45):1}));
  const D=1.15,WHITE='#ffd79a',BLUE='#7fb2ff',REDD='#ff6a48';
  const tA=t1(6)-.6,tR=t0(10)-.35; // push starts ; race
  const P=new T.Vector3();
  const o={scene,cam,env:.35,bloom:[.55,.7,.92],
  upd(t){const race=t>tR;B.visible=race;
    if(!race){A.position.set(0,0,0);A.scale.setScalar(1);
      let i=F.findIndex(f=>t<f[1]);if(i<0)i=F.length-1;const f=F[i],u=clamp((t-f[0])/(f[1]-f[0]));
      // box offset in the light's launch frame
      const off=(n,tt)=>{const q=F[n];if(!q||!q[3])return 0;const big=(q[1]-q[0])>2?D:.55;const v=clamp((tt-q[0])/(q[1]-q[0]));return big*v*v};
      let bx=off(i,t);const pv=F[i-1];if(pv&&pv[3]){const big=(pv[1]-pv[0])>2?D:.55;bx+=big*(1-ss(0,Math.min(1.1,.6*(f[1]-f[0])),t-pv[1]))}
      // camera catches up: subtract smooth residual so light path stays straight in the drawn frame
      const res=pv&&pv[3]?((pv[1]-pv[0])>2?D:.55)*(1-ss(0,Math.min(1.1,.6*(f[1]-f[0])),t-pv[1])):0;
      const end=f[3]?((f[1]-f[0])>2?D:.55):0;const s0=-f[2]*2.85,s1=f[2]*2.85+end;const lx=lerp(s0,s1,u)+res;
      A.position.x=bx;const born=ss(t0(4)+3.0,t0(4)+3.7,t);
      const pc=pv&&pv[3]?(pv[2]<0?BLUE:REDD):WHITE;const col=new T.Color(pc).lerp(new T.Color(WHITE),ss(0,.8,(t-f[0])/Math.min(2.2,f[1]-f[0]))*.75);
      A.show(lx-bx,f[2],col,t<F[0][0]?0:born);
      // before first flight: flash appears
      if(t<F[0][0]){A.show(-2.85,1,WHITE,born)}
      const arr=[a1,a2];a1.visible=a2.visible=left.visible=false;A.fl.forEach(h=>h.material.color.setScalar(0));
      for(let n=0;n<F.length;n++){const q=F[n],e=t-q[1];if(e<0||e>2.6||(t<F[0][0])||(!q[3]&&q[1]>tA-.1))continue;const back=q[2]<0,k=q[3]?(back?1.6:.5):1,slow=q[3]&&(q[1]-q[0])>2;const life=slow?2.2:.95;const o_=ss(0,.08,e)*(1-ss(life*.55,life,e));if(o_<=0)continue;
        const ar=back?a1:a2;const w=back?-3.32:3.32;const cc=q[3]?(back?BLUE:REDD):U.AMB;if(o_>=(ar.visible?ar.mat.opacity:0)){ar.hard=q[3];ar.mat.color.set(cc).multiplyScalar(1.6);ar.put(bx+w,.75,1.0,q[2],1.35*k*(.55+.45*ss(0,.18,e)),o_)}
        const fh=A.fl[back?0:1];fh.scale.setScalar(2.2+1.5*k);fh.material.color.set(cc).multiplyScalar(1.5*k*Math.exp(-e*5))}
      // slow flight ghost of the mirror's starting place
      const sl=f[3]&&(f[1]-f[0])>2;ghost.visible=!!sl;if(sl){ghost.position.set(f[2]*3.0+res,0,0);ghost.material.opacity=.30*win(0,1,u,.15)}
      const po=ss(tA-.5,tA,t);push.put(bx-5.35,-.75,0,1,1.95,po);push2.visible=false;
      // leftover
      const l=t-(t0(9)+2.1);left.put(bx+0.0,1.75,0,-1,1.7*ss(0,.6,l),ss(0,.4,l)*(1-ss(tR-.4,tR,t)));
      // distance travelled: s = a t^2/2
      const ta=Math.max(0,t-tA);setTicks(.30*ta*ta*.5*2+0);
      const z=ss(t0(4)-.5,t0(4)+5,t),near=ss(t0(7)-.6,t0(7)+.8,t)*(1-ss(t0(9)-.8,t0(9)+.4,t)),side=lerp(-1,1,ss(t1(7)-.1,t0(8)+.5,t));
      cam.fov=30;cam.position.set(lerp(-5.5,1.6,z)+near*side*.9,lerp(4.6,3.1,z)-near*.5,lerp(13.2,14.2,z)-near*2.4);P.set(near*side*.9,.25,0);cam.lookAt(P);
    }else{// two boxes, same push; the one with light lags. mass ratio exaggerated (1 : 2)
      const u=t-tR,tt=Math.max(0,u-1.1),s1=.5*.62*Math.pow(Math.min(tt,6),2),s2=s1/2;ghost.visible=a1.visible=a2.visible=left.visible=false;
      const fade=1;A.scale.setScalar(.62);B.scale.setScalar(.62);A.position.set(-6.2+s2,-.55,1.15);B.position.set(-6.2+s1,-.55,-2.4);
      const ph=(u/1.0)%2,dir=ph<1?1:-1,x=ph<1?lerp(-2.85,2.85,ph):lerp(2.85,-2.85,ph-1);A.show(x,dir,WHITE,1);B.p.visible=false;for(const h of[...A.fl,...B.fl])h.material.color.setScalar(0);
      const po=ss(.6,1.1,u);push.put(A.position.x-3.35,-.9,1.15,1,1.2,po);push2.put(B.position.x-3.35,-.9,-2.4,1,1.2,po);
      const cx=-6.2+(s1+s2)*.5;setTicks(0);cam.fov=30;cam.position.set(cx-.8,6.8,12.6);cam.lookAt(cx-.1,-.55,-.7);}
    cam.updateProjectionMatrix();cam.updateMatrixWorld();o.race=race},
  hud(G,t){const T_=X.txt,pj=(x,y,z)=>{P.set(x,y,z).project(cam);return[960+960*P.x,540-540*P.y]};
    if(!o.race){const lab=(ar,s,c)=>{if(!ar.visible)return;const d=ar===a1?-1:1;const q=pj(ar.position.x+d*.75,ar.position.y+.28,1.0);T_(G,s,q[0],q[1],32,{c,a:ar.mat.opacity,w:500})};
      lab(a1,a1.hard?'harder hit':'tap',a1.hard?'#a9ccff':U.AMB);lab(a2,a2.hard?'softer hit':'tap',a2.hard?'#ff9a80':U.AMB);
      if(push.visible){const q=pj(push.position.x+.9,-1.28,0);T_(G,'your push',q[0],q[1],30,{a:push.mat.opacity,w:500})}
      if(left.visible){const q=pj(left.position.x-.8,2.02,0);T_(G,'pushes back',q[0],q[1],34,{a:left.mat.opacity,c:'#ff9a80',w:500})}
      X.pill(G,'Effect exaggerated',960,1036,24,.9*ss(t0(7),t0(7)+.8,t),U.DIM);
    }else{const a=ss(.3,.9,t-tR);let q=pj(B.position.x,.55,-2.4);T_(G,'empty box',q[0],q[1],32,{a,w:500});q=pj(A.position.x,-1.35,2.9);X.pill(G,'box with light inside',q[0],q[1]+12,32,a,U.AMB);X.pill(G,'Same push. Effect exaggerated.',960,1040,24,.9*a,U.DIM)}}};
  return o}
