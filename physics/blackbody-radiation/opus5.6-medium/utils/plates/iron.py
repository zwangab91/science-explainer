from cm import *
N=6
steel=mat('iron',(.16,.15,.15),.55,.8); anv=mat('anvil',(.20,.20,.21),.34,1); wd=wood('stump','stump',.5); fl=mat('floor',(.05,.045,.042),.6); wl=mat('wall',(.09,.055,.04),.85)
for n,sc_,s in(('iron',28,.35),('anvil',10,.12)):
    m=MATS[n]['m'];b=MATS[n]['b'];ns=nd(m,'ShaderNodeTexNoise',Scale=float(sc_),Detail=12.);tc=nd(m,'ShaderNodeTexCoord');lk(m,tc.outputs['Object'],ns.inputs['Vector']);bp=nd(m,'ShaderNodeBump',Strength=s,Distance=.02);lk(m,ns.outputs[0],bp.inputs['Height']);lk(m,bp.outputs[0],b.inputs['Normal']);mr=nd(m,'ShaderNodeMapRange');mr.inputs[3].default_value=.25 if n=='anvil' else .4;mr.inputs[4].default_value=.6 if n=='anvil' else .8;lk(m,ns.outputs[0],mr.inputs[0]);lk(m,mr.outputs[0],b.inputs['Roughness'])
# bar along x: hot end at right part, handle to the left
m=MATS['iron']['m'];b=MATS['iron']['b']; geo=nd(m,'ShaderNodeNewGeometry'); sx=nd(m,'ShaderNodeSeparateXYZ'); lk(m,geo.outputs['Position'],sx.inputs[0])
X0,X1=-1.3,1.25; cen=[X0+(X1-X0)*i/(N-1) for i in range(N)]; w=(X1-X0)/(N-1)
sub=nd(m,'ShaderNodeMath'); sub.operation='SUBTRACT'; lk(m,sx.outputs[0],sub.inputs[0]); ab=nd(m,'ShaderNodeMath'); ab.operation='ABSOLUTE'; lk(m,sub.outputs[0],ab.inputs[0]); dv=nd(m,'ShaderNodeMath'); dv.operation='DIVIDE'; lk(m,ab.outputs[0],dv.inputs[0]); dv.inputs[1].default_value=w; inv=nd(m,'ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; inv.use_clamp=True; lk(m,dv.outputs[0],inv.inputs[1])
# scale flecks: cooler oxide looks a little darker
sc2=nd(m,'ShaderNodeTexNoise',Scale=7.,Detail=9.); lk(m,geo.outputs['Position'],sc2.inputs['Vector']); m2=nd(m,'ShaderNodeMapRange'); m2.inputs[1].default_value=.38; m2.inputs[2].default_value=.55; m2.inputs[3].default_value=.62; m2.inputs[4].default_value=1; lk(m,sc2.outputs[0],m2.inputs[0]); mu=nd(m,'ShaderNodeMath'); mu.operation='MULTIPLY'; lk(m,inv.outputs[0],mu.inputs[0]); lk(m,m2.outputs[0],mu.inputs[1]); b.inputs['Emission Color'].default_value=(1,1,1,1)
L=mu.outputs[0]
bar=box((-.9,0,.115),(4.3,.24,.23),steel,.03,(0,0,math.radians(0)))
# anvil: horn to the right
def prism(pts,y0,y1,m,bev=.03):
    v=[(x,y,z) for y in(y0,y1) for x,z in pts];n=len(pts);f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();o=link('p',me,m);d=o.modifiers.new('b','BEVEL');d.width=bev;d.segments=3;return o
prism([(-1.7,0),(1.05,0),(1.05,-.42),(.55,-.62),(.35,-1.1),(.8,-1.5),(-1.1,-1.5),(-.7,-1.1),(-.85,-.62),(-1.7,-.32)],-.45,.45,anv)
hn=[];
tube([(1.0,0,-.21),(1.5,0,-.18),(2.0,0,-.12),(2.55,0,-.03)],.2,anv,'horn',12,[1.05,.95,.62,.08])
bpy.ops.mesh.primitive_cylinder_add(radius=1.5,depth=2,location=(0,0,-2.5),vertices=96);o=bpy.context.object;o.data.materials.append(wd)
box((0,0,-3.6),(30,30,.2),fl,0); box((0,7,1),(30,.2,12),wl,0)
light((-3,4.0,3.0),(0,0,0),1.6,120,(.55,.72,1),3); light((3.5,-3,4),(0,0,0),1.5,38,(.8,.88,1))
cam((1.9,-4.3,1.75),(.05,0,-.16),40,.09,4.6)
bg=world((.25,.35,.6),.012)
for p in (['lamp']+['h%d'%i for i in range(N)] if PASS==['all'] else PASS):
    lp=p=='lamp'
    for q in LIGHTS: q.hide_render=not lp
    bg.inputs[1].default_value=.012 if lp else 0
    es=b.inputs['Emission Strength']
    if lp:
        for l in list(es.links): m.node_tree.links.remove(l)
        es.default_value=0
    else: sub.inputs[1].default_value=cen[int(p[1])]; lk(m,L,es)
    shoot(p)
