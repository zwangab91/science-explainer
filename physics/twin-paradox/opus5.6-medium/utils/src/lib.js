export const W=1920,H=1080,BEN='#6db4ff',ADA='#ffad55',INK='#f3ead9',DIM='#93a0b8';
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,k)=>a+(b-a)*k;
export const P=(t,a,b)=>cl((t-a)/(b-a));
export const E=x=>x*x*x*(x*(6*x-15)+10);
export const PE=(t,a,b)=>E(P(t,a,b));
export const out=x=>1-(1-x)**3;
export const win=(t,a,b,f=.5)=>Math.min(PE(t,a,a+f),1-PE(t,b-f,b));
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};
export const rgba=(h,a)=>{const n=parseInt(h.slice(1),16);return`rgba(${n>>16},${n>>8&255},${n&255},${a})`};
export function txt(c,s,x,y,o={}){const{size=40,color=INK,align='center',font='Inter',w=400,a=1,sp=0}=o;if(a<=0)return;if(size<46&&size>1)o.S=1;c.save();c.globalAlpha*=a;c.font=`${w} ${sp>3&&!o.fix?size*1.35:size<2?size:size<30?37:size<46?Math.max(40,size*1.15):size}px ${font}`;c.letterSpacing=sp+'px';c.textAlign=align;c.textBaseline='alphabetic';c.shadowColor='rgba(0,0,0,.75)';c.shadowBlur=14;c.fillStyle=color;c.fillText(s,x+(align=='center'?sp/2:0),y);c.restore()}
export function line(c,p,col,w=3,a=1){if(a<=0||p.length<2)return;c.save();c.globalAlpha*=a;c.strokeStyle=col;c.lineWidth=w;c.lineCap=c.lineJoin='round';c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.stroke();c.restore()}
export function dot(c,x,y,r,col,a=1,g=4){if(a<=0||r<=0)return;c.save();c.globalAlpha*=a;const G=c.createRadialGradient(x,y,0,x,y,r*g);G.addColorStop(0,rgba(col,.8));G.addColorStop(.25,rgba(col,.35));G.addColorStop(1,rgba(col,0));c.fillStyle=G;c.fillRect(x-r*g,y-r*g,2*r*g,2*r*g);c.fillStyle='#fff';c.beginPath();c.arc(x,y,r*.62,0,7);c.fill();c.fillStyle=col;c.globalAlpha*=.55;c.beginPath();c.arc(x,y,r,0,7);c.fill();c.restore()}
export function ring(c,x,y,r,col,w=3,a=1){if(a<=0||r<=0)return;c.save();c.globalAlpha*=a;c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.arc(x,y,r,0,7);c.stroke();c.restore()}
export function flame(c,x,y,s,seed,t){ // base at x,y ; s=height
 const f=1+.07*Math.sin(t*9+seed*5)+.05*Math.sin(t*17+seed*3),k=.06*Math.sin(t*5+seed*7)*s,h=s*f,w=s*.26;
 c.save();let G=c.createRadialGradient(x,y-h*.4,0,x,y-h*.4,s*1.9);G.addColorStop(0,'rgba(255,170,70,.42)');G.addColorStop(.3,'rgba(255,130,40,.14)');G.addColorStop(1,'rgba(255,110,20,0)');c.fillStyle=G;c.fillRect(x-s*2,y-h*.4-s*2,s*4,s*4);
 const sh=(m,col)=>{c.fillStyle=col;c.beginPath();c.moveTo(x+k*m,y-h*m);c.bezierCurveTo(x+w*.5*m,y-h*.6*m,x+w*1.25*m,y-h*.1*m,x,y);c.bezierCurveTo(x-w*1.25*m,y-h*.1*m,x-w*.5*m,y-h*.6*m,x+k*m,y-h*m);c.fill()};
 sh(1,'rgba(255,150,40,.9)');sh(.78,'#ffd070');sh(.5,'#fffbe6');c.restore()}
export function candle(c,x,y,s,col,lit,seed,t){ // base x,y
 const w=s*.17;c.save();const G=c.createLinearGradient(x-w,0,x+w,0);G.addColorStop(0,rgba(col,.55));G.addColorStop(.45,rgba(col,1));G.addColorStop(1,rgba(col,.35));c.fillStyle=G;c.fillRect(x-w,y-s,2*w,s);c.fillStyle='rgba(255,255,255,.35)';for(let i=0;i<3;i++){c.beginPath();c.moveTo(x-w,y-s*(.2+i*.28));c.lineTo(x+w,y-s*(.34+i*.28));c.lineTo(x+w,y-s*(.42+i*.28));c.lineTo(x-w,y-s*(.28+i*.28));c.fill()}
 c.strokeStyle='#222';c.lineWidth=2;c.beginPath();c.moveTo(x,y-s);c.lineTo(x,y-s*1.12);c.stroke();c.restore();if(lit>0){c.save();c.globalAlpha*=cl(lit);flame(c,x,y-s*1.08,s*.75*out(cl(lit)),seed,t);c.restore()}}
export function dial(c,x,y,r,turn,col,a=1){c.save();c.globalAlpha*=a;c.fillStyle='rgba(8,13,26,.85)';c.beginPath();c.arc(x,y,r,0,7);c.fill();ring(c,x,y,r,col,r*.05);for(let i=0;i<12;i++){const A=i*Math.PI/6;line(c,[[x+Math.sin(A)*r*.8,y-Math.cos(A)*r*.8],[x+Math.sin(A)*r*.9,y-Math.cos(A)*r*.9]],col,r*.03,.7)}
 const A=turn*2*Math.PI;c.save();c.fillStyle=rgba(col,.16);c.beginPath();c.moveTo(x,y);c.arc(x,y,r*.76,-Math.PI/2,-Math.PI/2+(A%(2*Math.PI)));c.fill();c.restore();line(c,[[x,y],[x+Math.sin(A)*r*.74,y-Math.cos(A)*r*.74]],'#fff',r*.055);dot(c,x,y,r*.06,col,1,3);c.restore()}
const mix=(a,b,k)=>{const p=parseInt(a.slice(1),16),q=parseInt(b.slice(1),16);return'#'+[16,8,0].map(s=>Math.round(lerp(p>>s&255,q>>s&255,k)).toString(16).padStart(2,'0')).join('')};
// --- people (age = years since the goodbye; it grows Ben's beard and Ada's hair): 1000x1000 box, head centre (500,420)
export function bust(c,who,cx,cy,S,o={}){
 const{age=0,smile=1,flip=1,blink=0,look=0}=o,A=who=='ada',old=cl(age/10),hl=A?age*17:0,k=S/1000;c.save();c.translate(cx,cy);c.scale(k*flip,k);c.translate(-500,-500);
 const skin='#d99a6c',skD='#9c5d3d',hair=A?'#4a2419':'#33201a',hairL=A?'#7c4029':'#573a2c',top=A?'#c9702a':'#2f659f',topD=A?'#7a3d14':'#173a63';
 const lg=(x0,y0,x1,y1,a,b)=>{const g=c.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,a);g.addColorStop(1,b);return g};
 const path=(f,st)=>{c.beginPath();f();c.fillStyle=st;c.fill()};
 if(A){path(()=>{c.moveTo(330,330);c.bezierCurveTo(230,470,270,640,250-hl*.12,760+hl);c.bezierCurveTo(330,830+hl,430,800+hl*.4,500,790);c.bezierCurveTo(580,800+hl*.4,680,830+hl,750+hl*.12,760+hl);c.bezierCurveTo(730,640,770,470,670,330)},lg(0,300,0,820,hair,'#2a130d'))}
 path(()=>{c.moveTo(120,1000);c.bezierCurveTo(130,820,250,780,400,745);c.lineTo(600,745);c.bezierCurveTo(750,780,870,820,880,1000)},lg(200,740,800,1000,top,topD));
 path(()=>{c.moveTo(425,600);c.lineTo(420,735);c.bezierCurveTo(450,800,550,800,580,735);c.lineTo(575,600)},lg(0,600,0,790,skD,skin));
 path(()=>{c.moveTo(385,735);c.bezierCurveTo(430,835,570,835,615,735);c.lineTo(640,755);c.bezierCurveTo(580,880,420,880,360,755)},A?'#e58b3c':'#4682bf');
 if(!A)for(const x of[322,678])path(()=>c.ellipse(x,440,28,46,0,0,7),skD);
 path(()=>{c.moveTo(325,400);c.bezierCurveTo(320,220,680,220,675,400);c.bezierCurveTo(680,540,610,665,500,668);c.bezierCurveTo(390,665,320,540,325,400)},lg(330,300,690,640,'#e9b083',skin));
 path(()=>{c.moveTo(675,400);c.bezierCurveTo(680,540,610,665,500,668);c.bezierCurveTo(590,620,630,520,640,330)},'rgba(120,55,30,.28)');
 for(const x of[395,605]){const g=c.createRadialGradient(x,520,0,x,520,60);g.addColorStop(0,'rgba(225,95,70,.35)');g.addColorStop(1,'rgba(225,95,70,0)');c.fillStyle=g;c.fillRect(x-60,460,120,120)}
 if(old&&!A)path(()=>{c.moveTo(326,440);c.bezierCurveTo(330,570,390,692,500,694);c.bezierCurveTo(610,692,670,570,674,440);c.bezierCurveTo(655,520,625,548,580,540);c.bezierCurveTo(540,522,460,522,420,540);c.bezierCurveTo(375,548,345,520,326,440)},`rgba(62,40,30,${.93*old**.75})`);
 if(A){path(()=>{c.moveTo(500,232);c.bezierCurveTo(330,200,280,340,300,520);c.bezierCurveTo(335,470,350,400,420,345);c.bezierCurveTo(500,320,570,318,588,304);c.bezierCurveTo(640,370,670,430,700,520);c.bezierCurveTo(730,330,670,190,500,232)},lg(300,200,700,520,hairL,hair))}
 else path(()=>{c.moveTo(318,420);c.bezierCurveTo(290,250,380,175,520,185);c.bezierCurveTo(660,180,715,290,684,420);c.bezierCurveTo(668,370,655,335,620,318);c.bezierCurveTo(530,345,430,330,385,305);c.bezierCurveTo(350,340,335,370,318,420)},lg(300,180,700,420,mix('#573a2c','#6a5348',old),hair));
 c.strokeStyle='#2b1712';c.lineCap='round';
 for(const x of[425,575]){c.lineWidth=11;c.beginPath();c.moveTo(x-34,392);c.quadraticCurveTo(x,374-6*smile,x+34,392);c.stroke();
  if(blink>.5){c.lineWidth=9;c.beginPath();c.moveTo(x-22,440);c.quadraticCurveTo(x,454,x+22,440);c.stroke()}else{path(()=>c.ellipse(x+look*8,438,14,18,0,0,7),'#23140f');path(()=>c.arc(x+look*8+5,431,5,0,7),'#fff')}}
 c.lineWidth=7;c.strokeStyle='rgba(130,65,40,.7)';c.beginPath();c.moveTo(503,460);c.quadraticCurveTo(524,508,492,510);c.stroke();
 c.lineWidth=10;c.strokeStyle=A?'#8a3a2c':mix('#8a3a2c','#d98672',old);c.beginPath();c.moveTo(450,574);c.quadraticCurveTo(500,574+38*smile,550,574);c.stroke();
 if(old>0){c.lineWidth=4;c.strokeStyle=`rgba(110,60,40,${.55*old})`;for(const s of[-1,1]){c.beginPath();c.moveTo(500+s*118,430);c.lineTo(500+s*138,422);c.moveTo(500+s*118,442);c.lineTo(500+s*139,444);c.stroke()}}
 c.restore()}
