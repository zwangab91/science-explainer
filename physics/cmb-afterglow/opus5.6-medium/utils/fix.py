import re
def sub(fn,prs):
    s=open(fn).read()
    for a,b in prs:
        assert s.count(a)==1,(fn,a,s.count(a));s=s.replace(a,b)
    open(fn,'w').write(s)
sub('nbr.py',[
("tb=TL[10]['t0']+3.9;te=t1-.3\n        if t>tb:x=(t-tb)/(te-tb);la=np.log(.031)*(min(x,1)**1.35)",
 "tb=TL[10]['t0']+3.9;tm=TL[11]['t0']+1.85\n        if t>tb:x=(t-tb)/(tm-tb);la=-3.0*min(x,1)**1.3-(3.9/(tm-tb)*1.07*(1-np.exp(-(t-tm)/1.07)) if t>tm else 0)"),
("    a=np.clip(a,.03,1);j=","    ar=a;a=np.clip(a,.03,1);j="),
("fd=ss(.031,.05,a) if mode=='rew'","fd=.35+.65*ss(.030,.055,ar) if mode=='rew'"),
("    if gA>0:\n","    gb=ss(birth*.85,birth*1.15,ar)\n    if gb.max()>0:\n        o=gb>0;blue=ss(.6,.15,a);Cc=C*(1-blue)+np.array([.62,.76,1.05])*blue;Sz=S*(.55+.45*min(1,a/.4))\n"),
("P=X[j][sel].astype('i4');dq=(X[j+1][sel].astype","P=X[j][sel].astype('i4');dq=(X[j+1][sel].astype"),
("gal(P.astype('f8'),S,C,Ax,R,s,foc,W,H,near,far,gl,-hi,hi,off,gA*1.25)","gal(P[o].astype('f8'),Sz[o],Cc[o]*gb[o][:,None],Ax[o],gb[o],R,s,foc,W,H,near,far,gl,-hi,hi,off,1.25)"),
("def gal(P,S,C,Ax,R,","def gal(P,S,C,Ax,G,R,"),
("img[jv,ju,0]+=e*(g*C[i,0]+core*1.0);img[jv,ju,1]+=e*(g*C[i,1]+core*.80);img[jv,ju,2]+=e*(g*C[i,2]+core*.55)","img[jv,ju,0]+=e*(g*C[i,0]+G[i]*core*1.0);img[jv,ju,1]+=e*(g*C[i,1]+G[i]*core*.80);img[jv,ju,2]+=e*(g*C[i,2]+G[i]*core*.55)"),
("def rot(yaw,pit):","# first light: the densest places switch on first, from about 200 million years (confirmed galaxies: 280 Myr, Naidu et al. 2025)\nje=int(np.argmin(abs(sv-.2)));rk=np.argsort(np.argsort(-(Dn[je][sel].astype('f4')+rng2.normal(0,.12,NG))))/NG;birth=.06*(.30/.06)**(rk**.6)\ndef rot(yaw,pit):"),
("rg=np.random.default_rng(4)\n","rg=np.random.default_rng(4);rng2=np.random.default_rng(9)\n"),
])
sub('web0/s_gas.js',[
("tb=L[10].t0+3.9,te=t1-.3;","tb=L[10].t0+3.9,tm=L[11].t0+1.85;"),
("if(t>tb)la=Math.log(.031)*Math.pow(Math.min(1,(t-tb)/(te-tb)),1.35);","if(t>tb)la=-3*Math.pow(Math.min(1,(t-tb)/(tm-tb)),1.3)-(t>tm?3.9/(tm-tb)*1.07*(1-Math.exp(-(t-tm)/1.07)):0);"),
("age(Math.max(a,.031))","age(a)"),
("[[g0,85],[l+.2,130]","[[g0,T0/rewA(L,g0)],[l+.2,175]"),
])
sub('web0/s_data.js',[
("a1=L[24].t0+5.2","a1=L[24].t0+3.5"),
("const nm=600*st;","const pk=980*st,nm=600*st;"),
("const nmT=nm<1000?Math.round(nm/10)*10+' nanometers':nm<1e6*.1?(nm/1000).toFixed(nm<1e4?1:0)+' micrometers':(nm/1e6).toFixed(2)+' millimeters';const nmN=nm<750?'orange light':nm<1.6e5?'infrared':'microwaves';",
 "const nmT=pk<1e5?(pk/1000).toFixed(pk<1e4?2:0)+' micrometers':(pk/1e6).toFixed(2)+' millimeters';const nmN=nm<750?'orange glow':pk<.995e6?'infrared':'microwaves';"),
("'wavelength '+nmT","'strongest wavelength '+nmT"),
("'predicted: a glow at −270 °C'","'the curve for a glow at −270 °C'"),
])
sub('audio.py',[("a1=T(24)+5.2","a1=T(24)+3.5")])
