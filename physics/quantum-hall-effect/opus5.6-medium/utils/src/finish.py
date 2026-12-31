import subprocess,json,os
# The published film's own compressed sound is joined, unless the sound was made again (NEWSOUND=1).
D=json.load(open('cues.json'))['dur'];n=(int(D*24)-1)//120+1
if os.environ.get('NEWSOUND'):
    f='loudnorm=I=-15:TP=-1.5:LRA=11';e=subprocess.run(['ffmpeg','-hide_banner','-i','audio/mix.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(e[e.rindex('{'):]);f+=f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    snd='audio/mix.wav';ac=['-af',f+',aresample=48000','-c:a','aac','-aac_coder','fast','-b:a','256k']
else: snd='../audio/film-sound.m4a';ac=['-c:a','copy']
open('list.txt','w').write(''.join(f"file 'seg/{k:03d}.mp4'\n" for k in range(n)))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','list.txt','-i',snd,'-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','19','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',*ac,'-movflags','+faststart','final.mp4'],check=True)
