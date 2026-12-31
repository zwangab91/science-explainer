"""Fetches the people and their movements from Microsoft Rocketbox and converts them into web/a. Run in src/.
The results are already in web/a; this step is only needed to make them again (REMAKE_ASSETS=1 ./build.sh)."""
from PIL import Image;import hashlib,os,shutil,subprocess,urllib.parse,numpy as np
from scipy.ndimage import binary_dilation
R='../models/rocketbox';C='0943055db6ec570bcef9f2c8b41c9e5467c808f9'
for l in open('rocketbox.sha256'):
    h,f=l.rstrip('\n').split('  ',1);p=f'{R}/{f}'
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p),exist_ok=True)
        subprocess.run(['curl','-fsSL','--retry','3','-o',p,f'https://raw.githubusercontent.com/microsoft/microsoft-rocketbox/{C}/Assets/'+urllib.parse.quote(f)],check=True)
    assert hashlib.sha256(open(p,'rb').read()).hexdigest()==h,'wrong checksum: '+f
os.makedirs('web/a',exist_ok=True)
for n,o in[('Female_Adult_01','maya'),('Male_Adult_17','leo'),('Male_Adult_08','sit'),('Female_Adult_07','walk')]:
    d=f'{R}/Avatars/Adults/{n}';shutil.copy(f'{d}/Export/{n}.fbx',f'web/a/{o}.fbx')
    for b in sorted(os.listdir(d+'/Textures')):
        k='_'.join(b[:-4].split('_')[1:])
        im=Image.open(f'{d}/Textures/{b}');im=im.resize((1024,1024),3)
        im.save(f'web/a/{o}_{k}.png') if 'opacity' in k else im.convert('RGB').save(f'web/a/{o}_{k}.jpg',quality=92)
for s,o in[('static/f_idle_neutral_01','f_idle'),('static/m_idle_neutral_01','m_idle'),('static/m_sit_chair_idle_neutral_01','m_sit'),('xy/f_walk_neutral','f_walk')]:
    shutil.copy(f'{R}/Animations/all_animations_max_motextr_{s}.max.fbx',f'web/a/{o}.fbx')
# paint out the brand logo on the jacket of the man on the train
im=Image.open(f'{R}/Avatars/Adults/Male_Adult_17/Textures/m022_body_color.tga').resize((1024,1024),3).convert('RGB');a=np.array(im).astype(int)
r=a[509:533,532:578];m=(r.min(-1)>42);m=binary_dilation(m,iterations=2);r[m]=[24,26,25];a[509:533,532:578]=r
Image.fromarray(a.astype('uint8')).save('web/a/leo_body_color.jpg',quality=94)
print('people ready')
