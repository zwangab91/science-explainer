import * as T from 'three';import * as U from './u.js';import {ss,win,lerp,lin,clamp} from './u.js';const V=U.V;
export function protonScene(X){const {L}=X,t0=L[21].t0-.3,a=L[21].t0;const scene=new T.Scene(),cam=new T.PerspectiveCamera();const un={t:{value:0},g:{value:0},z:{value:1},C:{value:new T.Vector2(0,0)},q:{value:[V(0,0,0),V(0,0,0),V(0,0,0)]}};
  scene.add(U.full(`uniform float t,g,z;uniform vec2 C;uniform vec3 q[3];float seg(vec3 x,vec3 a,vec3 b){vec3 d=b-a,e=x-a;float h=clamp(dot(e,d)/dot(d,d),0.,1.);return length(e-d*h);}
   void main(){vec2 s=(p-C)*z;vec3 c=vec3(.007,.008,.018)+vec3(.02,.025,.06)*exp(-dot(p,p)*.6);float rr=dot(s,s);const float R=.82;
    if(rr<R*R*1.25){float zz=sqrt(max(0.,R*R*1.25-rr));vec3 m=(q[0]+q[1]+q[2])/3.;float dz=2.*zz/22.;float jt=h3(vec3(p*913.,1.))*dz;for(int i=0;i<22;i++){vec3 x=vec3(s,zz-jt-float(i)*dz);float r=length(x)/R;float ed=1.-smoothstep(.80,1.08,r);if(ed<=0.)continue;
       vec3 y=x*4.2+vec3(0.,0.,t*.9)+1.3*vec3(n3(x*3.+t*.7),n3(x*3.+5.-t*.6),n3(x*3.+9.));float f=n3(y)*.6+n3(y*2.3-t*1.3)*.4;f=smoothstep(.52,.80,f);
       float tb=min(seg(x,m,q[0]),min(seg(x,m,q[1]),seg(x,m,q[2])));float tu=exp(-tb*tb*170.)*(.65+.7*n3(x*14.-t*3.));
       c+=dz*ed*(vec3(1.,.42,.10)*f*1.7*(.5+.8*g)+vec3(1.,.72,.34)*tu*3.4);
       c+=dz*ed*(vec3(1.,.10,.06)*exp(-dot(x-q[0],x-q[0])*300.)+vec3(.08,.9,.2)*exp(-dot(x-q[1],x-q[1])*300.)+vec3(.10,.25,1.)*exp(-dot(x-q[2],x-q[2])*300.))*95.;}
      float rim=smoothstep(.75,1.,sqrt(rr)/R)*(1.-smoothstep(1.,1.08,sqrt(rr)/R));c+=vec3(.45,.55,1.)*rim*.16;}
    gl_FragColor=vec4(c,1.);}`,un));
  const pos=(i,t)=>{const w=5.4,h=i*2.094;return V(.40*Math.sin(w*t*.83+h)+.10*Math.sin(w*t*1.9+h*2),.40*Math.sin(w*t*.71+h*1.7+1)+.10*Math.cos(w*t*2.1+h),.36*Math.cos(w*t*.77+h*1.3))};
  return{scene,cam,env:0,exp:.8,bloom:[.18,.6,.95],upd(t){const u=t-t0;un.t.value=t*.8;const Q=[0,1,2].map(i=>pos(i,t*.62)),m=Q[0].clone().add(Q[1]).add(Q[2]).divideScalar(3);Q.forEach((v,i)=>un.q.value[i].copy(v.sub(m).multiplyScalar(.92)));un.z.value=lerp(2.6,1.02,ss(-.2,1.8,u));un.C.value.set(lerp(0,-.72,ss(a-.2,a+1.2,t)),0);un.g.value=ss(a+3.4,a+4.6,t)},
  hud(G,t){const T_=X.txt;T_(G,'inside a proton (artist’s impression)',550,1030,28,{a:ss(a-.3,a+.3,t)*.9,c:U.DIM});const b1=ss(a+.2,a+.8,t),b2=ss(a+1.5,a+2.2,t),x=1150,y=300,h=470;G.save();G.globalAlpha=b1;G.strokeStyle='rgba(246,239,228,.35)';G.lineWidth=2;G.strokeRect(x,y,90,h);G.fillStyle='#e9f0ff';G.fillRect(x,y+h-h*.01,90,h*.01);G.globalAlpha=b2;G.fillStyle=U.AMB;const e=ss(a+1.4,a+2.8,t);G.fillRect(x,y+h-h*.01-(h*.99)*e,90,h*.99*e);G.restore();
    T_(G,'1%  the quarks’ own mass',x+125,y+h+6,38,{al:'left',a:b1,w:500});T_(G,'99%',x+125,y+190,92,{al:'left',a:b2,f:'Fr',c:U.AMB});T_(G,'energy',x+125,y+250,44,{al:'left',a:b2,w:500,c:U.AMB});}}}
