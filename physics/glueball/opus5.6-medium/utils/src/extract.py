import fitz,json,sys,numpy as np
# page 6 of arXiv:2312.05324v2, Fig 1(c): vector graphics -> event counts per 15 MeV
p=fitz.open(sys.argv[1])[5]; dots=[];lab=[]
for d in p.get_drawings():
    r=d['rect']
    if d['type']=='f' and len(d['items'])==2 and r.x1<175 and 415<r.y0<525 and d['fill']==(0,0,0): dots.append(((r.x0+r.x1)/2,(r.y0+r.y1)/2))
for w in p.get_text('words'):
    if w[0]<175 and 415<w[1]<535: lab.append((w[4],round((w[0]+w[2])/2,2),round((w[1]+w[3])/2,2)))
print(lab)
# tick marks: short horizontals at left edge / verticals at bottom
T=[]
for d in p.get_drawings():
    r=d['rect']
    if d['type']=='s' and len(d['items'])==1 and 415<r.y0<525 and r.x1<175 and (r.x0<72.8 and r.width>2.2 and r.width<6 or r.y1>520.9 and r.height>2.2 and r.height<6): T.append([round(v,2) for v in r])
print(T)
print(sorted(dots)); json.dump(sorted(dots),open('dots.json','w'))
