export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*x*(x*(x*6-15)+10)};
export const lin=(a,b,x)=>clamp((x-a)/(b-a));
export const lerp=(a,b,k)=>a+(b-a)*k;
export const win=(t,a,b,i=.5,o=.5)=>ss(a,a+i,t)*(1-ss(b-o,b,t));
export const hash=n=>{let x=Math.imul((n|0)^0x9E3779B9,0x85ebca6b);x^=x>>>13;x=Math.imul(x,0xc2b2ae35);x^=x>>>16;x=Math.imul(x,0x27d4eb2f);x^=x>>>15;return(x>>>0)/4294967296};
export const AM=[255,172,62],CY=[120,218,255],ST=[128,156,205],CR=[244,236,220],RD=[255,96,80],WH=[255,255,255];
export const rgba=(c,a=1)=>`rgba(${c[0]},${c[1]},${c[2]},${a})`;
const sp={};
function sprite(c){const k=c.join();if(sp[k])return sp[k];const s=document.createElement('canvas');s.width=s.height=128;const g=s.getContext('2d'),r=g.createRadialGradient(64,64,0,64,64,64);
 const w=c.map(v=>Math.round(v+(255-v)*.85));r.addColorStop(0,rgba(w,1));r.addColorStop(.10,rgba(w,.95));r.addColorStop(.2,rgba(c,.5));r.addColorStop(.42,rgba(c,.13));r.addColorStop(.7,rgba(c,.03));r.addColorStop(1,rgba(c,0));g.fillStyle=r;g.fillRect(0,0,128,128);return sp[k]=s}
// all 2D drawing is in a 1920x1080 frame
export class Pen{
 constructor(g){this.g=g}
 dot(x,y,r,c=AM,a=1){if(a<.004||r<.3)return;const g=this.g;g.save();g.globalCompositeOperation='lighter';g.globalAlpha*=clamp(a);const s=r*5;g.drawImage(sprite(c),x-s,y-s,2*s,2*s);g.restore()}
 glow(pts,w,c=AM,a=1,o={}){if(a<.004||pts.length<2)return;const g=this.g;g.save();g.globalCompositeOperation='lighter';g.lineCap=o.cap||'round';g.lineJoin='round';
  const P=()=>{g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke()};
  const st=(col,k)=>{if(!o.tail)return rgba(col,k);const p=pts[0],q=pts[pts.length-1],r=g.createLinearGradient(p[0],p[1],q[0],q[1]);r.addColorStop(0,rgba(col,0));r.addColorStop(1,rgba(col,k));return r};
  for(const[m,k]of[[7,.05],[3.6,.10],[2,.22]]){g.lineWidth=w*m;g.strokeStyle=st(c,k*a);P()}
  g.lineWidth=w;g.strokeStyle=st(c.map(v=>Math.round(v+(255-v)*.55)),.95*a);P();g.restore()}
 line(pts,w,c=CR,a=1,dash=null){if(a<.004)return;const g=this.g;g.save();g.lineWidth=w;g.lineCap='round';g.lineJoin='round';if(dash)g.setLineDash(dash);g.strokeStyle=rgba(c,a);g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke();g.restore()}
 text(s,x,y,o={}){const{size=30,c=CR,a=1,al='left',f='IN',w=500,it=0,sh=.75,ls=0}=o;if(a<.004)return 0;const g=this.g;g.save();g.globalAlpha*=clamp(a);g.font=`${it?'italic ':''}${w} ${size}px ${f}`;g.textAlign=al;g.textBaseline='alphabetic';g.letterSpacing=ls+'px';if(sh){g.shadowColor=`rgba(3,6,16,${sh})`;g.shadowBlur=size*.45}g.fillStyle=rgba(c);g.fillText(s,x,y);if(sh>.5){g.fillText(s,x,y)}const m=g.measureText(s).width;g.restore();return m}
 panel(x,y,w,h,a=1,r=22,k=.62){if(a<.004)return;const g=this.g;g.save();g.globalAlpha*=a;g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=`rgba(7,11,25,${k})`;g.fill();g.lineWidth=1.5;g.strokeStyle='rgba(190,210,255,.16)';g.stroke();g.restore()}
 // clock dial: f = fraction of the rim swept
 dial(x,y,R,f,c,a=1,o={}){if(a<.004)return;const g=this.g;g.save();g.globalAlpha*=a;g.beginPath();g.arc(x,y,R,0,7);const r=g.createRadialGradient(x,y-R*.4,R*.1,x,y,R);r.addColorStop(0,'rgba(34,44,74,.95)');r.addColorStop(1,'rgba(12,17,36,.95)');g.fillStyle=r;g.fill();
  const n=o.n||12;for(let i=0;i<n;i++){const q=i/n*6.2832-Math.PI/2,k=i%(o.maj||3)?.90:.84;g.beginPath();g.moveTo(x+Math.cos(q)*R*k,y+Math.sin(q)*R*k);g.lineTo(x+Math.cos(q)*R*.95,y+Math.sin(q)*R*.95);g.lineWidth=Math.max(1.5,R*.018);g.strokeStyle='rgba(230,235,250,.5)';g.stroke()}
  if(f>0&&!o.hand){g.beginPath();g.moveTo(x,y);g.arc(x,y,R*.8,-Math.PI/2,-Math.PI/2+f*6.2832);g.closePath();g.fillStyle=rgba(c,.28);g.fill()}
  g.lineWidth=R*.045;g.strokeStyle=rgba(c,.9);g.beginPath();g.arc(x,y,R,0,7);g.stroke();
  const q=f*6.2832-Math.PI/2;g.lineCap='round';g.lineWidth=R*.055;g.strokeStyle=rgba(CR);g.beginPath();g.moveTo(x-Math.cos(q)*R*.12,y-Math.sin(q)*R*.12);g.lineTo(x+Math.cos(q)*R*.72,y+Math.sin(q)*R*.72);g.stroke();g.beginPath();g.arc(x,y,R*.07,0,7);g.fillStyle=rgba(c);g.fill();g.restore()}
}
