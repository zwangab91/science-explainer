import * as THREE from 'three';import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';import {TexturePass} from 'three/addons/postprocessing/TexturePass.js';import {film} from './film.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1920),H=Math.round(W*9/16),K=W/1920;window.NS=+(Q.get('n')||0);
const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H,false);R.toneMapping=THREE.NoToneMapping;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d');
for(const f of['40px Serif1','italic 40px Serif1','400 40px Sans1','600 40px Sans1'])await document.fonts.load(f);
const opt={type:THREE.HalfFloatType,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter};
const one=new THREE.WebGLRenderTarget(W,H,opt),acc=new THREE.WebGLRenderTarget(W,H,{...opt,type:THREE.FloatType,depthBuffer:false});
const cam=new THREE.PerspectiveCamera(30,16/9,.1,400);
const q2=new THREE.Scene(),qm=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,uniforms:{t:{value:one.texture},k:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 u;uniform sampler2D t;uniform float k;void main(){gl_FragColor=vec4(min(texture2D(t,u).rgb,vec3(40.))*k,1.);}'});q2.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),qm));const oc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const comp=new EffectComposer(R,new THREE.WebGLRenderTarget(W,H,opt));comp.addPass(new TexturePass(acc.texture));const bl=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.4,.6,1);comp.addPass(bl);
const fin=new ShaderPass({uniforms:{tDiffuse:{value:null},ex:{value:1},sd:{value:0},vg:{value:.8}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;uniform float ex,sd,vg;
 float a1(float x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 void main(){vec3 c=texture2D(tDiffuse,u).rgb*ex;vec2 q=u-.5;c*=1.-dot(q,q)*vg;float m=max(c.r,max(c.g,c.b));c+=vec3(max(m-1.2,0.)*.045);c=vec3(a1(c.r),a1(c.g),a1(c.b));c=pow(c,vec3(1./2.2));c+=(fract(sin(dot(u*vec2(1920.,1080.)+sd,vec2(12.9898,78.233)))*43758.5453)-.5)*.013;gl_FragColor=vec4(c,1.);}`});comp.addPass(fin);
const TL=await(await fetch('/timeline.json')).json();
// Every picture is the average of n renders. Each has its own instant (motion blur), pixel offset (smooth edges), lens point (focus) and lamp points (soft shadows).
const hal=(i,b)=>{let f=1,r=0;i++;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
const A=new THREE.Vector3(),B=new THREE.Vector3(),C=new THREE.Vector3(),P0=new THREE.Vector3();
function draw(scene,tgt,{n=6,shut=.5/24,t=0,pose,lens=0,lamps=[],ex=1,bloom=.35,thr=1,rad=.6,vg=.8}={}){
 if(window.NS)n=window.NS;P0.copy(cam.position);qm.uniforms.k.value=1/n;R.setClearColor(0,1);R.setRenderTarget(acc);R.clear();R.autoClear=true;
 for(let i=0;i<n;i++){pose&&pose(t+shut*((i+.5)/n-.5));const u=hal(i,2),v=hal(i,3),w=hal(i,5),z=hal(i,7);
  cam.position.copy(P0);cam.up.set(0,1,0);cam.lookAt(tgt);if(lens){cam.updateMatrixWorld();A.setFromMatrixColumn(cam.matrixWorld,0);B.setFromMatrixColumn(cam.matrixWorld,1);const r=lens*Math.sqrt(w),a=6.2832*z;cam.position.addScaledVector(A,r*Math.cos(a)).addScaledVector(B,r*Math.sin(a));cam.lookAt(tgt)}
  cam.setViewOffset(W,H,u-.5,v-.5,W,H);for(const l of lamps)l(hal(i,2),hal(i,3),hal(i,5));
  R.setRenderTarget(one);R.autoClear=true;R.render(scene,cam);R.setRenderTarget(acc);R.autoClear=false;R.render(q2,oc);R.autoClear=true}
 cam.position.copy(P0);cam.lookAt(tgt);cam.clearViewOffset();cam.updateMatrixWorld();fin.uniforms.ex.value=ex;fin.uniforms.vg.value=vg;bl.strength=bloom;bl.threshold=thr;bl.radius=rad;comp.render();X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(R.domElement,0,0);X.setTransform(K,0,0,K,0,0)}
const proj=p=>{C.copy(p).project(cam);return[(C.x*.5+.5)*1920,(.5-C.y*.5)*1080,C.z]};
const f=await film({THREE,R,W,H,K,X,cam,TL,draw,proj});
window.frame=(t,q=.94)=>{fin.uniforms.sd.value=(t*7.13)%5;f(t);return cv.toDataURL('image/jpeg',q).split(',')[1]};window.ready=true;
