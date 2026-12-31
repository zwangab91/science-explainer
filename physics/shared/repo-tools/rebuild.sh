# usage: rebuild.sh folder [project-folder] : take the film's rebuild package, check it, upload it, make it the source for build.py
f=$1; P=PROJECT_FILES/${2:-$f}; a=$P/rebuild/source.tar.gz; [ -f $a ] || a=$P/source.tar.gz; [ -f $a ] || { echo "no package"; exit 1; }
d=/tmp/w/rb/$f; mkdir -p /tmp/w/rb; rm -rf $d; mkdir $d; cp $a /tmp/w/rb/$f.tar.gz; tar xzf /tmp/w/rb/$f.tar.gz -C $d --no-same-owner || exit 1
n=$(ls -A $d | wc -l); [ $n = 1 ] && [ -d $d/$(ls -A $d) ] && { mv $d/$(ls -A $d) $d.x; rmdir $d; mv $d.x $d; }
ls $d; for x in BUILD.md INPUTS.md versions.txt build.sh; do [ -f $d/$x ] || echo "MISSING $x"; done
echo "-- private:"; grep -rniIE "OWNER_NAME|MESSAGE_|SESSION_ID|SESSION_ID|PRIVATE_LINK|MOUNT/(project|attach|user)|OTHER_STORAGE|@MAIL|OTHER_PROJECT|sk-[a-z0-9]{20}|ghp_" $d | cut -c1-220 | head -20 | tee /tmp/w/rb/$f.leaks
find $d | grep -iE "node_modules|\.git/|whisper.*onnx|kokoro.*onnx" | head -3
echo "-- largest:"; find $d -type f -printf '%s %P\n' | sort -rn | head -6; echo "-- not included:"; grep -iE "\| *no\b|not included|CC BY|unknown|not stated" $d/INPUTS.md | cut -c1-260
[ -s /tmp/w/rb/$f.leaks ] && [ "$3" != ok ] && { echo "STOP: look at the lines above"; exit 1; }
python3 - $f <<'P'
import json,sys,hashlib,base64,subprocess as s,os
f=sys.argv[1];a=f'/tmp/w/rb/{f}.tar.gz';u=json.load(open('/tmp/up/ur.json'))[f];b=open(a,'rb').read()
r=json.loads(s.run(['curl','-fsS','--retry','3','-X','PUT','-H','Content-Type: application/gzip','-T',a,u],check=True,capture_output=True,text=True).stdout)
assert r['md5Hash']==base64.b64encode(hashlib.md5(b).digest()).decode()
h='/tmp/w/rbhost.json';d=json.load(open(h)) if os.path.exists(h) else {}
d[f]=dict(url=f'https://storage.googleapis.com/science-explainer-films/physics/{f}/opus5.6-medium/{f}-rebuild.tar.gz',size=len(b),sha=hashlib.sha256(b).hexdigest());json.dump(d,open(h,'w'),indent=1);print('uploaded',len(b))
P
[ $? = 0 ] && { rm -rf /tmp/w/src/$f; cp -r $d /tmp/w/src/$f; }
