# WRITTEN AFTERWARDS. During the check these were worked out by hand; no script existed.
h=1.054571817e-34; me=9.1093837e-31; yr=3.156e7; dx=1e-10
v=h/(2*.058*dx); print('tennis ball m/s',v,' drift since the Big Bang, micrometers',v*13.8e9*yr*1e6)
print('electron pinned to 0.1 nm, km/s',h/(2*me*dx)/1e3)
# hydrogen ground state squeezed by a factor L: kinetic energy x L^2, potential energy x L
Ry=13.6057; L=2.5; print('squeezed hydrogen eV',Ry*(L*L-2*L),' normal',-Ry,' rise',Ry*(L*L-2*L+1))
print('Vienna beam widths',43/17)
print('slow motion factor',1/(3.2*2.4188843e-17))   # the film plays 3.2 atomic time units per second
