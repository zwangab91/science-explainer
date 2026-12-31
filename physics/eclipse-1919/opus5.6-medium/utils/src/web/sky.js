import * as T from 'three';import {V,ss,lerp,lin,clamp} from './util.js';import {NO,COR} from './glsl.js';
export const RS=946.65/206264.806; // solar angular radius on 29 May 1919
export const TE2=1.7512/946.65;     // (Einstein angle)^2 in solar radii^2
// Three states of the code made the finished film (see BUILD.md): A first render, B finer ground, C corrected Sobral sky.
export const VER=new URLSearchParams(location.search).get('ver')||'C';
export const ALT=(VER=='C'?44:43)*Math.PI/180;
export const S=V(0,Math.sin(ALT),-Math.cos(ALT)),N=V(0,Math.cos(ALT),Math.sin(ALT)),E=V(1,0,0); // x to the right (west), y up (north)
export const ROLL=118.4*Math.PI/180; // Sobral, 12:01 UT: turns celestial north from screen-up to its true place, so that up is the zenith
// planets at that moment [x,y,mag]; Venus and Jupiter dimmed for their height of 3 and 6 degrees
const PLANETS=[[56.3,-14.6,-.9,.9,'Mercury',1],[-191.5,43.2,-1.6,.9,'Venus',1],[18.4,-2.2,1.34,1.4,'Mars',1],[-173.5,29.3,-.6,.9,'Jupiter',1]];
export const dirOf=(x,y)=>S.clone().addScaledVector(E,x*RS).addScaledVector(N,y*RS).normalize();
const FS='varying vec2 u;void main(){u=position.xy*2.;gl_Position=vec4(position.xy*2.,.9999,1.);}';
export class Sky{
 async init(){this.field=[...await(await fetch('/field.json')).json(),...(VER=='C'?PLANETS:[])];this.Er=E.clone();this.Nr=N.clone();this.seven=await(await fetch('/seven.json')).json();
  this.U={time:{value:0},inv:{value:new T.Matrix4()},sun:{value:new T.Vector2()},moon:{value:new T.Vector2()},day:{value:0},night:{value:0},co:{value:1},disc:{value:0},gl:{value:0},gp:{value:new T.Vector2()},cloud:{value:0},cs:{value:1},cz:{value:1},mr:{value:1.072},sunon:{value:1},hz:{value:1},over:{value:0},Er:{value:this.Er},Nr:{value:this.Nr}};
  this.scene=new T.Scene();const q=new T.Mesh(new T.PlaneGeometry(1,1),new T.ShaderMaterial({uniforms:this.U,depthTest:false,depthWrite:false,vertexShader:FS,fragmentShader:`varying vec2 u;uniform float time,day,night,co,disc,gl,cloud,cs,cz,mr,sunon,hz,over;uniform mat4 inv;uniform vec2 sun,moon,gp;uniform vec3 Er,Nr;${NO}${COR}
  void main(){vec4 q=inv*vec4(u,1.,1.);vec3 d=normalize(q.xyz/q.w);vec3 S=vec3(0.,${Math.sin(ALT)},${-Math.cos(ALT)});float w=dot(d,S);vec2 p=vec2(dot(d,Er),dot(d,Nr))/max(w,.02)/${RS};
   vec2 s=p-sun;float r=length(s);float el=max(d.y,0.);
   vec3 dk=mix(vec3(.013,.021,.052),vec3(.05,.075,.13),exp(-el*4.));float az=.75+.25*sin(atan(d.x,-d.z)*1.7+.6);dk+=hz*az*(vec3(1.1,.42,.11)*exp(-el*13.)*.62+vec3(.55,.30,.22)*exp(-el*5.)*.16);
   vec3 nt=mix(vec3(.004,.006,.014),vec3(.012,.017,.03),exp(-el*4.));dk=mix(dk,nt,night);
   vec3 dy=mix(vec3(.10,.27,.68),vec3(.55,.75,.98),exp(-el*3.6))*1.15;
   vec3 c=mix(dk,dy,day);float mk=1.;
   if(w>0.){float m=length(s-moon);float mo=smoothstep(mr-.006,mr+.006,m);
    c+=sunon*co*(1.-day)*cor(s)*1.25*mo;
    c=mix(c,mix(vec3(.0035,.0045,.008),c,day*.94),(1.-mo)*sunon*(1.-smoothstep(.0,.9,day)*step(1.,r)));
    c+=sunon*disc*vec3(22.,20.,17.)*(1.-smoothstep(.992,1.004,r))*mo;
    float gr=length(s-gp);c+=sunon*gl*(vec3(1.,.93,.8)*(1.5*exp(-gr*1.5)+.42/(1.+gr*gr*.35)+.05*exp(-gr*.012))); }
   if(cloud>0.){vec2 cp=(w>0.?p:d.xz*100.)*cs+vec2(time*.10,time*.03);float f=fb(cp+1.3*fb(cp*1.7+time*.05));float a=smoothstep(.30,.72,f+(cloud-.5)*.8);vec3 lit=mix(vec3(.030,.036,.055),vec3(.62,.66,.72),day);lit*=.55+.9*fb(cp*2.3+7.);float near=exp(-r*.32)*sunon*(1.-day);lit+=vec3(.42,.40,.38)*near*(1.-a*.75);c=mix(c,c*.25+lit,a*cz);}
   if(over>0.){vec2 g=d.xz/max(d.y+.12,.1);float f=fb(g*1.1+time*.012)*.6+fb(g*3.+2.)*.4;c=mix(c,vec3(.20,.225,.25)*(.45+1.05*f),over);}
   gl_FragColor=vec4(c,1.);}`}));q.frustumCulled=false;q.renderOrder=-10;this.scene.add(q);
  const n=this.field.length,g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);
  this.po=new T.InstancedBufferAttribute(new Float32Array(n*3),3);this.po.setUsage(T.DynamicDrawUsage);g.setAttribute('po',this.po);const col=new Float32Array(n*3);
  this.field.forEach((s,i)=>{const b=clamp((s[3]+.2)/1.7);col.set([lerp(.78,1.15,b),lerp(.88,.86,b),lerp(1.18,.55,b)],i*3)});g.setAttribute('col',new T.InstancedBufferAttribute(col,3));g.instanceCount=n;
  this.P={asp:{value:16/9},blur:{value:0},sz:{value:1}};this.pts=new T.Mesh(g,new T.ShaderMaterial({uniforms:this.P,transparent:true,depthTest:false,depthWrite:false,blending:T.AdditiveBlending,vertexShader:'attribute vec3 po,col;varying vec2 u;varying vec3 c;varying float b;uniform float asp,blur,sz;void main(){u=position.xy;b=po.z;float s=(b<=0.)?0.:(blur>0.?blur:.006+.030*pow(b,.42)*sz);c=col*min(b*1.,3.);gl_Position=vec4(po.x+position.x*s/asp,po.y+position.y*s,.5,1.);}',
   fragmentShader:'varying vec2 u;varying vec3 c;varying float b;uniform float blur;void main(){float d=length(u);if(d>1.)discard;float g=blur>0.?smoothstep(1.,.8,d)*(.35+.65*smoothstep(.3,.95,d))*.5:exp(-d*d*38.)*5.+exp(-d*d*8.)*.35+.10*pow(1.-d,3.);gl_FragColor=vec4(c*g,1.);}'}));this.pts.frustumCulled=false;this.pts.renderOrder=-9;this.scene.add(this.pts);
  this.cam=new T.PerspectiveCamera(5,16/9,.1,5000);this.v=new T.Vector3()}
 // o: sun [x,y], moon offset, amp, day, night..., center [x,y] in solar radii, height (view height in solar radii) or cam
 set(t,o){const rl=o.roll||0,cr=Math.cos(rl),sr=Math.sin(rl);this.Er.copy(E).multiplyScalar(cr).addScaledVector(N,sr);this.Nr.copy(N).multiplyScalar(cr).addScaledVector(E,-sr);const U=this.U,c=o.cam||this.cam;this.c=c;if(!o.cam){c.fov=2*Math.atan(o.h*RS/2)*180/Math.PI;c.position.set(0,0,0);c.up.set(0,1,0);c.lookAt(dirOf(...(o.center||[0,0])))}
  c.updateProjectionMatrix();c.updateMatrixWorld();const m=new T.Matrix4().extractRotation(c.matrixWorld);this.inv=m.clone().invert();U.inv.value.copy(m).multiply(c.projectionMatrixInverse);
  this.sun=o.sun||[0,0];U.time.value=t;U.sun.value.set(...this.sun);U.moon.value.set(...(o.moon||[0,0]));
  for(const [k,d] of Object.entries({day:0,night:0,co:1,disc:0,gl:0,cloud:0,cs:.12,cz:1,sunon:1,hz:1,over:0,mr:1.072}))U[k].value=o[k]??d;U.gp.value.set(...(o.gp||[0,0]));
  this.amp=o.amp??0;this.P.blur.value=o.blur||0;this.P.sz.value=o.sz??1;const vis=o.vis??1,lim=o.lim??9.5,tw=o.tw??.12,A=this.po.array,f=this.field;const z=5.5/Math.max(c.fov,1e-3);const gain=o.gain??1;
  for(let i=0;i<f.length;i++){const s=f[i];let b=0;if(s[2]<lim&&vis>0&&(!s[5]||o.planets)){const p=this.app(s[0],s[1]);const dx=p[0]-this.sun[0],dy=p[1]-this.sun[1],r=Math.hypot(dx,dy);const q=this.ndc(p[0],p[1]);
    if(q&&Math.abs(q[0])<1.1&&Math.abs(q[1])<1.1&&!(U.sunon.value&&Math.hypot(dx-(o.moon?.[0]||0),dy-(o.moon?.[1]||0))<1.075)){b=Math.pow(10,-.17*(s[2]-4.6))*vis*gain*(1+tw*Math.sin(t*(7+i%5)+i*2.1))*clamp((lim-s[2])*1.2);A[i*3]=q[0];A[i*3+1]=q[1]}}A[i*3+2]=b}
  this.po.needsUpdate=true}
 app(x,y){const dx=x-this.sun[0],dy=y-this.sun[1],r=Math.max(1.06,Math.hypot(dx,dy)),k=this.amp*TE2;return[x+dx*k/(r*r),y+dy*k/(r*r)]} // weak-field law: shift = amp * 1.75 arcsec / r
 ndc(x,y){const v=this.v.copy(S).addScaledVector(this.Er,x*RS).addScaledVector(this.Nr,y*RS).applyMatrix4(this.inv);if(v.z>=0)return null;v.applyMatrix4(this.c.projectionMatrix);return[v.x,v.y]}
 px(x,y){const q=this.ndc(x,y)||[-9,-9];return[960+960*q[0],540-540*q[1]]}
 draw(api){api.draw(this.scene,this.c)}}
// fraction of the solar disc left uncovered by the Moon
export function uncovered(d,m=1.072){if(d>=1+m)return 1;if(d<=m-1)return 0;const a=Math.acos((d*d+1-m*m)/(2*d)),b=Math.acos((d*d+m*m-1)/(2*d*m));return 1-(a+m*m*b-.5*Math.sqrt((-d+1+m)*(d+1-m)*(d-1+m)*(d+1+m)))/Math.PI}
export const sunState=(mx,my)=>{const d=Math.hypot(mx,my),f=uncovered(d);const e=Math.pow(f,.32);const k=f>0?-1/Math.max(d,1e-6):0;return{moon:[mx,my],day:clamp(Math.pow(f,.62)),disc:f>0?1:0,gl:f>0?.25+2.2*e:0,gp:f>.5?[0,0]:[mx*k*lerp(1,0,f*2),my*k*lerp(1,0,f*2)],vis:1-ss(0,.012,f),co:1}};
