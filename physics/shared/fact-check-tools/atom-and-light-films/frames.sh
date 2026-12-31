n=$1; mkdir -p f/$n
ffmpeg -v error -threads 1 -i v/$n.mp4 -an -vf "fps=1/2,scale=960:-2,drawtext=text='%{pts\:hms}':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6" -q:v 3 f/$n/%03d.jpg
echo $n done
