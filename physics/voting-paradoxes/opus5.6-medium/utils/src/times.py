"""Start time of every narration line, from the recorded voice."""
import soundfile as sf, os
from script import L
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T={};D={};t=3.4
for id,g,x in L: d=sf.info(f"{R}/audio/lines/{id}.wav").duration; T[id]=t; D[id]=d; t+=d+g
END=t; FPS=24; NF=int(END*FPS)
if __name__=="__main__": print(END,NF); print({k:round(v,2) for k,v in T.items()})
