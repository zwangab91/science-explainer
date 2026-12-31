# Makes the skin, hair and clothing pictures in web/a from the original Microsoft Rocketbox textures (needs the network, about 130 MB).
import hashlib,os,sys,urllib.request
from PIL import Image
B='https://raw.githubusercontent.com/microsoft/microsoft-rocketbox/0943055db6ec570bcef9f2c8b41c9e5467c808f9/Assets/Avatars/Adults/'
F='''alice_body_color Female_Adult_09/Textures/f009_body_color 7e2a7688798489cb2a124947c581c1f5c0cd62b36303d5cee1d9b0baf320724b
alice_body_normal Female_Adult_09/Textures/f009_body_normal 90e9d6392791536cb461ec213a92a5462c1d5dbe4c9c750a4518e9813f2ba6c6
alice_head_color Female_Adult_09/Textures/f009_head_color b311e6f30a9b587d62e4fd301354b24ea7f58a6cdf2c39abb73d46d9d40e799a
alice_head_normal Female_Adult_09/Textures/f009_head_normal e64c9aecd08b5e872d06ed830e17dfa83d2095702ccb5cdab6870e82bfdaabb7
alice_opacity_color Female_Adult_09/Textures/f009_opacity_color 868688524e4427758e716da5cc9bc3a6c6b35cf640e4fbe81c99618a750babf4
bob_body_color Male_Adult_02/Textures/m003_body_color 52ef8bad71600de972eabeab2845019cf8ce6e274f11b9c7fbd315566c51e232
bob_body_normal Male_Adult_02/Textures/m003_body_normal 531408d53eb369c8b546af69dac123ac8fb88e3238abb8e4cd7dd923580275eb
bob_head_color Male_Adult_02/Textures/m003_head_color f7d7d06bc9e3bee73bb037a0c55ca2915593fa5ef7b08da3f6a59409ed5cfc8f
bob_head_normal Male_Adult_02/Textures/m003_head_normal 92c0dc60b1df8eec91a7528a5bde296ccc8f278c8c92945620c6d87435d67764
bob_opacity_color Male_Adult_02/Textures/m003_opacity_color 2c0751e05d78587d3898ce60bbea8b3f23e78150b7e497b7e97fe8c66e91ee1e'''
os.makedirs('tga',exist_ok=True)
for l in F.split('\n'):
    n,u,h=l.split();p=f'tga/{n}.tga'
    if not os.path.exists(p):urllib.request.urlretrieve(B+u+'.tga',p)
    if hashlib.sha256(open(p,'rb').read()).hexdigest()!=h:sys.exit('wrong download: '+u)
    i=Image.open(p).resize((1024,1024),Image.BICUBIC)
    i.save(f'web/a/{n}.png') if 'opacity' in n else i.save(f'web/a/{n}.jpg',quality=92)
