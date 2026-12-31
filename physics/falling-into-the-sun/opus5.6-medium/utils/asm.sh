set -e; cd ~/sun; # run asm3.py first
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i audio/final.wav -i film.srt -map 0:v -map 1:a -map 2:s -c:v copy -c:a aac -aac_coder fast -b:a 256k -c:s mov_text -metadata:s:s:0 language=eng -metadata title="What If You Fell Into the Sun?" -movflags +faststart out.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -show_entries format=size,bit_rate -of compact out.mp4
ffmpeg -hide_banner -i out.mp4 -map 0:a -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:" | tail -2
