import json,re
T=[dict(t0=a,t1=b,text=x) for a,b,x in json.load(open('vo/cues.json'))['cues'].values()]
s=open('PROJECT_FILES/gravitational-waves/source/srt.py').read().split('\n',1)[1]
exec(s.replace('import json,re','').replace("T=json.load(open('tl.json')); C=[]","C=[]").replace("'/tmp/gw/captions.srt'","'out/the-double-slit.srt'")) if "T=json" in s else exec("C=[]\n"+s)
