# rv.sh from to out : middle frame of each segment, tiled 3 wide
cd /home/user/ns/out; rm -f rv/t_*.png; for i in $(seq $1 $2); do f=$(printf %04d $i); ffmpeg -v error -y -ss 1 -i seg/$f.mp4 -frames:v 1 -vf scale=960:-1 rv/t_$f.png; done
ffmpeg -v error -y -pattern_type glob -i 'rv/t_*.png' -vf "tile=2x5:padding=4" -frames:v 1 rv/$3.png
