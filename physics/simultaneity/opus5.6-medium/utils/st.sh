# st.sh dir width list  -> two parallel workers
rm -rf $1; cd web; IFS=, read -ra A <<< "$3"; a=();b=(); for i in "${!A[@]}"; do ((i%2)) && b+=(${A[i]}) || a+=(${A[i]}); done
j(){ local IFS=,; echo "$*"; }
timeout 110 node render.mjs out=../$1 w=$2 list=$(j ${a[@]}) | grep -v -E "404|Motion" & timeout 110 node render.mjs out=../$1 w=$2 list=$(j ${b[@]}) | grep -v -E "404|Motion" & wait
