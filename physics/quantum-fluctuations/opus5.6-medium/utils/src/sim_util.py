import numpy as np,numba as nb
@nb.njit(fastmath=True)
def cic(x,N):
    r=np.zeros((N,N,N))
    for i in range(len(x)):
        u=x[i]*N;a=int(u[0]);b=int(u[1]);c=int(u[2]);f,g,h=u[0]-a,u[1]-b,u[2]-c
        for I in(0,1):
            for J in(0,1):
                for M in(0,1):r[(a+I)%N,(b+J)%N,(c+M)%N]+=(f if I else 1-f)*(g if J else 1-g)*(h if M else 1-h)
    return r
@nb.njit(fastmath=True,parallel=True)
def interp(x,F,N):
    o=np.zeros((len(x),F.shape[0]))
    for i in nb.prange(len(x)):
        u=x[i]*N;a=int(u[0]);b=int(u[1]);c=int(u[2]);f,g,h=u[0]-a,u[1]-b,u[2]-c
        for I in(0,1):
            for J in(0,1):
                for M in(0,1):
                    w=(f if I else 1-f)*(g if J else 1-g)*(h if M else 1-h)
                    for q in range(F.shape[0]):o[i,q]+=w*F[q,(a+I)%N,(b+J)%N,(c+M)%N]
    return o
