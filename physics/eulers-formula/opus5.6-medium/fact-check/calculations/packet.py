# Free electron wave at 3:28: compare the film's formula with an independent Fourier calculation (hbar = m = 1).
import numpy as np
s0,k0=1.5,4.2
def film(x,t):
    b=t/(2*s0*s0);D=1+b*b;X=x-k0*t
    return D**-.25*np.exp(-X*X/(4*s0*s0*D))*np.exp(1j*(k0*x-k0*k0*t/2+X*X*b/(4*s0*s0*D)-.5*np.arctan(b)))
N=4096;L=80;x=(np.arange(N)-N/2)*L/N;k=2*np.pi*np.fft.fftfreq(N,L/N)
z=np.fft.ifft(np.fft.fft(film(x,-.55))*np.exp(-1j*k*k/2*1.6))
print('electron wave after 1.6 time units: largest difference from the film formula %.1e (height about 1)'%abs(z-film(x,1.05)).max())
