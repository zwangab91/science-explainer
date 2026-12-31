import numpy as np
u=931.49410242;D={}
for l in open('ame.txt'):
    s=l.split()
    try: A,Z,d=int(s[0]),int(s[1]),float(s[2])
    except: continue
    D[(A,Z)]=d
m=lambda A,Z:u+D[(A,Z)]/A          # mass per particle of neutral atom, MeV
M=lambda A,Z:A*u+D[(A,Z)]
if __name__=='__main__':
    print(len(D));L=sorted((m(a,z),a,z) for a,z in D);print(L[:5])
    b=m(56,26);print('Fe',b)
    for k in [(1,1),(1,0),(2,1),(3,2),(4,2),(6,3),(12,6),(16,8),(62,28),(235,92),(236,92),(238,92),(141,56),(92,36),(141,59),(92,40),(144,56),(89,36)]: print(k,round(m(*k)-b,3))
    q=4*M(1,1)-M(4,2);print('4H->He',q,q/(4*M(1,1)),'frac of cliff',(m(1,1)-m(4,2))/(m(1,1)-b))
    qf=M(235,92)+M(1,0)-M(141,56)-M(92,36)-3*M(1,0);print('U+n->Ba+Kr+3n prompt',qf);qt=M(235,92)+M(1,0)-M(141,59)-M(92,40)-3*M(1,0);print('after decays',qt, qt/M(235,92))
    print('per kg ratio H/U',(q/M(4,2)*1)/(qt/M(235,92)),(q/(4*M(1,1)))/(202.8/M(235,92)))
    # pellet
    for g in (7.,8.,10.): 
        U=g*.8815;print(g,'g UO2',[f'{U*1e-6*bu*86400e9/1e9:.1f} GJ' for bu in (33,45,50,55)],'coal 24-29 GJ/t')
    # liquid drop per particle
    aS,aC,aA=17.8,.711,23.7
    for A,Z in((4,2),(56,26),(236,92)): print(A,'surface',aS*A**(-1/3),'push',aC*Z*(Z-1)/A**(4/3))
    A,Z=236,92;s=lambda A:aS*A**(2/3);c=lambda A,Z:aC*Z*(Z-1)/A**(1/3)
    print('fission: glue lost',s(141)+s(92)-s(233),'push saved',c(236,92)-c(141,56)-c(92,36))
    print('Fe reactions', 2*M(56,26)-M(112,52) if (112,52) in D else None)
    print('barrier pp keV (touch 2 fm)',1440/2,'kT at 15.7MK keV',8.617e-8*15.7e6)
