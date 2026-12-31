import * as THREE from 'three';import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';import {film} from './film.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1920),H=Math.round(W*9/16),K=W/1920;
const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H,false);R.toneMapping=THREE.NoToneMapping;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d');
for(const f of['40px Cor','40px CorI','40px Inter','40px InterB'])await document.fonts.load(f);
const cam=new THREE.PerspectiveCamera(32,16/9,.02,900);R.autoClear=true;const tgt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});const comp=new EffectComposer(R,tgt);const rp=new RenderPass(new THREE.Scene(),cam);comp.addPass(rp);const bl=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.5,.6,.85);comp.addPass(bl);
const fin=new ShaderPass({uniforms:{tDiffuse:{value:null},ex:{value:1},sd:{value:0},vg:{value:.8}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;uniform float ex,sd,vg;
 float a1(float x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 void main(){vec3 c=min(texture2D(tDiffuse,u).rgb,vec3(60.))*ex;vec2 q=u-.5;c*=1.-dot(q,q)*vg;float m=max(c.r,max(c.g,c.b));c+=vec3(max(m-1.2,0.)*.045);c=vec3(a1(c.r),a1(c.g),a1(c.b));c=pow(c,vec3(1./2.2));c+=(fract(sin(dot(u*vec2(1920.,1080.)+sd,vec2(12.9898,78.233)))*43758.5453)-.5)*.014;gl_FragColor=vec4(c,1.);}`});comp.addPass(fin);
const TL=await(await fetch('/timeline.json')).json();
window.cam=cam;const ctx={THREE,R,W,H,K,X,cam,comp,rp,bl,fin,TL,ren(scene,{ex=1,bloom=.5,thr=.85,rad=.6,vg=.8}={}){rp.scene=scene;rp.camera=cam;fin.uniforms.ex.value=ex;bl.strength=bloom;bl.threshold=thr;bl.radius=rad;fin.uniforms.vg.value=vg;comp.render()}};
const f=await film(ctx);
// fast moves are blurred like a camera's: 8 moments across half a frame, averaged. In order: the look up at the dome, the way down the wire, the falling cord, the camera swinging round to the back, the turning Earth
const FAST=[[13.2,15.4],[29.2,34.4],[38.5,39.3],[72.3,75.6],[125.6,128.7],[134,138.2],[154.3,159.8],[172.8,176.2],[180.2,184.4]];
globalThis.SAID=[]; // numbers on screen keep the value of the first moment, so that digits do not smear
const blur=t=>{const n=8,A=new Float32Array(W*H*4);for(let j=0;j<n;j++){globalThis.SUB={j,i:0};f(t+j/n/48);const d=X.getImageData(0,0,W,H).data;for(let i=0;i<A.length;i++)A[i]+=d[i]}const o=X.createImageData(W,H);for(let i=0;i<A.length;i++)o.data[i]=A[i]/n+.5;X.putImageData(o,0,0);globalThis.SUB=null};
window.frame=(t,q=.94)=>{fin.uniforms.sd.value=(t*7.13)%5;if(FAST.some(([a,b])=>t>a&&t<b))blur(t);else f(t);return cv.toDataURL('image/jpeg',q).split(',')[1]};window.ready=true;
