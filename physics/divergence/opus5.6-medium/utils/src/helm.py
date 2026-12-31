"""A messy flow, its two maps, and the flow rebuilt from the maps alone (Helmholtz). Saves a/helm.npz"""
import numpy as np, os
from scipy.special import exp1
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
R=4.5; N=512; h=2*R/N; x=(np.arange(N)+.5)*h-R; X,Y=np.meshgrid(x,x)
SRC=[(-1.9,1.2,5.,.36),(1.7,-1.5,4.,.36),(1.5,1.7,-5.,.36),(-1.5,-1.7,-4.,.36)]
VOR=[(-.1,.1,6.,.5),(2.7,.2,-4.5,.42),(-3.,-.3,-4.,.42),(.3,-2.7,3.5,.42),(0.,2.8,-3.,.42)]
def vfield(x,y,parts=False):
    a=np.zeros(np.shape(x)+(2,)); b=a.copy()
    for px,py,q,s in SRC: dx,dy=x-px,y-py; r2=dx**2+dy**2+1e-12; k=q/(2*np.pi)*-np.expm1(-r2/(2*s*s))/r2; a[...,0]+=k*dx; a[...,1]+=k*dy
    for px,py,q,s in VOR: dx,dy=x-px,y-py; r2=dx**2+dy**2+1e-12; k=q/(2*np.pi)*-np.expm1(-r2/(2*s*s))/r2; b[...,0]-=k*dy; b[...,1]+=k*dx
    return (a,b) if parts else a+b
def conv(m,k):  # free-space convolution, zero padded
    M=2*N; return np.fft.irfft2(np.fft.rfft2(m,(M,M))*np.fft.rfft2(np.roll(k,(-N,-N),(0,1))),(M,M))[:N,:N]*h*h
if __name__=='__main__':
    # step 1: only the flow is known. Measure it, count tiny boxes and tiny loops
    e=h; U=lambda x,y:vfield(x,y); div=(U(X+e/2,Y)[...,0]-U(X-e/2,Y)[...,0]+U(X,Y+e/2)[...,1]-U(X,Y-e/2)[...,1])/e; cur=(U(X+e/2,Y)[...,1]-U(X-e/2,Y)[...,1]-U(X,Y+e/2)[...,0]+U(X,Y-e/2)[...,0])/e
    # step 2: rebuild from the two maps alone
    g=(np.arange(2*N)-N)*h; GX,GY=np.meshgrid(g,g); r2=GX**2+GY**2; r2[N,N]=1; kx,ky=GX/(2*np.pi*r2),GY/(2*np.pi*r2); lg=-np.log(np.maximum(r2,(h*.3)**2))/(4*np.pi)
    A=np.stack([conv(div,kx),conv(div,ky)],-1); B=np.stack([conv(cur,-ky),conv(cur,kx)],-1); hill=conv(div,lg); psi=conv(cur,lg)
    V=vfield(X,Y); err=np.abs(A+B-V).max()/np.linalg.norm(V,axis=-1).max(); print('rebuilt flow differs from the original by at most %.2f%% of the top speed'%(100*err))
    gy,gx=np.gradient(hill,h); print('spring part = downhill of the hill, error %.2f%%'%(100*np.abs(np.stack([-gx,-gy],-1)-A)[4:-4,4:-4].max()/np.linalg.norm(A,axis=-1).max()))
    f=lambda a:a.astype('f4'); np.savez(HERE+'a/helm.npz',div=f(div),cur=f(cur),A=f(A),B=f(B),hill=f(hill-hill.mean()),psi=f(psi))
