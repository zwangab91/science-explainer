// Standing waves between mirrors-like walls: one flat slice (nx, ny) of the full three-number set. Colour from wavelength = 2L/|n|.
import * as T from 'three';import {ss,lerp,lin,clamp,cam,look,V} from './util.js';import {band,planck,css} from './bb.js';
let sc,c,near,far;const N0=13,N1=64,NR=15;// |n|=NR is 700 nm
const lam=n=>700*NR/n;
export async function init(a){sc=new T.Scene();c=cam(38);
 const mk=(seg,list)=>{const g=new T.InstancedBufferGeometry();const p=new T.PlaneGeometry(1,1,seg,seg);g.index=p.index;g.setAttribute('position',p.attributes.position);const q=new Float32Array(list.length*2),col=new Float32Array(list.length*3);list.forEach(([x,y],i)=>{q[2*i]=x;q[2*i+1]=y;const b=band(lam(Math.hypot(x,y)));col.set(b,3*i)});g.setAttribute('n',new T.InstancedBufferAttribute(q,2));g.setAttribute('col',new T.InstancedBufferAttribute(col,3));g.instanceCount=list.length;
  const m=new T.ShaderMaterial({uniforms:U,side:T.DoubleSide,vertexShader:`attribute vec2 n;attribute vec3 col;varying vec2 q,N;varying vec3 C,P;varying float w,A;uniform float time,R0,rw,amp;
  void main(){q=position.xy+.5;N=n;C=col;float r=length(n);w=cos(time*(1.1+.32*r));A=amp*.52/(1.+.75*r);float s=smoothstep(R0,R0-rw,r);float k=.90;vec3 p=vec3(n.x+(position.x)*k,A*w*s*sin(3.14159*n.x*q.x)*sin(3.14159*n.y*q.y),-(n.y+position.y*k));P=p;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
  fragmentShader:`varying vec2 q,N;varying vec3 C,P;varying float w,A;uniform float time,R0,rw,gain,ring,old,x0;uniform vec3 cp;void main(){float r=length(N);float on=smoothstep(R0,R0-rw,r);vec2 a=3.14159*N*q;float px=fwidth(a.x)+fwidth(a.y);float det=1.-smoothstep(.8,2.6,px);float f=sin(a.x)*sin(a.y);float z=f*w;
  vec2 g=3.14159*N*vec2(cos(a.x)*sin(a.y),sin(a.x)*cos(a.y))*w*A;vec3 nn=normalize(vec3(-g.x,.9,g.y));vec3 v=normalize(cp-P);vec3 L=normalize(vec3(-.5,.8,-.45));float dif=max(dot(nn,L),0.);float sp=pow(max(dot(reflect(-L,nn),v),0.),40.);
  float e=mix(1.,x0*r/(exp(x0*r)-1.),1.-old);float I=mix(.40,.05+.95*pow(.5+.5*z,1.3)*(.25+.75*dif),det);vec3 c=C*I*e*2.1+C*sp*.55*e*det+vec3(.9)*sp*.10*e*det;
  float b=min(min(q.x,1.-q.x),min(q.y,1.-q.y));float bw=fwidth(q.x)+fwidth(q.y);float ed=1.-smoothstep(.012,.012+bw,b);c+=C*ed*.55*e*(1.-smoothstep(.05,.3,bw));
  c*=1.+ring*exp(-pow((r-R0+rw)/1.2,2.));c=mix(vec3(.012,.013,.018),c*gain,on);gl_FragColor=vec4(c,1.);}`});
  const o=new T.Mesh(g,m);o.frustumCulled=false;sc.add(o);return o};
 const U=init.U={time:{value:0},R0:{value:1},rw:{value:1},gain:{value:1},ring:{value:0},old:{value:1},x0:{value:.2},amp:{value:1},cp:{value:V(0,0,0)}};
 const A=[],B=[];for(let x=1;x<=N1;x++)for(let y=1;y<=N1;y++){(Math.hypot(x,y)<N0?A:B).push([x,y])}near=mk(40,A);far=mk(3,B)}
function go(a,t,R0,p,q,o={}){const U=init.U;U.time.value=t;U.R0.value=R0;U.rw.value=o.rw??1.2;U.ring.value=o.ring??.8;U.gain.value=o.gain??1;U.old.value=o.old??1;U.x0.value=o.x0??.2;U.amp.value=o.amp??1;look(c,p,q);U.cp.value.copy(p);sc.background=new T.Color(.004,.005,.008);a.draw(sc,c)}
export function shots(L,a){const t=i=>L[i].t0,e=i=>L[i].t1,S=[];
 const P=(k)=>{ // camera path, k 0..1 pulls back from one tile to the whole field
  const s=lerp(Math.log(1.0),Math.log(58),k),d=Math.exp(s);return[V(1+d*.47+.25,d*.62+.35,-1+d*.80-d*.35+.9),V(1+(d*.52-.02)*ss(0,.34,k)+.02,0,-1-d*.42*ss(-.12,.3,k))]};
 const lab=(a,s,l,o)=>{const r=NR*700/l*.985;const v=V(r*.7071,0,-r*.7071).project(c);if(Math.abs(v.x)<1&&Math.abs(v.y)<1&&o>0)a.text(s,Math.max(120,960+v.x*960),540-v.y*540,{s:36,w:600,a:o})};
 S.push({t:t(12)-.5,n:'modes',fi:.5,f:(tt,u,D)=>{const k0=ss(t(12)+3.6,t(12)+6.6,tt)*.30,k=k0+ss(t(13)-.2,e(13)+.6,tt)*.62;const R0=lerp(lerp(2.0,3.6,ss(t(12)+5.4,t(12)+6.8,tt)),70,Math.pow(lin(t(13)+.4,e(13)+1,tt),2.0));const[p,q]=P(k);go(a,tt,R0,p,q,{rw:lerp(.7,2,k)});a.FX.bloom=.2;
   a.over(()=>{const o=ss(t(12)+2.0,t(12)+2.8,tt)*(1-ss(t(12)+4.6,t(12)+5.4,tt));a.text('a wave trapped between walls',960,985,{s:38,w:500,a:o});a.text('long waves: a few patterns',960,985,{s:38,w:500,a:ss(t(13)+.2,t(13)+.7,tt)*(1-ss(t(13)+2.1,t(13)+2.5,tt))});a.text('short waves: many more',960,985,{s:38,w:500,a:ss(t(13)+2.8,t(13)+3.2,tt)*(1-ss(e(13)-.7,e(13)-.3,tt))});
    const oo=ss(e(13)-1.2,e(13)-.2,tt);})}});
 S.push({t:t(14)-.35,n:'old',f:(tt,u,D)=>{const k=.92+.10*ss(0,D,u);const[p,q]=P(k);const sh=ss(t(14)+2.0,t(14)+4.0,tt);const w=ss(t(14)+6.2,e(14),tt);go(a,tt,100,p,q,{ring:0,gain:lerp(1,1.2,sh)*lerp(1,1.8,w)});a.FX.bloom=0;a.FX.exp=1+1.1*w;a.over(()=>{const o=ss(.4,1.0,u)*(1-ss(D-.5,D-.1,u));lab(a,'infrared',1500,o);lab(a,'visible',540,o);lab(a,'ultraviolet',330,o);a.text('old rule: every pattern gets an equal share',960,1000,{s:38,w:600,a:ss(t(14)+2,t(14)+2.6,tt)*(1-ss(e(14)-.4,e(14),tt))})})}});
 return S}
