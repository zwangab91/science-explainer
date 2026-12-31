# Numbers behind the quantum eraser report. Standard library only.
# Times in the 144 km experiment, from the pair's emission: first photon measured 5 us, choice 454 us, twin measured 479 us
c=299792.458; dt=454e-6; L=144
print('v/c above which the order flips: choice',c*(dt-5e-6)/L,'twin measured',c*(479e-6-5e-6)/L)
print('light needs, us',L/c*1e6)
# 2.5 m of extra path in the year-2000 experiment, in ns
print('2.5 m ns',2.5/.299792)
