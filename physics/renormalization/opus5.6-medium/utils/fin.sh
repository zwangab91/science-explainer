set -e
cd /tmp/w; ls seg/[0-9]*.mp4 | sort | sed "s|^|file '/tmp/w/|;s|$|'|" > list.txt; wc -l list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio/mix.flac -c:v libx264 -preset medium -crf 17 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -af "loudnorm=I=-15:TP=-2:LRA=11,aresample=48000" -c:a aac -aac_coder fast -b:a 256k -movflags +faststart -shortest out/Renormalization.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 out/Renormalization.mp4
ffmpeg -hide_banner -nostats -i out/Renormalization.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:"
