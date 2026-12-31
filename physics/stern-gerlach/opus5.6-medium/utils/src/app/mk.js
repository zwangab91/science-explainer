import {T,ss,lin,clamp,lerp,V,hash,ctex,pixtex,fbm} from './kit.js';
// colours for the answers
export const K={up:new T.Color(1,.6,.16),dn:new T.Color(.16,.5,1),lf:new T.Color(1,.2,.5),rt:new T.Color(.2,1,.45),ag:new T.Color(.72,.82,1),wh:new T.Color(1,1,1)};
export const css={up:'#ffc46a',dn:'#86bcff',lf:'#ff8fb6',rt:'#8dffb9'};
export function kit(A){
 const env=(()=>{const s=new T.Scene();const box=(x,y,z,w,h,c,k)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);s.add(m)};s.background=new T.Color(.012,.012,.016);box(-6,5,3,5,4,0xffd9a8,9);box(6,3,-4,3,6,0x88aaff,4);box(0,8,0,6,2,0xfff0dd,5);box(5,1,6,2,5,0xffc890,3);box(-7,0,-5,1.2,6,0xaaccff,3);const f=new T.Mesh(new T.PlaneGeometry(40,40),new T.MeshBasicMaterial({color:0x140c07}));f.rotation.x=-Math.PI/2;f.position.y=-3;s.add(f);return A.pm.fromScene(s,.03).texture})();
 const std=(c,r=.4,m=0,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,envMap:env,...o});
 const spot=(x,y,z,c,k,tx=0,ty=0,tz=0,an=.5,sh=true)=>{const l=new T.SpotLight(c,k,0,an,.7,2);l.position.set(x,y,z);l.target.position.set(tx,ty,tz);l.target.updateMatrixWorld();if(sh){l.castShadow=true;l.shadow.mapSize.set(2048,2048);l.shadow.radius=4;l.shadow.bias=-.0004;l.shadow.normalBias=.02;l.shadow.camera.near=.5;l.shadow.camera.far=60}return l};
 const sh=(m,c=true,r=true)=>{m.castShadow=c;m.receiveShadow=r;return m};
 const mesh=(g,m,x=0,y=0,z=0)=>{const q=sh(new T.Mesh(g,m));q.position.set(x,y,z);return q};
 const box=(w,h,d,m,x=0,y=0,z=0)=>mesh(new T.BoxGeometry(w,h,d),m,x,y,z);
 const cyl=(r,h,m,x=0,y=0,z=0,s=64)=>mesh(new T.CylinderGeometry(r,r,h,s),m,x,y,z);
 const brushed=(()=>{const t=pixtex(512,512,(x,y)=>{const g=fbm(x*3,y*220,3)*.5+fbm(x*9+4,y*5,3)*.5;const v=150+100*g;return[v,v,v]},false);t.repeat.set(.6,.6);return t})();
 const mat={steel:std(0xb4bac2,.42,1,{roughnessMap:brushed}),yoke:std(0x1d3a4a,.42,.35),copper:std(0xd9763a,.24,1),brass:std(0xc98f3c,.26,1),dark:std(0x23211f,.5,.7),cer:std(0xd8d0c2,.85),glass:new T.MeshPhysicalMaterial({color:0x0b141c,roughness:.12,transparent:true,opacity:.42,envMap:env,envMapIntensity:.5,depthWrite:false})};
 // pole shapes as solved in phys.py; 1 mm of the calculation = .3 units
 const poly=p=>{const s=new T.Shape();p.forEach((q,i)=>i?s.lineTo(...q):s.moveTo(...q));s.closePath();return s};
 const ext=(p,L,m)=>{const g=new T.ExtrudeGeometry(poly(p),{depth:L-.04,bevelEnabled:true,bevelSize:.012,bevelThickness:.02,bevelSegments:2});g.translate(0,0,-(L-.04)/2);g.rotateY(Math.PI/2);return sh(new T.Mesh(g,m))};
 function magnet(L=2.4,o={}){const g=new T.Group();
  g.add(o.flat?ext([[-.9,.45],[.9,.45],[.9,1.9],[-.9,1.9]],L,mat.steel):ext([[-.02,.3],[.02,.3],[.9,1.32],[.9,1.9],[-.9,1.9],[-.9,1.32]],L,mat.steel));
  g.add(o.flat?ext([[-.9,-1.9],[.9,-1.9],[.9,-.45],[-.9,-.45]],L,mat.steel):ext([[-.9,-1.9],[.9,-1.9],[.9,-.3],[.375,-.3],[.375,-.9],[-.375,-.9],[-.375,-.3],[-.9,-.3]],L,mat.steel));
  if(o.bare)return g;
  const R=Math.max(.8,L*.36),n=9,pts=[new T.Vector2(R*.62,0)];for(let i=0;i<n;i++)for(let k=0;k<=6;k++){const a=Math.PI*(k/6);pts.push(new T.Vector2(R+.045*Math.sin(a),(i+.5-.5*Math.cos(a))*.1))}pts.push(new T.Vector2(R*.62,n*.1));
  const cg=new T.LatheGeometry(pts,72);for(const y of[1.95,-1.95-n*.1]){const c=sh(new T.Mesh(cg,mat.copper));c.position.y=y;g.add(c);for(const q of[-.03,n*.1+.03]){const d=cyl(R+.1,.06,mat.dark,0,y+q,0,72);g.add(d)}}
  const W=L*.62;g.add(box(W,.42,3.6,mat.yoke,0,3.2,-.75),box(W,.42,3.6,mat.yoke,0,-3.2,-.75),box(W,6.8,.5,mat.yoke,0,0,-2.4));
  return g}
 // atoms: silver ball with an arrow through it (arrow = its magnetism, tip = north end)
 class Atoms{constructor(N,o={}){this.N=N;const w=std(0xffffff,.35,.1,{emissive:0xffffff,emissiveIntensity:0});
   this.b=new T.InstancedMesh(new T.SphereGeometry(1,40,28),std(0xdfe6f2,.16,1,{envMapIntensity:1.7}),N);
   const gl=o.glow??.55;this.am=new T.MeshStandardMaterial({color:0xffffff,roughness:.35,envMap:env});this.am.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <emissivemap_fragment>',`totalEmissiveRadiance+=vColor.rgb*${gl.toFixed(2)};`)};
   this.s=new T.InstancedMesh(new T.CylinderGeometry(.2,.2,3.5,20).translate(0,-.25,0),this.am,N);this.t=new T.InstancedMesh(new T.ConeGeometry(.58,1.25,28).translate(0,2.1,0),this.am,N);
   this.m=[this.b,this.s,this.t];for(const m of this.m){m.frustumCulled=false;sh(m);m.setColorAt(0,K.wh)}this.M=new T.Matrix4();this.Q=new T.Quaternion();this.Y=V(0,1,0);this.k=0;this.D=V(0,1,0);this.z0=new T.Matrix4().makeScale(0,0,0)}
  addTo(s){for(const m of this.m)s.add(m)}
  begin(){this.k=0}
  add(x,y,z,r,dx,dy,dz,col,arrow=1,ball=1){if(this.k>=this.N)return;const k=this.k++;this.D.set(dx,dy,dz).normalize();this.Q.setFromUnitVectors(this.Y,this.D);const p=V(x,y,z);
   ball>0?this.b.setMatrixAt(k,this.M.compose(p,this.Q,V(r*ball*.85,r*ball*.85,r*ball*.85))):this.b.setMatrixAt(k,this.z0);
   if(arrow>.01){this.M.compose(p,this.Q,V(r*arrow,r*arrow,r*arrow))}else this.M.copy(this.z0);this.s.setMatrixAt(k,this.M);this.t.setMatrixAt(k,this.M);this.b.setColorAt(k,K.wh);this.s.setColorAt(k,col);this.t.setColorAt(k,col)}
  end(){for(const m of this.m){m.count=this.k;m.instanceMatrix.needsUpdate=true;m.instanceColor.needsUpdate=true;m.visible=this.k>0}}}
 // force arrow
 const farrow=(c)=>{const g=new T.Group(),m=new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(1.3),transparent:true});const a=new T.Mesh(new T.CylinderGeometry(.035,.035,1,16).translate(0,.5,0),m),b=new T.Mesh(new T.ConeGeometry(.1,.2,24).translate(0,.1,0),m);g.add(a,b);g.set=(x,y,z,l,op=1)=>{g.position.set(x,y,z);g.visible=op>.01&&Math.abs(l)>.02;g.scale.y=Math.sign(l)||1;a.scale.y=Math.abs(l);b.position.y=Math.abs(l);m.opacity=op};return g};
 // glass detector plate facing -x. Shows grains: probability from a texture and/or up to 4 spots
 const plate=(w=1.6,h=1.6,holder=true)=>{const g=new T.Group();const gl=new T.Mesh(new T.BoxGeometry(.05,h,w),mat.glass);gl.renderOrder=2;g.add(gl);
  const m=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{tx:{value:null},n:{value:0},use:{value:0},col:{value:new T.Color(.8,.9,1)},S:{value:[0,1,2,3].map(()=>new T.Vector4(0,0,.06,0))},C:{value:[0,1,2,3].map(()=>new T.Color(1,1,1))},wh:{value:new T.Vector2(w,h)},R:{value:new T.Vector4(0,0,1,1)}},
   vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
   fragmentShader:`uniform sampler2D tx;uniform float n,use;uniform vec3 col;uniform vec4 S[4];uniform vec3 C[4];uniform vec2 wh;uniform vec4 R;varying vec2 u;float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
   void main(){vec2 p=(u-.5)*wh;vec2 q=floor(p*170.);vec3 c=vec3(0.);float a=0.;
    if(use>.5){vec2 w=(p-R.xy)/R.zw+.5;if(all(greaterThan(w,vec2(0.)))&&all(lessThan(w,vec2(1.)))){float H=textureLod(tx,w,0.).r;float P=1.-exp(-n*H);float g=mix(P,step(h(q)+.004,P),.45);c+=col*g*1.25;a=max(a,g);}}
    for(int i=0;i<4;i++){float d=length(p-S[i].xy)/S[i].z;float P=1.-exp(-S[i].w*exp(-d*d*1.6));float g=mix(P,step(h(q+float(i)*7.)+.004,P),.5);c+=C[i]*g*1.5;a=max(a,g);}
    gl_FragColor=vec4(c,a*.9);}`});
  const pl=new T.Mesh(new T.PlaneGeometry(w,h),m);pl.rotation.y=-Math.PI/2;pl.position.x=-.03;pl.renderOrder=3;g.add(pl);g.u=m.uniforms;
  // note: plane faces -x; its local +x axis points to +z
  g.spot=(i,z,y,r,k,c)=>{m.uniforms.S.value[i].set(z,y,r,k);if(c)m.uniforms.C.value[i].copy(c)};
  if(holder){for(const q of[-1,1])g.add(box(.09,h+.14,.07,mat.brass,0,0,q*(w/2+.03)));g.add(box(.09,.07,w+.13,mat.brass,0,h/2+.035,0),box(.09,.07,w+.13,mat.brass,0,-h/2-.035,0))}return g};
 const wood=(()=>{const w=pixtex(1024,512,(x,y)=>{const pl=Math.floor(y*4),g=fbm(x*3+pl*7,y*70+3*fbm(x*4,y*6+pl,3),4),k=.55+.6*g-(((y*4)%1)<.02?.35:0);return[92*k,50*k,25*k]});return w})();
 const floor=(y,o={})=>{const f=mesh(new T.PlaneGeometry(60,60,40,40),std(o.c??0x15171c,o.r??.32,o.m??.2,{envMapIntensity:.5}),0,y,0);f.rotation.x=-Math.PI/2;return f};
 return{env,std,spot,sh,mesh,box,cyl,mat,magnet,Atoms,farrow,plate,wood,floor}}
// schematic path height through a magnet spanning xa..xb, final slope continuing in a straight line
export const path=(x,xa,xb,A)=>{const q=(x-xa)/(xb-xa);return q<0?0:q<1?A*q*q:A*(1+2*(q-1))};
