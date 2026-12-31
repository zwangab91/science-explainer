import numpy as np
SY="H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og".split()
Z={s:i+1 for i,s in enumerate(SY)}
BB,MS,AG,WD,FA,CR=range(6)
COL=np.array([[.10,.36,1.],[1.,.13,.05],[.04,.80,.36],[.66,.74,.92],[1.,.45,.03],[.60,.14,1.]])
def pos(z): # col,row
    if z==1:return 0,0
    if z==2:return 17,0
    for r,(a,n) in enumerate([(3,8),(11,8)]):
        if a<=z<a+n:k=z-a;return (k if k<2 else k+10),r+1
    for r,a in((3,19),(4,37)):
        if a<=z<a+18:return z-a,r
    for r,a in((5,55),(6,87)):
        if a<=z<a+32:
            k=z-a
            if k<2:return k,r
            if k<17:return k,r+2
            return k-14,r
FR=np.zeros((119,6))
def S(s,**k):
    for a,b in k.items():FR[Z[s],globals()[a]]=b
S('H',BB=1);S('He',BB=.9,MS=.05,AG=.05);S('Li',BB=.25,CR=.2,AG=.55);S('Be',CR=1);S('B',CR=1)
S('C',MS=.51,AG=.49);S('N',MS=.26,AG=.74);S('F',MS=.49,AG=.51)
for s in "O Ne Na Mg Al P Cl K Sc Ti V Co Cu Zn Ga Ge".split():S(s,MS=1)
for s,w in dict(Si=.22,S=.29,Ar=.34,Ca=.39,Cr=.6,Mn=.6,Fe=.6,Ni=.6).items():S(s,WD=w,MS=1-w)
PR="""As .581 .419;Se .379 .612;Br .265 .735;Kr .387 .610;Rb .510 .490;Sr .912 .083;Y .778 .222;Zr .817 .183;Nb .651 .349;Mo .497 .275;Ru .338 .591;Rh .122 .878;Pd .448 .542;Ag .209 .791;Cd .548 .432;In .374 .582;Sn .680 .301;Sb .247 .753;Te .192 .807;I .032 .968;Xe .182 .816;Cs .157 .843;Ba .888 .109;La .799 .200;Ce .848 .148;Pr .535 .465;Nd .615 .385;Sm .325 .647;Eu .049 .951;Gd .163 .835;Tb .072 .928;Dy .151 .847;Ho .074 .926;Er .184 .799;Tm .128 .872;Yb .429 .570;Lu .204 .796;Hf .605 .393;Ta .503 .497;W .601 .397;Re .154 .846;Os .103 .897;Ir .011 .989;Pt .078 .922;Au .058 .942;Hg .548 .450;Tl .760 .240;Pb .831 .169;Bi .216 .784;Th 0 1;U 0 1"""
for l in PR.split(';'):
    s,a,b=l.split();a,b=float(a),float(b);p=1-a-b
    w={'As':1,'Se':1,'Br':1,'Kr':.5,'Rb':.5}.get(s,0) # weak s-process belongs to massive stars
    FR[Z[s]]=[0,max(p,0)+a*w,a*(1-w),0,b,0]
if __name__=='__main__':
    for z in range(1,119):
        if FR[z].sum() and abs(FR[z].sum()-1)>.002:print(SY[z-1],FR[z].sum())
    print([SY[z-1] for z in range(1,119) if FR[z].sum()==0][:12],len({pos(z) for z in range(1,119)}))
