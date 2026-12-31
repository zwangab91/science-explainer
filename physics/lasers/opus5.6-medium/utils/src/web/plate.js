import * as THREE from 'three';
export async function Plates(names){const S=await(await fetch('/a/plates.json')).json(),L=new THREE.TextureLoader(),T={};
 for(const n of names){const t=await L.loadAsync(`/a/${n}.png`);t.colorSpace=THREE.NoColorSpace;t.minFilter=THREE.LinearFilter;t.generateMipmaps=false;T[n]=t}
 const bk=new THREE.DataTexture(new Uint8Array([0,0,0,255]),1,1);bk.needsUpdate=true;
 const u={cr:{value:new THREE.Vector4()},fl:{value:0},sk:{value:0},tm:{value:0},ar:{value:new THREE.Vector4()},ac:{value:new THREE.Vector3()}};for(let i=0;i<3;i++){u['t'+i]={value:bk};u['g'+i]={value:new THREE.Vector3()}}
 for(let i=0;i<3;i++){u['s'+i]={value:new THREE.Vector4()};u['w'+i]={value:new THREE.Vector4()};u['c'+i]={value:new THREE.Vector3()}}
 const m=new THREE.ShaderMaterial({uniforms:u,depthTest:false,depthWrite:false,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 v;uniform sampler2D t0,t1,t2;uniform vec3 g0,g1,g2,c0,c1,c2;uniform vec4 cr,s0,s1,s2,w0,w1,w2;uniform float sk,tm;uniform vec4 ar;uniform vec3 ac;
  vec3 d(sampler2D t,vec2 p){return pow(texture2D(t,p).rgb,vec3(2.2));}float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  // glowing line from s.xy to s.zw; w = width at start, width at end, how far it has got (0..1), tail start
  vec3 ln(vec2 q,vec4 s,vec4 w,vec3 c){if(w.x<=0.)return vec3(0.);vec2 as=vec2(16./9.,1.);vec2 a=s.xy*as,b=s.zw*as,p=q*as;vec2 e=b-a;float k=dot(p-a,e)/dot(e,e);float r=length(p-a-e*clamp(k,0.,1.));float W=mix(w.x,w.y,clamp(k,0.,1.));float on=smoothstep(w.w-.01,w.w+.01,k)*(1.-smoothstep(w.z-.012,w.z+.002,k));float x=r/W;return c*on*(exp(-x*x*3.)+.10/(1.+x*x*.7));}
  void main(){vec2 q=vec2(v.x,1.-v.y);q=cr.xy+(q-.5)*cr.z;vec2 p=vec2(q.x,1.-q.y);vec3 a0=d(t0,p);vec3 c=a0*g0+d(t1,p)*g1+d(t2,p)*g2;
  if(sk>0.&&q.y>-.0){vec3 l=a0*g0;float isS=smoothstep(.0045,.0015,abs(l.r/sk-.0035*1.)+abs(l.g/sk-.006)+abs(l.b/sk-.013));if(p.y<.0)isS=0.;vec2 z=q*vec2(320.,180.)*1.;vec2 i=floor(z);float r=h(i);vec2 o=vec2(h(i+7.),h(i+13.))*.7+.15;float D=length(fract(z)-o);float st=step(.965,r)*exp(-D*D*60.)*pow(h(i+3.),4.)*1.7*(1.+.25*sin(tm*4.+r*900.));c+=isS*st*mix(vec3(.8,.9,1.1),vec3(1.1,.9,.7),h(i+5.))*smoothstep(1.,.35,q.y);}
  c+=ln(q,s0,w0,c0)+ln(q,s1,w1,c1)+ln(q,s2,w2,c2);if(ar.w>0.){float X=(q.x-ar.z)/ar.w;float R=sqrt(max(1e-4,1.-X*X));float dy=(q.y-ar.x-ar.y*R)/sqrt(1.+pow(ar.y*X/(R*ar.w)*9./16.,2.));float x=dy/.0042;c+=ac*step(abs(X),.945)*(exp(-x*x*3.)+.10/(1.+x*x*.7));}gl_FragColor=vec4(c,1.);}`});
 const sc=new THREE.Scene(),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m);q.frustumCulled=false;sc.add(q);
 const P=(passes,cx,cy,zoom,o={})=>{for(let i=0;i<3;i++){const p=passes[i];u['t'+i].value=p?T[p[0]]:bk;const g=p?S[p[0]]*p[1]:0;const c=p?.[2]||[1,1,1];u['g'+i].value.set(g*c[0],g*c[1],g*c[2]);const l=o.lines?.[i];if(l){u['s'+i].value.set(...l.a,...l.b);u['w'+i].value.set(l.w0,l.w1,l.to??1.2,l.from??-.1);u['c'+i].value.set(...l.c)}else u['w'+i].value.set(0,0,0,0)}
  if(o.arc){u.ar.value.set(...o.arc.e);u.ac.value.set(...o.arc.c)}else u.ar.value.w=0;const z=1/zoom;u.cr.value.set(cx,cy,z,0);u.sk.value=o.sky||0;u.tm.value=o.t||0;P.map=(x,y)=>[(x-cx)/z+.5,(y-cy)/z+.5];return sc};
 P.tex=T;return P}
