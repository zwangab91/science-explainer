import subprocess,json,glob
f='loudnorm=I=-15:TP=-1.2:LRA=11'
e=subprocess.run(['ffmpeg','-hide_banner','-i','cache/mix.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(e[e.rindex('{'):]);f+=f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
S=sorted(glob.glob('cache/seg/???.mp4'));open('cache/list.txt','w').write(''.join(f"file '{s[6:]}'\n" for s in S))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','cache/list.txt','-i','cache/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f+',aresample=48000','-c:a','aac','-b:a','256k','-movflags','+faststart','out/film.mp4'],check=True)
