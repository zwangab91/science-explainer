import json,re,numpy as np,soundfile as sf
from script import L
T=json.load(open('timing.json'));P={}
for i,g,x in L:
    a,sr=sf.read(f'au/{i}.wav');h=sr//100;e=np.array([np.abs(a[k:k+h]).max() for k in range(0,len(a)-h,h)])
    s=e<.012;gaps=[];k=0
    while k<len(s):
        if s[k]:
            j=k
            while j<len(s) and s[j]:j+=1
            if j-k>=14 and k>5 and j<len(s)-3:gaps.append(j)
            k=j
        else:k+=1
    st=[T[i][0]+.0]+[round(T[i][0]+g/100,2) for g in gaps]
    P[i]=st;print(i,st,'|',len(re.findall(r'[,.?:]+',x)))
json.dump(P,open('phr.json','w'))
