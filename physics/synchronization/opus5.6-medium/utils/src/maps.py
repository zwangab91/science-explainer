# film time -> simulation time, shared by pictures and sound. [set, film start, film end, sim start, sim end]
import json
TL=json.load(open('web/timeline.json'));END=TL['dur'];L={l['i']:l for l in json.load(open('web/timeline.json'))['lines']};T=lambda i,k=0:L[i]['t1'] if k<0 else L[i]['s'][k]
m=[["a",0,T('h3')-.3,0,T('h3')-.3],              # from the very start; the cut to the front view skips 4 seconds
["a",T('h3')-.3,T('a1')-.3,T('h3')+3.7,T('a1')+3.7],
["f",T('a1',1)+1.35,T('a2')-.25,0,T('a2')-.25-T('a1',1)-1.35],
["f10",T('a2')-.25,T('b1')-.35,.3,.3+T('b1')-.1-T('a2')],
["s",T('b1')-.35,T('b2',0)-.1,0,T('b2')-T('b1')+.25],
["s",T('b2')-.1,T('b3')-.25,8,8+(T('b3')-T('b2')-.15)/5],
["p",T('b3')-.25,T('c1')-.3,30,30+(T('c1')-T('b3')-.05)/5],
["p",T('c1')-.3,T('c1',-1)+.4,0,3.6],
["p",T('c3',1)-.2,T('c3',-1)+.9,3.6,8.0],
["p",T('c3',-1)+.9,T('d1')-.35,24,24+(T('d1')-.35-T('c3',-1)-.9)/3],
["a",T('d1')-.35,T('d3')-.35,3,3+T('d3')-T('d1')],
["o",T('d3')-.35,T('e1')-.4,4,4+T('e1')-.05-T('d3')],
["a",T('z1')-.5,T('z1',2)-.05,70,70+T('z1',2)+.45-T('z1')],
["s",T('z1',2)-.05,T('z1',3)-.05,12,12+T('z1',3)-T('z1',2)],
["a",T('z1',3)-.05,T('z2')-.25,80,80+T('z2')-.2-T('z1',3)],
["a",T('z2',2)-.15,END,90,90+END-T('z2',2)+.15]]
json.dump(m,open('web/maps.json','w'));[print(x) for x in m]
