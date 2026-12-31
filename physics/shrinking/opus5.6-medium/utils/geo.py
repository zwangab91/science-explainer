# all geometry in nanometres, relative to the target carbon atom (C4' of one DNA sugar in PDB 1KX5). camera comes from +z
import gzip,numpy as np
from scipy.spatial import cKDTree,Voronoi
from scipy.cluster.vq import kmeans2
r=np.random.default_rng(11)
A=[]
for l in gzip.open('pdb/20240101-pdb1kx5.gz','rt'):
    if l.startswith('ATOM') and l[16] in ' A': A.append((l[12:16].strip(),l[17:20].strip(),l[21],int(l[22:26]),float(l[30:38]),float(l[38:46]),float(l[46:54]),l[76:78].strip()))
P=np.array([a[4:7] for a in A])/10;el=np.array([a[7] for a in A]);an=np.array([a[0] for a in A]);ch=np.array([a[2] for a in A]);rs=np.array([a[3] for a in A]);dna=np.isin(ch,['I','J']);res=np.array([a[1] for a in A])
print(len(P),'atoms; DNA',dna.sum())
hi=~dna;c0=P[dna].mean(0);u,s,vt=np.linalg.svd(P[dna]-c0);ax=vt[2] # disc axis
# target: C4' with largest radial distance, away from DNA ends, no crowding outside
best=None
for i in np.where((an=="C4'")&(abs(rs)<60))[0]:
    d=P[i]-c0;d=d-ax*(d@ax);R=np.linalg.norm(d);d/=R
    q=P-P[i];z=q@d;rho=np.linalg.norm(q-z[:,None]*d,axis=1);block=((z>.25)&(rho<.35+z*.45)).sum();near=((z>0)&(np.linalg.norm(q,axis=1)<.6)).sum()
    sc=block*3+near
    if best is None or sc<best[0]: best=(sc,i,d,block,near)
_,ti,dr,*b=best;print('target',A[ti][:4],'blocking',b)
# add hydrogens on carbon (idealised)
T=cKDTree(P);nb=T.query_ball_point(P,.165)   # C-C 1.53, C-O 1.43
nb2=[[j for j in n if j!=i and not(el[i]=='C' and el[j]=='P')] for i,n in enumerate(nb)]
Hs=[];Hc=[]
def unit(v):return v/np.linalg.norm(v)
arom={'C2','C4','C5','C6','C8'}
for i in np.where((el=='C')&dna)[0]:
    v=[unit(P[j]-P[i]) for j in nb2[i]]
    if len(v)==3:
        s=-sum(v)
        if np.linalg.norm(s)>.5: Hs.append(P[i]+.109*unit(s));Hc.append(i)
    elif len(v)==2:
        s=-unit(v[0]+v[1])
        if an[i] in arom: Hs.append(P[i]+.108*s);Hc.append(i)
        else:
            n=unit(np.cross(v[0],v[1]))
            for k in(1,-1): Hs.append(P[i]+.109*(.58*s+k*.81*n));Hc.append(i)
print(len(Hs),'H added')
# frame: z = outward radial, disc axis tilted in x-y
z=dr;x=unit(np.cross(ax,z));y=np.cross(z,x);c,s_=np.cos(.6),np.sin(.6);M=np.array([c*x+s_*y,-s_*x+c*y,z])
Q=(P-P[ti])@M.T;QH=(np.array(Hs)-P[ti])@M.T
VDW=dict(C=.17,N=.155,O=.152,P=.18,S=.18,H=.12);ZZ=dict(C=6,N=7,O=8,P=15,S=16,H=1)
pos=np.r_[Q,QH];elem=np.r_[el,np.full(len(QH),'H')];isd=np.r_[dna,np.ones(len(QH),bool)];strand=np.r_[ch=='I',(ch=='I')[Hc]];bb=np.r_[np.array(["'" in a or a in('P','OP1','OP2','O1P','O2P') for a in an]),np.array(["'" in an[i] for i in Hc])]
cen=Q.mean(0)
# residue level beads
key=np.array([f'{a}{b}' for a,b in zip(ch,rs)]);uq,inv=np.unique(key,return_inverse=True);RB=[];RD=[];RR=[]
for k in range(len(uq)):
    m=np.where(inv==k)[0]
    if dna[m[0]]:
        b_=np.array(["'" in an[i] or 'P' in an[i] for i in m]);RB+= [Q[m][b_].mean(0),Q[m][~b_].mean(0)];RD+=[1,2];RR+=[.34,.33]
    else: RB.append(Q[m].mean(0));RD.append(0);RR.append(.30)
RB=np.array(RB)-cen;RD=np.array(RD);RR=np.array(RR)
cb,lab=kmeans2(Q-cen,150,seed=2,minit='++');cd=np.array([dna[lab==k].mean()>.5 if (lab==k).any() else 0 for k in range(150)]);cr=np.array([1.15*np.sqrt(((Q-cen-cb[k])[lab==k]**2).sum(1).mean()+.01) if (lab==k).any() else .1 for k in range(150)])
# neighbours: random close packing at about the real mean density of a human nucleus (32 million nucleosomes in ~150 um^3)
Rb=420.;n0=int(4/3*np.pi*(Rb/1000)**3*32e6/150*.8);print('nucleosomes in ball',n0)
C=[cen];cell={};g=11.5
def kk(p):return tuple((p//g).astype(int))
cell[kk(cen)]=[cen]
from itertools import product
off=list(product((-1,0,1),repeat=3));tries=0
while len(C)<n0 and tries<9*n0:
    tries+=1;p=r.uniform(-Rb,Rb,3)
    if p@p>Rb*Rb or (p[2]>-4 and np.hypot(p[0],p[1])<9+(p[2]+4)*.62): continue
    k=kk(p)
    if all(((q-p)@(q-p))>g*g for o in off for q in cell.get((k[0]+o[0],k[1]+o[1],k[2]+o[2]),())): cell.setdefault(k,[]).append(p);C.append(p)
C=np.array(C);print(len(C),'placed')
from scipy.spatial.transform import Rotation as Ro
RM=Ro.random(len(C),random_state=4).as_matrix();RM[0]=np.eye(3)
dd=np.linalg.norm(C,axis=1)
# linker DNA: chain by nearest unused neighbour, within 150 nm
near=np.where(dd<170)[0];T=cKDTree(C[near]);used=set([0]);cur=0;links=[]
order=[0]
while len(used)<len(near)*.93:
    ds,ii=T.query(C[near][cur],k=40);nx=[i for i in ii if i not in used]
    if not nx: 
        rest=[i for i in range(len(near)) if i not in used];cur=rest[0];used.add(cur);continue
    links.append((cur,nx[0]));cur=nx[0];used.add(cur)
LP=[];LC=[]
for a,b_ in links:
    p,q=C[near][a],C[near][b_];L=np.linalg.norm(q-p)
    if L>40: continue
    m1=(p+q)/2+r.normal(0,3,3);t=np.linspace(0,1,int(L*3.4))[:,None];c_=(1-t)**2*p+2*t*(1-t)*m1+t*t*q;dt=np.gradient(c_,axis=0);dt/=np.linalg.norm(dt,axis=1,keepdims=True);e1=np.cross(dt,[.3,.5,.81]);e1/=np.linalg.norm(e1,axis=1,keepdims=True);e2=np.cross(dt,e1);ph=np.arange(len(t))[:,None]*2*np.pi/10.5
    keep=(np.linalg.norm(c_-p,axis=1)>4.2)&(np.linalg.norm(c_-q,axis=1)>4.2)
    for k,o in((1,0),(1,2.4)): LP.append((c_+.85*(np.cos(ph+o)*e1+np.sin(ph+o)*e2))[keep]);LC.append(np.ones(keep.sum()))
    LP.append(c_[keep]);LC.append(np.full(keep.sum(),2))
LP=np.concatenate(LP);LC=np.concatenate(LC)
m=~((LP[:,2]>-3)&(np.hypot(LP[:,0],LP[:,1])<6+(LP[:,2]+3)*.62));LP,LC=LP[m],LC[m]
hb=np.where((dd<48)&(dd>cen@cen*0)&(np.arange(len(C))>0))[0];mb=np.where((dd>=48)&(dd<135))[0]
fb=np.where(dd>=135)[0];c2,l2=kmeans2(Q-cen,13,seed=3,minit='++');d2_=np.array([dna[l2==k].mean()>.5 for k in range(13)]);r2=np.array([1.1*np.sqrt(((Q-cen-c2[k])[l2==k]**2).sum(1).mean()) for k in range(13)])
def inst(idx,B): return (np.einsum('nij,kj->nki',RM[idx],B)+C[idx][:,None]).reshape(-1,3)
print('hi',len(hb),'mid',len(mb),'link beads',len(LP))
np.savez('cache/dna.npz',pos=pos,r=np.array([VDW[e] for e in elem]),Z=np.array([ZZ[e] for e in elem]),isd=isd,strand=strand,bb=bb,cen=cen,
 hp=inst(hb,RB),hd=np.tile(RD,len(hb)),hr=np.tile(RR,len(hb)),mp=inst(mb,cb),md=np.tile(cd,len(mb)),mr=np.tile(cr,len(mb)),far=inst(fb,c2),fd=np.tile(d2_,len(fb)),fr=np.tile(r2,len(fb)),lp=LP,lc=LC)
# ---- nucleus: chromatin clumps ~150-300 nm
um=1000.;NC=np.array([.35,-.3,-1.7])*um;NR=3.3*um
G=[];
bl=r.uniform(-NR,NR,(60000,3));bl=bl[np.linalg.norm(bl,axis=1)<NR*.955]+NC
f=sum(np.sin(bl@r.normal(0,.0024,3)+r.uniform(0,6)) for _ in range(9));edge=np.linalg.norm(bl-NC,axis=1)/NR
bl=bl[(f+3.2*(edge>.9)+r.normal(0,1,len(bl)))>.5]
co=(bl[:,2]>-150)&(np.hypot(bl[:,0],bl[:,1])<180+(bl[:,2]+150)*.6)
bl=bl[~co&(np.linalg.norm(bl,axis=1)>260)];br=r.uniform(60,130,len(bl));print(len(bl),'chromatin clumps')
pores=r.normal(size=(2200,3));pores=pores/np.linalg.norm(pores,axis=1,keepdims=True)*NR+NC
# ---- cells: rounded Voronoi polyhedra, ~12 um
s=11.5*um;pt=[]
for i in range(-5,6):
    for j in range(-5,6):
        for k in range(-3,2): pt.append([(i+.5*(k%2)+.25*(j%2))*s,j*s*.9,k*s*.85])
pt=np.array(pt);pt=pt-pt[np.argmin((pt**2).sum(1))]+r.normal(0,.13*s,pt.shape);i0=np.argmin((pt**2).sum(1));CC=np.array([.6,-.2,-1.6])*um;pt[i0]=CC
import trimesh
ic=trimesh.creation.icosphere(4);D=ic.vertices;V_=[];N_=[];F_=[];I_=[];o=0;T=cKDTree(pt)
sel=[i for i in range(len(pt)) if np.abs(pt[i][:2]).max()<48*um and -30*um<pt[i][2]<9*um]
for i in sel:
    q=[j for j in T.query(pt[i],k=22)[1][1:]];n=pt[q]-pt[i];L=np.linalg.norm(n,axis=1);n/=L[:,None];pl=L*.5*.94
    cs=np.maximum(D@n.T,1e-3)/pl;R=1/(np.sum(cs**14,1)+(1/(8.2*um))**14)**(1/14);R=R*(1+.012*np.sin(D@r.normal(0,9,3))+.01*np.sin(D@r.normal(0,14,3)))
    m=trimesh.Trimesh(D*R[:,None],ic.faces,process=False);V_.append(D*R[:,None]+pt[i]);N_.append(m.vertex_normals);F_.append(ic.faces+o);I_.append(np.full(len(D),i==i0));o+=len(D)
print(len(sel),'cells')
on=np.array([pt[i] for i in sel if i!=i0])+r.normal(0,.6*um,(len(sel)-1,3))
# organelles in the central cell and a few in neighbours
def shell(n,c,a,b_):
    d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);return c+d*(r.uniform(a**3,b_**3,(n,1))**(1/3)),d
on=on[~((on[:,2]>1.5*um)&(np.hypot(on[:,0],on[:,1])<17*um))]
mt=[]
mc,_=shell(420,CC,3.0*um,5.3*um)
for p in mc:
    if np.linalg.norm(p-NC)<NR+350: continue
    d=unit(r.normal(size=3));k=r.uniform(3,9);b_=unit(r.normal(size=3))
    for t in np.linspace(-1,1,int(k*7)): mt.append(p+d*t*k*110+b_*180*t*t)
mt=np.array(mt);vs,_=shell(2600,CC,3.3*um,5.5*um);vs=vs[np.linalg.norm(vs-NC,axis=1)>NR+150];vr=r.uniform(50,170,len(vs))
rb,_=shell(26000,CC,3.3*um,5.6*um);rb=rb[np.linalg.norm(rb-NC,axis=1)>NR+60]
kf=[];_,d1=shell(150,CC,1,2)
for d in d1:
    a=NC+d*(NR+80);d2=unit(d+r.normal(0,.35,3));e=CC+d2*5.4*um;m_=(a+e)/2+r.normal(0,500,3);t=np.linspace(0,1,60)[:,None];kf.append((1-t)**2*a+2*t*(1-t)*m_+t*t*e)
def cone(p,a,k): return ~((p[:,2]>0)&(np.hypot(p[:,0],p[:,1])<a+p[:,2]*k))
k1,k2,k3,k4=cone(mt,2500,.12),cone(vs,2400,.12),cone(rb,2300,.1),None
# ---- dead layer: flat cells ~30 um wide, ~1 um thick, 230 um deep, with a shaft for the camera
top=300*um;bot=11*um;lay=int((top-bot)/(1.15*um));pv=[];pn=[];pf=[];pc=[];o=0
for l in range(lay):
    zz=bot+l*1.15*um;w=31*um;m=5 if l<lay-30 else 9;g_=np.array([((a+.5*(b_%2))*w,b_*w*.866) for a in range(-m,m+1) for b_ in range(-m,m+1)])+r.uniform(-w/2,w/2,2)+r.normal(0,.13*w,((2*m+1)**2,2))
    vo=Voronoi(g_)
    for i,rg in enumerate(vo.point_region):
        q=vo.regions[rg]
        if not q or -1 in q: continue
        dist=np.hypot(*g_[i])
        if dist<(34+7*np.sin(l*.21)+r.uniform(-5,7))*um or dist>(112 if l<lay-30 else 215)*um: continue
        v=vo.vertices[q]
        if np.abs(v).max()>260*um: continue
        c=v.mean(0);an_=np.arctan2(*(v-c).T[::-1]);v=v[np.argsort(an_)];v=c+(v-c)*r.uniform(.96,1.08);v=np.stack([.78*v+.22*np.roll(v,-1,0),.22*v+.78*np.roll(v,-1,0)],1).reshape(-1,2);tl=r.normal(0,.03,2);h=.40*um;cu=r.uniform(-.02,.16)
        n=len(v);hz_=lambda p:zz+(p-c)@tl+cu*((p-c)**2).sum(1)/(16*um)
        vm=c+(v-c)*.86;ring=[np.c_[c[None],[zz+h]],np.c_[vm,hz_(vm)+h],np.c_[v,hz_(v)+h*.55],np.c_[v,hz_(v)-h]]
        VV=np.concatenate(ring);nn=np.concatenate([[[0,0,1]],np.tile([0,0,1.],(n,1)),np.c_[(v-c)/np.linalg.norm(v-c,axis=1)[:,None]*.45,np.full(n,.9)],np.c_[(v-c)/np.linalg.norm(v-c,axis=1)[:,None],np.full(n,-.1)]])
        for a in range(n):
            b_=(a+1)%n;pf+=[[o,o+1+a,o+1+b_],[o+1+a,o+1+n+a,o+1+n+b_],[o+1+a,o+1+n+b_,o+1+b_],[o+1+n+a,o+1+2*n+a,o+1+2*n+b_],[o+1+n+a,o+1+2*n+b_,o+1+n+b_]]
        pv.append(VV);pn.append(nn);pc.append(np.full(len(VV),r.random()));o+=len(VV)
pv=np.concatenate(pv);print('plate verts',len(pv),'tris',len(pf))
np.savez('cache/cell.npz',bl=bl,br=br,NC=NC,NR=NR,pores=pores,CC=CC,cv=np.concatenate(V_),cn=np.concatenate(N_),cf=np.concatenate(F_),ci=np.concatenate(I_),on=on,mt=mt[k1],vs=vs[k2],vr=vr[k2],rb=rb[k3],kf=np.array(kf),pv=pv,pn=np.concatenate(pn),pc=np.concatenate(pc),pf=np.array(pf))
