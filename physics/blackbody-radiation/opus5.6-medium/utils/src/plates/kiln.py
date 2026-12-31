# Sealed kiln. Each body emits (1-albedo) per channel, so at one shared temperature the picture must come out perfectly even (Kirchhoff).
from cm import *
cy.max_bounces=64; cy.diffuse_bounces=64; cy.glossy_bounces=64; cy.adaptive_threshold=.005; cy.blur_glossy=0
sc.cycles.use_light_tree=False
def kmat(n,col,rough,metal,var=0,scale=6,bump=0):
    """energy-conserving: pure diffuse or pure metal with known albedo, emission=1-albedo"""
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nd(m,'ShaderNodeOutputMaterial'); add=nd(m,'ShaderNodeAddShader')
    s=nt.nodes.new('ShaderNodeBsdfAnisotropic' if metal else 'ShaderNodeBsdfDiffuse'); s.inputs['Roughness'].default_value=rough if metal else 0
    if metal: s.distribution='MULTI_GGX'
    em=nd(m,'ShaderNodeEmission'); col4=(*col,1)
    if var:
        tc=nd(m,'ShaderNodeTexCoord'); ns=nd(m,'ShaderNodeTexNoise',Scale=scale,Detail=10.); cr=nd(m,'ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.35;e[1].position=.65; e[0].color=(*[c*(1-var) for c in col],1); e[1].color=(*[min(.95,c*(1+var)) for c in col],1); lk(m,tc.outputs['Object'],ns.inputs['Vector']); lk(m,ns.outputs[0],cr.inputs[0]); src=cr.outputs[0]
        if bump: bp=nd(m,'ShaderNodeBump',Strength=bump,Distance=.02); lk(m,ns.outputs[0],bp.inputs['Height']); lk(m,bp.outputs[0],s.inputs['Normal'])
    else: rg=nd(m,'ShaderNodeRGB'); rg.outputs[0].default_value=col4; src=rg.outputs[0]
    lk(m,src,s.inputs['Color']); inv=nd(m,'ShaderNodeInvert'); lk(m,src,inv.inputs['Color']); lk(m,inv.outputs[0],em.inputs['Color']); em.inputs['Strength'].default_value=0
    lk(m,s.outputs[0],add.inputs[0]); lk(m,em.outputs[0],add.inputs[1]); lk(m,add.outputs[0],o.inputs['Surface']); m.cycles.emission_sampling='FRONT_BACK'; MATS[n]=dict(em=em); return m
W=kmat('walls',(.44,.36,.29),0,0,.22,5,.5); P=kmat('white',(.86,.85,.82),0,0); K=kmat('black',(.035,.034,.037),0,0,.3,30,.2); C=kmat('shiny',(.93,.66,.47),.16,1); T=kmat('clay',(.55,.20,.09),0,0,.2,9,.15); S=kmat('blue',(.07,.17,.42),0,0,.25,12)
# brick chamber, camera inside; bricks as separate beveled boxes on back wall/floor/sides
random.seed(3)
box((0,1.75,1.4),(5.2,.1,3.4),W,0); box((-2.45,-.6,1.4),(.1,5,3.4),W,0); box((2.45,-.6,1.4),(.1,5,3.4),W,0); box((0,-.6,-.06),(5.2,5,.1),W,0); box((0,-.6,2.95),(5.2,5,.1),W,0); f=box((0,-2.9,1.4),(5.2,.1,3.4),W,0); f.visible_camera=False
bh=.27;bw=.62
for j in range(11):
    for i in range(-5,6):
        x=(i+.5*(j%2))*bw
        if abs(x)<2.6: box((x+random.uniform(-.006,.006),1.66+random.uniform(-.012,.012),.13+j*bh),(bw-.025,.12,bh-.025),W,.018)
    for i in range(-5,5):
        for s in(-1,1): box((s*2.37+random.uniform(-.01,.01),(i+.5*(j%2))*bw+.2,.13+j*bh),(.12,bw-.025,bh-.025),W,.018)
box((0,.25,.12),(3.9,1.5,.12),W,.02)
z=.18
lathe(spl([(0,0),(.20,0),(.24,.03),(.42,.34),(.44,.62),(.30,.98),(.17,1.18),(.155,1.32),(.23,1.44),(.21,1.445),(.13,1.32),(.13,1.15),(.0,.9)],10),P,'vase',(-1.28,.42,z))
# black iron teapot
tp=(-.32,.02,z); lathe(spl([(0,.04),(.25,.04),(.40,.18),(.46,.36),(.38,.55),(.20,.66),(0,.68)],10),K,'pot',tp); lathe(spl([(.0,.75),(.05,.76),(.07,.80),(.045,.85),(0,.86)],8),K,'knob',tp); lathe(rnd([(0,.72),(.19,.69),(.21,.655),(.19,.64)],.01),K,'lid',tp)
v=Vector(tp); tube([v+Vector(q) for q in((.36,0,.25),(.52,0,.30),(.60,0,.46),(.70,0,.60))],.065,K,'sp',taper=[1.3,1.1,.8,.6]); tube([v+Vector(q) for q in((-.30,0,.56),(-.34,0,.95),(0,0,1.12),(.34,0,.95),(.30,0,.56))],.028,K,'h')
# polished copper jug
jp=(1.36,.36,z); lathe(spl([(0,0),(.30,0),(.33,.03),(.36,.30),(.30,.62),(.20,.84),(.19,.98),(.25,1.08),(.24,1.085),(.17,.98),(.17,.8),(0,.5)],10),C,'jug',jp); v=Vector(jp); tube([v+Vector(q) for q in((.21,0,1.0),(.48,0,1.0),(.52,0,.66),(.34,0,.38))],.032,C,'jh')
lathe(spl([(0,0),(.16,0),(.18,.04),(.13,.09),(.22,.18),(.36,.36),(.39,.50),(.37,.50),(.33,.36),(.18,.21),(0,.18)],10),T,'bowl',(.62,-.18,z)); lathe(spl([(0,0),(.17,0),(.185,.02),(.19,.38),(.20,.42),(.185,.42),(.172,.38),(.16,.06),(0,.05)],8),S,'cup',(1.98,-.02,z))
light((-1.2,-2.6,2.7),(0,.3,.6),1.0,75,(1,.86,.7)); light((2.0,-2.4,1.5),(0,.5,.6),.8,28,(.7,.82,1))
cam((0,-2.75,1.32),(0,.4,.72),27)
sc.render.film_transparent=False; world((0,0,0),0)
def em(n):
    for k,v in MATS.items(): v['em'].inputs['Strength'].default_value=1. if k in n else 0.
for p in (['lamp','walls','white','black','shiny','clay','blue','sum'] if PASS==['all'] else PASS):
    for L in LIGHTS: L.hide_render=p!='lamp'
    em(MATS.keys() if p=='sum' else [p]); shoot(p)
