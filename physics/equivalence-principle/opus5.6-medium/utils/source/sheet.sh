# sheet.sh dir cols width
cd $1; rm -f m.jpg; ffmpeg -loglevel error -y -pattern_type glob -i '*.jpg' -vf "scale=${3:-960}:-1,tile=${2:-2}x$(( ($(ls *.jpg|wc -l)+${2:-2}-1)/${2:-2} )):padding=4" -frames:v 1 /tmp/m.jpg
