# usage: fetch.sh folder : unpack source, media, upload
f=$1; P=PROJECT_FILES/${2:-$f}; d=/tmp/w/src/$f; ls -la $P; mkdir -p $d
s=$(find $P -name '*.tar.gz' | head -1); if [ -n "$s" ]; then tar xzf "$s" -C $d; elif [ -d $P/source ]; then cp -r $P/source/. $d/; fi
[ -d $d/$f ] && { cp -r $d/$f/. $d/ && rm -rf $d/$f; }
(cd /tmp/w; bash tools/media.sh $f $2; cat media/$f.json; echo) & (cd /tmp/up; python3 put.py $f) & wait
find $d -type f -not -path '*/node_modules/*' -printf '%s %P\n' | sort -k2 | head -60
grep -niE "licen|credit|CC BY|CC0|MIT" $P/*.md
