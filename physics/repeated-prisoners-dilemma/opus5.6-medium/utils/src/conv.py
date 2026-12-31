# Prepares the people: conv.py <rocketbox folder>. Uniform colours are changed to plain 1915-style cloth.
from PIL import Image;import glob,os,shutil,sys,numpy as np
R=sys.argv[1]+'/Assets';os.makedirs('web/a',exist_ok=True)
for n,o,tint in[('Pilot_Male_01','off',(128,108,72)),('Military_Male_02','g1',(96,102,92)),('Military_Male_05','g2',(90,95,86))]:
    d=f'{R}/Avatars/Professions/{n}';shutil.copy(f'{d}/Export/{n}.fbx',f'web/a/{o}.fbx')
    for f in sorted(glob.glob(d+'/Textures/*.tga')):
        k='_'.join(os.path.basename(f)[:-4].split('_')[1:])
        if 'specular' in k or 'wrinkle' in k:continue
        im=Image.open(f);im=im.resize((1024,1024),3);print(o,k,im.mode)
        if 'color' in k and 'head' not in k and 'opacity' not in k:
            a=np.asarray(im.convert('RGB')).astype(float);l=a.mean(2);sat=a.max(2)-a.min(2);skin=(a[...,0]>a[...,2]+38)&(o!='off')
            g=(l-l.mean())/max(l.std(),1)
            t=np.array(tint)[None,None]*(1+.16*np.clip(g,-2.5,2.5))[...,None];a=np.where(skin[...,None],a*.8,t);im=Image.fromarray(np.clip(a,0,255).astype('uint8'))
        if 'head_color' in k:
            a=np.asarray(im.convert('RGB')).astype(float);l=a.mean(2);sat=(a[...,0]-a[...,2]);m=np.clip((26-sat)/14,0,1)[...,None]*(l>40)[...,None]
            if o!='off':a=a*(1-m)+m*np.array(tint)[None,None]*(.75+.25*(l/max(l.mean(),1)))[...,None]
            else:
                m=np.clip((95-l)/30,0,1)[...,None]*np.clip((40-sat)/20,0,1)[...,None];a=a*(1-m)+m*(np.array((92,76,50))[None,None]*(.6+.6*l/60)[...,None])
            im=Image.fromarray(np.clip(a,0,255).astype('uint8'))
        k=k.replace('_acu','')
        im.save(f'web/a/{o}_{k}.png') if 'opacity' in k else im.convert('RGB').save(f'web/a/{o}_{k}.jpg',quality=92)
for s,o in[('static/m_idle_neutral_01','m_idle'),('static/m_gestic_talk_excited_01','m_talk'),('static/m_wave_01','m_wave'),('xy/m_walk_stroll_01','m_stroll'),('xy/m_walk_neutral_01','m_walk'),('static/m_crouch_idle','m_crouch')]:
    shutil.copy(f'{R}/Animations/all_animations_max_motextr_{s}.max.fbx',f'web/a/{o}.fbx')
