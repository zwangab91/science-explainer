import subprocess,json
f='loudnorm=I=-15:TP=-1.5:LRA=11'
e=subprocess.run(['ffmpeg','-hide_banner','-i','cache/mix.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(e[e.rindex('{'):]);f+=f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000,alimiter=limit=0.75:level=false"
for c in('fast','twoloop'):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','cache/mix.wav','-af',f,'-c:a','aac','-aac_coder',c,'-b:a','256k',f'cache/{c}.m4a'],check=True)
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f'cache/{c}.m4a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    print(c,[l.strip() for l in e[e.rindex('Summary'):].split('\n') if 'I:' in l or 'Peak:' in l])
