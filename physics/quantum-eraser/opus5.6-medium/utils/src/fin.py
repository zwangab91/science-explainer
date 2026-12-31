# Loudness: measure cache/mix.wav, then set it to -15 LUFS with a peak limit. Writes cache/final.wav (24 bit) and cache/twoloop.m4a (the film's sound).
import subprocess,json
f='loudnorm=I=-15:TP=-1.5:LRA=11'
e=subprocess.run(['ffmpeg','-hide_banner','-i','cache/mix.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(e[e.rindex('{'):]);f+=f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000,alimiter=limit=0.75:level=false"
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','cache/mix.wav','-af',f,'-c:a','pcm_s24le','cache/final.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','cache/mix.wav','-af',f,'-c:a','aac','-aac_coder','twoloop','-b:a','256k','cache/twoloop.m4a'],check=True)
