import * as THREE from 'three';import {NOISE} from './lib.js';
export async function loadTex(){const L=new THREE.TextureLoader(),o={};for(const[k,f,s]of[['day','earth_day_4096',1],['night','earth_night_4096',1],['brc','earth_bump_roughness_clouds_4096',0]]){o[k]=await L.loadAsync('/tex/'+f+'.jpg');o[k].wrapS=THREE.RepeatWrapping;o[k].anisotropy=4;if(s)o[k].colorSpace=THREE.SRGBColorSpace}return o}
export function makeEarth(tx,R=1){
  const g=new THREE.Group(),sun={value:new THREE.Vector3(1,.2,.3).normalize()},cl={value:0},I={value:1};
  const body=new THREE.Mesh(new THREE.SphereGeometry(R,192,96),new THREE.ShaderMaterial({uniforms:{day:{value:tx.day},night:{value:tx.night},brc:{value:tx.brc},sun,cl,I},
   vertexShader:`varying vec2 u;varying vec3 n,w,t;void main(){u=uv;n=normalize(mat3(modelMatrix)*normal);t=normalize(mat3(modelMatrix)*vec3(-position.z,0.,position.x)*-1.);vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
   fragmentShader:`uniform sampler2D day,night,brc;uniform vec3 sun;uniform float cl,I;varying vec2 u;varying vec3 n,w,t;void main(){vec3 N=normalize(n),V=normalize(cameraPosition-w),T=normalize(t),B=cross(N,T);
    vec3 s=texture2D(brc,u).rgb;float e=1.5/4096.;float bx=texture2D(brc,u+vec2(e,0.)).r-texture2D(brc,u-vec2(e,0.)).r,by=texture2D(brc,u+vec2(0.,e)).r-texture2D(brc,u-vec2(0.,e)).r;
    float cloud=smoothstep(.18,.95,texture2D(brc,u+vec2(cl,0.)).b);float csh=smoothstep(.18,.95,texture2D(brc,u+vec2(cl,0.)+vec2(dot(sun,T),dot(sun,B))*.0025).b);
    vec3 Nb=normalize(N-(T*bx+B*by)*1.6*(1.-cloud));float d0=dot(N,sun),d=max(dot(Nb,sun),0.);float dayK=smoothstep(-.12,.22,d0);
    vec3 alb=texture2D(day,u).rgb;alb=mix(vec3(dot(alb,vec3(.33))),alb,1.15);float sea=1.-smoothstep(.35,.7,s.g);
    vec3 warm=mix(vec3(1.,.42,.18),vec3(1.,.97,.92),smoothstep(0.,.35,d0));
    vec3 c=alb*d*warm*2.6*(1.-.55*csh);vec3 H=normalize(V+sun);c+=warm*pow(max(dot(N,H),0.),90.)*.9*sea*(1.-cloud)*step(0.,d0);
    c=mix(c,vec3(.95)*max(d0*1.1+.03,0.)*warm*2.1,cloud*.92);
    vec3 nt=texture2D(night,u).rgb;c+=nt*nt*vec3(1.,.72,.42)*5.*(1.-dayK)*(1.-cloud*.8);
    float f=pow(1.-max(dot(N,V),0.),3.2);c+=vec3(.22,.48,1.)*f*1.5*smoothstep(-.25,.4,d0);c+=vec3(1.,.35,.12)*f*.5*exp(-pow(d0*7.,2.));
    gl_FragColor=vec4(c*I,1.);}`}));
  const atm=new THREE.Mesh(new THREE.SphereGeometry(R*1.06,128,64),new THREE.ShaderMaterial({side:THREE.BackSide,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{sun,I,R:{value:R}},
   vertexShader:`varying vec3 w,c;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;c=(modelMatrix*vec4(0.,0.,0.,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
   fragmentShader:`uniform vec3 sun;uniform float I,R;varying vec3 w,c;void main(){vec3 D=normalize(w-cameraPosition),o=cameraPosition-c;float tm=-dot(o,D);vec3 q=o+D*tm;float h=(length(q)/R-1.)/.06;float a=exp(-max(h,0.)*5.5)*(1.-smoothstep(.75,1.,h));vec3 N=normalize(q);float s=dot(N,sun);vec3 V=-D;float fw=pow(max(dot(D,sun),0.),6.);vec3 col=mix(vec3(1.,.38,.12),vec3(.25,.52,1.),smoothstep(-.12,.3,s));float k=smoothstep(-.32,.35,s);gl_FragColor=vec4(col*a*k*(1.25+fw*5.)*I,1.);}`}));
  g.add(body,atm);g.sun=sun;g.cl=cl;g.I=I;g.body=body;return g}
