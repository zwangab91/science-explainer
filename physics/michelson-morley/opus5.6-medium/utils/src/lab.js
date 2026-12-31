import * as THREE from 'three';import {C,rng,makeRibbon,glow} from './lib.js';
function cv(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;return t}
function stone(base,var1,seed){return cv(1024,1024,(x,w,h)=>{const r=rng(seed);const im=x.createImageData(w,h);
  const G=[];for(let o=0;o<6;o++){const n=4<<o;G.push([n,Float32Array.from({length:(n+1)*(n+1)},()=>r())])}
  for(let j=0;j<h;j++)for(let i=0;i<w;i++){let v=0,a=.5;for(const[n,g]of G){const X=i/w*n,Y=j/h*n,a0=X|0,b0=Y|0,fx=X-a0,fy=Y-b0,id=(p,q)=>g[(q%n)*(n+1)+(p%n)];v+=a*((id(a0,b0)*(1-fx)+id(a0+1,b0)*fx)*(1-fy)+(id(a0,b0+1)*(1-fx)+id(a0+1,b0+1)*fx)*fy);a*=.55}
   v=v/1.1;const s=(r()-.5)*.18;const k=1+(v-.5)*var1+s;const q=(j*w+i)*4;im.data[q]=base[0]*k;im.data[q+1]=base[1]*k;im.data[q+2]=base[2]*k;im.data[q+3]=255}x.putImageData(im,0,0)})}
export function buildLab(renderer){
  const sc=new THREE.Scene();sc.background=new THREE.Color(.004,.005,.008);sc.fog=new THREE.Fog(0x05060a,5,13);
  // environment for metal reflections
  const es=new THREE.Scene();es.background=new THREE.Color(.012,.016,.028);const pan=(x,y,z,w,h,c,I)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(...c).multiplyScalar(I),side:THREE.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)};
  pan(-4,5,-3,2.4,1.6,[1,.72,.42],9);pan(6,3,2,1,4,[.35,.5,1],2.4);pan(1,2.5,-7,6,.5,[1,.75,.5],1.6);pan(-6,1.5,4,.6,3,[1,.6,.35],2);
  const env=new THREE.PMREMGenerator(renderer).fromScene(es,.02).texture;sc.environment=env;sc.environmentIntensity=.7;
  const std=(o)=>new THREE.MeshStandardMaterial(o);
  const brass=std({color:0xc79a4b,metalness:1,roughness:.24}),iron=std({color:0x2b2d31,metalness:.85,roughness:.5}),wood=std({color:0x5a3519,roughness:.62}),dark=std({color:0x15161a,metalness:.6,roughness:.45});
  const mm=std({color:0xffffff,metalness:1,roughness:.03});
  const st=stone([176,142,104],.55,3),fl=stone([84,80,78],.7,9);
  const slabM=std({map:st,bumpMap:st,bumpScale:1.2,roughness:.88});
  const cast=m=>{m.castShadow=m.receiveShadow=true;return m};
  // floor
  const f=fl.clone();f.repeat.set(5,5);const floor=new THREE.Mesh(new THREE.PlaneGeometry(26,26),std({map:f,bumpMap:f,bumpScale:1.5,roughness:.7}));floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;sc.add(floor);
  // brick walls
  const br=cv(1024,1024,(x,w,h)=>{const r=rng(4);x.fillStyle='#2a2522';x.fillRect(0,0,w,h);const bh=64,bw=170.67;for(let j=0;j<16;j++)for(let i=-1;i<7;i++){const k=.7+r()*.5;x.fillStyle=`rgb(${120*k|0},${66*k|0},${48*k|0})`;x.fillRect(i*bw+(j%2)*bw/2+4,j*bh+4,bw-8,bh-8)}const im=x.getImageData(0,0,w,h);for(let i=0;i<im.data.length;i+=4){const n=(r()-.5)*34;im.data[i]+=n;im.data[i+1]+=n;im.data[i+2]+=n}x.putImageData(im,0,0)});
  const wm=std({map:br,bumpMap:br,bumpScale:3,roughness:.9});br.repeat.set(6,2);br.colorSpace=THREE.SRGBColorSpace;st.colorSpace=THREE.SRGBColorSpace;f.colorSpace=THREE.SRGBColorSpace;
  for(let i=0;i<4;i++){const w=new THREE.Mesh(new THREE.PlaneGeometry(13,4.6),wm);w.position.set([0,6.5,0,-6.5][i],2.3,[-6.5,0,6.5,0][i]);w.rotation.y=[0,-Math.PI/2,Math.PI,Math.PI/2][i];w.receiveShadow=true;sc.add(w)}
  // pier + trough + mercury
  const pier=cast(new THREE.Mesh(new THREE.CylinderGeometry(1.325,1.34,.34,96,1,true),std({map:br,roughness:.9})));pier.position.y=.17;sc.add(pier);
  const lathe=(pts,m)=>cast(new THREE.Mesh(new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(...p)),128),m));
  sc.add(lathe([[1.32,.34],[1.36,.34],[1.36,.60],[1.32,.60],[1.32,.36]],iron));
  for(const y of[.4,.585]){const t=new THREE.Mesh(new THREE.TorusGeometry(1.36,.012,10,128),brass);t.rotation.x=Math.PI/2;t.position.y=y;sc.add(t)}
  const merc=new THREE.Mesh(new THREE.RingGeometry(.64,1.32,160,6),mm);merc.rotation.x=-Math.PI/2;merc.position.y=.572;merc.receiveShadow=true;sc.add(merc);
  const mercM=mm.clone();merc.material=mercM;mercM.color.set(0xe8edf5);mercM.roughness=.08;
  {const e2=new THREE.Scene();const g=new THREE.Mesh(new THREE.SphereGeometry(20,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,vertexShader:`varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec3 d;void main(){vec3 n=normalize(d);float b=smoothstep(-.1,.9,n.y);float s=.5+.5*sin(n.x*16.+n.z*9.);vec3 c=mix(vec3(.02,.02,.025),vec3(.20,.25,.34),b*(.12+.88*s*s));c+=vec3(.5,.30,.15)*pow(max(dot(n,normalize(vec3(-.6,.55,-.5))),0.),14.);gl_FragColor=vec4(c,1.);}`}));e2.add(g);mercM.envMap=new THREE.PMREMGenerator(renderer).fromScene(e2).texture;mercM.envMapIntensity=.8;mercM.transparent=true;mercM.opacity=.45;}const nt=cv(512,512,(x,w,h)=>{const im=x.createImageData(w,h);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const a=i/w*6.2832,b=j/h*6.2832;let v=Math.sin(3*a+Math.sin(2*b)*1.5)+Math.sin(4*b+Math.sin(3*a)*1.2)+.6*Math.sin(5*a+6*b)+.5*Math.sin(9*b-7*a+Math.sin(2*a));v=128+v*34;const q=(j*w+i)*4;im.data[q]=im.data[q+1]=im.data[q+2]=v;im.data[q+3]=255}x.putImageData(im,0,0)});mercM.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','outgoingLight=outgoingLight/(1.+max(max(outgoingLight.r,outgoingLight.g),outgoingLight.b)*.9);\n#include <opaque_fragment>')};mercM.bumpMap=nt;mercM.bumpScale=2.5;
  // rotating rig
  const rig=new THREE.Group();sc.add(rig);
  rig.add(lathe([[1.03,.5725],[1.03,.68],[.72,.68]],wood));
  const slab=cast(new THREE.Mesh(new THREE.BoxGeometry(1.5,.3,1.5),slabM));slab.position.y=.83;rig.add(slab);
  const Y=1.13,A=.60; // beam height, arm length
  const post=(x,z,ry,w=.15,h=.15,mat=mm)=>{const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=ry;
    const b=cast(new THREE.Mesh(new THREE.CylinderGeometry(.05,.055,.03,32),brass));b.position.y=.995;const s=cast(new THREE.Mesh(new THREE.CylinderGeometry(.012,.012,.08,16),brass));s.position.y=1.03;
    g.add(b,s);return g};
  const mirror=(x,z,ry)=>{const g=post(x,z,ry);const r=cast(new THREE.Mesh(new THREE.CylinderGeometry(.075,.075,.03,48),brass));r.rotation.x=Math.PI/2;r.position.set(0,Y,-.018);const m=new THREE.Mesh(new THREE.CircleGeometry(.064,48),mm);m.position.set(0,Y,-.002);const t=new THREE.Mesh(new THREE.TorusGeometry(.07,.008,12,48),brass);t.position.set(0,Y,0);g.add(r,m,t);rig.add(g);return g};
  mirror(A+.01,0,-Math.PI/2);mirror(0,-A-.01,0);
  const bs=post(0,0,Math.PI/4);const gl=new THREE.Mesh(new THREE.BoxGeometry(.17,.15,.014),new THREE.MeshPhysicalMaterial({color:0xbfd8ff,metalness:.3,roughness:.04,transparent:true,opacity:.5}));gl.position.y=Y;const fr=cast(new THREE.Mesh(new THREE.BoxGeometry(.19,.012,.03),brass));fr.position.y=Y-.08;const f2=fr.clone();f2.position.y=Y+.08;bs.add(gl,fr);rig.add(bs);
  // lamp
  const lamp=post(-.60,0,0);const lb=cast(new THREE.Mesh(new THREE.CylinderGeometry(.055,.055,.17,40),dark));lb.position.y=Y;const lt=cast(new THREE.Mesh(new THREE.ConeGeometry(.06,.05,40),brass));lt.position.y=Y+.11;const nz=new THREE.Mesh(new THREE.CylinderGeometry(.026,.03,.07,32),brass);nz.rotation.z=-Math.PI/2;nz.position.set(.075,Y,0);lamp.add(lb,lt,nz);rig.add(lamp);
  // telescope
  const tel=post(0,.60,0);const tb=cast(new THREE.Mesh(new THREE.CylinderGeometry(.034,.034,.24,40),brass));tb.rotation.x=Math.PI/2;tb.position.set(0,Y,.0);const te=cast(new THREE.Mesh(new THREE.CylinderGeometry(.044,.044,.05,40),dark));te.rotation.x=Math.PI/2;te.position.set(0,Y,.13);const tc=new THREE.Mesh(new THREE.TorusGeometry(.036,.007,12,40),brass);tc.position.set(0,Y,-.12);tel.add(tb,te,tc);rig.add(tel);
  // true mirror image of the rig, seen in the mercury
  const mir=rig.clone(true);mir.scale.y=-1;mir.position.y=2*.572;mir.traverse(o=>{o.castShadow=false;o.receiveShadow=false});sc.add(mir);const bd=new THREE.Mesh(new THREE.CircleGeometry(1.32,96),new THREE.MeshBasicMaterial({color:0x020204}));bd.rotation.x=-Math.PI/2;bd.position.y=.04;sc.add(bd);
  // beams
  const B={};const mk=(k,c,a,b,I)=>{const r=makeRibbon(rig,2,c,.021,I);r.line(a,b);r.I0=I;B[k]=r};
  mk('in',C.gold,[-.49,Y,0],[0,Y,0],1.5);mk('x',C.coral,[0,Y,0],[A,Y,0],1.7);mk('z',C.teal,[0,Y,0],[0,Y,-A],1.4);mk('out',C.gold,[0,Y,0],[0,Y,.48],1.5);
  const G={s:glow(rig,C.gold,.22,.8),x:glow(rig,C.coral,.17,.6),z:glow(rig,C.teal,.17,.5)};G.s.position.set(0,Y,0);G.x.position.set(A,Y,0);G.z.position.set(0,Y,-A);
  const P={x:glow(rig,C.coral,.12,2.5),z:glow(rig,C.teal,.12,2.5),i:glow(rig,C.gold,.12,2.5)};for(const k in P)P[k].visible=false;
  // lights
  const key=new THREE.SpotLight(0xffc98a,46,14,.62,.7,1.7);key.position.set(-2.6,4.2,-1.6);key.target.position.set(0,.7,0);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0004;key.shadow.normalBias=.01;key.shadow.radius=5;sc.add(key,key.target);
  const rim=new THREE.SpotLight(0x6d8cff,26,14,.7,.9,1.7);rim.position.set(3.8,2.6,-3);rim.target.position.set(0,.8,0);sc.add(rim,rim.target);
  const fill=new THREE.PointLight(0xff9a50,1.6,9,1.6);fill.position.set(-3.6,1.6,3.4);sc.add(fill);
  const bl=new THREE.PointLight(0xffb35a,.35,1.6,2);bl.position.set(0,Y+.05,0);rig.add(bl);
  return{sc,mir,nt,rig,B,G,P,key,rim,fill,bl,Y,A,merc}}
