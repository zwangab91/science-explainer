// Equations of motion for the things in the car. All SI.
export const g=9.81,ACC=3.5,TH=Math.atan(ACC/g); // steady lean 19.6 deg
// acceleration of the car, tau seconds after it pulls away
export const acc=u=>u<=0?0:ACC*Math.min(1,u/.45);
function solve(f,T=14,h=1/600){const n=Math.ceil(T/h),o=new Float32Array(n+1);let x=0,v=0;for(let i=0;i<=n;i++){o[i]=x;const t=i*h;v+=f(t,x,v)*h;x+=v*h}return u=>u<=0?0:o[Math.min(n,Math.floor(u/h))]}
// charm on a thread: pendulum, positive = swings backward (toward -x). L' th'' = -g sin th + a cos th - damping
const LC=.15,cC=1.3;export const charm=solve((t,x,v)=>(-g*Math.sin(x)+acc(t)*Math.cos(x))/LC-cC*v);
// helium balloon on a string: upside-down pendulum driven by buoyancy. positive = leans forward.
export const BAL={r:.14,L:.66};{const V=4/3*Math.PI*BAL.r**3*1.12,ma=1.2*V,m=.0032+.17*V,add=.5*ma,lift=ma-m;BAL.w2=lift/(m+add);BAL.liftGrams=lift*1000}
export const balloon=solve((t,x,v)=>BAL.w2*(-g*Math.sin(x)+acc(t)*Math.cos(x))/BAL.L-1.5*v-1.2*v*Math.abs(v));
// driver's head: mass on a stiff damped neck, backward tilt (rad)
export const head=solve((t,x,v)=>-90*x-11*v+acc(t)*7.5);
