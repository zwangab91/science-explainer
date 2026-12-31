// Exact solutions of the string (massless) and string-on-springs (Klein-Gordon) equations:  u_tt = c^2 u_xx - w0^2 u
export const C=3; const g=(x,s)=>Math.exp(-x*x/(2*s*s));
export const free=(x,t,s)=>.5*(g(x-C*t,s)+g(x+C*t,s));                       // d'Alembert, released from rest
const Q=33; // modes
function modes(s){const d=7/(s*(Q-1)),m=[];for(let i=0;i<Q;i++){const q=(i-(Q-1)/2)*d;m.push([q,Math.exp(-q*q*s*s/2)])}const n=m.reduce((a,b)=>a+b[1],0);m.forEach(e=>e[1]/=n);return m}
export const om=(k,w)=>Math.sqrt(C*C*k*k+w*w), vg=(k,w)=>C*C*k/om(k,w);
// packet: K(t) is the momentum handed over by a uniform push (ends at K1 after time T); returns function of x
export function packet({w,s,K0=0,K1=null,T=1}){const m=modes(s);return t=>{const K=K1===null?K0:K0+(K1-K0)*Math.min(1,Math.max(0,t/T));
  const ph=m.map(([q])=>{if(K1===null||t<=0)return om(q+K0,w)*t;const te=Math.min(t,T),n=24;let I=0;for(let i=0;i<=n;i++){const k=q+K0+(K1-K0)*(i/n)*(te/T);I+=(i==0||i==n?1:i%2?4:2)*om(k,w)}I*=te/n/3;return I+(t>T?om(q+K1,w)*(t-T):0)});
  return x=>{let u=0;for(let i=0;i<Q;i++)u+=m[i][1]*Math.cos((m[i][0]+K)*x-ph[i]);return u}}}
// centre of a pushed packet
export function centre({w,K1,T},t){const n=40,te=Math.min(Math.max(t,0),T);let I=0;for(let i=0;i<=n;i++)I+=(i==0||i==n?.5:1)*vg(K1*(i/n)*(te/T),w);I*=te/n;return I+(t>T?vg(K1,w)*(t-T):0)}
// radial 2D Klein-Gordon struck at r=0: table[time][r]
export function drum({w=6,c=2,R=16,nr=320,tm=9,fps=60,hit=.22}){const dr=R/nr,sub=8,dt=1/fps/sub;let a=new Float64Array(nr+1),b=new Float64Array(nr+1);const out=[];
  for(let f=0;f<=tm*fps;f++){out.push(Float32Array.from(a));for(let q=0;q<sub;q++){const t=f/fps+q*dt,n=new Float64Array(nr+1),F=t<hit*2?Math.sin(Math.PI*t/(hit*2))**2:0;
    for(let i=0;i<nr;i++){const r=i*dr,l=i?(a[i+1]-2*a[i]+a[i-1])/dr/dr+(a[i+1]-a[i-1])/(2*dr*r):4*(a[1]-a[0])/dr/dr;const damp=r>R*.8?6*((r/R-.8)/.2)**2:0;const f_=-60*F*Math.exp(-r*r/(2*.45*.45));
      n[i]=(2*a[i]-b[i]*(1-damp*dt/2)+dt*dt*(c*c*l-w*w*a[i]+f_))/(1+damp*dt/2)}b=a;a=n}}
  return(r,t)=>{if(t<=0)return 0;const f=Math.min(t*fps,out.length-1.001),i=f|0,u=f-i,x=r/dr;if(x>=nr-1)return 0;const j=x|0,v=x-j,A=out[i],B=out[i+1];return(A[j]*(1-v)+A[j+1]*v)*(1-u)+(B[j]*(1-v)+B[j+1]*v)*u}}
