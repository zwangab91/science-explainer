import {C,free,packet,centre,vg,om,drum} from './waves.js';
// direct leapfrog of the bead equation, compared with the formulas the film draws
function pde({w,u0,v0,L=24,n=2400,T}){const dx=2*L/n,dt=.4*dx/C;let x=[...Array(n+1)].map((_,i)=>-L+i*dx),a=x.map(u0);const acc=(a,i)=>C*C*(a[i+1]-2*a[i]+a[i-1])/dx/dx-w*w*a[i];let p=a.map((q,i)=>i&&i<n?q-dt*v0(x[i])+.5*dt*dt*acc(a,i):0);let N=Math.round(T/dt);for(let s=0;s<N;s++){const m=a.map((q,i)=>i&&i<n?2*q-p[i]+dt*dt*acc(a,i):0);p=a;a=m}return{x,a,t:N*dt}}
const cmp=(r,f)=>{let e=0;r.x.forEach((x,i)=>{if(Math.abs(x)<11)e=Math.max(e,Math.abs(r.a[i]-f(x)))});return e.toExponential(1)};
let r=pde({w:0,u0:x=>free(x,0,1),v0:()=>0,T:2.5});console.log('free max err',cmp(r,x=>free(x,r.t,1)));
let P=packet({w:9,s:1.9});r=pde({w:9,u0:P(0),v0:()=>0,T:4});console.log('rest max err',cmp(r,P(r.t)),'peak envelope at 4 s',Math.max(...r.a.map(Math.abs)).toFixed(2));
P=packet({w:9,s:1.9,K0:1.5});const h=1e-4;r=pde({w:9,u0:P(0),v0:x=>(P(h)(x)-P(-h)(x))/(2*h),T:4});console.log('coast max err',cmp(r,P(r.t)));
let s0=0,s1=0;r.x.forEach((x,i)=>{s0+=r.a[i]**2;s1+=x*r.a[i]**2});console.log('coast centre',(s1/s0).toFixed(3),'group speed x t',(vg(1.5,9)*r.t).toFixed(3),'speed/c',(vg(1.5,9)/C).toFixed(3));
for(const w of[5,13])console.log('push w',w,'final v',vg(1.2,w).toFixed(3),'v/c',(vg(1.2,w)/C).toFixed(3));
// numbers in the narration (PDG): apple taken as mostly water; masses in MeV
const mu=2.16,md=4.70,me=.51100,u=931.494,p=2*mu+md,n=mu+2*md,q=(10*p+8*n)/18;console.log('200 g apple: quarks',(200*q/u).toFixed(2),'g, electrons',(200*me*10/18.0153/u*1).toFixed(3),'g; proton share %',(100*p/938.272).toFixed(2));
console.log('muon/electron',(105.6584/me).toFixed(1),'electron quiver Hz (mc2/h)',(me*1.602177e-13/6.62607e-34).toExponential(2),'electron Yukawa',(Math.SQRT2*me/246220).toExponential(2));
console.log('H->ee SM BR ~5.0e-9, CMS limit 3.0e-4 -> coupling limit x',Math.sqrt(3e-4/5e-9).toFixed(0));
