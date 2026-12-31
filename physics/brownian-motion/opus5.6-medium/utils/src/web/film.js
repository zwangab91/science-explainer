import {smooth,lin,mix,win} from './gl.js';import {Ball} from './ball.js';
export async function film(c){const {THREE,X,W,H,K,R,cam,TL}=c;const T0=TL.d1,T1=TL.d3;window.NV=8;const B=await Ball(R,T0-.5,T1+.5);window.SHOTS=[[T0,T1]];
 const cn=R.domElement;let sx=null;
 const pr=(x,y,z)=>{const v=new THREE.Vector3(x,y,z).project(cam);return[(v.x*.5+.5)*1920,(.5-v.y*.5)*1080]};
 function arrow(a,b,col,w,al){const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy);if(l<8||al<=0)return;const u=[dx/l,dy/l],h=Math.min(l*.55,w*3.4);X.globalAlpha=al;X.strokeStyle=X.fillStyle=col;X.lineWidth=w;X.lineCap='round';X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=10;X.beginPath();X.moveTo(...a);X.lineTo(b[0]-u[0]*h*.8,b[1]-u[1]*h*.8);X.stroke();X.beginPath();X.moveTo(...b);X.lineTo(b[0]-u[0]*h-u[1]*h*.55,b[1]-u[1]*h+u[0]*h*.55);X.lineTo(b[0]-u[0]*h+u[1]*h*.55,b[1]-u[1]*h-u[0]*h*.55);X.fill();X.globalAlpha=1;X.shadowBlur=0}
 return t=>{const q=B.at(t);const e=smooth(TL.close-.4,TL.crowd+.9,t),o=smooth(TL.crowd,T1+2,t);const e2=smooth(TL.push-1.6,TL.push+.8,t),h=mix(52,8.2,Math.pow(e,.55))+e2*8.6,az=mix(.0,.75,e)+.6*o,rad=mix(.6,15.5,smooth(.25,1,e))-3.6*e2;
  cam.fov=34;cam.near=.3;cam.far=400;cam.updateProjectionMatrix();const fx=q.x*.55*e,fz=q.z*.55*e;cam.position.set(fx+Math.sin(az)*rad,h,fz+Math.cos(az)*rad);cam.up.set(0,1,0);cam.lookAt(fx,mix(0,1.6,e),fz);cam.updateMatrixWorld();
  B.draw(t,smooth(.18,.80,e));c.ren(B.scene,{ex:1.0,bloom:mix(.42,.2,e),thr:.8,rad:.6,vg:.9});X.globalAlpha=1;X.drawImage(cn,0,0,W,H);X.setTransform(K,0,0,K,0,0);
  const a=smooth(TL.push-.2,TL.push+.6,t)*(1-smooth(T1-.5,T1-.1,t));
  if(a>0){for(const p of B.people(t)){if(p[4]<.12)continue;const dx=q.x-p[0],dz=q.z-p[1],d=Math.hypot(dx,dz),l=.55*p[4],y=2.1;const s=2.05;arrow(pr(q.x-dx/d*(s+1.05+l),y+.9,q.z-dz/d*(s+1.05+l)),pr(q.x-dx/d*(s+1.05),y+.9,q.z-dz/d*(s+1.05)),'rgb(140,205,255)',5,a*.9)}
   const n=smooth(TL.net-.1,TL.net+.6,t)*a;const g=.62;arrow(pr(q.x,6.05,q.z),pr(q.x+q.fx*g,6.05,q.z+q.fz*g),'rgb(255,120,40)',15,n)}
  const f=1-smooth(T0-.05,T0+.5,t)+smooth(T1-.45,T1-.05,t);if(f>0){X.globalAlpha=Math.min(1,f);X.fillStyle='#000';X.fillRect(0,0,1920,1080);X.globalAlpha=1}
  X.setTransform(1,0,0,1,0,0)}}
