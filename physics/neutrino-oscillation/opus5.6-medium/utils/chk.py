# checks finished film: levels, black/frozen stretches, sheet
import subprocess as s,re
f='/root/w/out/Neutrino Oscillation.mp4'
print(s.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,duration,nb_frames:format=duration,size','-of','compact',f],capture_output=True,text=True).stdout)
P=[s.Popen(['ffmpeg','-hide_banner','-i',f]+x+['-f','null','-'],stderr=s.PIPE,text=True) for x in(['-vn','-af','loudnorm=print_format=summary'],['-an','-vf','scale=480:-1,blackdetect=d=0.3:pix_th=0.05,freezedetect=n=-60dB:d=1'])]
for p in P:
    e=p.communicate()[1];print('\n'.join(l for l in e.splitlines() if re.search('Input (Int|True)|black_start|freeze_',l)))
