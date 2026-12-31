import * as THREE from 'three';import {smooth,lin,mix,rng} from './gl.js';import {Crowd} from './crowd.js';
// The square: 989 people (8.3 billion halved 23 times), each with a paper lantern
const AMB=[1,.5,.13];
export async function film(ctx){const{R,W,H,X,cv,cam,ren,TL}=ctx;const q=TL.Q,C=TL.CUT;const CR=await Crowd(R);const r=rng(11);
 const N=989,TG={x:2.2,z:15.6};const P=[];const G=new Map(),key=(x,z)=>Math.floor(x/1.2)+','+Math.floor(z/1.2);const free=(x,z,d)=>{for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)for(const p of G.get(key(x+i*1.2,z+j*1.2))||[])if(Math.hypot(p.x-x,p.z-z)<d)return false;return true};
 const add=(x,z,a,v)=>{const p={x,z,a,v:v??(P.length%8),ph:r(),s:.95+.1*r(),c:[0,0,0],i:P.length,d:r()};P.push(p);const k=key(x,z);G.has(k)||G.set(k,[]);G.get(k).push(p);return p};
 add(TG.x,TG.z,.12,2);
 // the last ones standing are spread where the camera can see them
 const last=[[-3.2,13.4],[5.6,10.5],[-7.5,8],[9.5,6],[-1.5,5.5],[3.4,1.5],[-11.5,2.5],[13.5,-1],[-6,-3.5],[7,-6],[-15,-7],[0,-10],[16,-11],[-9,-14],[8.5,-16]];for(const[x,z]of last)add(x,z,(r()-.5)*1.2);
 let tr=0;while(P.length<N&&tr++<2e5){const x=(r()-.5)*54,z=(r()-.5)*47-4.5;if(!free(x,z,1.12))continue;if(Math.hypot(x-TG.x,z-TG.z)<1.5)continue;if(z>15.9&&z<23&&x>1.9-.35*(z-15)-.6&&x<3.3+.35*(z-15)-.2)continue;if(Math.hypot(x-3.75,z-15.45)<1.0)continue;{let hit=0;for(let k=0;k<=20;k++){const u=k/20;if(Math.hypot(x-mix(-7.5,-1.5,u),z-mix(19.5,21.2,u))<1.25||Math.hypot(x-mix(-1.5,1.6,u),z-mix(21.2,25.5,u))<1.1)hit=1}if(hit)continue}const f=r();add(x,z,f<.72?(r()-.5)*1.5:r()*6.283)}
 // order in which lights survive: person 0 last; the fifteen others next; then chance
 const ord=[0,...[...Array(15).keys()].map(i=>i+1)],rest=[];for(let i=16;i<P.length;i++)rest.push(i);for(let i=rest.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[rest[i],rest[j]]=[rest[j],rest[i]]}ord.push(...rest);const rk=[];ord.forEach((i,k)=>rk[i]=k);
 // people left after question 23+k
 const left=[N];while(left.at(-1)>1)left.push(Math.ceil(left.at(-1)/2));console.log('left',left.join(' '),'people',P.length);
 const out=i=>{let k=0;while(k<left.length&&rk[i]<left[k])k++;return k}; // answer that removes person i (11 = never)
 const OUT=P.map((_,i)=>out(i));
 // a second pair for the closing line
 const put=(p,l)=>{const f=1+.05*Math.sin(p.ph*50+ctx.t*2.1);p.c[0]=AMB[0]*l*f;p.c[1]=AMB[1]*l*f;p.c[2]=AMB[2]*l*f};
 const V=(a,b,k)=>a.map((x,i)=>mix(x,b[i],k));
 function path(t,K){let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[i],b=K[i+1],k=smooth(a[0],b[0],t);return[V(a[1],b[1],k),V(a[2],b[2],k)]}
 // smooth camera through several keys (Catmull-Rom in time)
 function fly(t,K){t=Math.min(K.at(-1)[0],Math.max(K[0][0],t));let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const g=j=>K[Math.max(0,Math.min(K.length-1,j))];const a=g(i),b=g(i+1),h=b[0]-a[0],u=(t-a[0])/h;const o=[];for(const e of[1,2]){const v=[];for(let c=0;c<3;c++){const m0=i>0?(b[e][c]-g(i-1)[e][c])/(b[0]-g(i-1)[0]):0,m1=i<K.length-2?(g(i+2)[e][c]-a[e][c])/(g(i+2)[0]-a[0]):0;const u2=u*u,u3=u2*u;v.push((2*u3-3*u2+1)*a[e][c]+(u3-2*u2+u)*h*m0+(-2*u3+3*u2)*b[e][c]+(u3-u2)*h*m1)}o.push(v)}return o}
 return t=>{ctx.t=t;let c,moon=1,list=P,ex=1.12,fov=34;
  if(t<C.mapA+1){ // opening: through the crowd, then every light but one goes out
   c=fly(t,[[0,[-7.5,1.62,19.5],[-3.2,1.15,9]],[C.title-5.2,[-1.5,1.72,21.2],[1.2,1.05,9]],[C.title-1.2,[1.6,3.4,25.5],[2,1.0,8]],[C.mapA+1,[2.2,4.6,29.5],[2.2,1.35,10]]]);
   const a=C.title-.5;P.forEach((p,i)=>{const x=a+OUT[i]*.115+p.d*.08;put(p,OUT[i]>10?1.05:1-smooth(x,x+.22,t))});moon=mix(1,.5,smooth(a,C.title+.6,t))}
  else if(t<C.fork+3){
   c=fly(t,[[C.crowd-.8,[-10,19,40],[0,0,-3]],[q[24],[-4,13.5,37],[0,0,-1]],[q[28],[1,8.6,33],[1,.2,3]],[q[31]-.2,[2.4,4.4,28],[1.2,.9,8]],[q[33]+.4,[2.6,1.75,21.4],[2.2,1.22,15.6]],[C.fork+1,[1.0,1.58,19.0],[1.9,1.3,15.6]]]);
   P.forEach((p,i)=>{const k=OUT[i];if(k>10){put(p,1.05);return}const x=q[23+k]+p.d*(k<5?.35:.05);put(p,1-smooth(x,x+.3,t))});moon=mix(1,.75,smooth(q[28],q[33],t))}
  else{ // closing: two lights, then one
   const h=TL.half;const p2={...P[1],x:3.75,z:15.45,a:-.14,v:5,c:[0,0,0]};list=[...P.filter((p,i)=>i!=1),p2];c=fly(t,[[C.crowd2-.6,[3.0,1.6,20.6],[2.95,1.18,15.5]],[C.mapZ+1,[2.7,1.55,19.6],[2.75,1.25,15.5]]]);
   P.forEach((p,i)=>put(p,i?0:1.05));put(p2,1.05*(1-smooth(h,h+.35,t)));moon=.75}
  if(window.FACE){c=[[2.55,1.62,17.3],[2.2,1.5,15.6]];fov=19;moon=2.5;ex=1.5}cam.fov=fov;cam.updateProjectionMatrix();cam.position.set(...c[0]);cam.lookAt(...c[1]);cam.updateMatrixWorld(true);
  CR.draw(list,0,-3,32,moon,cam,t);ren(CR.scene,{ex,bloom:.45,thr:.7,rad:.55,vg:.9});X.drawImage(R.domElement,0,0)}}
