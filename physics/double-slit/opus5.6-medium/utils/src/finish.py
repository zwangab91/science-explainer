import subprocess,json,re,sys
f='loudnorm=I=-15:TP=-1.2:LRA=11'
e=subprocess.run(['ffmpeg','-hide_banner','-i','cache/mix.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(e[e.rindex('{'):]);f+=f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
open('list.txt','w').write(''.join(f"file 'seg/{k:03d}.mp4'\n" for k in range(128)))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','list.txt','-i','cache/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','19.5','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af',f+',aresample=48000','-c:a','aac','-aac_coder','fast','-b:a','256k','-movflags','+faststart','-t','256','out/final.mp4'],check=True)
