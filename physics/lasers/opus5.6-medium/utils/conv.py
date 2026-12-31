from PIL import Image;import glob,os,shutil
R='/root/ref/rb/Assets';O='/root/w/web/a/'
for n,o in[('Female_Adult_01','p0'),('Female_Adult_04','p1'),('Female_Adult_06','p2'),('Female_Adult_07','p3'),('Male_Adult_02','p4'),('Male_Adult_03','p5'),('Male_Adult_05','p6'),('Male_Adult_07','p7')]:
    d=f'{R}/Avatars/Adults/{n}';shutil.copy(f'{d}/Export/{n}.fbx',f'{O}{o}.fbx')
    # atlas: body | head | opacity(rgba)
    A=Image.new('RGBA',(1536,512))
    for k,i in(('body',0),('head',1),('opacity',2)):
        f=[x for x in glob.glob(d+'/Textures/*') if k+'_color' in x][0];im=Image.open(f).convert('RGBA').resize((512,512),3)
        if k!='opacity':im.putalpha(255)
        A.paste(im,(i*512,0))
    A.save(f'{O}{o}.png')
for g in'fm':
    shutil.copy(glob.glob(f'{R}/Animations/all_animations_max_motextr_xy/{g}_walk_neutral.max.fbx')[0] if os.path.exists(f'{R}/Animations/all_animations_max_motextr_xy/{g}_walk_neutral.max.fbx') else '/dev/null',f'{O}{g}_walk.fbx')
