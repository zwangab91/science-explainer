import json,sys,re,numpy as np,soundfile as sf,sherpa_onnx
D='/tmp/tp/asr/sherpa-onnx-whisper-base.en/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'base.en-encoder.onnx',decoder=D+'base.en-decoder.onnx',tokens=D+'base.en-tokens.txt',num_threads=4,language='en',task='transcribe')
x,sr=sf.read('/tmp/tp2/audio/mono16k.wav',dtype='float32')
C=json.load(open('<project files>/twin-paradox/next-cut/with-mechanical-clock/source/cues.json'))
hook={'h1','h2','h3','h4','h5'}
out=[]
k=0
for L in C['lines']:
    off=4.0 if L['id'] in hook else 0.0
    ss=L['s']; tx=L['text']
    for i,(s0,t) in enumerate(zip(ss,tx)):
        s1=ss[i+1] if i+1<len(ss) else L['e']
        a=int(max(0,s0+off-0.10)*sr); b=int((s1+off+0.10)*sr)
        # whisper window is 30 s: split long chunks in two at the quietest point near the middle
        chunks=[(a,b)]
        if (b-a)/sr>28:
            mid=(a+b)//2; w=int(3*sr); seg=np.abs(x[mid-w:mid+w]); n=int(0.2*sr)
            e=np.convolve(seg,np.ones(n)/n,mode='same'); cut=mid-w+int(np.argmin(e)); chunks=[(a,cut),(cut,b)]
        hyp=[]
        for (p,q) in chunks:
            st=rec.create_stream(); st.accept_waveform(sr,x[p:q]); rec.decode_stream(st); hyp.append(st.result.text.strip())
        out.append(dict(k=k,id=L['id'],start=round(s0+off,2),end=round(s1+off,2),ref=t,hyp=' '.join(hyp)))
        k+=1
        if k%25==0: print(k,out[-1]['id'],out[-1]['hyp'],flush=True)
json.dump(out,open('/tmp/tp2/asr/film_asr.json','w'),indent=0)
print('DONE',k,flush=True)
