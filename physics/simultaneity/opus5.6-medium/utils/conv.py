from PIL import Image;import glob,os,shutil,sys
R=sys.argv[1]
for n,o in[('Female_Adult_01','maya'),('Male_Adult_17','leo'),('Male_Adult_08','sit'),('Female_Adult_07','walk')]:
    d=f'{R}/Avatars/Adults/{n}';shutil.copy(f'{d}/Export/{n}.fbx',f'web/a/{o}.fbx')
    for f in glob.glob(d+'/Textures/*.tga'):
        k='_'.join(os.path.basename(f)[:-4].split('_')[1:])
        if 'wrinkle' in k:continue
        im=Image.open(f);im=im.resize((1024,1024),3)
        im.save(f'web/a/{o}_{k}.png') if 'opacity' in k else im.convert('RGB').save(f'web/a/{o}_{k}.jpg',quality=92)
for s,o in[('all_animations_max_motextr_static/f_idle_neutral_01','f_idle'),('all_animations_max_motextr_static/f_idle_look_around_01','f_look'),('all_animations_max_motextr_static/m_idle_neutral_01','m_idle'),('all_animations_max_motextr_static/m_idle_neutral_03','m_idle3'),('all_animations_max_motextr_static/m_sit_chair_idle_neutral_01','m_sit'),('all_animations_max_motextr_xy/f_walk_neutral','f_walk')]:
    shutil.copy(f'{R}/Animations/{s}.max.fbx',f'web/a/{o}.fbx')
