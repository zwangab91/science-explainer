# Reads the loudness that ffmpeg measured (ln.json) and prints the filter that brings the mix to -14.5 LUFS.
import json;j=json.load(open('ln.json'))
print(f"loudnorm=I=-14.5:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
