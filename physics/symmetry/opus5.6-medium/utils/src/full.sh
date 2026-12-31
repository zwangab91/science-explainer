cd ~/sym; mkdir -p out/c; T=7542; S=189
seq 0 $S $((T-1)) | xargs -P 4 -I{} sh -c 'e=$(( {}+'$S' )); [ $e -gt '$T' ] && e='$T'; f=$(printf %05d {}); [ -f out/c/$f.mp4 ] || (node src/render.mjs clip out/c/$f.tmp.mp4 1920 {} $e 30 >out/c/$f.log 2>&1 && mv out/c/$f.tmp.mp4 out/c/$f.mp4)'
