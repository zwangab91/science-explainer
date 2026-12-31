import re,json
L=[l for l in open('shots.txt') if l.startswith('[[')][0];S=json.loads(L)
src=open('web/film.js').read();fr=set();full={'rings2','street','street2'}
for n,a,b in S:
    m=re.search(r"add\('%s'.*?(?=\n add\('|\Z)"%n,src,re.S).group(0)
    o=re.findall(r"\{(?:fi:([\d.]+))?,?(?:fo:([\d.]+))?\}\)",m);o=o[-1] if o else ('','')
    fi=float(o[0] or 0);fo=float(o[1] or 0)
    # overlay only matters where a fade is active
    if n in full: r=[(a,b)]
    else: r=[(a,a+fi)]*(fi>0)+[(b-fo,b)]*(fo>0)
    for x,y in r: fr|=set(range(max(0,int(x*30)-1),min(7367,int(y*30)+2)))
    print(n,a,b,fi,fo)
fr=sorted(fr);print(len(fr));json.dump(fr,open('web/redo.json','w'))
