import sys;from nailscene import *
def exr(p):
    if os.path.exists(p):return
    i=bpy.context.scene.render.image_settings;i.file_format='OPEN_EXR';i.color_depth='16';render(p)
# lying nail: tip->head along d. The magnet comes down over it; nail hops the last few mm and bridges both poles.
resting();P0=N.location.copy();Q0=N.rotation_quaternion.copy()
d0=(Q0@Vector((0,0,1)));mid=P0-d0*(LN/2)
HX=mid.x-.6;  # poles at HX-2.1, HX+2.1 ; H.location.x is the arch centre
R=.2;ZC=TBL+R+.75 # height of the pole faces when the nail hops (gap .75 unit = about 1 cm for a 6 cm nail)
Hs=Vector((2.1,0,Z0));Hl=Vector((HX,mid.y,ZC))
Q1=Vector((1,0,0)).to_track_quat('Z','Y')
if Q1.dot(Q0)<0:Q1.negate()
def ease(x):x=min(1,max(0,x));return x*x*(3-2*x)
def state(f):
    # 0..36 descend, hop at 36..40, hold to 48, lift 48..84
    if f<=36:H.location=Hs.lerp(Hl,ease(f/36));pose(P0,Q0);return
    H.location=Hl.copy();x=min(1,(f-36)/4)**2
    c=mid.lerp(Vector((HX,mid.y,ZC-R)),x);q=Q0.slerp(Q1,x)
    if f>48:
        z=(Z0+.0-ZC)*ease((f-48)/36);H.location.z+=z;c.z+=z
    pose(c+(q@Vector((0,0,1)))*(LN/2),q)
a,b_,st=map(int,sys.argv[1:4]);os.makedirs('nail',exist_ok=True)
bpy.context.scene.cycles.samples=int(os.environ.get('SPP',12));lights(1);glow(0)
for f in range(a,b_,st):t0=time.time();state(f);exr(f'nail/{sys.argv[4]}{f:03d}.exr');print(f,round(time.time()-t0,1),flush=True)
