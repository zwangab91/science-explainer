import * as THREE from 'three';import {FBXLoader} from 'three/addons/loaders/FBXLoader.js';
const L=new FBXLoader(),T=new THREE.TextureLoader();
const tex=(u,s)=>T.loadAsync(u).then(t=>{t.wrapS=t.wrapT=THREE.RepeatWrapping;if(s)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t}).catch(()=>null);
export async function person(n,anim,patch){
  const o=await L.loadAsync(`/a/${n}.fbx`);const M={};
  for(const k of['body','head']){M[k]=new THREE.MeshStandardMaterial({map:await tex(`/a/${n}_${k}_color.jpg`,1),normalMap:await tex(`/a/${n}_${k}_normal.jpg`),roughness:k=='head'?.62:.8,metalness:0,envMapIntensity:.5});patch(M[k])}
  const op=n=='leo'?null:await tex(`/a/${n}_opacity_color.png`,1);
  M.opacity=new THREE.MeshStandardMaterial({map:op,alphaTest:.35,side:2,roughness:.6});patch(M.opacity);
  o.traverse(m=>{if(m.isMesh){const f=x=>/opac/i.test(x.name)?(op?M.opacity:M.head):/head/i.test(x.name)?M.head:M.body;m.material=Array.isArray(m.material)?m.material.map(f):f(m.material);m.frustumCulled=false}});
  const a=await L.loadAsync(`/a/${anim}.fbx`);const mx=new THREE.AnimationMixer(o);const c=a.animations[0];
  // keep the root from drifting
  const act=mx.clipAction(c);act.play();mx.setTime(.01);
  const g=new THREE.Group();g.add(o);o.scale.setScalar(o.scale.x*.01);
  g.pose=t=>{mx.setTime(((t%c.duration)+c.duration)%c.duration);g.updateMatrixWorld(true)};g.clip=c;g.obj=o;g.mats=M;
  g.bone=k=>{let r;o.traverse(b=>{if(b.isBone&&b.name.includes(k)&&!r)r=b});return r};
  return g}
