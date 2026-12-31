import * as T from 'three';
export const W=1920,H=1080;
export const U={fog:{value:new T.Color(.022,.032,.07)},fogD:{value:.0085},time:{value:0},dawn:{value:0}};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
export const sm5=x=>{x=clamp(x);return x*x*x*(x*(6*x-15)+10)};
export const mix=(a,b,t)=>a+(b-a)*t;
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const FOG=`uniform vec3 uFog;uniform float uFogD,uTime,uDawn;
vec3 fogc(){return mix(uFog,vec3(.50,.30,.25),uDawn*.75);}
vec3 fogit(vec3 c,float d){float f=1.-exp(-pow(d*uFogD,1.6));return mix(c,fogc(),f);}
float h1(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
`;
export function mat(vs,fs,un={},o={}){return new T.ShaderMaterial({vertexShader:vs,fragmentShader:FOG+fs,uniforms:{uFog:U.fog,uFogD:U.fogD,uTime:U.time,uDawn:U.dawn,...un},...o})}
// ---------- buildings
export function buildings(list){ // {x,z,w,d,h,warm,seed}
 const g=new T.BoxGeometry(1,1,1);g.translate(0,.5,0);
 const m=mat(`attribute vec3 aI;varying vec3 vL,vN,vS,vI;varying float vD;
 void main(){vL=position;vN=normal;vI=aI;vS=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));
 vec4 w=modelMatrix*instanceMatrix*vec4(position,1.);vec4 v=viewMatrix*w;vD=-v.z;gl_Position=projectionMatrix*v;}`,
 `varying vec3 vL,vN,vS,vI;varying float vD;uniform float uWin;
 void main(){vec3 n=floor(vN+.5);vec3 p=vL*vS;float sd=floor(vI.y*9999.+.5);float cell=vI.z;
 vec3 base=mix(vec3(.030,.040,.070),vec3(.055,.055,.075),vI.x);
 base=mix(base,vec3(.16,.13,.15),uDawn*.6);
 float li=.35+.4*max(0.,n.x*-.5+n.z*.6)+.5*max(n.y,0.);vec3 c=base*li;
 c+=vec3(.035,.05,.11)*pow(clamp(vL.y,0.,1.),2.)*.5;
 if(abs(n.y)<.5){float u=abs(n.x)>.5?p.z:p.x;vec2 q=vec2(u+vS.x,p.y)/vec2(cell*.8,cell);vec2 id=floor(q),f=fract(q);
  float r=h1(vec3(id,mod(sd,97.)*1.37+n.x*3.+n.z*7.));float on=step(.58,r);
  float w=smoothstep(.18,.26,f.x)*smoothstep(.82,.74,f.x)*smoothstep(.22,.3,f.y)*smoothstep(.8,.72,f.y);
  float aa=clamp(max(fwidth(q.x),fwidth(q.y))*1.4,0.,1.);
  float v=mix(on*w,.42*.33,aa);
  vec3 wc=mix(vec3(.55,.75,1.),vec3(1.,.62,.28),step(.35,fract(r*17.3)*.6+vI.x*.5));
  c+=wc*v*(.35+1.0*fract(r*7.7))*uWin*(1.-uDawn*.6);
  c*=.55+.45*smoothstep(0.,1.5,p.y);
 } gl_FragColor=vec4(fogit(c,vD),1.);}`,{uWin:{value:1.}});
 const I=new T.InstancedMesh(g,m,list.length),a=new Float32Array(list.length*3),M=new T.Matrix4();
 list.forEach((b,i)=>{M.makeScale(b.w,b.h,b.d);M.setPosition(b.x,b.y||0,b.z);I.setMatrixAt(i,M);a.set([b.warm,b.seed,b.cell||.7],i*3)});
 g.setAttribute('aI',new T.InstancedBufferAttribute(a,3));I.frustumCulled=false;return I}
// ---------- generic lit
export const litMat=(o={},un={})=>mat(`attribute vec3 color;attribute float glow;varying vec3 vC,vN,vW;varying float vD,vG;uniform vec3 uTint;
 #ifdef USE_INSTANCING_COLOR
 #endif
 void main(){vC=color;vG=glow;mat4 mm=modelMatrix;
 #ifdef USE_INSTANCING
 mm=mm*instanceMatrix;
 #ifdef USE_INSTANCING_COLOR
 if(glow<-.5)vC=instanceColor;
 #endif
 #endif
 vec4 w=mm*vec4(position,1.);vW=w.xyz;vN=normalize(mat3(mm)*normal);vec4 v=viewMatrix*w;vD=-v.z;gl_Position=projectionMatrix*v;}`,
 `varying vec3 vC,vN,vW;varying float vD,vG;uniform float uAmb;
 void main(){vec3 n=normalize(vN),V=normalize(cameraPosition-vW);vec3 L=normalize(vec3(-.4,.8,.5));
 float df=max(dot(n,L),0.),sp=pow(max(dot(reflect(-L,n),V),0.),24.),rim=pow(1.-max(dot(n,V),0.),3.);
 vec3 c=vC*(uAmb*(.35+.3*n.y)+df*uAmb*1.3)+sp*.25*uAmb+rim*vec3(.15,.25,.5)*.35*uAmb;
 if(vG>.5)c=vC*vG; if(vG<-.5)c=vC*(.45+.5*df+.3*rim)+sp*.3;
 gl_FragColor=vec4(fogit(c,vD),1.);}`,{uAmb:{value:.6},...un},o);
export function col(g,c,glow=0){const n=g.attributes.position.count,a=new Float32Array(n*3),e=new Float32Array(n).fill(glow);for(let i=0;i<n;i++)a.set(c,i*3);
 g.setAttribute('color',new T.BufferAttribute(a,3));g.setAttribute('glow',new T.BufferAttribute(e,1));g.deleteAttribute('uv');return g}
export function merge(gs){gs=gs.map(g=>g.index?g.toNonIndexed():g);const o=new T.BufferGeometry();
 for(const [k,s] of [['position',3],['normal',3],['color',3],['glow',1]]){const tot=gs.reduce((a,g)=>a+g.attributes[k].array.length,0),A=new Float32Array(tot);let p=0;for(const g of gs){A.set(g.attributes[k].array,p);p+=g.attributes[k].array.length}
 o.setAttribute(k,new T.BufferAttribute(A,s))}return o}
const bx=(w,h,d,x,y,z)=>{const g=new T.BoxGeometry(w,h,d);g.translate(x,y,z);return g};
export function carGeo(){ // length 1 along +x ; glow -1 => instance colour
 const cab=bx(.5,.16,.36,-.05,.34,0);const p=cab.attributes.position;for(let i=0;i<p.count;i++)if(p.getY(i)>.36){p.setX(i,-.05+(p.getX(i)+.05)*.68);p.setZ(i,p.getZ(i)*.82)}cab.computeVertexNormals();
 const roof=bx(.32,.02,.28,-.05,.425,0);
 const wh=[];for(const x of[-.3,.3])for(const z of[-.19,.19]){const g=new T.CylinderGeometry(.09,.09,.07,14);g.rotateX(Math.PI/2);g.translate(x,.09,z);wh.push(col(g,[.012,.012,.015]))}
 return merge([col(bx(1,.17,.42,0,.18,0),[1,1,1],-1),col(cab,[.03,.05,.08]),col(roof,[1,1,1],-1),...wh,
 col(bx(.02,.05,.09,.505,.2,.14),[1,.93,.75],5),col(bx(.02,.05,.09,.505,.2,-.14),[1,.93,.75],5),
 col(bx(.02,.045,.1,-.505,.21,.14),[1,.06,.04],3.2),col(bx(.02,.045,.1,-.505,.21,-.14),[1,.06,.04],3.2)])}
export class Cars{ // instanced cars + glow decals
 constructor(n,parent,glowK=1){this.n=n;this.m=new T.InstancedMesh(carGeo(),litMat(),n);this.m.setColorAt(0,new T.Color(1,1,1));this.m.frustumCulled=false;parent.add(this.m);
  const g=new T.PlaneGeometry(1,1);g.rotateX(-Math.PI/2);
  this.g=new T.InstancedMesh(g,mat(`varying vec2 vU;varying vec3 vC;varying float vD;void main(){vU=uv;vC=instanceColor;vec4 v=viewMatrix*modelMatrix*instanceMatrix*vec4(position,1.);vD=-v.z;gl_Position=projectionMatrix*v;}`,
  `varying vec2 vU;varying vec3 vC;varying float vD;uniform float uK;void main(){vec2 p=(vU-.5)*2.;float body=exp(-dot(p*vec2(3.2,3.),p*vec2(3.2,3.))*1.6);
  float x=p.x-.18;float beam=x>0.?exp(-x*3.2)*exp(-pow(p.y/(.18+x*.75),2.)*2.)*smoothstep(0.,.1,x)*smoothstep(1.,.6,p.x):0.;
  float e=(1.-smoothstep(.7,1.,length(p)));vec3 c=(vC*body*1.1+vec3(1.,.9,.7)*beam*.5)*e*uK*exp(-pow(vD*uFogD,1.6));gl_FragColor=vec4(c,1.);}`,{uK:{value:glowK}},{blending:T.AdditiveBlending,depthWrite:false,transparent:true}),n);
  this.g.setColorAt(0,new T.Color(1,1,1));this.g.frustumCulled=false;parent.add(this.g);this.i=0;this.o=new T.Object3D()}
 begin(){this.i=0}
 add(x,y,z,ry,s,c,k=1,gs=3.2,pitch=0){if(this.i>=this.n)return;const o=this.o;o.rotation.set(0,ry,pitch,'YZX');o.position.set(x,y,z);o.scale.setScalar(s);o.updateMatrix();this.m.setMatrixAt(this.i,o.matrix);
  this.m.setColorAt(this.i,TMP.setRGB(c[0]*k,c[1]*k,c[2]*k));o.position.y+=.04*s;o.scale.set(s*gs,1,s*gs*.62);o.updateMatrix();this.g.setMatrixAt(this.i,o.matrix);this.g.setColorAt(this.i,TMP);this.i++}
 end(){for(const q of[this.m,this.g]){q.count=this.i;q.instanceMatrix.needsUpdate=true;q.instanceColor.needsUpdate=true}}}
const TMP=new T.Color();
// ---------- glow points
export function lights(pts,size,color){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pts,3));
 const p=new T.Points(g,mat(`varying float vD;uniform float uS;void main(){vec4 v=modelViewMatrix*vec4(position,1.);vD=-v.z;gl_Position=projectionMatrix*v;gl_PointSize=clamp(uS*1900./vD,1.5,90.);}`,
 `varying float vD;uniform vec3 uC;void main(){float r=length(gl_PointCoord-.5)*2.;float a=exp(-r*r*5.)*(1.-smoothstep(.8,1.,r));gl_FragColor=vec4(uC*a*exp(-pow(vD*uFogD,1.6))*(1.-uDawn*.7),1.);}`,{uS:{value:size},uC:{value:new T.Color(...color)}},{blending:T.AdditiveBlending,depthWrite:false,transparent:true}));p.frustumCulled=false;return p}
export function sky(){const m=new T.Mesh(new T.SphereGeometry(900,48,24),mat(`varying vec3 vP;void main(){vP=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 `varying vec3 vP;void main(){vec3 d=normalize(vP);float h=max(d.y,0.);vec3 night=mix(fogc(),vec3(.004,.007,.022),1.-exp(-h*5.));
 vec3 dw=mix(vec3(.62,.36,.26),vec3(.07,.12,.27),1.-exp(-h*4.));dw+=vec3(.9,.4,.12)*exp(-h*9.)*pow(max(dot(normalize(vec3(d.x,0,d.z)),normalize(vec3(.8,0.,-1.))),0.),6.)*.8;
 vec3 c=mix(night,dw,uDawn*step(0.,1.));
 vec2 q=vec2(atan(d.x,d.z)*120.,d.y*140.);vec2 i=floor(q);float r=h2(i);float s=step(.985,r)*exp(-dot(fract(q)-.5,fract(q)-.5)*28.);c+=vec3(.7,.8,1.)*s*h2(i+7.)*.9*smoothstep(.03,.25,h)*(1.-uDawn);
 gl_FragColor=vec4(c,1.);}`,{}, {side:T.BackSide,depthWrite:false}));m.renderOrder=-10;m.frustumCulled=false;return m}
export function sample(pts,n=500){const c=new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(p[0],0,p[1])),false,'centripetal');c.arcLengthDivisions=1200;const L=c.getLength(),P=[];
 for(let i=0;i<=n;i++){const p=c.getPointAt(i/n);P.push([p.x,p.z])}
 const N=P.map((p,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(n,i+1)];const dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz);return[dx/l,dz/l]});
 return{L,P,N,n,y:P.map(()=>.06)}}
export function at(R,s){const f=clamp(s/R.L)*R.n,i=Math.min(R.n-1,Math.floor(f)),k=f-i;const a=R.P[i],b=R.P[i+1];return{x:mix(a[0],b[0],k),z:mix(a[1],b[1],k),y:mix(R.y[i],R.y[i+1],k),dx:mix(R.N[i][0],R.N[i+1][0],k),dz:mix(R.N[i][1],R.N[i+1][1],k),sl:(R.y[i+1]-R.y[i])/(R.L/R.n)}}
export function ribbon(R,w0,dy=0,tp=0,tw=1.1){const v=[],u=[],ix=[];for(let i=0;i<=R.n;i++){const[p,n]=[R.P[i],R.N[i]];const q=i/R.n*R.L,w=tp?tw+(w0-tw)*ss(0,tp,Math.min(q,R.L-q)):w0;for(const s of[-1,1]){v.push(p[0]-n[1]*s*w/2,R.y[i]+dy,p[1]+n[0]*s*w/2);u.push(i/R.n*R.L,(s+1)/2)}if(i<R.n){const a=i*2;ix.push(a,a+1,a+2,a+1,a+3,a+2)}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setIndex(ix);return g}
export function roadMat(lanes,w,L){return mat(`varying vec2 vU;varying float vD;void main(){vU=uv;vec4 v=modelViewMatrix*vec4(position,1.);vD=-v.z;gl_Position=projectionMatrix*v;}`,
 `varying vec2 vU;varying float vD;uniform float uLanes,uW,uL,uProg,uHi,uDim,uCut;uniform vec3 uHC;void main(){if(vU.x>uCut*uL)discard;float v=vU.y;vec3 c=vec3(.040,.046,.066)*(.9+.2*ns(vU*vec2(6.,40.)));c=mix(c,vec3(.13,.12,.14),uDawn*.7);
 float e=smoothstep(.10/uW,.05/uW,abs(min(v,1.-v)-.10/uW));c+=vec3(.55,.6,.7)*e*.35;
 if(uLanes>1.5){float q=fract(v*uLanes);float dl=min(q,1.-q)/uLanes*uW;float edge=step(.5/uLanes,v)*step(v,1.-.5/uLanes);c+=vec3(.6)*smoothstep(.06,.03,dl)*step(.5,fract(vU.x*.5))*edge*.5;}
 float lamp=.5+.5*cos(vU.x*6.2832/5.);c+=vec3(.10,.065,.03)*lamp*(1.-uDawn);
 float on=smoothstep(uProg*uL+.5,uProg*uL-1.5,vU.x);float sweep=exp(-pow((vU.x-uProg*uL)/3.,2.))*step(uProg,.999);
 float eg=pow(abs(v-.5)*2.,3.);c+=uHC*uHi*(on*(.12+.75*eg)+sweep*1.5);c*=uDim;
 gl_FragColor=vec4(fogit(c,vD),1.);}`,{uLanes:{value:lanes},uW:{value:w},uL:{value:L},uProg:{value:1},uHi:{value:0},uDim:{value:1},uCut:{value:1},uHC:{value:new T.Color(1,1,1)}},{side:T.DoubleSide})}
export function ground(size,c){const g=new T.PlaneGeometry(size,size);g.rotateX(-Math.PI/2);return new T.Mesh(g,mat(`varying vec3 vW;varying float vD;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vec4 v=viewMatrix*w;vD=-v.z;gl_Position=projectionMatrix*v;}`,
 `varying vec3 vW;varying float vD;uniform vec3 uC;void main(){float n=ns(vW.xz*.12)*.6+ns(vW.xz*.7)*.4;vec3 c=uC*(.6+.8*n);c=mix(c,vec3(.10,.10,.085)*(.6+.8*n),uDawn*.7);gl_FragColor=vec4(fogit(c,vD),1.);}`,{uC:{value:new T.Color(...c)}}))}
// ---------- post
export class Post{constructor(r){this.r=r;const rt=(w,h,s=0)=>new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,samples:s,minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:s>0});
 this.a=rt(W,H,4);this.l=[4,8,16,32].map(k=>[rt(W/k|0,H/k|0),rt(W/k|0,H/k|0)]);this.h=[rt(W/2,H/2),rt(W/2,H/2)];
 this.s=new T.Scene();this.c=new T.OrthographicCamera(-1,1,1,-1,0,1);this.q=new T.Mesh(new T.PlaneGeometry(2,2));this.q.frustumCulled=false;this.s.add(this.q);
 const vs=`varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}`,M=(fs,u)=>new T.ShaderMaterial({vertexShader:vs,fragmentShader:`varying vec2 vU;`+fs,uniforms:u,depthTest:false,depthWrite:false});
 this.br=M(`uniform sampler2D t;uniform vec2 px;uniform float th;void main(){vec3 s=vec3(0);for(int i=0;i<4;i++){vec2 o=vec2(i==0||i==2?-1.:1.,i<2?-1.:1.);vec3 c=texture2D(t,vU+o*px).rgb;c=min(c,vec3(12.));float b=max(c.r,max(c.g,c.b));s+=c*(th<0.?1.:smoothstep(th,th+.6,b));}gl_FragColor=vec4(s/4.,1.);}`,{t:{value:null},px:{value:new T.Vector2()},th:{value:.55}});
 this.bl=M(`uniform sampler2D t;uniform vec2 d;void main(){vec3 s=texture2D(t,vU).rgb*.227;s+=(texture2D(t,vU+d*1.385).rgb+texture2D(t,vU-d*1.385).rgb)*.316;s+=(texture2D(t,vU+d*3.231).rgb+texture2D(t,vU-d*3.231).rgb)*.0703;gl_FragColor=vec4(s,1.);}`,{t:{value:null},d:{value:new T.Vector2()}});
 this.f=M(`uniform sampler2D t,b0,b1,b2,b3,hb,ov;uniform float tm,fade,tilt,foc,bloom,dimS,sat;
 vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 float hh(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+tm)*43758.5453);}
 void main(){vec3 c=texture2D(t,vU).rgb;float k=clamp((abs(vU.y-foc)-.2)*2.6,0.,1.)*tilt;c=mix(c,texture2D(hb,vU).rgb,k);
 c+=(texture2D(b0,vU).rgb*.5+texture2D(b1,vU).rgb*.45+texture2D(b2,vU).rgb*.4+texture2D(b3,vU).rgb*.35)*bloom;
 float g=dot(c,vec3(.3,.59,.11));c=mix(vec3(g)*vec3(.8,.95,1.25),c,sat);
 vec2 q=vU-.5;c*=1.-dot(q,q)*.9;c=aces(c*1.35*dimS);c=pow(c,vec3(1./2.2));c=mix(c,c*c*(3.-2.*c),.55);c+=(hh(floor(gl_FragCoord.xy/1.5))-.5)*.022;
 vec4 o=texture2D(ov,vU);c=mix(c,o.rgb/max(o.a,.001),o.a);gl_FragColor=vec4(c*fade,1.);}`,{t:{value:null},b0:{value:null},b1:{value:null},b2:{value:null},b3:{value:null},hb:{value:null},ov:{value:null},tm:{value:0},fade:{value:1},tilt:{value:1},foc:{value:.5},bloom:{value:1},dimS:{value:1},sat:{value:1}});}
 pass(m,out){this.q.material=m;this.r.setRenderTarget(out);this.r.render(this.s,this.c)}
 render(sc,cam,ov){const r=this.r;r.setRenderTarget(this.a);r.clear();r.render(sc,cam);
 const u=this.br.uniforms;let src=this.a.texture,sw=W,sh=H;
 u.t.value=src;u.th.value=-1;u.px.value.set(1/W,1/H);this.pass(this.br,this.h[0]);for(let i=0;i<2;i++)for(const[a,b,dx,dy]of[[0,1,1.6+i,0],[1,0,0,1.6+i]]){this.bl.uniforms.t.value=this.h[a].texture;this.bl.uniforms.d.value.set(dx*2/W,dy*2/H);this.pass(this.bl,this.h[b])}
 u.th.value=.55;src=this.a.texture;
 this.l.forEach(([A,B],i)=>{u.t.value=src;u.px.value.set((i?1:1.5)/sw,(i?1:1.5)/sh);this.pass(this.br,A);u.th.value=-1;for(const[a,b,x,y]of[[A,B,1,0],[B,A,0,1]]){this.bl.uniforms.t.value=a.texture;this.bl.uniforms.d.value.set(x/A.width,y/A.height);this.pass(this.bl,b)}src=A.texture;sw=A.width;sh=A.height});
 const f=this.f.uniforms;f.t.value=this.a.texture;f.hb.value=this.h[0].texture;this.l.forEach((l,i)=>f['b'+i].value=l[0].texture);f.ov.value=ov;this.pass(this.f,null)}}
