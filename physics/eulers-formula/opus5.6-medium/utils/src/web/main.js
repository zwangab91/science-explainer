import * as THREE from 'three';import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';import {film} from './film.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1920),H=Math.round(W*9/16),K=W/1920;
const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H,false);R.toneMapping=THREE.NoToneMapping;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d',{willReadFrequently:true});
for(const f of['40px Cor','40px CorI','40px Inter','40px InterB','40px KM','40px KI'])await document.fonts.load(f);
const cam=new THREE.PerspectiveCamera(32,16/9,.05,1600);R.autoClear=true;const tgt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});const comp=new EffectComposer(R,tgt);const rp=new RenderPass(new THREE.Scene(),cam);comp.addPass(rp);const bl=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.5,.6,.85);comp.addPass(bl);
const fin=new ShaderPass({uniforms:{tDiffuse:{value:null},ex:{value:1},sd:{value:0},vg:{value:.8}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;uniform float ex,sd,vg;
 float a1(float x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 void main(){vec3 c=min(texture2D(tDiffuse,u).rgb,vec3(60.))*ex;vec2 q=u-.5;c*=1.-dot(q,q)*vg;float m=max(c.r,max(c.g,c.b));c+=vec3(max(m-1.2,0.)*.045);c=vec3(a1(c.r),a1(c.g),a1(c.b));c=pow(c,vec3(1./2.2));c+=(fract(sin(dot(u*vec2(1920.,1080.)+sd,vec2(12.9898,78.233)))*43758.5453)-.5)*.014;gl_FragColor=vec4(c,1.);}`});comp.addPass(fin);
const TL=await(await fetch('/timeline.json')).json();
window.cam=cam;const ctx={THREE,R,W,H,K,X,cam,comp,rp,bl,fin,TL,ren(scene,{ex=1,bloom=.5,thr=.85,rad=.6,vg=.8}={}){rp.scene=scene;rp.camera=cam;fin.uniforms.ex.value=ex;bl.strength=bloom;bl.threshold=thr;bl.radius=rad;fin.uniforms.vg.value=vg;comp.render()}};
const f=await film(ctx);
window.frame=(t,q=.94)=>{fin.uniforms.sd.value=(t*7.13)%5;f(t);return cv.toDataURL('image/jpeg',q).split(',')[1]};window.ready=true;
