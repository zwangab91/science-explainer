# whole film, small and coarse: prev.sh fps width
export VK_DRIVER_FILES=/opt/swiftshader-llvm-fast/vk_swiftshader_icd.json; cd ~/film/web; rm -rf /tmp/p; for k in 0 1 2 3; do timeout 600 node render.mjs out=/tmp/p w=${2:-480} fast=1 fps=${1:-2} start=0 end=258.6 n=4 k=$k > /tmp/p.log$k 2>&1 & done; wait; ls /tmp/p | wc -l
