import sys
u=931.49410242;me=.51099895
def load(p):
    D={}
    for l in open(p):
        s=l.split()
        try: A,Z,d=int(s[0]),int(s[1]),float(s[2])
        except: continue
        D[(A,Z)]=d
    return D
D=load(sys.argv[1])  # ame.txt from the film's source archive
print('rows',len(D))
known={(1,1):7.288971,(1,0):8.071318,(4,2):2.424916,(12,6):0,(56,26):-60.607,(62,28):-66.746,(235,92):40.919,(238,92):47.308,(141,56):-79.733,(92,36):-68.769}
for k,v in known.items(): print(k,D[k],v)
m=lambda A,Z:u+D[(A,Z)]/A; M=lambda A,Z:A*u+D[(A,Z)]
L=sorted((m(a,z),a,z) for a,z in D if a>1); print('lightest atoms per particle',[(round(x,4),a,z) for x,a,z in L[:4]])
L=sorted((m(a,z)-z*me/a,a,z) for a,z in D if a>1); print('bare nuclei',[(round(x,4),a,z) for x,a,z in L[:4]])
q=4*M(1,1)-M(4,2); print('H->He',q,q/(4*M(1,1))*100,'% ; share of cliff',(m(1,1)-m(4,2))/(m(1,1)-m(56,26)))
Q=M(235,92)-M(141,56)-M(92,36)-2*M(1,0); Qt=M(235,92)-M(141,59)-M(92,40)-2*M(1,0); print('fission',Q,Qt)
for e in(Qt,202.8): print('per pound ratio',(q/(4*M(1,1)))/(e/M(235,92)), (q/(4*M(1,1)))/(e/(M(235,92)+M(1,0))))
b=m(56,26)
for k in[(1,1),(2,1),(4,2),(6,3),(7,3),(9,4),(12,6),(56,26),(92,36),(141,56),(92,40),(141,59),(235,92),(238,92)]: print(k,round(m(*k)-b,3))
print('C12 per particle',(12-6*me/u)/12,'p',1.007276467,'n',M(1,0)/u)
aS,aC,aA=17.8,.711,23.7
s=lambda A:aS*A**(2/3);c=lambda A,Z:aC*Z*(Z-1)/A**(1/3)
print('glue lost',s(141)+s(92)-s(233),s(141)+s(92)-s(236),'push saved',c(236,92)-c(141,56)-c(92,36))
# other parameter sets
for n,(S,C) in dict(Krane=(16.8,.72),Rohlf=(17.8,.711),Wapstra=(18.34,.714)).items():
    s=lambda A:S*A**(2/3);c=lambda A,Z:C*Z*(Z-1)/A**(1/3); g=s(141)+s(92)-s(236);p=c(236,92)-c(141,56)-c(92,36);print(n,g,p,p/g,p-g)
for g in(7,8,9.9):
    U=g*.8815;print('pellet',g,[round(U*1e-6*b*86400/1000*1e3,1) for b in(45,50,55)],'GJ')
print('Fe+He4->Ni60',M(56,26)+M(4,2)-M(60,28),'Fe+n->Fe57',M(56,26)+M(1,0)-M(57,26),'Fe+Fe->Te112?',2*M(56,26)-M(112,52) if (112,52) in D else None,'2Fe->Cd112',2*M(56,26)-M(112,48),'Fe->2Al28',M(56,26)-2*M(28,13),'Fe->2Si28',M(56,26)-2*M(28,14))
print('Fe->loose H/n MeV per particle',m(1,1)-b)
print('U spacing/width', 10.97/270.03*6.022e23, (10.97*.8815/235*6.022e23)**(-1/3)/1e-13/(2*1.2*235**(1/3)))
# sum curve vs parts at A=238
z=lambda A:A/2/(1+.711/(4*23.7)*A**(2/3))
SA=lambda A:17.8*A**(-1/3);PC=lambda A:.711*z(A)*(z(A)-1)/A**(4/3)+23.7*(1-2*z(A)/A)**2
mn=min(SA(a)+PC(a) for a in range(9,239))
for a in(9,56,120,238): print(a,'glue',round(SA(a),2),'push',round(PC(a),2),'sum',round(SA(a)+PC(a),2),'drawn at',round(SA(a)+PC(a)-mn,2))
