import sys,numpy as np,hero
k=int(sys.argv[1]);r=np.random.default_rng(100)
for i in range(28):
    a=(1000+i*7,r.choice([-1,1])*r.uniform(2.3,4.4),r.uniform(1.0,1.9),r.random()<.4,np.arccos(r.uniform(.13,.98)),r.uniform(-.2,.2))
    if i%4==k: hero.galaxy(*a,f'gal/a_{i:02d}',N=1_500_000,G=384)
