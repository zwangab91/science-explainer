# pv.sh width t,t,t cols -> /tmp/m.jpg  (3 workers)
export VK_DRIVER_FILES=/opt/swiftshader-llvm-fast/vk_swiftshader_icd.json; cd ~/film/web; rm -rf /tmp/pv; mkdir /tmp/pv
IFS=, read -ra X <<< "$2"; n=${#X[@]}
for k in 0 1 2 3; do l=""; for((i=k;i<n;i+=4)); do l+="${X[i]},"; done; [ -n "$l" ] && node render.mjs out=/tmp/pv w=$1 fast=1 list=${l%,} > /tmp/pv.log$k 2>&1 & done; wait
grep -hE 'ERR|LOG|Error|timeout' /tmp/pv.log? | sort | uniq -c | head -20; ls /tmp/pv|wc -l; bash ~/film/sheet.sh /tmp/pv ${3:-4} ${4:-480}
