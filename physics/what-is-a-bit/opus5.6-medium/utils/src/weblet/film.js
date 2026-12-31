import * as THREE from 'three';import {smooth,lin,mix,rng,Glow,NOI} from './gl.js';
// Glass columns, eight cells tall: the room a computer sets aside for a letter.  The light inside is the letter's surprise, in bits.
export async function film(ctx){const{R,W,X,cam,ren,TL}=ctx;const L={};TL.lines.forEach(l=>L[l.i]=l);const S=(i,k=0)=>L[i].s[k],E=i=>L[i].t1;const LT=await(await fetch('/letters.json')).json();
 const TXT=LT.text,BITS=LT.bits,RND=LT.random,RB=Math.log2(27),n=TXT.length,DX=1.12,CS=.5,BY=1.08,X0=-(n-1)/2*DX;const iQ=TXT.lastIndexOf(' ')+2; // the letter to guess
 const sc=new THREE.Scene();
 // ---- glass cells
 const MAX=900,bg=new THREE.BoxGeometry(1,1,1),G=new THREE.InstancedBufferGeometry();G.index=bg.index;G.attributes.position=bg.attributes.position;const at=(k,s)=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(MAX*s),s);G.setAttribute(k,a);return a};const P=at('ip',4),Q=at('iq',4);
 const cm=new THREE.ShaderMaterial({transparent:true,depthWrite:false,depthTest:true,blending:THREE.AdditiveBlending,uniforms:{},vertexShader:`attribute vec4 ip,iq;varying vec3 o,c;varying vec4 q;varying float sz,fl;void main(){sz=ip.w;q=iq;o=position*sz;vec3 w=ip.xyz+position*sz*vec3(1.,iq.w,1.);fl=iq.w;c=(cameraPosition-ip.xyz)*vec3(1.,iq.w,1.);gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
  fragmentShader:`varying vec3 o,c;varying vec4 q;varying float sz,fl;void main(){vec3 d=normalize(o-c);float h=sz*.5;vec3 a=abs(o)/h;float px=length(fwidth(o))/h;vec3 e=smoothstep(vec3(.90-px),vec3(.955),a);float ed=clamp(e.x*e.y+e.y*e.z+e.x*e.z,0.,1.);
   vec3 hi=vec3(h*.86,-h*.86+2.*h*.86*q.x,h*.86),lo=-vec3(h*.86);vec3 t0=(lo-o)/d,t1=(hi-o)/d,mn=min(t0,t1),mx=max(t0,t1);float a0=max(max(mn.x,mn.y),max(mn.z,0.)),a1=min(mx.x,min(mx.y,mx.z));float len=q.x>.004?max(a1-a0,0.)/h:0.;
   vec3 en=o+d*a0;float top=q.x>.004&&len>0.&&abs(en.y-hi.y)<.004?1.:0.;vec3 amb=vec3(1.,.50,.13);
   vec3 g=vec3(.10,.15,.24)*(ed*.55+.045);g+=amb*q.x*ed*.35;g+=amb*(1.-exp(-len*1.1))*1.25+vec3(.9,.7,.4)*top*.35+vec3(.5,.4,.25)*pow(clamp(len*.5,0.,1.),2.)*.5;gl_FragColor=vec4(g*q.y,1.);}`});
 const cells=new THREE.Mesh(G,cm);cells.frustumCulled=false;cells.renderOrder=3;sc.add(cells);let k=0;
 const cell=(x,y,z,s,fill,al)=>{if(al<.003||k>=MAX-1)return;P.setXYZW(k,x,y,z,s);Q.setXYZW(k,fill,al,0,1);k++;P.setXYZW(k,x,-y,z,s);Q.setXYZW(k,fill,al*.13,0,-1);k++}; // and its reflection
 // ---- letters
 const TT={};const glyph=(ch,f='500 200px Fraunces')=>{const id=ch+f;if(TT[id])return TT[id];const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.font=f;x.textAlign='center';x.fillStyle='#fff';x.fillText(ch,128,178);const t=new THREE.CanvasTexture(c);t.anisotropy=8;return TT[id]=t};
 const LM=[],pg=new THREE.PlaneGeometry(1,1);let lk=0;const letter=(ch,x,y,z,s,al,col=[1,.93,.82],f)=>{if(al<.003||ch==' ')return;let m=LM[lk];if(!m){m=new THREE.Mesh(pg,new THREE.MeshBasicMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));m.renderOrder=4;sc.add(m);LM.push(m)}lk++;m.visible=true;m.material.map=glyph(ch,f);m.material.color.setRGB(col[0]*al*.72,col[1]*al*.72,col[2]*al*.72);m.position.set(x,y,z);m.scale.set(s,s,1);m.rotation.set(0,0,0)};
 // ---- floor lit by the columns
 const lf=Glow(80);const FL=new THREE.Mesh(new THREE.PlaneGeometry(90,50).rotateX(-Math.PI/2),new THREE.ShaderMaterial({uniforms:{lt:{value:new Float32Array(64)},x0:{value:X0},dx:{value:DX},amb:{value:1}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}',fragmentShader:NOI+`uniform float lt[64];uniform float x0,dx;varying vec3 p;void main(){float s=0.;for(int i=0;i<30;i++){float x=p.x-(x0+dx*float(i));s+=lt[i]/(1.+x*x*1.6+p.z*p.z*1.3);}float g=.7+.3*ns(p.xz*vec2(3.,14.))+.12*ns(p.xz*vec2(12.,60.));float f=exp(-dot(p.xz,p.xz)*.0016);vec3 c=(vec3(.010,.014,.024)*f+vec3(1.,.5,.15)*s*.018)*g;gl_FragColor=vec4(c,1.);}`}));FL.position.y=-.001;FL.renderOrder=-1;FL.material.depthWrite=false;sc.add(FL);sc.background=new THREE.Color(.0025,.004,.009);
 // ---- lever switches
 sc.add(new THREE.HemisphereLight(0x8fa8d8,0x1a1410,.7));const dl=new THREE.DirectionalLight(0xffe2b8,2.2);dl.position.set(-4,7,9);sc.add(dl);const LV=[];for(let i=0;i<8;i++){const g=new THREE.Group(),me=new THREE.MeshStandardMaterial({color:0x9aa3b5,metalness:.6,roughness:.35}),dk=new THREE.MeshStandardMaterial({color:0x232a38,metalness:.3,roughness:.5});const b=new THREE.Mesh(new THREE.CylinderGeometry(.34,.38,.12,40),dk),h=new THREE.Group(),s=new THREE.Mesh(new THREE.CylinderGeometry(.045,.06,.62,20),me),o=new THREE.Mesh(new THREE.SphereGeometry(.11,24,16),me);b.position.y=.06;s.position.y=.31;o.position.y=.64;h.add(s,o);h.position.y=.1;g.add(b,h);g.h=h;sc.add(g);LV.push(g)}
 const M=[0,1,1,0,1,1,0,1]; // the letter m in a computer: 109 = 01101101
 function fly(t,K){let i=0;t=Math.max(K[0][0],Math.min(K.at(-1)[0],t));while(i<K.length-2&&t>K[i+1][0])i++;const u=smooth(K[i][0],K[i+1][0],t);return[1,2].map(e=>K[i][e].map((v,c)=>mix(v,K[i+1][e][c],u)))}
 const e1=S('e1'),sw=S('e1',2),e8=S('e1',3),e2=S('e2'),gq=S('e2',2),a3=S('e3'),o3=S('e3',1),c3=S('e3',2),d3=S('e3',3),e4=S('e4'),z4=S('e4',3),m5=S('e5'),mk=S('e5',1),n5=S('e5',2),C=TL.CUT;
 const xm=X0+(iQ-1)*DX; // column of the m
 // when each column appears, and when its letter does
 const born=i=>e2-.5+i*.045,typed=i=>i<iQ?e2-.1+i*.085:i==iQ?o3+.25:i==iQ+1?c3+1.3:d3+1.35;
 return t=>{k=0;lk=0;for(const m of LM)m.visible=false;const lt=FL.material.uniforms.lt.value;lt.fill(0);
  const tog=t<sw+.1?(Math.floor((t-e1+.2)/1.15)%2==1?1:0):t<sw+1.0?0:t<sw+2.1?1:0;const tl=.12;const tf=x=>{ // smooth lever and lamp
    const f=u=>u<sw+.1?(Math.floor((u-e1+.2)/1.15)%2==1?1:0):u<sw+1.?0:u<sw+2.1?1:0;let s=0;for(let i=0;i<5;i++)s+=f(x-i*.03);return s/5};
  // act 1: one switch, then eight
  const one=1-smooth(e8+.1,e8+.7,t),row=smooth(e8+.1,e8+.7,t),st=smooth(e8+2.35,e8+3.75,t);
  if(t<e2+.6){const v=tf(t);for(let i=0;i<8;i++){const c0=xm+(i-3.5)*1.0;const u=i==4?1:smooth(e8+.15+Math.abs(i-4)*.06,e8+.6+Math.abs(i-4)*.06,t);const val=i==4?mix(v,M[i],row):M[i]*smooth(e8+.9+i*.07,e8+1.1+i*.07,t);
    // from a row of eight to a column of eight: first switch on top
    const sz=mix(mix(1.0,.8,row),CS,st),x=mix(mix(xm,c0,row),xm,st),y=mix(mix(1.72,1.62,row),CS/2+BY+(7-i)*(CS+.02),st);const lit=val*(1-smooth(e2-.55,e2-.1,t));cell(x,y,0,sz*.96,lit,u*mix(1.5,1,row));const g=LV[i];g.visible=u>.01&&st<.35;g.position.set(x,mix(0,-.9,smooth(0,.35,st)),.0);g.scale.setScalar(.85*u*mix(1.15,1,row));g.h.rotation.z=-(val*2-1)*.42;
    letter(val>.5?'1':'0',x,mix(mix(2.85,2.55,row),2.2,st),0,mix(1.05,.8,row),u*(1-smooth(0,.35,st))*Math.abs(val*2-1),val>.5?[1,.78,.42]:[.45,.55,.75],'600 170px Inter');lt[Math.min(63,iQ-1)]+=lit*.5}
   letter('m',xm,mix(3.75,.50,st),mix(0,.3,st),mix(1.7,1.55,st),smooth(e8+1.5,e8+1.9,t))}
  else for(const g of LV)g.visible=false;
  // act 2: the sentence
  const pack=smooth(z4+.9,z4+3.6,t),un=smooth(m5-.5,m5+.4,t);const pk=pack*(1-un);
  if(t>e2-.6){let before=0;for(let i=0;i<n;i++){const al=i==iQ-1?1:smooth(born(i),born(i)+.5,t),x=X0+i*DX,ty=smooth(typed(i),typed(i)+.3,t);const rt=mk+.2+i*.07,rr=smooth(rt,rt+.3,t);
    const show=i<iQ?smooth(typed(i)+.75,typed(i)+1.6,t):smooth(typed(i)+.12,typed(i)+.75,t);const b=BITS[i]*show*(1-smooth(m5-.3,m5+.4,t))+RB*smooth(rt+.15,rt+.75,t);
    // packing: the used part of every column slides into the first few columns; the empty cells fade away
    for(let c=0;c<8;c++){const f=Math.max(0,Math.min(1,b-c));if(pk<.001){if(i==iQ-1&&t<e2+.6)break;cell(x,CS/2+BY+c*(CS+.02),0,CS*.96,f,al)}else{cell(x,CS/2+BY+c*(CS+.02),0,CS*.96,f*(1-smooth(0,.5,pk)),al*(i<Math.ceil(LT.total/8)?1:1-.93*smooth(.05,.7,pk)))}}
    if(pk>=.001){ // light in transit
      const tot=LT.total;for(let c=0;c<Math.ceil(b);c++){const amt=Math.min(1,b-c);const dst=before+c+amt*.5;const dc=Math.floor(Math.min(dst,tot-.01)/8),dy=Math.min(dst,tot-.01)-dc*8;const u=smooth(0,.85,Math.max(0,Math.min(1,pk*1.25-i/n*.25)));const tx=X0+dc*DX,ty_=BY+(dy)*(CS+.02);const gone=smooth(.86,1,pk);cell(mix(x,tx,u),mix(CS/2+BY+c*(CS+.02),ty_,u)+Math.sin(u*Math.PI)*1.6,.3*Math.sin(u*Math.PI),CS*.8*mix(1,amt**.4,.5),1,(1-gone)*.8*Math.min(1,amt*2)*smooth(0,.06,pk))}
      if(i<Math.ceil(tot/8)){const f8=tot-i*8;const g=smooth(.80,1,pk);for(let c=0;c<8;c++){const f=Math.max(0,Math.min(1,f8-c));if(f>0)cell(x,CS/2+BY+c*(CS+.02),0,CS*.955,f,g)}}}
    before+=b;const o=(1-smooth(m5-.3,m5+.3,t));if(!(i==iQ-1&&t<e2+.6))letter(TXT[i],x,.50,.3,1.55,ty*o*(1-.75*pk)*(1+1.2*Math.exp(-Math.max(0,t-typed(i))*3)*(i>=iQ?1:.2)));letter(RND[i],x,.50,.3,1.55,rr);
    lt[i]=b*.22*(1-pk)+(i<LT.total/8?pk*1.4:0)}
   const qa=smooth(gq+.2,gq+.7,t)*(1-smooth(o3-.1,o3+.2,t));letter('?',X0+iQ*DX,.50,.3,1.55,qa*(.75+.35*Math.sin(t*4.2)),[1,.75,.35]);
   const ga=smooth(a3+.9,a3+1.3,t)*(1-smooth(o3-.05,o3+.25,t));letter('a',X0+iQ*DX,2.1,.6,1.5,ga*.9,[.5,.65,.95]);if(ga>0)lk;}
  if(t>gq+1.2&&t<e4+.8){const o=1-smooth(e4,e4+.7,t);for(let i=iQ-1;i<n;i++){const a=(i<iQ?smooth(gq+1.4,gq+2,t):smooth(typed(i)+.6,typed(i)+1,t))*o;letter(BITS[i].toFixed(1),X0+i*DX,BY+8*(CS+.02)+.32,.2,.95,a*.95,[1,.78,.42],'600 92px Inter')}}
  G.instanceCount=k;P.needsUpdate=Q.needsUpdate=true;
  const xq=X0+iQ*DX;const c=fly(t,[[C.let-.6,[xm-1.2,2.5,9.6],[xm,1.75,0]],[e8,[xm-.4,2.5,8.4],[xm,1.8,0]],[e8+.9,[xm+.3,3.0,14.0],[xm,2.1,0]],[e8+2.4,[xm+.5,3.1,13.6],[xm,2.1,0]],[e2-.4,[xm+.6,2.9,13],[xm,2.6,0]],[e2+1.5,[-.8,4.2,27.5],[0,2.05,0]],[gq-.1,[.2,4.1,27.2],[0,2.05,0]],[gq+1.7,[xq-1.6,3.0,12.2],[xq-.6,2.35,0]],[d3+2.6,[xq+.2,2.9,11.7],[xq-.3,2.35,0]],[e4+1.6,[1.5,4.4,27.8],[0,2.0,0]],[z4,[.4,4.3,27.4],[0,2.0,0]],[E('e4')+.2,[-.8,4.3,27.2],[0,2.0,0]],[C.wall+.8,[.9,4.0,26.2],[0,2.0,0]]]);
  cam.fov=32;cam.updateProjectionMatrix();cam.position.set(...c[0]);cam.lookAt(...c[1]);cam.updateMatrixWorld(true);ren(sc,{ex:1.15,bloom:.5,thr:.55,rad:.6,vg:.8});X.drawImage(R.domElement,0,0)}}
