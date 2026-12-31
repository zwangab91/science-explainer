# puts the recorded simulation results back where the film code looks for them, then recomputes the stream flow
set -e
cd /tmp/w; mkdir -p sim cache seg out; cat render-data.tar.gz.* | gzip -dc | tar xf - 
cp cache/md.npz cache/md2.npz cache/honey.bin sim/
python3 -c "
import numpy as np
for n in('hot','crit','cold'):np.unpackbits(np.fromfile(f'cache/is_{n}.pack','u1'))[:6561**2].tofile(f'sim/is_{n}.bin')"
g++ -std=c++17 -O3 -march=native -fopenmp -ffast-math src/lbm.cpp -o lbm
./lbm sim/st.bin 40 .08 600 85 20
