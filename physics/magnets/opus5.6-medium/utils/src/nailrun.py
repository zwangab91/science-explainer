import sys;from nailscene import *
os.makedirs('nail',exist_ok=True)
def exr(p):
    if os.path.exists(p):return
    i=bpy.context.scene.render.image_settings;i.file_format='OPEN_EXR';i.color_depth='16';render(p);i.file_format='JPEG'
HOT=(1.0,.105,.012)
def go(job):
    t0=time.time();k=job[0]
    if k in('fall','snap'):
        r=bpy.context.scene.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=.27,.68,0,.80;bpy.context.scene.cycles.samples=14
    if k=='test':
        pose(*HANG);lights(1);glow(1.3,HOT);render('nail/test1.jpg');resting();glow(1.3,HOT);render('nail/test2.jpg')
    if k=='plates':
        for nm,ps in(('hang',lambda:pose(*HANG)),('lie',resting)):
            ps();lights(1);glow(0);exr(f'nail/{nm}_base.exr');lights(0);glow(1,(1,1,1),-1.4,-3.3);exr(f'nail/{nm}_g1.exr');glow(1,(1,1,1),.6,-.8);exr(f'nail/{nm}_g2.exr')
        lights(1);H2=N;N.hide_render=True;exr('nail/empty.exr');N.hide_render=False
    if k=='fall':
        for f in range(int(job[1]),int(job[2])):
            lights(1);fall((f+.0)/24);glow(1.6,HOT,.6,-.8);exr(f'nail/fall{f:03d}.exr')
    if k=='snap':
        for f in range(1,9):lights(1);glow(0);snap(f/9);exr(f'nail/snap{f:03d}.exr')
    print(job,time.time()-t0,flush=True)
bpy.context.scene.view_settings.view_transform='AgX'
go(sys.argv[1:])
