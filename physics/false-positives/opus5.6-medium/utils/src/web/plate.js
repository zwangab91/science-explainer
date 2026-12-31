// Shows the Blender pictures (light passes added together) with drawn fire, smoke and a flashing lamp.
import * as THREE from 'three';import {NOI} from './gl.js';
export async function Plates(names){const S=await(await fetch('/a/plates.json')).json(),L=new THREE.TextureLoader(),T={};
 for(const n of names){const t=await L.loadAsync(`/a/${n}.png`);t.colorSpace=THREE.NoColorSpace;t.minFilter=THREE.LinearFilter;t.generateMipmaps=false;T[n]=t}
 const u={t0:{value:null},t1:{value:null},g:{value:new THREE.Vector2()},cr:{value:new THREE.Vector3()},fire:{value:0},smoke:{value:0},led:{value:0},tm:{value:0},pan:{value:new THREE.Vector2(.3626,.772)},al:{value:new THREE.Vector2(.6238,.1142)}};
 const m=new THREE.ShaderMaterial({uniforms:u,depthTest:false,depthWrite:false,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:NOI+`varying vec2 v;uniform sampler2D t0,t1;uniform vec2 g,pan,al;uniform vec3 cr;uniform float fire,smoke,led,tm;
 float fb(vec2 p){return ns(p)*.5+ns(p*2.1+3.)*.27+ns(p*4.3+7.)*.15+ns(p*8.7+1.)*.08;}
 void main(){vec2 q=cr.xy+(vec2(v.x,1.-v.y)-.5)*cr.z;vec2 p=vec2(q.x,1.-q.y);vec3 c=pow(texture2D(t0,p).rgb,vec3(2.2))*g.x+pow(texture2D(t1,p).rgb,vec3(2.2))*g.y;
  vec2 d=(q-pan)*vec2(16./9.,1.);
  if(smoke>0.){float h=-d.y;float top=smoothstep(.62,.50,h);float w=.022+.17*h*h+.05*h;float x=d.x-.03*sin(h*9.-tm*.9)*h*3.-.16*h*h;float s=fb(vec2(x*9.,h*7.+tm*-.75)+fb(vec2(x*5.+4.,h*5.-tm*.5))*1.6);float a=exp(-x*x/(w*w))*smoothstep(0.,.05,h)*smoothstep(.35,.75,s)*.55*exp(-h*1.0);
   float ce=exp(-pow((q.y-.10)/.07,2.))*exp(-pow((q.x-.48)*2.6,2.))*fb(vec2(q.x*7.-tm*.25,q.y*16.+tm*.1))*.35;a=clamp((a+ce)*smoke,0.,.8);c=mix(c,vec3(.55,.50,.45)*(.35+.65*smoothstep(.9,.0,abs(h-.3)))*(g.x*.6)+vec3(1.,.3,.06)*fire*.25,a);}
  if(fire>0.){float h=-d.y+.010;float y=max(h,0.)/.27;float n=fb(vec2(d.x*15.,h*9.-tm*2.9)),n2=fb(vec2(d.x*32.+9.,h*20.-tm*4.6));float x=d.x/.062+(n-.5)*2.2*y+(n2-.5)*.7*y;float s=(1.-abs(x)*(.95+1.3*y))-y*.85+(n-.5)*1.5*smoothstep(0.,.35,y)+(n2-.5)*.5*y;s*=step(0.,h);c=mix(c,c*.35,smoothstep(0.,.3,s)*fire);c+=fire*(vec3(1.,.20,.02)*smoothstep(0.,.35,s)*.75+vec3(1.,.50,.08)*smoothstep(.18,.60,s)*.75+vec3(1.,.80,.42)*smoothstep(.55,1.,s)*.7);}
  vec2 e=(q-al)*vec2(16./9.,1.);c+=vec3(1.,.05,.03)*led*(exp(-dot(e,e)*2500.)*.9+exp(-dot(e,e)*90.)*.10);
  gl_FragColor=vec4(c,1.);}`});
 const sc=new THREE.Scene(),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m);q.frustumCulled=false;sc.add(q);
 const P=(a,ga,b,gb,cx,cy,zoom,o={})=>{u.t0.value=T[a];u.t1.value=T[b||a];u.g.value.set(ga*S[a],b?gb*S[b]:0);u.cr.value.set(cx,cy,1/zoom);u.fire.value=o.fire||0;u.smoke.value=o.smoke||0;u.led.value=o.led||0;u.tm.value=o.t||0;P.map=(x,y)=>[((x-cx)*zoom+.5)*1920,((y-cy)*zoom+.5)*1080];return sc};return P}
