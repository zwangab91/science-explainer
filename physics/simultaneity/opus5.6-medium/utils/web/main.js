import * as THREE from 'three';import {makeWorld} from './world.js';import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1920),H=Math.round(W*9/16),K=W/1920;
const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H,false);R.toneMapping=THREE.NoToneMapping;R.info.autoReset=true;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d');document.body.append(cv);
window.THREE=THREE;
const wd=await makeWorld();await document.fonts.load('500 40px Fraunces');await document.fonts.load('500 40px Inter');await document.fonts.load('600 40px Inter');
const cam=new THREE.PerspectiveCamera(32,16/9,.25,900);
const tgt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});const comp=new EffectComposer(R,tgt);const rp=new RenderPass(wd.scene,cam);comp.addPass(rp);const bl=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.55,.6,.9);comp.addPass(bl);
const fin=new ShaderPass({uniforms:{tDiffuse:{value:null},ex:{value:1},fade:{value:1},sd:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;uniform float ex,fade,sd;
 vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 void main(){vec3 c=texture2D(tDiffuse,u).rgb*ex;vec2 q=u-.5;c*=1.-dot(q,q)*.75;c=aces(c*.95);c=pow(c,vec3(1./2.2));c+=(fract(sin(dot(u*vec2(1920.,1080.)+sd,vec2(12.9898,78.233)))*43758.5453)-.5)*.016;gl_FragColor=vec4(c*fade,1.);}`});comp.addPass(fin);
const ctx={THREE,R,W,H,K,X,cam,wd,comp,rp,bl,fin,GOLDc:'#ffc46b',ICEc:'#8fbcff',MAYA:'#ff8f7d',LEO:'#5fe3c8'};window.ctx=ctx;
const TL=await(await fetch('/timeline.json')).json();ctx.TL=TL;
const {draw}=await import('./film.js?'+Date.now());const f=await draw(ctx);
window.frame=(t,q=.93)=>{f(t);return cv.toDataURL('image/jpeg',q).split(',')[1]};window.ready=true;
