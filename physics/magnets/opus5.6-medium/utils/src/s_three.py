from gfx import *
from scipy.ndimage import gaussian_filter
from skimage.measure import marching_cubes
s=np.load('sim/d3.npy').astype('f4');n=84;s=-s[20:20+n,20:20+n,20:20+n]
import os
if not os.path.exists('sim/mesh.npz'):
    g=gaussian_filter(s,1.15,mode='nearest');z=(np.arange(n)-(n-1)/2)/((n-1)/2);rr=np.sqrt(z[:,None,None]**2+z[None,:,None]**2+z[None,None,:]**2);g=np.minimum(g-.03,(.97-rr)*18);print((g>0).sum()/(rr<.97).sum());g=np.pad(g,1,constant_values=-1.)
    v,f,nn,_=marching_cubes(g,0.0);v=(v-1-(n-1)/2)/((n-1)/2)*4.
    # orient normals outwards (towards lower g)
    np.savez('sim/mesh.npz',v=v.astype('f4'),f=f.astype('i4'),n=nn.astype('f4'));print(len(v),len(f))
M=np.load('sim/mesh.npz')
_m=Prog('''void main(){vec3 V=normalize(eye-wp),N=normalize(wn);if(dot(N,V)<0.)N=-N;float w=smoothstep(-.25,.25,e.x*9.6-4.8-lp.z+.35*sin(lp.x*1.7+lp.y*1.3));
 float dep=clamp(length(lp)/5.,0.,1.);float ao=.25+.75*pow(dep,1.6);
 vec3 g=pbr(N,V,vec3(1.,.46,.075),.75,.30,ao)+vec3(1.,.46,.075)*.05*ao;
 float fr=.03+.97*pow(1.-max(dot(N,V),0.),4.);vec3 R=refract(-V,N,.75);vec3 w0=env(reflect(-V,N),.06)*fr*1.6+env(R,.25)*vec3(.45,.8,1.)*1.2*ao+vec3(.006,.05,.11)*ao+pbr(N,V,vec3(.03,.12,.20),0.,.12,ao)*.5;
 vec3 q=mix(g,w0,w);float ed=exp(-pow((e.x*9.6-4.8-lp.z+.35*sin(lp.x*1.7+lp.y*1.3))*7.,2.))*step(.001,e.x)*step(e.x,.999);q+=vec3(.6,.85,1.)*ed*.8;q*=e.z;F=fin(q);}''')
_v=Prog('''void main(){vec3 V=normalize(eye-wp);F=fin(c.rgb*e.x);}''')
me=Inst(_m,M['v'],M['n'],M['f'],1);rng=np.random.default_rng(3)
# vapour specks: points placed in the 'down' phase
idx=np.argwhere(gaussian_filter(s,1.)<-.35);idx=idx[np.linalg.norm(idx-(n-1)/2,axis=1)<(n-1)/2*.95];idx=idx[rng.choice(len(idx),2600,replace=False)];VP_=(idx-(n-1)/2)/((n-1)/2)*4.
sp=Inst(_v,*ball(.022,5),2600);sp.cast=False;ov=Ov()
def frame(t):
    a=.6+.13*(t-183);d=20-3.6*smooth((t-183)/7)+0*t;el=.36
    eye=np.array((d*math.sin(a)*math.cos(el),-d*math.cos(a)*math.cos(el),d*math.sin(el)));al=smooth((t-183.0)/1.2)
    w=smooth((t-188.6)/2.6);k=1+(1-al)*.25
    # keep composition: shift right in u3
    sh=.33*smooth((t-188.2)/1.2)*(1-0*t)+.67*smooth((t-199.9)/1.2);rt=np.array((math.cos(a),math.sin(a),0));tg=rt*3.3*sh+np.array((0,0,-.1));eye=eye+rt*3.3*sh
    me.set((0,0,0,1),[(0,0,0)],(1,1,1,1),[(w,0,1,k)])
    jt=.05*np.sin(t*2+VP_[:,[1,2,0]]*3);cv=BLUE*(1-w)*2.2+np.array((.55,.75,.95))*.55*w
    sp.set((0,0,0,1),VP_+jt,(*cv,1),np.tile((1.,1,1,1),(len(VP_),1)))
    P=scene([me,sp],eye,tg,34,shc=(0,0,0),shr=7,fogd=.045,fog0=d-4,t=t);ov.clear()
    f=win(t,188.4,191.8,.4)
    f1=win(t,189.0,199.4,.5);f2=win(t,190.2,199.4,.5)
    ov.dot(1460,330,13,(.55,.86,1.),f1);ov.text(1490,345,'liquid',46,UIW,f1,0)
    ov.dot(1452,410,6,(.7,.8,1.),f2);ov.dot(1468,398,4,(.7,.8,1.),f2);ov.text(1490,425,'vapor',46,UIW,f2,0)
    f=win(t,193.2,199.6,.5)
    ov.text(1450,560,'374 °C',64,UIG,f,0);ov.text(1450,622,'218 atmospheres',36,UIW,f,0)
    f=win(t,200.6,207.0,.5)
    if f>0:
        x=1110;ov.text(x,330,'How fast the difference fades at the edge',34,UID,f,0)
        for y,nm,c,t0 in((450,"one-axis magnets",UIG,201.2),(560,"water",(.55,.86,1.),201.7)):
            g=f*smooth((t-t0)/.5);ov.text(x,y,nm,50,c,g,0);ov.text(x+430,y,'≈0.326',64,UIW,g,0,face='JetBrains Mono')
        ov.text(x,650,'Iron’s atoms can point any way, not just up or',28,UID,f*smooth((t-202.3)/.5),0);ov.text(x,688,'down. That gives a sister pattern, ≈0.37.',28,UID,f*smooth((t-202.3)/.5),0)
    return post(focus=d-2,dof=10,maxr=8,bloom=.05,expo=.85,ov=ov.done(),seed=int(t*24))
