import * as THREE from 'three';import {C,NOISE,rng,makeRibbon,glow,lerp,cl} from './lib.js';
export const TOT_A=62.5,TOT_X=50;
// real race: boats do 5 m/s through water, river runs 3 m/s, 100 m each way
export function race(tau){
  const a=cl(tau,0,62.5),x=cl(tau,0,50);
  const ax=a<12.5?8*a:100-2*(a-12.5);const cz=x<25?4*x:100-4*(x-25);
  return{ax,cz,aBack:a>=12.5,xBack:x>=25,aDone:tau>=62.5,xDone:tau>=50}}
export function buildRiver(){
  const sc=new THREE.Scene();sc.background=new THREE.Color(.012,.016,.034);
  const U={T:{value:0},F:{value:0},fade:{value:1}};
  const water=new THREE.Mesh(new THREE.PlaneGeometry(700,132),new THREE.ShaderMaterial({uniforms:U,vertexShader:`varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
   fragmentShader:NOISE+`uniform float T,F,fade;varying vec3 w;
   float H(vec2 p){vec2 q=vec2(p.x-3.*F,p.y);return fbm(q*vec2(.10,.24)+vec2(0.,T*.05))*1.2+vn(q*vec2(.55,1.1)+vec2(T*.5,T*.3))*.35+vn(q*vec2(1.3,2.2)-vec2(T*.8,-T*.4))*.14;}
   void main(){vec2 p=w.xz;float e=.35;float h=H(p);vec3 n=normalize(vec3(-(H(p+vec2(e,0))-h)/e*.8,1.,-(H(p+vec2(0,e))-h)/e*.8));vec3 V=normalize(cameraPosition-w);vec3 R=reflect(-V,n);
    float f=.04+.96*pow(1.-max(dot(n,V),0.),5.);vec3 sky=mix(vec3(.95,.45,.24),vec3(.035,.07,.17),smoothstep(-.02,.55,R.y))*.9;sky+=vec3(1.,.55,.3)*pow(max(dot(R,normalize(vec3(.35,.22,-1.))),0.),60.)*2.5;
    vec3 c=vec3(.005,.020,.034)+vec3(.0,.020,.028)*h;c=mix(c,sky,f*1.6+.04);
    vec2 q=vec2(p.x-3.*F,p.y);float s=fbm(q*vec2(.045,.42)+4.);float foam=smoothstep(.60,.74,s)*(.5+.5*vn(q*vec2(.6,2.5)));c+=vec3(.42,.60,.72)*foam*.30;
    float ed=smoothstep(62.,57.,abs(p.y+46.));c=mix(vec3(.05,.06,.07),c,ed);gl_FragColor=vec4(c*fade,1.);}`}));
  water.rotation.x=-Math.PI/2;water.position.set(50,0,-44);sc.add(water);
  // banks
  const bm=new THREE.ShaderMaterial({uniforms:U,vertexShader:`varying vec3 w,n;void main(){n=normal;vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,fragmentShader:NOISE+`uniform float fade;varying vec3 w,n;void main(){float f=fbm(w.xz*.12)*.7+fbm(w.xz*.9)*.5;vec3 c=mix(vec3(.006,.012,.012),vec3(.026,.036,.026),f);float d=max(dot(normalize(n),normalize(vec3(.4,.5,-.7))),0.);c*=.45+d*1.1;c+=vec3(.25,.11,.05)*pow(d,3.)*.18;gl_FragColor=vec4(c*fade,1.);}`});
  for(const s of[1,-1]){const g=new THREE.PlaneGeometry(700,190,180,60);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);const d=s>0?z+95:95-z;const k=Math.min(1,d/40);p.setY(i,-1.2+Math.pow(k,.7)*3.2+(Math.sin(x*.05+s)*Math.cos(z*.07)+1)*k*3.5+k*k*Math.max(0,d-50)*(s<0?.22:.0))}g.computeVertexNormals();const m=new THREE.Mesh(g,bm);m.position.set(50,0,s>0?95+14:-106-95);sc.add(m)}
  // trees
  const r=rng(11),N=2600,tg=new THREE.ConeGeometry(2.0,7,9),tm=new THREE.ShaderMaterial({uniforms:U,vertexShader:`varying float y;varying vec3 n;varying float k;void main(){y=position.y/8.+.5;n=normalize(mat3(instanceMatrix)*normal);k=fract(instanceMatrix[3][0]*.713);vec4 p=modelMatrix*instanceMatrix*vec4(position,1.);gl_Position=projectionMatrix*viewMatrix*p;}`,fragmentShader:`uniform float fade;varying float y,k;varying vec3 n;void main(){float d=max(dot(normalize(n),normalize(vec3(.5,.35,-.8))),0.);vec3 c=mix(vec3(.005,.012,.014),vec3(.014,.027,.024),k)*(.3+y)+vec3(.34,.15,.07)*d*d*.30*y;gl_FragColor=vec4(c*fade,1.);}`});
  const im=new THREE.InstancedMesh(tg,tm,N),M=new THREE.Matrix4();for(let i=0;i<N;i++){const far=i<2000;const x=-190+r()*480,z=far?-116-Math.pow(r(),1.3)*110:26+Math.pow(r(),.8)*60;const s=.7+r()*1.1;const y=far?3+(Math.abs(z)-112)*.12:2;const ok=far||((Math.abs(x-60)>75||z>75)&&z>30+18*Math.sin(x*.07)*Math.sin(x*.031+1.));M.makeScale(ok?s:0,ok?s*(1+r()*.5):0,ok?s:0);M.setPosition(x,y+3*s,z);im.setMatrixAt(i,M)}im.frustumCulled=false;sc.add(im);
  // boats
  const boat=(col)=>{const g=new THREE.Group();const sh=new THREE.Shape();sh.moveTo(6,0);sh.bezierCurveTo(3.5,2.1,0,2.2,-5,1.7);sh.lineTo(-5,-1.7);sh.bezierCurveTo(0,-2.2,3.5,-2.1,6,0);
    const hull=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:1.3,bevelEnabled:true,bevelSize:.25,bevelThickness:.25,bevelSegments:3,curveSegments:20}),new THREE.MeshStandardMaterial({color:col.clone().multiplyScalar(.75),roughness:.4,emissive:col,emissiveIntensity:.22}));hull.rotation.x=-Math.PI/2;hull.position.y=.1;
    const sh2=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:.12,bevelEnabled:false,curveSegments:20}),new THREE.MeshStandardMaterial({color:0x4b2f1c,roughness:.7}));sh2.rotation.x=-Math.PI/2;sh2.scale.set(.86,.8,1);sh2.position.y=1.66;
    const cab=new THREE.Mesh(new THREE.BoxGeometry(3,1.6,2),new THREE.MeshStandardMaterial({color:0xe9dcc4,roughness:.5,emissive:0xffb060,emissiveIntensity:.25}));cab.position.set(-1.6,2.4,0);const roof=new THREE.Mesh(new THREE.BoxGeometry(3.5,.25,2.5),new THREE.MeshStandardMaterial({color:col.clone().multiplyScalar(.8),emissive:col,emissiveIntensity:.35}));roof.position.set(-1.6,3.3,0);
    g.add(hull,sh2,cab,roof);const gl=glow(g,col,17,.55);gl.position.y=3;const l=glow(g,C.gold,4,1.6);l.position.set(2.5,2.6,0);sc.add(g);return g};
  const bx=boat(C.teal),ba=boat(C.coral);
  sc.add(new THREE.HemisphereLight(0x8fa6d8,0x20140c,1.1));const dl=new THREE.DirectionalLight(0xffa56a,2.2);dl.position.set(40,30,-100);sc.add(dl);const d2=new THREE.DirectionalLight(0x9fb4ff,.8);d2.position.set(-30,60,60);sc.add(d2);
  const buoy=(x,z,c)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(1.3,24,16),new THREE.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:.9}));m.position.set(x,.8,z);const g=glow(sc,c,12,.7);g.position.set(x,1.5,z);sc.add(m);return{m,g}};
  buoy(107,4,C.coral);buoy(-14,-107,C.teal);
  const R={px:makeRibbon(sc,2,C.teal,.8,.55),pa:makeRibbon(sc,2,C.coral,.8,.55),tx:makeRibbon(sc,2,C.teal,1.1,1.1),ta:makeRibbon(sc,2,C.coral,1.1,1.1),wx:makeRibbon(sc,40,new THREE.Color(.6,.75,.85),1.6,.35),wa:makeRibbon(sc,40,new THREE.Color(.6,.75,.85),1.6,.35)};
  R.px.line([-14,.7,0],[-14,.7,-100]);R.pa.line([0,.7,4],[100,.7,4]);
  function set(tau,T,o){U.T.value=T;U.F.value=o.flow??T;U.fade.value=o.fade;const s=race(tau),bob=Math.sin(T*2)*.12;
    bx.position.set(-14,bob,-s.cz);const tn=(a,b)=>{const k=cl((tau-a)/(b-a));return k*k*(3-2*k)};bx.rotation.y=Math.PI/2+.6435*tn(0,1.5)+(Math.PI-1.287)*tn(23.5,26.5)+.6435*tn(48.5,50.5)*0; // points upstream to hold a straight line
    
    ba.position.set(s.ax,bob*.8,4);ba.rotation.y=Math.PI*tn(11,14);
    R.px.u.a1.value=o.pathX;R.pa.u.a1.value=o.pathA;R.px.u.I.value=R.pa.u.I.value=.5*o.path;
    const tr=o.trail;R.tx.line(s.xBack?[-14,.8,-100]:[-14,.8,0],[-14,.8,-s.cz]);R.ta.line(s.aBack?[100,.8,4]:[0,.8,4],[s.ax,.8,4]);R.tx.u.I.value=s.xDone?0:tr;R.ta.u.I.value=s.aDone?0:tr;
    return s}
  return{sc,set,bx,ba,U,R}}
