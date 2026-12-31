from fix_ import sub
sub('nbr.py',[("    img=.55*img+.7*cv2","    img[:2]=img[2];img[-3:]=img[-4];img[:,:2]=img[:,2:3];img[:,-3:]=img[:,-4:-3]\n    img=.55*img+.7*cv2")])
body="""vec3 q=vec3(p*sc+float(i)*7.3,float(i)*3.+time*.05);vec2 wv=vec2(n3(q*1.3+11.),n3(q*1.3+23.))-.5;s+=a*f3(q+vec3(wv*.9,0.));w+=a;}s/=w;"""
sub('web0/s_gas.js',[
("k:{value:1},z:{value:1}};","k:{value:1},z:{value:1},gz:{value:0},time:{value:0},m:{value:0}};"),
("uniform sampler2D t;uniform float k,z;void main(){vec3 c=texture2D(t,(u-.5)/z+.5).rgb;c=pow(c,vec3(2.2));gl_FragColor=vec4(c*k,1.);}'",
 "uniform sampler2D t;uniform float k,z,gz,time,m;'+noise3+' void main(){vec3 c=texture2D(t,(u-.5)/z+.5).rgb;c=pow(c,vec3(2.2));if(m>0.){vec2 p=(u-.5)*vec2(1.7778,1.);float s=0.,w=0.;for(int i=0;i<5;i++){float l=fract(gz+float(i)/5.);float sc=mix(.9,5.2,l*l);float a=sin(l*3.14159);a*=a;"+body+"c*=mix(1.,exp((s-.47)*4.41)*(1.-.35*dot(p,p)),m);}gl_FragColor=vec4(c*k,1.);}'"),
("show('rew',1.35);","G.u.gz.value=(-(t-g0)*.05*+400)%1;G.u.time.value=t;G.u.m.value=ss(L[11].t0+1.2,L[11].t0+3.2,t);show('rew',1.35);G.u.m.value=0;"),
("G.f.b.value=.020*am*ss(0,1.6,u)","G.f.b.value=GB*am"),
("const G={};const P={};","const G={};const P={};const GB=.020;"),
])
