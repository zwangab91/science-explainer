# Joins the pieces, sets the loudness (two passes) and encodes the film.
# PIECES="0 45 127" joins only those pieces, as a short trial, into trial.mp4.
import root,subprocess,json,os
ks=[int(x) for x in os.environ.get('PIECES','').split()] or list(range(128));out='trial.mp4' if os.environ.get('PIECES') else 'the-double-slit.mp4'
f='loudnorm=I=-15:TP=-1.2:LRA=11'
e=subprocess.run(['ffmpeg','-hide_banner','-i','cache/mix.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr
j=json.loads(e[e.rindex('{'):]);f+=f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
open('seg/list.txt','w').write(''.join(f"file '{k:03d}.mp4'\n" for k in ks))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','seg/list.txt','-i','cache/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','19.5','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af',f+',aresample=48000','-c:a','aac','-aac_coder','fast','-b:a','256k','-movflags','+faststart','-t',str(2*len(ks)),out],check=True)
print('wrote',out)
