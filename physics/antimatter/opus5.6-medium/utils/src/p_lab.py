from bl import *
# Anderson-type vertical chamber between two big coils. 1 unit = 10 cm; chamber axis along y; coils wound from copper tube
cu,cb=mat('cu',(.72,.33,.16),.34,1); ramp(cu,cb,(1,1,1),2.2,8,(.42,.17,.08),(.85,.42,.22),.3,.7,0,(.22,.5))
ir,ib=mat('ir',(.05,.05,.055),.5,.7); ramp(ir,ib,(1,1,1),3,10,(.03,.03,.033),(.09,.085,.08),.3,.7,0,(.35,.65),.15)
bs=mat('br',(.80,.55,.25),.25,1)[0]; ch=mat('ch',(.01,.012,.016),.4)[0]
Z=3.0
for k in range(5):
    for j in range(5): torus((0,-1.55+.30*j-0,Z),1.42+.29*k,.135,cu,(math.pi/2,0,0),128,16)
for k in range(5):
    for j in range(5): torus((0,.65+.30*j,Z),1.42+.29*k,.135,cu,(math.pi/2,0,0),96,12)
# iron yoke
box((0,.3,Z+3.45),(6.6,4.2,.9),ir,.06); box((0,.3,Z-2.95+.02),(6.6,4.2,.55),ir,.06)
for s in(-1,1): box((s*3.45,.3,Z+.25),(.8,3.6,6.4),ir,.06)
for s in(-1,1):
    for z in(-2.0,-.7,.9,2.2): lathe([(0,0),(.13,0),(.13,.10),(0,.12)],bs,(s*3.45,-1.5,Z+z),6).rotation_euler=(math.pi/2,0,0)
# chamber window
t=lathe([(1.0,0),(1.22,0),(1.22,.30),(1.0,.30)],bs,(0,-1.55,Z),128); t.rotation_euler=(math.pi/2,0,0)
for i in range(12): a=i*math.pi/6; o=lathe([(0,0),(.05,0),(.05,.06),(0,.07)],ir,(1.11*math.cos(a),-1.85,Z+1.11*math.sin(a)),6); o.rotation_euler=(math.pi/2,0,0)
win,wb=mat('wi',(0,0,0),.05,coat=1,em=(.62,.80,1),es=.9)
N,K=nodes(win); tc=N.new('ShaderNodeTexCoord'); ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=2.2; ns.inputs['Detail'].default_value=7; K.new(tc.outputs['Object'],ns.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.75; mr.inputs[3].default_value=.06; mr.inputs[4].default_value=.30; K.new(ns.outputs[0],mr.inputs[0]); K.new(mr.outputs[0],wb.inputs['Emission Strength'])
d=lathe([(0,0),(1.0,0),(1.0,.02),(0,.02)],win,(0,-1.62,Z),96); d.rotation_euler=(math.pi/2,0,0)
box((0,-1.68,Z),(1.98,.05,.10),mat('pb',(.20,.21,.23),.55,.6)[0],.01)
light((0,-2.6,Z),(0,-6,Z-.6),1.2,26,(.62,.80,1))
# pipes, bench, floor
for s in(-1,1): rod((s*2.2,-1.75,Z-2.4),(s*2.6,-1.75,.0),.09,cu); rod((s*2.75,-1.6,Z+1.2),(s*2.75,-1.6,6.4),.08,cu)
fl,fb=mat('fl',(.06,.055,.05),.35); ramp(fl,fb,(1,1,1),.7,10,(.035,.03,.027),(.11,.095,.08),.3,.7,0,(.18,.5),.1); box((0,0,-.25),(60,40,.5),fl,0)
br,bb=mat('bk',(.16,.09,.06),.9); N,K=nodes(br); bt=N.new('ShaderNodeTexBrick'); bt.inputs['Scale'].default_value=1.; bt.inputs['Color1'].default_value=(.15,.07,.045,1); bt.inputs['Color2'].default_value=(.10,.05,.035,1); bt.inputs['Mortar'].default_value=(.10,.09,.08,1); bt.inputs['Mortar Size'].default_value=.02; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(math.pi/2,0,0); K.new(tc.outputs['Object'],mp.inputs[0]); K.new(mp.outputs[0],bt.inputs['Vector']); K.new(bt.outputs[0],bb.inputs['Base Color'])
o=box((0,9,8),(60,.4,24),br,0)
wd=wood('t',(.05,.022,.01),(.17,.085,.04)); box((6.8,.5,2.3),(4.2,3,.18),wd,.03)
for x in(5,8.6): box((x,.5,1.1),(.25,2.6,2.2),wd,.02)
gls=mat('gg',(.9,.95,1),.02,0,1,1.45)[0]
box((6.1,.2,2.95),(1.3,1.0,1.1),ir,.05); lathe([(0,0),(.36,0),(.36,.10),(0,.10)],bs,(6.1,-.33,3.05),48).rotation_euler=(math.pi/2,0,0); lathe([(0,.105),(.29,.105),(.29,.11),(0,.11)],mat('dl',(.8,.76,.62),.5,em=(1,.8,.5),es=.25)[0],(6.1,-.33,3.05),48).rotation_euler=(math.pi/2,0,0)
for x in(7.5,8.1): lathe([(0,0),(.22,0),(.24,.7),(.10,.95),(.10,1.1),(0,1.1)],gls,(x,.0,2.4),32); ball((x,.0,2.75),.06,mat('tb%f'%x,(0,0,0),1,em=(1,.45,.12),es=60)[0],16)
box((-7,2.5,2.6),(3,1.4,5.2),ir,.05)
for i in range(3):
    for j in range(2): lathe([(0,0),(.32,0),(.32,.08),(0,.08)],mat('dm%d%d'%(i,j),(.75,.70,.55),.5,em=(1,.8,.5),es=.18)[0],(-7.7+.9*i,1.8,3.4+.95*j),40).rotation_euler=(math.pi/2,0,0)
light((7,-4,9),(1,0,2.5),1.4,1500,(1,.68,.38)); light((-8,-2,8),(-1,0,3),2.5,700,(.42,.58,1)); light((-3,7,9),(0,9,3),2,500,(1,.7,.45)); light((0,5,8),(0,0,3),2,500,(1,.75,.5))
world((.3,.4,.6),.05)
c=cam((-2.6,-10.8,3.5),(.35,0,3.05),35,9.2,.55); render('hi/lab.exr'); e=proj(c,(0,-1.62,Z)); print(json.dumps([e,proj(c,(1,-1.62,Z)),proj(c,(0,-1.62,Z+1))]))
