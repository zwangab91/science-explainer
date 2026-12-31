cd ~/mm/app2
seq 0 240 6153 | grep -vxE '720|2880' | xargs -P4 -I{} bash -c 'e=$(({}+240)); [ $e -gt 6154 ] && e=6154; node r.mjs video ../out/t{}.mp4 {} $e > ../out/l{}.log 2>&1 && mv ../out/t{}.mp4 ../out/p$(printf %05d {}).mp4'
echo ALLDONE > ../out/done
