cd /home/user/w
ffmpeg -v error -y -framerate 30 -i fr/%06d.jpg -i out/final.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 16 -maxrate 14M -bufsize 28M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart out/film.mp4
echo ok > fin.done
