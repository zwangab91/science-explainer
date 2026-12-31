import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'src')
from script import S
from kokoro_onnx import Kokoro
k=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin');C=json.load(open('src/cues.json'))
T={i:x for i,x,_ in S}
T['c1']=T['c1'].replace('1918','nineteen eighteen');T['f1']=T['f1'].replace('2014','twenty fourteen');T['h4']=T['h4'].replace('1846','eighteen forty-six')
T['i1']='You can even bring the symmetry out of hiding. Chill certain materials until they superconduct. Inside, that free ripple is gone. And the magnetic lines get squeezed into separate threads, each carrying exactly the same amount.'
C['i1']['text']=T['i1'];json.dump(C,open('src/cues.json','w'),indent=0)
v,r=sf.read('audio/vo.wav');v=np.r_[v,np.zeros(max(0,int(252*r)-len(v)))]
def gen(p,sp):
    s,_=k.create(p,voice='af_heart',speed=sp,lang='en-us',is_phonemes=True)
    e=np.convolve(np.abs(s),np.ones(480)/480,'same');w=np.where(e>.004)[0];s=s[max(0,w[0]-600):w[-1]+1400];s[-600:]*=np.linspace(1,0,600);return s
for i in('i1',):
    p=k.tokenizer.phonemize(T[i],'en-us').replace('nˈoʊðɚ','nˈɜːtɚ');print(p[:90])
    a,b=C[i]['s'],C[i]['e'];sp=.98
    for _ in range(3): s=gen(p,sp);sp*=len(s)/r/(b-a);sp=max(.88,min(1.12,sp))
    print(i,b-a,len(s)/r,sp)
    v[int((a-.05)*r):int((b+.05)*r)]=0;j=int(a*r);v[j:j+len(s)]=s
sf.write('audio/vo.wav',v,r)
