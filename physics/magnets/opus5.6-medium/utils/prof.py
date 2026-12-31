import time,s_atoms as s,gfx
from gfx import ctx
s.frame(38)
def T(n,f):
    t=time.process_time();w=time.time();r=f();ctx.finish();print(n,'cpu',round(time.process_time()-t,2),'wall',round(time.time()-w,2));return r
T('dirs',lambda:s.dirs(38,'main'));T('scene',lambda:s.draw(38));T('post nodof',lambda:gfx.post(ov=s.ov.done()));T('post dof',lambda:gfx.post(focus=15,dof=26,maxr=13,ov=s.ov.done()))
gfx._ms.use();T('clear+resolve',lambda:(gfx._ms.clear(),ctx.copy_framebuffer(gfx._hf,gfx._ms)))
