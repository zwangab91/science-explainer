import json
T=json.load(open('out/t.json'))
o=''.join(f'const float T_{k}={v[0]}f,E_{k}={v[1]}f;\n' for k,v in T.items() if k!='END')+f"const float T_END={T['END']}f;\n"
open('src/times.h','w').write(o)
