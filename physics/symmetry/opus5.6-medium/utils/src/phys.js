// Solved physics used by the scenes. Pure functions, tested in test_phys.mjs
const TAU=Math.PI*2;
export const CR={r:.36,v:1.5,ph:-.62}; // elastic hard-disc collision, equal masses, target at rest
export function crash(tau){const{r,v,ph}=CR,n=[Math.cos(ph),Math.sin(ph)],B=[.35,.12],Ac=[B[0]-2*r*n[0],B[1]-2*r*n[1]];
  if(tau<0)return{A:[Ac[0]+v*tau,Ac[1]],B};const vn=v*n[0],vB=[vn*n[0],vn*n[1]],vA=[v-vB[0],-vB[1]]; // impulse along line of centres
  return{A:[Ac[0]+vA[0]*tau,Ac[1]+vA[1]*tau],B:[B[0]+vB[0]*tau,B[1]+vB[1]*tau]}}
// full nonlinear pendulum th''=-w0^2 sin th, RK4 table
export const PD={th0:.95,w0:2.15,dt:.002};const tab=[];{let a=PD.th0,b=0;const f=x=>-(PD.w0**2)*Math.sin(x),h=PD.dt;for(let i=0;i<12000;i++){tab.push([a,b]);const k1=b,l1=f(a),k2=b+h/2*l1,l2=f(a+h/2*k1),k3=b+h/2*l2,l3=f(a+h/2*k2),k4=b+h*l3,l4=f(a+h*k3);a+=h/6*(k1+2*k2+2*k3+k4);b+=h/6*(l1+2*l2+2*l3+l4)}}
export function pendulum(t){t=Math.max(0,t);const i=Math.min(tab.length-1,Math.round(t/PD.dt)),[th,om]=tab[i];const E=PD.w0**2*(1-Math.cos(PD.th0));return{th,ke:.5*om*om/E,pe:PD.w0**2*(1-Math.cos(th))/E}}
// light on a uniform field: B=B0 z + b(z-ct) y is an exact vacuum Maxwell solution; its field lines are y=y0+xi(z-ct), xi'=b/B0
export const LW={k:.62,c:8.4,A:.42};const s5=x=>{x=Math.min(1,Math.max(0,x));return x*x*x*(x*(6*x-15)+10)};
export const xi=(z,t)=>{const u=z-LW.c*t;return LW.A*(1-s5((u+38)/7))*Math.sin(LW.k*u)};
export const env=(z,t)=>1-s5((z-LW.c*t+38)/7);
// uniform field + weak plane waves (each transverse, w=c|k|): exact vacuum solution. B/B0 at (x,y,z,t)
export const CW=.55;export const WV=[[.55,.75,.3],[-.5,.45,.8],[.8,-.6,.5],[.35,.9,-.6],[-.75,-.35,.7],[.6,.2,-.95]].map((k,i)=>{const p=[[0,1,0],[0,0,1]][i%2];const kk=k[0]**2+k[1]**2+k[2]**2,d=(k[0]*p[0]+k[1]*p[1]+k[2]*p[2])/kk;const e=p.map((v,c)=>v-d*k[c]),l=Math.hypot(...e);return{k,w:CW*Math.sqrt(kk),e:e.map(v=>v/l*.075),f:i*1.9}});
export function field(x,y,z,t){let a=1,b=0,c=0;for(const w of WV){const q=Math.cos(w.k[0]*x+w.k[1]*y+w.k[2]*z-w.w*t+w.f);a+=w.e[0]*q;b+=w.e[1]*q;c+=w.e[2]*q}return[a,b,c]}
export function trace(y0,z0,t,xs,put){ // field line through (0,y0,z0), RK2 in x
  const m=xs.length,mid=m>>1;for(const dir of[1,-1]){let x=0,y=y0,z=z0;for(let j=dir>0?mid:mid-1;j>=0&&j<m;j+=dir){const h=xs[j]-x;const a=field(x,y,z,t),ym=y+h/2*a[1]/a[0],zm=z+h/2*a[2]/a[0],b=field(x+h/2,ym,zm,t);y+=h*b[1]/b[0];z+=h*b[2]/b[0];x=xs[j];put(j,x,y,z)}}}
