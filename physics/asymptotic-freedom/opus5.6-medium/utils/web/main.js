import {pipeline,ss,V} from './lib.js';import {scenes,DUR} from './scenes.js';
const gl=document.createElement('canvas');gl.width=1920;gl.height=1080;const P=pipeline(gl);const out=document.createElement('canvas');out.width=1920;out.height=1080;document.body.appendChild(out);const x=out.getContext('2d');
window.DUR=DUR;window.ready=(async()=>{for(const w of[300,400,500])await document.fonts.load(`${w} 40px Jost`);return DUR})();
window.renderAt=(t,q=.95)=>{const act=scenes.filter(s=>t>=s.a&&t<s.b);const list=[];const fog=V();let ex=0,fl=0,ks=0;
 for(const s of act.slice(0,2)){s.o??=s.mk();s.k=ss(s.a,s.a+s.f,t)*(1-ss(s.b-s.f,s.b,t));if(s.a<0)s.k=ss(-3.2,-2.3,t)*(1-ss(s.b-s.f,s.b,t));const r=s.o.up(t)||{};s.o.camera.updateMatrixWorld();ex=r.ex??1;fl+=r.fl??0;const F=s.o.fog||[.018,.022,.055];fog.add(V(...F).multiplyScalar(s.k*(r.ex??1)));list.push({scene:s.o.scene,camera:s.o.camera,k:s.k*(r.ex??1)})}
 P.draw(list,{ex:1,fl,t,fog});x.globalAlpha=1;x.drawImage(gl,0,0);for(const s of act)s.o.d2&&s.o.d2(x,t);return out.toDataURL('image/jpeg',q)};
