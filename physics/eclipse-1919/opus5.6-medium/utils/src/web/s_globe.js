import * as T from 'three';import {V,ss,lerp,lin,clamp,stars,earth,retube,glow,cam,look} from './util.js';
let sc,G={},c=cam(28),W;const ll=(la,lo,r=1)=>{la*=Math.PI/180;lo*=Math.PI/180;return V(Math.cos(la)*Math.cos(lo)*r,Math.sin(la)*r,-Math.cos(la)*Math.sin(lo)*r)};
const SOB=[-3.69,-40.35],PRI=[1.62,7.39],LON=[51.5,-.12],BER=[52.52,13.4];
const arc=(A,B,h,n=60)=>{const a=ll(...A),b=ll(...B),w=a.angleTo(b),o=[];for(let i=0;i<=n;i++){const s=i/n;o.push(a.clone().multiplyScalar(Math.sin((1-s)*w)).addScaledVector(b,Math.sin(s*w)).divideScalar(Math.sin(w)).normalize().multiplyScalar(1.006+h*Math.sin(Math.PI*s)))}return o};
export async function init(){sc=new T.Scene();sc.add(stars(4000,300,6,1.1));W=await(await fetch('/path.json')).json();G.e=await earth(1,V(1,0,0));sc.add(G.e);const tb=(col,k)=>{const m=new T.Mesh(new T.BufferGeometry(),glow(col,k));sc.add(m);return m};
 G.path=tb('#ffcf70',1.7);G.routes=[tb('#9fdcff',1.6),tb('#9fdcff',1.6)];G.link=tb('#ffd98a',2);G.news=[[40.7,-74],[48.86,2.35],[35.68,139.7],[-33.9,151.2],[-22.9,-43.2],[30.04,31.2],[19.1,72.9],[55.75,37.6],[59.9,10.7],[40.4,-3.7],[-33.9,18.4],[31.2,121.5]].map(p=>({p,m:tb('#ffd98a',1.5)}));
 G.mk=[SOB,PRI,LON,BER].map(p=>{const m=new T.Mesh(new T.SphereGeometry(.011,20,14),glow('#ffffff',2.4));m.position.copy(ll(...p,1.006));sc.add(m);return m})}
const at=m=>{const i=clamp((m-W[0][0])/2,0,W.length-1.001),k=Math.floor(i),f=i-k;return W[k].map((x,j)=>lerp(x,W[k+1][j],f))};
const pj=v=>{const q=v.clone().project(c);return[960+960*q.x,540-540*q.y]};
const dot=(api,g,p,a,s,dx,dy,al='center')=>{if(a<=0)return;api.text(s,p[0]+dx,p[1]+dy,{s:38,w:600,a:a*api.f,al})};
export function shots(L,api){const o=[];const l=L[17].t0;
 o.push({t:l-.45,n:'globe',xf:.6,f(t,u,E){const m=t<l+4.9?lerp(700,721,ss(l+.6,l+4.3,t)):lerp(721,855,ss(l+4.9,l+8.8,t));const p=at(m);const s=ll(p[3],p[4]);G.e.U.sun.value.copy(s);G.e.U.shd.value.copy(ll(p[1],p[2]));G.e.U.co.value=.02;G.e.U.spec.value=.12;
   const lo=lerp(-34,-8,ss(l+4.0,l+8.6,t)),la=lerp(18,12,ss(l+3,l+8,t));look(c,ll(la,lo,lerp(4.6,3.9,ss(0,9,u))),V(0,.03,0));c.fov=30;c.updateProjectionMatrix();c.updateMatrixWorld();
   const N=at(m),pts=W.filter(w=>w[0]<m).map(w=>ll(w[1],w[2],1.004));pts.push(ll(N[1],N[2],1.004));retube(G.path,pts,.0042);
   const r1=arc(LON,SOB,.10),r2=arc(LON,PRI,.08);const k1=lin(l+1.4,l+3.2,t),k2=lin(l+4.6,l+7.4,t);[[r1,k1],[r2,k2]].forEach(([r,k],i)=>{G.routes[i].visible=k>0;if(k>0)retube(G.routes[i],r.slice(0,Math.max(2,Math.ceil(k*61))),.0032)});
   G.mk[0].visible=k1>=1;G.mk[1].visible=k2>=1;G.mk[2].visible=true;G.mk[3].visible=false;G.link.visible=false;G.news.forEach(n=>n.m.visible=false);G.path.visible=true;
   api.FX.bloom=.3;api.draw(sc,c);api.over(g=>{dot(api,g,pj(G.mk[2].position),ss(.6,1.1,u),'London',0,-36);dot(api,g,pj(G.mk[0].position),ss(l+3.1,l+3.6,t),'Sobral',-24,46,'right');dot(api,g,pj(G.mk[1].position),ss(l+7.2,l+7.7,t),'Príncipe',26,44,'left');api.text('path of the Moon’s shadow',960,1012,{s:34,w:500,c:'#ffdf9e',a:ss(l+3.4,l+4,t)*api.f})})}});
 const n=L[28].t0;o.push({t:n-.4,n:'fame',xf:.6,f(t,u,E){const z=ss(n+4.6,n+8.0,t);G.e.U.shd.value.set(0,0,0);G.e.U.sun.value.copy(ll(18,lerp(-5,0,z)));G.e.U.co.value=.31;G.e.U.spec.value=.1;look(c,ll(lerp(36,24,z),lerp(6,-12,z),lerp(2.35,4.4,z)),V(0,lerp(.40,.0,z),0).add(ll(40,8,.45*(1-z)).setY(0)));c.fov=28;c.updateProjectionMatrix();c.updateMatrixWorld();G.path.visible=false;G.routes.forEach(r=>r.visible=false);G.mk[0].visible=G.mk[1].visible=false;G.mk[2].visible=G.mk[3].visible=true;
   const k=lin(n+1.9,n+4.2,t);G.link.visible=k>0;if(k>0)retube(G.link,arc(LON,BER,.03).slice(0,Math.max(2,Math.ceil(k*61))),.0036);G.news.forEach((q,i)=>{const a=lin(n+5.0+i*.13,n+6.7+i*.13,t);q.m.visible=a>0;if(a>0){q.r??=arc(LON,q.p,.05+.12*ll(...LON).distanceTo(ll(...q.p))/2);retube(q.m,q.r.slice(0,Math.max(2,Math.ceil(a*61))),.0035)}});
   api.FX.bloom=.3;api.draw(sc,c);api.over(g=>{const a=1-ss(n+4.6,n+5.6,t);dot(api,g,pj(G.mk[2].position),ss(.6,1.1,u)*a,'London',-10,-40);dot(api,g,pj(G.mk[3].position),ss(n+3.4,n+3.9,t)*a,'Berlin',20,-40)})}});
 return o}
