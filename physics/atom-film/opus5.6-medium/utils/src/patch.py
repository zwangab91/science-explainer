import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'src');from script import L
from kokoro_onnx import Kokoro
k=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin');T=json.load(open('out/t0.json'));N,sr=sf.read('out/narr0.wav');X={i:x for i,x,_ in L}
def say(id,sp):
    ph=k.tokenizer.phonemize(X[id],'en-us');a,_=k.create(ph,voice='af_heart',speed=sp,lang='en-us',is_phonemes=True)
    nz=np.where(np.abs(a)>.008)[0];a=a[max(0,nz[0]-500):nz[-1]+1500];a[-600:]*=np.linspace(1,0,600);print(id,len(a)/sr,ph);return a
z3=T['z3'][0];h2=T['h2'][1]
a,b,c=say('z1',1.0),say('z2',1.0),say('n5',.93)
for i in('z1','z2','n5'):N[int(T[i][0]*sr)-200:int(T[i][1]*sr)+200]=0
tb=z3-.40-len(b)/sr;ta=tb-.40-len(a)/sr;print('gap after h2',ta-h2,'n5 slack',T['n6'][0]-T['n5'][0]-len(c)/sr)
for i,t,x in(('z1',ta,a),('z2',tb,b),('n5',T['n5'][0],c)):
    j=int(t*sr);N[j:j+len(x)]+=x;T[i]=[round(t,3),round(t+len(x)/sr,3)]
sf.write('out/narr.wav',N,sr);json.dump(T,open('out/t.json','w'),indent=0);print({i:T[i] for i in('h2','z1','z2','z3','n5','n6')})
