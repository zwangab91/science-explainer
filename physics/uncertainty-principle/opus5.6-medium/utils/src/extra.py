from eng import *
NO='''float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float r=0.;for(int k=0;k<8;k++){vec3 o_=vec3(k&1,(k>>1)&1,k>>2);vec3 w=mix(1.-f,f,o_);r+=w.x*w.y*w.z*h3(i+o_);}return r;}
'''
ball=Pass(NO+'''uniform vec2 c;uniform float r,rot,wt;void main(){vec2 q=(gl_FragCoord.xy-c)/r;float d=length(q);o=vec4(0);if(d>1.25)return;
float hz=ns(vec3(normalize(q+1e-4)*34.,3.))*.6+ns(vec3(normalize(q+1e-4)*90.,7.))*.4;float edge=smoothstep(1.+.045*hz,.985,d);if(edge<=0.)return;
vec3 n=vec3(q,sqrt(max(1.-d*d,0.)));n=normalize(n);float cr=cos(rot),sr=sin(rot);mat3 A=mat3(cr,0,sr,0,1,0,-sr,0,cr);float ct=cos(.55),st=sin(.55);mat3 B=mat3(1,0,0,0,ct,-st,0,st,ct);vec3 m=B*(A*n);
float dm=9.;vec3 pv=normalize(vec3(1.,0.,0.));for(int i=1;i<=60;i++){float t=6.28318*float(i)/60.;vec3 s=normalize(vec3(.75*cos(t)+.25*cos(3.*t),.75*sin(t)-.25*sin(3.*t),.866*sin(2.*t)));vec3 e=s-pv,f_=m-pv;dm=min(dm,length(f_-e*clamp(dot(f_,e)/dot(e,e),0.,1.)));pv=s;}
float sm=smoothstep(.075,.045,dm);float f=ns(m*28.)*.5+ns(m*70.)*.35+ns(m*150.)*.3;vec3 g=vec3(ns(m*60.+5.),ns(m*60.+15.),ns(m*60.+25.))-.5;vec3 nn=normalize(n+g*.55*(1.-sm));
vec3 al=mix(vec3(.50,.66,.045)*(.55+.75*f),vec3(.72,.74,.70)*(.9+.1*f),sm);
vec3 l1=normalize(vec3(-.6,.65,.55)),l2=normalize(vec3(.9,.1,-.35));float k=max(dot(nn,l1)*.85+.15,0.);vec3 col=al*(k*1.05*vec3(1,.97,.9)+vec3(.02,.03,.05));col*=1.-.45*smoothstep(.12,.07,dm)*(1.-sm);
col+=vec3(.12,.22,.40)*pow(max(dot(nn,l2),0.),1.5)*.9*(.4+f);col+=al*pow(1.-n.z,3.)*.35;o=vec4(col*edge*wt,edge);}''')
hair=Pass(NO+'''uniform float yc,r,wt,x0;void main(){float y=(gl_FragCoord.y-yc)/r;float x=(gl_FragCoord.x+x0)/r;float e=.012*sin(x*5.+2.*ns(vec3(x*2.,1,1)));y+=e;o=vec4(0);if(abs(y)>1.01)return;float a=asin(clamp(y,-1.,1.));
float s=x*3.2+.55*ns(vec3(x*2.4,a*2.6,2.))+.25*ns(vec3(x*7.,a*7.,5.));float c=fract(s);float st=ns(vec3(floor(s)*3.1,a*9.,1.));vec3 n=normalize(vec3(.35*(c-.5)+.25*(ns(vec3(x*30.,a*8.,2.))-.5),sin(a),cos(a)));
float dk=smoothstep(.0,.10,c);vec3 al=mix(vec3(.045,.02,.011),vec3(.13,.062,.032),.35+.5*st)*(.35+.65*dk);vec3 l=normalize(vec3(-.35,.8,.6));float k=max(dot(n,l),0.);float sp=pow(max(dot(n,normalize(l+vec3(0,0,1))),0.),40.);
vec3 col=al*(k*1.5+.05)+vec3(1.,.8,.6)*sp*.35*dk+vec3(.2,.35,.6)*pow(1.-cos(a),2.5)*.35;float ed=smoothstep(1.01,.985,abs(y));o=vec4(col*ed*wt,ed);}''')
radial=Pass('uniform sampler2D s;uniform vec2 c;uniform float sc,wt;uniform vec3 col;void main(){float b=length(gl_FragCoord.xy-c)/sc;float v=texture(s,vec2(b/14.,.5)).r*step(b,13.9);o=vec4(mix(col,vec3(.75,.95,1.),clamp(v*.35,0.,1.))*v*wt,0);}')
fan=Pass('uniform float x0,yc,s0,L,wt,xe;uniform vec3 col;void main(){float x=gl_FragCoord.x-x0;float s=s0*sqrt(1.+(x/L)*(x/L));float y=(gl_FragCoord.y-yc)/s;o=vec4(col*exp(-.5*y*y)*pow(s0/s,.55)*wt*smoothstep(-6.,30.,x)*smoothstep(xe-x0+6.,xe-x0-60.,x),0);}')
D=np.load('cache/atom.npz');S1=2*0;b_=D['b'];S=D['S'];r_=np.linspace(0,40,1600)
S1=2*np.exp(-2*np.sqrt(b_[:,None]**2+r_**2)).sum(1)*(r_[1])/np.pi
rt_=ctx.texture((420,1),1,dtype='f4');rt_.filter=(moderngl.LINEAR,)*2;rt_.repeat_x=False
def atom(p,cx,cy,sc,w):
    rt_.write(((np.maximum(p,0)/S1[0])**.6).astype('f4').tobytes());radial(fb,s=rt_,c=(cx,H-cy),sc=sc,wt=float(w),col=CY*.75)
def squeezed(s): return s*s*np.interp(b_*s,b_,S1,right=0)
Q=np.load('cache/c70.npz');cq=Q['q']-Q['q'].mean(0);cE=Q['E']
def c70(x,y,r,rot,w,a=1.):
    c,s=np.cos(rot),np.sin(rot);R=np.array([[c,0,s],[0,1,0],[-s,0,c]])@np.array([[.94,-.34,0],[.34,.94,0],[0,0,1]])@np.array([[0,0,1],[0,1,0],[1,0,0]]);p=cq@R.T/4.6
    xy=np.stack([x+p[:,0]*r,y-p[:,1]*r],1);z=p[:,2];m=(z[cE[:,0]]+z[cE[:,1]])/2;it=[(zz,0,i) for i,zz in enumerate(m)]+[(zz+.02,1,i) for i,zz in enumerate(z)]
    # batch by depth slabs (painter's order)
    it.sort();N=14
    for q_ in np.array_split(np.arange(len(it)),N):
        b=[it[i][2] for i in q_ if it[i][1]==0];d=[it[i][2] for i in q_ if it[i][1]==1]
        sh=lambda zz:(.22+.78*(zz+1)/2)[:,None]*w
        if b: e=cE[b];seg=np.stack([xy[e[:,0]],xy[e[:,1]]],1);g=seg[:,:1]+(seg[:,1:]-seg[:,:1])*np.linspace(0,1,3)[None,:,None];cc=sh(m[b])[:,:,None]*np.array([.22,.42,.60]);line(g,np.broadcast_to(cc,(len(b),3,3)),r*.034,1.)
        if d:
            rr=r*.085;dots(xy[d],rr,sh(z[d])*np.array([.10,.24,.36]),3,1.);dots(xy[d]+[-rr*.22,-rr*.25],rr*.85,sh(z[d])*np.array([.35,.75,1.])*.9,2)
