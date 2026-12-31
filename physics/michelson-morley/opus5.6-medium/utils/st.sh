# st.sh dir "times A" "times B" : stills in two procs then sheet(s) of 8
rm -rf $1; cd ~/mm/app2; (timeout 115 node r.mjs stills $1 $2 & timeout 115 node r.mjs stills $1 $3 & wait)|grep -vE "ms$|404|PCF"
cd $1; F=($(ls)); echo ${F[@]}; ~/mm/sheet.sh $1 $1/A.jpg ${F[@]:0:8}; [ ${#F[@]} -gt 8 ] && ~/mm/sheet.sh $1 $1/B.jpg ${F[@]:8:8}; [ ${#F[@]} -gt 16 ] && ~/mm/sheet.sh $1 $1/C.jpg ${F[@]:16:8};true
