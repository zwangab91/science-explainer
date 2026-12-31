export const NO=`float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.7;a*=.5;}return s;}
float smin0(float a){return max(a,0.);}`;
// corona seen around the Sun. p in solar radii.
export const COR=`vec3 cor(vec2 p){float r=length(p);if(r<.97)return vec3(0.);vec2 d=p/r;float lr=log(r);
 vec2 dd=mat2(cos(lr*.12),sin(lr*.12),-sin(lr*.12),cos(lr*.12))*d;
 float big=fb(dd*1.5+vec2(11.3,4.1)),med=fb(dd*4.2+vec2(2.,9.)+lr*.5),fine=fb(dd*15.+vec2(lr*1.6,5.)),hair=n(dd*64.+vec2(lr*2.5,3.));
 float st=smoothstep(.30,.62,big);
 float fall=mix(4.6,2.7,st*.6+med*.5);
 float g=pow(1./r,fall)*(.62+.42*med+.18*st);
 g*=.74+.40*fine+.14*hair*smoothstep(3.,1.05,r);
 // helmet-shaped inner loops
 g+=.22*exp(-pow((r-1.28-.16*med)/.16,2.))*st;
 vec3 c=vec3(1.,.975,.94)*g*1.75;c+=vec3(1.,.96,.92)*exp(-(r-1.)*8.)*1.0;
 // chromosphere and prominences
 float a=atan(p.y,p.x);c+=vec3(2.6,.35,.55)*exp(-abs(r-1.)*90.)*.9;
 float w=a-.78;float ar=length(vec2(w*1.,(r-1.02)*1.15));float arch=exp(-pow((ar-.17)/.032,2.))*step(1.,r)*(.5+1.*fb(p*17.));float fil=smoothstep(.42,.7,fb(vec2(w*22.,r*15.)))*exp(-pow(w/.13,2.))*smoothstep(1.24,1.08,r);
 c+=vec3(3.2,.42,.62)*(arch*1.3+fil*.6);
 float w2=a+2.5;c+=vec3(3.,.4,.6)*exp(-pow(w2/.05,2.))*smoothstep(1.12,1.04,r)*fb(p*22.)*1.4;
 return c;}`;
