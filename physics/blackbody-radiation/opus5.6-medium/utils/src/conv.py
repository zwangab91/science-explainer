import sys,numpy as np,json,glob,os
sys.path.insert(0,'plates');from show import rd
src=sys.argv[1];M={};os.makedirs('web/p',exist_ok=True)
for p in('t','i','k'):
    for f in sorted(glob.glob(f'{src}/{p}*_*.exr')):
        n=p+'_'+os.path.basename(f).rsplit('_',1)[1][:-4]
        if n=='k_sum':continue
        x=np.clip(rd(f),0,60)[::-1];h,w,_=x.shape;o=np.ones((h,w,4),np.float16);o[...,:3]=x;o.tofile(f'web/p/{n}.bin');M[n]=[w,h]
json.dump(M,open('web/p/meta.json','w'));print(M)
