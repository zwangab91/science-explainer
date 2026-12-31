from lib import *
wood=mat('wood',r=.38,noise=(2.2,(.10,.05,.025),(.25,.135,.065),(1,10,10)),coat=.3);wall=mat('wall',(.42,.43,.45),.9,bump=(40,.12,5))
br=mat('br',(.85,.6,.28),.25,1);blk=mat('blk',(.025,.025,.03),.3,coat=.4);st=mat('st',(.8,.8,.82),.2,1);gl=mat('gl',(1,1,1),0,0,1,1.05);fil=mat('fil',(1,.7,.4),.4,em=(1,.62,.28),es=0);pap=mat('pap',(.7,.66,.58),.8);bk1=mat('b1',(.10,.17,.24),.6);bk2=mat('b2',(.3,.09,.07),.6)
cube((0,0,-.05),(5,1.6,.1),wood,bv=.01);cube((0,1.1,1.5),(9,.1,5),wall);cube((1.3,0,1.5),(.1,5,5),wall)
# lamp: bare bulb on brass stand
L=(-.62,.12)
cyl((*L,.012),.11,.024,br,bv=.008);cyl((*L,.09),.012,.16,br);cyl((*L,.185),.03,.07,blk,bv=.004)
import math
opal=mat('opal',(.9,.88,.84),.35,em=(1,.70,.40),es=0,coat=.4)
nt=opal.node_tree;lw=nt.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=1.0;mr.inputs[4].default_value=.42;nt.links.new(lw.outputs['Facing'],mr.inputs[0])
mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=0;nt.links.new(mr.outputs[0],mu.inputs[0]);nt.links.new(mu.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Strength'])
lathe([(.0135,.215),(.0150,.228),(.0185,.243),(.0245,.259),(.0305,.275),(.0345,.291),(.0360,.306),(.0350,.320),(.0315,.332),(.0255,.341),(.0170,.3475),(.008,.3503),(.0001,.351)],(*L,0),opal).visible_shadow=False
tube([(L[0]-.11,L[1],.01),(L[0]-.3,L[1]+.2,.008),(L[0]-.9,L[1]+.3,.008),(-2.6,.3,.008)],.006,blk)
# books carrying the pointer
z=0
for i,(M,h,w) in enumerate([(bk1,.055,.34),(bk2,.045,.30)]):
    cube((-.12,.12,z+h/2),(w,.24,h),M,(0,0,.06*(1-2*i)),.004);cube((-.12,.118,z+h/2),(w-.012,.246,h-.012),pap,(0,0,.06*(1-2*i)));z+=h
P=z+.0135;cyl((-.12,.05,P),.0125,.15,blk,(0,math.pi/2,0),.002);cyl((-.045,.05,P),.0128,.02,st,(0,math.pi/2,0),.002);cyl((-.035,.05,P),.009,.012,blk,(0,math.pi/2,0));cyl((-.09,.05,P+.012),.005,.006,st,bv=.001)
tip=(-.028,.05,P);hit=(1.25,.05,P)
camera((-.35,-1.75,.52),(.17,.2,.23),30,4,(-.3,.05,.1))
print('P',proj((*L,.32)),proj(tip),proj(hit),flush=True)
amb=light('AREA',(-1,-2.5,3),12,(.5,.65,1),3,(0,.3,0));bg((0.01,0.013,0.02),1);render('desk_amb')
amb.hide_render=True;bg((0,0,0),0);mu.inputs[1].default_value=7
b=light('POINT',(*L,.306),14,(1,.72,.42),.02);render('desk_bulb')
mu.inputs[1].default_value=0;b.hide_render=True
R=mat('spot',(1,0,0),1,em=(1,.03,.02),es=400);d=cyl((1.249,.05,P),.011,.002,R,(0,math.pi/2,0));light('POINT',(1.21,.05,P),.6,(1,.03,.02),.01);render('desk_las')
