# makes the 1024 px JPEG textures of the avatar from Microsoft Rocketbox's TGA files (pinned commit)
# The jacket texture is not remade here: inputs/leo_body_color.orig.jpg has a small logo on the chest painted over (see BUILD.md).
import io,urllib.request as U
from PIL import Image
B='https://raw.githubusercontent.com/microsoft/Microsoft-Rocketbox/0943055db6ec570bcef9f2c8b41c9e5467c808f9/Assets/'
get=lambda p:U.urlopen(B+p,timeout=120).read()
open('app/a/leo.fbx','wb').write(get('Avatars/Adults/Male_Adult_17/Export/Male_Adult_17.fbx'))
open('app/a/m_idle.fbx','wb').write(get('Animations/all_animations_max_motextr_static/m_idle_neutral_01.max.fbx'))
for k in('body_normal','body_specular','head_color','head_normal','head_specular'):
    Image.open(io.BytesIO(get(f'Avatars/Adults/Male_Adult_17/Textures/m022_{k}.tga'))).resize((1024,1024),3).convert('RGB').save(f'app/a/leo_{k}.jpg',quality=92)
