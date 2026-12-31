import * as THREE from 'three';import {RoundedBoxGeometry,mergeGeometries,V,rng,cl,mix} from './util.js';
export async function Metro(R){
 const L=new THREE.TextureLoader(),T={};for(const n of['dark','dark_b','pine','pine_b','mahog','mahog_b','plaster','plaster_b']){const t=T[n]=await L.loadAsync(`/tex/${n}.jpg`);t.wrapS=t.wrapT=THREE.MirroredRepeatWrapping;t.anisotropy=4;if(!/_b/.test(n))t.colorSpace=THREE.SRGBColorSpace}
 // room for reflections: one big window-like softbox and a cool rim
 const es=new THREE.Scene(),eb=(x,y,z,w,h,i,c)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)};
 es.add(new THREE.Mesh(new THREE.SphereGeometry(30,32,16),new THREE.MeshBasicMaterial({color:new THREE.Color(.05,.047,.045),side:1})));eb(-8,8,5,7,5,5,0xfff0dc);eb(10,4,-3,3,8,3,0xbcd2ff);eb(0,11,-2,9,4,2,0xffffff);eb(2,3,12,9,5,1.6,0xffe2c4);
 const env=new THREE.PMREMGenerator(R).fromScene(es,.02).texture;
 const std=o=>new THREE.MeshStandardMaterial(o),M={steel:std({color:0xdfe2e6,metalness:1,roughness:.25}),brass:std({color:0xe0a850,metalness:.75,roughness:.38}),brass0:0,card:null,alu:std({color:0xd6d9dd,metalness:.9,roughness:.32}),board:std({color:0xcbc4b6,roughness:.55}),lead:std({color:0xf4bd55,metalness:.45,roughness:.3,emissive:0x8a5210,emissiveIntensity:.9}),black:std({color:0x15161a,roughness:.5})};
 // scale card
 {const c=document.createElement('canvas');c.width=256;c.height=512;const x=c.getContext('2d');x.fillStyle='#f6f0e2';x.fillRect(0,0,256,512);x.fillStyle='#3a332b';for(let i=0;i<22;i++){const y=30+i*21,w=i%5?26:48;x.fillRect(128-w-14,y,w,3);x.fillRect(142,y,w,3)}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;M.card=std({map:t,roughness:.6})}
 // can label
 {const c=document.createElement('canvas');c.width=1024;c.height=512;const x=c.getContext('2d');x.fillStyle='#c8402f';x.fillRect(0,0,1024,512);x.fillStyle='#f4ead6';for(let i=0;i<4;i++)x.fillRect(i*256+40,0,90,512);x.fillStyle='#d9dbde';x.fillRect(0,0,1024,26);x.fillRect(0,486,1024,26);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;M.can=std({map:t,metalness:.45,roughness:.32})}
 const PY=.42,ZF=.275,H=1.05;     // pivot height, plane of the rod, body height (1 unit = 10 cm)
 const taper=y=>mix(1,.50,cl(y/H));
 const bodyG=()=>{const g=new RoundedBoxGeometry(.56,H,.5,4,.035);g.translate(0,H/2,0);const p=g.attributes.position;for(let i=0;i<p.count;i++){const k=taper(p.getY(i));p.setX(i,p.getX(i)*k);p.setZ(i,p.getZ(i)*k)}g.computeVertexNormals();return g};
 const cardG=()=>{const y0=.36,y1=.96,g=new THREE.PlaneGeometry(1,1,1,1),p=g.attributes.position;for(let i=0;i<4;i++){const y=p.getY(i)>0?y1:y0,k=taper(y);p.setXYZ(i,p.getX(i)*.36*k*1.15,y,.25*k+.004)}g.computeVertexNormals();return g};
 const cyl=(a,b,r,r2=r,n=16)=>{const g=new THREE.CylinderGeometry(r2,r,a.distanceTo(b),n);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0,1,0),b.clone().sub(a).normalize()));g.translate(...a.clone().add(b).multiplyScalar(.5));return g};
 const rodG=()=>mergeGeometries([cyl(V(0,0,.03),V(0,.55,.03),.011),cyl(V(0,0,-.09),V(0,0,.055),.03,.03,24)]);
 const slG=()=>{const s=new THREE.Shape();s.moveTo(-.075,.05);s.lineTo(.075,.05);s.lineTo(.045,-.06);s.lineTo(-.045,-.06);s.closePath();const g=new THREE.ExtrudeGeometry(s,{depth:.035,bevelEnabled:true,bevelSize:.008,bevelThickness:.008,bevelSegments:2});g.translate(0,.37,.015);return g};
 const bobG=()=>{return mergeGeometries([cyl(V(0,-.225,-.09),V(0,-.225,.03),.10,.10,40),cyl(V(0,-.2,-.03),V(0,0,-.03),.014)])};
 const G={body:bodyG(),card:cardG(),rod:rodG(),sl:slG(),bob:bobG(),foot:mergeGeometries([[-.2,.17],[.2,.17],[-.2,-.17],[.2,-.17]].map(([x,z])=>cyl(V(x,-.03,z),V(x,.02,z),.035)))};
 const COL=[0xe9674a,0xf0b24a,0x3f9c97,0xf1e7d3,0x31507e,0xd98fa0,0x7fae6b,0xe8d9b8];
 const sh=m=>{m.castShadow=m.receiveShadow=true;return m};
 // a board full of metronomes. pos: [[x,z]..]; set(xmm, th(i))
 function Rig({pos,w,d,cans=[],colors,bobs=false}){const g=new THREE.Group(),n=pos.length,bd=new THREE.Group();g.add(bd);
  const im=(geo,mat)=>{const m=sh(new THREE.InstancedMesh(geo,mat,n));m.frustumCulled=false;bd.add(m);return m};
  const plank=sh(new THREE.Mesh(new RoundedBoxGeometry(w,.09,d,3,.02),M.board));plank.position.y=-.045;bd.add(plank);
  const body=im(G.body,std({color:0xffffff,roughness:.36})),card=im(G.card,M.card),foot=im(G.foot,M.black),rod=im(G.rod,M.steel),sl=im(G.sl,M.brass),bob=bobs?im(G.bob,M.lead):null;card.castShadow=false;
  const r=rng(12);colors=colors||pos.map((_,i)=>COL[Math.floor(r()*COL.length)]);const m4=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler();
  pos.forEach(([x,z],i)=>{m4.makeTranslation(x,.03,z);body.setMatrixAt(i,m4);card.setMatrixAt(i,m4);foot.setMatrixAt(i,m4);body.setColorAt(i,new THREE.Color(colors[i]))});
  const CR=.33,cg=[];for(const[x,z,len=1.2]of cans){const c=new THREE.Group(),k=sh(new THREE.Mesh(new THREE.CylinderGeometry(CR,CR,len-.12,48,1,true).rotateX(Math.PI/2),M.can));c.add(k);for(const s of[-1,1]){const rim=sh(new THREE.Mesh(new THREE.CylinderGeometry(CR-.055,CR,.06,48,1,true).rotateX(-s*Math.PI/2*-1),M.alu));rim.position.z=s*(len/2-.03);c.add(rim);const cap=sh(new THREE.Mesh(new THREE.CircleGeometry(CR-.055,48).rotateY(s>0?0:Math.PI),M.alu));cap.position.z=s*(len/2-.012);c.add(cap);if(s>0){const tab=sh(new THREE.Mesh(new RoundedBoxGeometry(.11,.24,.02,2,.009),M.steel));tab.position.set(0,.05,len/2+.004);c.add(tab);const hole=new THREE.Mesh(new THREE.CircleGeometry(.03,20),M.black);hole.position.set(0,.12,len/2+.016);c.add(hole);const rg=new THREE.Mesh(new THREE.TorusGeometry(.225,.008,8,48),M.alu);rg.position.z=len/2-.01;c.add(rg)}}c.position.set(x,CR,z);c.x0=x;g.add(c);cg.push(c)}
  const top=CR*2+.09;bd.position.y=cans.length?top:.09;
  const o={g,bd,body,card,rod,sl,bob,cans:cg,plank,top,pos,n,CR,lift:null,set(xmm,th){const x=xmm/100;bd.position.x=x;bd.position.y=cans.length?top:.09;for(const c of cg){c.position.x=c.x0+x/2+(c.dx||0);c.rotation.z=-(c.position.x-c.x0)/CR+(c.r0||.6)}
   for(let i=0;i<n;i++){q.setFromEuler(e.set(0,0,th(i)));m4.makeRotationFromQuaternion(q);m4.setPosition(pos[i][0],PY+.03,pos[i][1]+ZF-.03);rod.setMatrixAt(i,m4);sl.setMatrixAt(i,m4);if(bob){m4.setPosition(pos[i][0],PY+.03,pos[i][1]+.02);bob.setMatrixAt(i,m4)}}rod.instanceMatrix.needsUpdate=sl.instanceMatrix.needsUpdate=true;if(bob)bob.instanceMatrix.needsUpdate=true},
   pivot(i){return V(pos[i][0]+bd.position.x+g.position.x,bd.position.y+PY+.03,pos[i][1]+ZF)}};return o}
 const spot=(sc,p,t,i,c,ang=.6,ms=2048,far=40)=>{const l=new THREE.SpotLight(c,i,0,ang,.7,2);l.position.set(...p);l.target.position.set(...t);l.castShadow=true;l.shadow.mapSize.set(ms,ms);l.shadow.radius=2.5;l.shadow.bias=-.0002;l.shadow.normalBias=.012;l.shadow.camera.near=1;l.shadow.camera.far=far;sc.add(l,l.target);return l};
 // table top studio. returns scene + lamp jitter for soft light
 function Studio(){const sc=new THREE.Scene();sc.environment=env;sc.environmentIntensity=.34;sc.background=new THREE.Color(.012,.013,.017);sc.fog=new THREE.Fog(new THREE.Color(.012,.013,.017),12,32);
  const tx=T.dark.clone(),tb=T.dark_b.clone();for(const t of[tx,tb]){t.repeat.set(9,9);t.needsUpdate=true}
  const tab=new THREE.Mesh(new THREE.PlaneGeometry(60,60).rotateX(-Math.PI/2),std({map:tx,bumpMap:tb,bumpScale:1.2,roughness:.42,color:new THREE.Color(.95,.86,.80)}));tab.receiveShadow=true;sc.add(tab);
  const key=spot(sc,[-7,10,6],[0,.5,0],620,0xffe6c8,.52),dome=spot(sc,[0,14,0],[0,.5,0],150,0xc4d4f4,.5,1024);
  const lamp=(a,b,c)=>{key.position.set(-7+(a-.5)*3.4,10+(c-.5)*1.5,6+(b-.5)*3.4);const r=11*Math.sqrt(b),f=6.2832*a;dome.position.set(r*Math.cos(f),Math.sqrt(Math.max(9,196-r*r)),r*Math.sin(f)*.9+1)};
  return{sc,tab,key,dome,lamp}}
 return{T,M,env,std,G,Rig,Studio,spot,sh,COL,cyl,PY,ZF}}
