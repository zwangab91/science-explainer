// the hanging arm, solved from Newton's law with Cavendish's own numbers
const G=6.6743e-11,M=158.045,m=.72977,RB=.9309,OFF=.22479,g=9.82;export const HALF=423;   // seconds for one swing, side to side
const SC=.97282/RB/.00127;  // ball movement (m) -> 1/20 inch marks on the scale, 38.3 in from the middle
export const PHI=Math.asin(OFF/RB);
// torque per ball: pull of the near and far big ball on a small ball at angle th
export function acc(th,ph){const b=[RB*Math.cos(th),RB*Math.sin(th)];let a=0;for(const s of[1,-1]){const w=[s*RB*Math.cos(ph),s*RB*Math.sin(ph)];const d=[w[0]-b[0],w[1]-b[1]],r=Math.hypot(...d),f=G*M/r**3;a+=f*(-d[0]*Math.sin(th)+d[1]*Math.cos(th))}return a/RB}
const w0=Math.PI/HALF,damp=-Math.log(.86)/HALF;
// weights: midway (90 deg), then to one side at t=30, then to the other at swap
export function run(swap,end,dt=1){const th=[0];let x=0,v=0;const ph=t=>{const e=(a,b)=>{let u=Math.min(1,Math.max(0,(t-a)/(b-a)));return u*u*(3-2*u)};return Math.PI/2+(PHI-Math.PI/2)*e(30,60)+(Math.PI-2*PHI)*e(swap,swap+45)};
 for(let t=0;t<end;t+=dt){const f=(x,v,t)=>acc(x,ph(t))-w0*w0*x-2*damp*v;const k1=v,l1=f(x,v,t),k2=v+dt/2*l1,l2=f(x+dt/2*k1,v+dt/2*l1,t+dt/2),k3=v+dt/2*l2,l3=f(x+dt/2*k2,v+dt/2*l2,t+dt/2),k4=v+dt*l3,l4=f(x+dt*k3,v+dt*l3,t+dt);x+=dt/6*(k1+2*k2+2*k3+k4);v+=dt/6*(l1+2*l2+2*l3+l4);th.push(x)}
 return{th,ph,at:t=>{const i=Math.min(th.length-2,Math.max(0,t/dt)),k=Math.floor(i);return th[k]+(th[k+1]-th[k])*(i-k)},div:t=>{const i=Math.min(th.length-2,Math.max(0,t/dt)),k=Math.floor(i);return(th[k]+(th[k+1]-th[k])*(i-k))*RB*SC}}}
export const rest=ph=>{let x=0;for(let i=0;i<60;i++)x=acc(x,ph)/w0/w0;return{th:x,mm:x*.97282*1000,div:x*RB*SC}};
