import soundfile as sf,numpy as np;x,s=sf.read('audio/mix.wav');print(len(x)/s,abs(x).max());print([round(20*np.log10(np.sqrt((x[i*s*10:(i+1)*s*10]**2).mean())+1e-9),1) for i in range(27)])
