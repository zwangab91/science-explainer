# usage: sheet.sh name t,t,t
cd ~/film/web; rm -rf ../t/$1; node render.mjs out=../t/$1 w=${W:-960} list=$2 | grep -E "LOG|ERR"; cd ../t/$1; n=$(ls|wc -l); ffmpeg -v error -y -pattern_type glob -i '*.jpg' -vf "scale=640:-1,tile=3x$(( (n+2)/3 ))" -frames:v 1 ../$1.png
