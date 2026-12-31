# copies the chosen Rocketbox people and builds one 1536x512 texture (body | head | hair) for each
from PIL import Image;import glob,os,shutil,sys
R=sys.argv[1]+'/Assets';O=os.path.dirname(os.path.abspath(__file__))+'/web/a/'
os.makedirs(O,exist_ok=True)
N=['Female_Adult_01','Female_Adult_04','Female_Adult_06','Female_Adult_07','Female_Adult_02','Female_Adult_05','Female_Adult_14','Female_Adult_11','Male_Adult_02','Male_Adult_03','Male_Adult_05','Male_Adult_07','Male_Adult_01','Male_Adult_04','Male_Adult_08','Male_Adult_12']
for i,n in enumerate(N):
    d=f'{R}/Avatars/Adults/{n}';shutil.copy(f'{d}/Export/{n}.fbx',f'{O}p{i}.fbx')
    A=Image.new('RGBA',(1536,512))
    for k,j in(('body',0),('head',1),('opacity',2)):
        f=[x for x in glob.glob(d+'/Textures/*') if k+'_color' in x]
        if not f:print(n,'no',k);continue
        im=Image.open(f[0]).convert('RGBA').resize((512,512),3)
        if k!='opacity':im.putalpha(255)
        A.paste(im,(j*512,0))
    A.save(f'{O}p{i}.png')
for g in'fm':
    shutil.copy(f'{R}/Animations/all_animations_max_motextr_xy/{g}_walk_neutral.max.fbx',f'{O}{g}_walk.fbx')
    shutil.copy(f'{R}/Animations/all_animations_max_motextr_static/{g}_idle_neutral_01.max.fbx',f'{O}{g}_idle.fbx')
