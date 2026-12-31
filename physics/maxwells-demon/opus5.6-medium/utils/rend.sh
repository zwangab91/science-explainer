# rend.sh outdir width fps start end  (4 workers, interleaved blocks, resumable)
export VK_DRIVER_FILES=/opt/swiftshader-llvm-fast/vk_swiftshader_icd.json; cd ~/film/web; mkdir -p ../fr
for k in 0 1 2 3; do (for try in 1 2 3; do node render.mjs out=$1 w=$2 fps=$3 start=$4 end=$5 n=4 k=$k $6 && break; done) > $1.log$k 2>&1 & done; wait; ls $1 | wc -l > $1.done
