import soundfile as sf,numpy as np,json
v,sr=sf.read('audio/voice_af_heart.wav'); C={c[0]:c[1:] for c in json.load(open('audio/cues.json'))['cues']}
def gaps(id):
    a,b=C[id];x=np.abs(v[int(a*sr):int(b*sr)]);h=int(.01*sr);e=[x[i:i+h].max()<.02 for i in range(0,len(x)-h,h)];o=[];i=0
    while i<len(e):
        j=i
        while j<len(e) and e[j]: j+=1
        if j-i>14:o.append((round(a+i*.01,2),round(a+j*.01,2)))
        i=j+1
    return o
for k in('gas3','ice2','out3','out4','esc2','esc4'): print(k,C[k],gaps(k))
c=json.load(open('src/cfg.json')); g=gaps('gas3'); hit=g[-2][1]; i=gaps('ice2'); land=i[-2][1]-.15
c.update(hits=[hit+.05],lands=[land],g0=int(2621-72*(hit+.05-C['gas1'][0]))); json.dump(c,open('src/cfg.json','w')); print(c)
