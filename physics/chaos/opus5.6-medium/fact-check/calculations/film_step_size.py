# The film's own pendulum code, run with finer steps. Run: python3 film_step_size.py PATH (needs g++; writes only to a temporary folder)
import sys,os,shutil,subprocess,tempfile
S=sys.argv[1].rstrip('/')+'/src/film/';D=tempfile.mkdtemp()
for f in('dp.cpp','dp.py'): shutil.copy(S+f,D)
os.chdir(D);subprocess.check_call(['g++','-O3','-shared','-fPIC','dp.cpp','-o','libdp.so']);sys.path.insert(0,D)
import numpy as np;from dp import run,tip,L1
for sub in(60,120,240,480):
    a=run(2.1,2.1,T=18,sub=sub);r=[]
    for g in(7e-5,7e-8,1e-10,1.7e-15): b=run(2.1,2.1,g/L1,T=18,sub=sub);r.append(round(float(np.argmax(np.linalg.norm(tip(a)-tip(b),axis=1)>.1)/240),2))
    print('steps per 1/240 s:',sub,'hair, virus, atom, proton part at',r)
