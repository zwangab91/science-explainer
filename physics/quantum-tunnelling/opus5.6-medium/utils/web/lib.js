import * as T from 'three';import {rng,V} from './util.js';
export const NOISE=`float hs(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hs(i),hs(i+vec3(1,0,0)),f.x),mix(hs(i+vec3(0,1,0)),hs(i+vec3(1,1,0)),f.x),f.y),mix(mix(hs(i+vec3(0,0,1)),hs(i+vec3(1,0,1)),f.x),mix(hs(i+vec3(0,1,1)),hs(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p,int o){float a=.5,s=0.;for(int i=0;i<8;i++){if(i>=o)break;s+=a*ns(p);p=p*2.03+vec3(7.1,3.3,1.7);a*=.5;}return s;}`;
export const COL={p:new T.Color(1.0,.17,.05),n:new T.Color(.36,.46,.62),wave:new T.Color(.16,.62,1.),gold:new T.Color(1.,.62,.22)};
// luminous particle: lit sphere with rim glow
export function partMat(col,em=.5){return new T.ShaderMaterial({uniforms:{c:{value:col.clone()},em:{value:em},o:{value:1}},transparent:true,vertexShader:`varying vec3 n,p;
varying vec3 ic;
void main(){ic=vec3(1.);vec4 q=vec4(position,1.);vec3 nn=normal;
#ifdef USE_INSTANCING
q=instanceMatrix*q;nn=mat3(instanceMatrix)*nn;
#endif
#ifdef USE_INSTANCING_COLOR
ic=instanceColor;
#endif
q=modelViewMatrix*q;n=normalize(normalMatrix*nn);p=q.xyz;gl_Position=projectionMatrix*q;}`,fragmentShader:`uniform vec3 c;uniform float em,o;varying vec3 n,p;
varying vec3 ic;
void main(){vec3 k=c*ic;
vec3 N=normalize(n),v=normalize(-p);float d=max(dot(N,normalize(vec3(-.5,.8,.6))),0.);float f=pow(1.-max(dot(N,v),0.),2.5);vec3 h=normalize(normalize(vec3(-.5,.8,.6))+v);gl_FragColor=vec4(k*(.10+.75*d+em)+k*f*1.3+vec3(1.)*pow(max(dot(N,h),0.),60.)*.4,o);}`})}
export const sph=(r,m,s=48)=>new T.Mesh(new T.SphereGeometry(r,s,s*.66|0),m);
export function halo(col,s=1){const m=new T.Mesh(new T.PlaneGeometry(1,1),new T.ShaderMaterial({uniforms:{c:{value:col.clone()},k:{value:1}},transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:'varying vec2 u;void main(){u=uv-.5;vec4 q=modelViewMatrix*vec4(0.,0.,0.,1.);q.xy+=position.xy*length(modelMatrix[0].xyz);gl_Position=projectionMatrix*q;}',fragmentShader:'varying vec2 u;uniform vec3 c;uniform float k;void main(){float r=length(u)*2.;gl_FragColor=vec4(c*k*(exp(-r*r*7.)*.6+exp(-r*3.)*.25)*smoothstep(1.,.6,r),1.);}'}));m.scale.setScalar(s);m.frustumCulled=false;return m}
// glass: fresnel edges + faint body + contour lines
export function glassMat(col=new T.Color(1.,.62,.28),o={}){return new T.ShaderMaterial({uniforms:{c:{value:col.clone()},body:{value:o.body??.05},rim:{value:o.rim??.6},ct:{value:o.ct??0},k:{value:1},cut:{value:o.cut??99},slope:{value:0},H:{value:1}},side:o.side??T.DoubleSide,transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:`${o.vs||'vec3 warp(vec3 p){return p;}'} varying vec3 n,p,w;void main(){vec3 l=warp(position);vec4 q=modelViewMatrix*vec4(l,1.);w=(modelMatrix*vec4(l,1.)).xyz;p=q.xyz;n=normalize(normalMatrix*normal);gl_Position=projectionMatrix*q;}`,fragmentShader:`uniform vec3 c;uniform float body,rim,ct,k,cut;varying vec3 n,p,w;void main(){if(w.z>cut)discard;float f=1.-abs(dot(normalize(n),normalize(-p)));float g=body+rim*pow(f,3.);if(ct>0.){float y=w.y*ct;float d=abs(fract(y)-.5)/fwidth(y);g+=.22*(1.-smoothstep(0.,1.3,abs(d-.5/fwidth(y))));}gl_FragColor=vec4(c*g*k,1.);}`})}
export function line(pts,col,r=.03,k=1.5){const m=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts,false,'centripetal'),Math.max(2,pts.length*2),r,6),new T.MeshBasicMaterial({color:col.clone().multiplyScalar(k),transparent:true}));return m}
export function boxEdges(sx,sy,sz,col,r=.03,k=1.2){const g=new T.Group(),m=new T.MeshBasicMaterial({color:col.clone().multiplyScalar(k),transparent:true});const e=(l,ax,x,y,z)=>{const q=new T.Mesh(new T.CylinderGeometry(r,r,l,6),m);if(ax=='x')q.rotation.z=Math.PI/2;if(ax=='z')q.rotation.x=Math.PI/2;q.position.set(x,y,z);g.add(q)};for(const a of[-.5,.5])for(const b of[-.5,.5]){e(sx,'x',0,a*sy,b*sz);e(sy,'y',a*sx,0,b*sz);e(sz,'z',a*sx,b*sy,0)}g.mat=m;return g}
export function gridFloor(s=200,col='.05,.09,.15'){const m=new T.Mesh(new T.PlaneGeometry(s,s),new T.ShaderMaterial({transparent:true,depthWrite:false,vertexShader:'varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',fragmentShader:`varying vec3 w;void main(){vec2 q=w.xz/2.;vec2 d=abs(fract(q-.5)-.5)/fwidth(q);float l=1.-min(min(d.x,d.y),1.);float f=exp(-length(w.xz)*.045);gl_FragColor=vec4((vec3(.012,.018,.03)+vec3(${col})*l)*f,1.);}`}));m.rotation.x=-Math.PI/2;return m}
