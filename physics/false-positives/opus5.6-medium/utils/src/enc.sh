# joins the frames, the sound and the captions: bash enc.sh result.mp4
set -euo pipefail
O=$1; cd "$(dirname "$(readlink -f "$0")")"
A="-af volume=-0.8dB -c:a aac -b:a 256k"; S=out/mix.wav
# the film's own compressed sound, unless the sound was remade (REMAKE=1)
if [ -f ../audio/film-sound.m4a ] && [ -z "${REMAKE:-}" ]; then S=../audio/film-sound.m4a; A="-c:a copy"; fi
ffmpeg -y -loglevel error -framerate 24 -i fr/%06d.jpg -i $S -i out/film.srt -map 0:v -map 1:a -map 2 -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset medium -crf 17 -maxrate 14M -bufsize 28M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv $A -c:s mov_text -metadata:s:a:0 language=eng -metadata:s:s:0 language=eng -disposition:s:0 0 -metadata title="False Positives" -t 230.2 -movflags +faststart "$O"
