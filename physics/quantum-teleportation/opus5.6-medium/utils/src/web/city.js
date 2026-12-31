import {T,V,ss,lin,lerp,clamp,hash,rng,Streaks,Dots,col,blueDot,per,aim,sky} from './util.js';
// metres. avenue along z (30 m wide) every 240 m; streets along x (18 m) every 80 m. The phone stands on a sidewalk of the street z=0.
export const HOME=[44,6.6];
export function city(){const s=new T.Scene();s.background=new T.Color(.006,.010,.022);s.fog=new T.FogExp2(new T.Color(.012,.018,.036),.00075);
 const AX=240,SZ=80,gr=new T.Mesh(new T.PlaneGeometry(9000,9000),new T.ShaderMaterial({uniforms:{fc:{value:s.fog.color}},vertexShader:'varying vec2 p;varying float d;void main(){vec4 q=modelMatrix*vec4(position,1.);p=q.xz;vec4 v=viewMatrix*q;d=-v.z;gl_Position=projectionMatrix*v;}',
 fragmentShader:`uniform vec3 fc;varying vec2 p;varying float d;float h(vec2 a){return fract(sin(dot(a,vec2(12.9898,78.233)))*43758.5453);}float n(vec2 a){vec2 i=floor(a),f=fract(a);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
 float bx(float x,float w,float e){return 1.-smoothstep(w-e,w+e,abs(x));}
 void main(){float e=clamp(fwidth(p.x)+fwidth(p.y),.02,3.);float ax=mod(p.x+120.,240.)-120.,sz=mod(p.y+40.,80.)-40.;
 float av=bx(ax,10.5,e),st=bx(sz,5.,e),rd=max(av,st);float g=.8+.4*n(p*3.)+.25*n(p*.35);
 vec3 c=mix(vec3(.060,.058,.055),vec3(.020,.021,.025),rd)*g;
 float j=max(bx(mod(p.x,1.5)-.75,.02,e*.5),bx(mod(p.y,1.5)-.75,.02,e*.5));c*=1.-.35*(1.-rd)*j*step(e,.4);
 float fd=1.-smoothstep(.15,1.2,e);
 float cr=(1.-av)*0.;float ln=0.;
 ln+=bx(sz,.07,e*.5)*(1.-bx(ax,17.,.2))*st*step(.5,fract(p.x/6.));
 ln+=(bx(abs(ax)-3.5,.07,e*.5))*(1.-bx(sz,11.,.2))*av*step(.5,fract(p.y/8.));
 ln+=bx(abs(ax)-13.,1.5,e*.5)*bx(sz,4.7,e)*step(.45,fract(p.y/1.1));
 ln+=bx(abs(sz)-7.6,1.5,e*.5)*bx(ax,10.,e)*step(.45,fract(p.x/1.1));
 c+=vec3(.20,.20,.19)*clamp(ln,0.,1.)*fd;c+=vec3(.04)*(bx(abs(ax)-10.5,.12,e)*(1.-st)+bx(abs(sz)-5.,.12,e)*(1.-av))*fd;
 // lamp pools
 vec2 L=vec2(mod(p.x+15.,30.)-15.,abs(sz)-5.8);float w=exp(-dot(L,L)/75.);vec2 K=vec2(abs(ax)-11.4,mod(p.y+13.33,26.667)-13.33);w+=exp(-dot(K,K)/95.);
 c*=1.+vec3(1.,.66,.34)*w*3.2;c+=vec3(1.,.6,.28)*w*.008+vec3(1.,.55,.22)*.009*(av*.8+st*.5);
 float f=1.-exp(-d*d*.00075*.00075);gl_FragColor=vec4(mix(c,fc,f),1.);}`}));gr.rotation.x=-Math.PI/2;s.add(gr);
 const r=rng(12),B=[];for(let i=-5;i<5;i++)for(let j=-14;j<14;j++){const x0=i*AX+15.5,z0=j*SZ+9.4;let x=0;while(x<AX-31-6){const w=Math.min(14+r()*22,AX-31-x);for(let k=0;k<2;k++){let h=14+r()*26;if(r()<.16)h=50+r()*90;const cx=x0+x+w/2,cz=z0+15.3+k*30.6;const near=Math.hypot(cx-20,cz)<75;if(near)h=9+r()*6;B.push([cx,cz,w-.5,29.8,h])}x+=w}}
 const g=new T.BoxGeometry(1,1,1);g.translate(0,.5,0);const im=new T.InstancedMesh(g,new T.ShaderMaterial({uniforms:{fc:{value:s.fog.color}},vertexShader:'attribute float sd;varying vec3 q,N;varying float d;flat varying float S;flat varying vec3 z;void main(){vec4 w=instanceMatrix*vec4(position,1.);z=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));q=(position+vec3(.5,0.,.5))*z;N=normal;S=sd;vec4 v=viewMatrix*w;d=-v.z;gl_Position=projectionMatrix*v;}',
 fragmentShader:`uniform vec3 fc;varying vec3 q,N;varying float d;flat varying float S;flat varying vec3 z;float h(vec2 a){return fract(sin(dot(a,vec2(12.9898,78.233)))*43758.5453);}
 void main(){vec3 c;vec3 base=mix(vec3(.05,.035,.028),vec3(.034,.04,.055),fract(S*7.3))*(.7+.6*fract(S*3.1));if(N.y>.5){float e=min(min(q.x,z.x-q.x),min(q.z,z.z-q.z));c=vec3(.016,.018,.024)*(.8+.5*h(floor(q.xz*.6)));c+=vec3(.03,.032,.036)*step(e,.5);vec2 b=abs(q.xz-z.xz*vec2(.3+.4*fract(S*5.),.4));c+=vec3(.02)*step(max(b.x,b.y),2.4);}
 else{float u=abs(N.x)>.5?q.z:q.x,W=abs(N.x)>.5?z.z:z.x;float n=floor(W/2.6),cu=W/n;vec2 a=vec2(u/cu,q.y/3.4),i=floor(a),f=fract(a);float e=fwidth(u)/cu+fwidth(q.y)/3.4;float w=smoothstep(.22-e,.22+e,f.x)*(1.-smoothstep(.78-e,.78+e,f.x))*smoothstep(.25-e,.25+e,f.y)*(1.-smoothstep(.82-e,.82+e,f.y));
 float k=h(i+S*91.+N.xz*7.),on=step(.66,k);vec3 lc=mix(vec3(1.,.62,.28),vec3(.75,.85,1.),step(.86,fract(k*17.)));vec3 win=mix(vec3(.010,.014,.024),lc*(.10+.42*fract(k*31.)),on);float fr=1.;win*=.8+.3*f.y;c=mix(base*(.35+.0*q.y)+vec3(1.,.55,.24)*.10*base*20.*exp(-q.y/6.)*.5,win*fr,w);
 if(q.y<4.){vec2 sh=vec2(fract(u/6.5),q.y/4.);float o=step(.08,sh.x)*step(sh.x,.92)*step(.12,sh.y)*step(sh.y,.72);float kk=h(vec2(floor(u/6.5),S*33.));c=mix(base*.6,mix(vec3(.03,.035,.05),mix(vec3(1.,.72,.4),vec3(.5,.8,1.),step(.7,kk)),step(.35,kk))*.55*(.6+.4*sh.y),o);}}
 float g=1.-exp(-d*d*.00075*.00075);gl_FragColor=vec4(mix(c,fc,g),1.);}`}),B.length);
 const M=new T.Matrix4(),sd=new Float32Array(B.length);B.forEach((b,i)=>{M.makeScale(b[2],b[4],b[3]).setPosition(b[0],0,b[1]);im.setMatrixAt(i,M);sd[i]=r()});g.setAttribute('sd',new T.InstancedBufferAttribute(sd,1));im.frustumCulled=false;s.add(im);
 // cars
 const mrg=L=>{const P=[],N=[];for(const q of L){const t=q.index?q.toNonIndexed():q;P.push(...t.attributes.position.array);N.push(...t.attributes.normal.array)}const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(P,3));o.setAttribute('normal',new T.Float32BufferAttribute(N,3));return o};
 const prof=(pts,w,b)=>{const q=new T.Shape(pts.map(p=>new T.Vector2(...p)));const e=new T.ExtrudeGeometry(q,{depth:w-2*b,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:3});e.translate(0,0,-(w-2*b)/2);e.rotateY(-Math.PI/2);return e};
 const cg=mrg([prof([[-2.1,.42],[2.1,.42],[2.12,.66],[1.95,.80],[1.0,.92],[-1.5,.95],[-2.1,.86]],1.82,.1),prof([[-1.05,1.36],[.12,1.38],[.0,1.42],[-.9,1.41]],1.36,.05)]);
 const wh4=[];for(const x of[-.82,.82])for(const z of[-1.35,1.35]){const w=new T.CylinderGeometry(.33,.33,.22,20);w.rotateZ(Math.PI/2);w.translate(x,.33,z);wh4.push(w)}const cg2=mrg([prof([[-1.75,.95],[1.05,.93],[.2,1.34],[-1.1,1.33]],1.5,.06),...wh4]);
 const NC=170,cars=new T.InstancedMesh(cg,new T.MeshStandardMaterial({roughness:.35,metalness:.5}),NC);cars.frustumCulled=false;s.add(cars);const glz=new T.InstancedMesh(cg2,new T.MeshStandardMaterial({color:'#0a0d12',roughness:.12,metalness:.6}),NC);glz.frustumCulled=false;s.add(glz);const C=[];
 for(let i=0;i<NC;i++){const parked=i<34;if(parked){const k=i%17;C.push({p:1,x:20+k*6.3+hash(i)*.6,z:(i<17?-4.0:4.0),d:i<17?-1:1,a:'x'});if(k==1||k==2)C[i].x+=400}else if(i<70){C.push({a:'x',z:((i*7)%13-6)*SZ,d:i%2?1:-1,o:hash(i*3)*900,v:7+hash(i)*3,lane:2.1})}else C.push({a:'z',x:((i*5)%7-3)*AX,d:i%2?1:-1,o:hash(i*5)*1400,v:9+hash(i)*4,lane:i%4<2?1.8:5.4})}
 C.forEach((c,i)=>cars.setColorAt(i,col(['#c8ccd2','#20242c','#7b1f1a','#d8b13a','#2b3f63','#8b8f96'][Math.floor(hash(i*11)*6)])));
 s.add(new T.HemisphereLight('#5a6f9c','#70451f',.5));const kl=new T.DirectionalLight('#ffc58a',.6);kl.position.set(-3,8,4);s.add(kl);
 const D=new Dots(900),S=new Streaks(700);s.add(D.mesh,S.mesh);const am=col('#ffab58'),wh=col('#fff0d8'),rd=col('#ff2a18');
 // lamp posts near home
 const lp=new T.InstancedMesh(new T.CylinderGeometry(.07,.1,7,8),new T.MeshStandardMaterial({color:'#2a2e36'}),26);let q=0;for(let x=30;x<=210&&q<13;x+=30)for(const z of[-5.8,5.8]){M.makeTranslation(x-0,3.5,z);lp.setMatrixAt(q++,M)}lp.count=q;s.add(lp);
 const dot=blueDot(3);dot.rotation.x=-Math.PI/2;dot.material.depthTest=false;s.add(dot);const ghost=blueDot(2);ghost.rotation.x=-Math.PI/2;ghost.visible=false;s.add(ghost);
 const O=new T.Object3D();
 const upd=(t)=>{D.begin();S.begin();C.forEach((c,i)=>{let x,z,ry;if(c.p){x=c.x;z=c.z;ry=c.d>0?-Math.PI/2:Math.PI/2}else if(c.a=='x'){x=((c.o+c.v*t)%900)-450;x*=c.d;z=c.z+c.d*c.lane;ry=c.d>0?-Math.PI/2:Math.PI/2;ry=c.d>0?Math.PI/2:-Math.PI/2}else{z=(((c.o+c.v*t)%1400)-700)*c.d;x=c.x-c.d*c.lane;ry=c.d>0?0:Math.PI}
  if(!c.p&&c.a=='x'&&c.z==0)x=9999;O.position.set(x,0,z);O.rotation.set(0,ry,0);O.updateMatrix();cars.setMatrixAt(i,O.matrix);glz.setMatrixAt(i,O.matrix);
  if(!c.p){const dx=Math.sin(ry),dz=Math.cos(ry);for(const k of[-.6,.6]){D.add(x+dx*2.25+dz*k,.65,z+dz*2.25-dx*k,1.5,wh,1.5);D.add(x-dx*2.25+dz*k,.75,z-dz*2.25-dx*k,1.,rd,1.2)}S.add(x+dx*2.5,.12,z+dz*2.5,x+dx*15,.12,z+dz*15,wh,.10,2.2,1.6)}});cars.instanceMatrix.needsUpdate=glz.instanceMatrix.needsUpdate=true;
  for(let x=-210;x<=390;x+=30)if(Math.abs(((x+120)%240+240)%240-120)>16)for(const z of[-5.8,5.8])D.add(x,7,z,2.6,am,1.7);for(let z=-400;z<=400;z+=26.667)if(Math.abs(((z+40)%80+80)%80-40)>8)for(const x of[-11.4,11.4])D.add(x,8,z,2.6,am,1.6)};
 return{s,D,S,dot,ghost,upd,end(){D.end();S.end()}}}
