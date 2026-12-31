# Makes the people's texture sheets from Microsoft Rocketbox: body, head and hair/lashes side by side, each 512 px (bicubic).
from PIL import Image;import glob,shutil
R='rocketbox/Assets/Avatars/Adults/'
for i,n in enumerate(('Female_Adult_01','Female_Adult_04','Female_Adult_06','Female_Adult_07','Male_Adult_02','Male_Adult_03','Male_Adult_05','Male_Adult_07')):
    W=Image.new('RGBA',(1536,512))
    for k,t in enumerate(('body','head','opacity')):W.paste(Image.open(glob.glob(f'{R}{n}/Textures/*_{t}_color.tga')[0]).convert('RGBA').resize((512,512),Image.BICUBIC),(k*512,0))
    W.save(f'web/a/p{i}.png');shutil.copy(f'{R}{n}/Export/{n}.fbx',f'web/a/p{i}.fbx')
for g in 'fm':shutil.copy(f'rocketbox/Assets/Animations/all_animations_max_motextr_static/{g}_idle_neutral_01.max.fbx',f'web/a/{g}_idle.fbx')
