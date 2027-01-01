# Runs here. Decrypts the session list and sends each film; checks md5 as reported by Google.
import sys,json,subprocess as s,glob,hashlib,base64,concurrent.futures as c,urllib.parse as p
B="https://storage.googleapis.com/science-explainer-films/"
run=lambda a:s.run(a,shell=True,check=True,capture_output=True,text=True).stdout
if "--fetch" in sys.argv: run(f"cd /tmp/up; curl -fsS -O {B}tmp/u.enc -O {B}tmp/a.enc; openssl pkeyutl -decrypt -inkey k.pem -in a.enc -out a.key -pkeyopt rsa_padding_mode:oaep; openssl enc -d -aes-256-cbc -pbkdf2 -in u.enc -out u.json -pass file:a.key")
if "--fetch" in sys.argv and glob.glob("/tmp/up/u_old.json"): json.dump({**json.load(open("/tmp/up/u_old.json")),**json.load(open("/tmp/up/u.json"))},open("/tmp/up/u.json","w"))
d=json.load(open("/tmp/up/u.json"))
# usage: put.py [--fetch] film ...  (each session works once)
d={n:d[n] for n in sys.argv[1:] if n!="--fetch"}
def src(n):
    n={"why-there-is-something":"why-something","rotated-objects":"why-fast-objects-look-rotated"}.get(n,n)
    g=[x for x in glob.glob(f"PROJECT_FILES/{n}/*.mp4")]
    if n=="twin-paradox": g=[f"PROJECT_FILES/{n}/twin-paradox.mp4"]
    assert len(g)==1,(n,g); return g[0]
S={n:src(n) for n in d}
def f(n):
    try:
        h=hashlib.md5()
        with open(S[n],"rb") as q:
            for b in iter(lambda:q.read(1<<22),b""): h.update(b)
        r=json.loads(s.run(["curl","-fsS","--retry","3","-X","PUT","-H","Content-Type: video/mp4","-T",S[n],d[n]],check=True,capture_output=True,text=True).stdout)
        ok=r["md5Hash"]==base64.b64encode(h.digest()).decode()
        print("ok" if ok else "BAD",n,r["size"],flush=True); return n,ok
    except Exception as e: print("FAIL",n,type(e).__name__,flush=True); return n,False
r=dict(c.ThreadPoolExecutor(6).map(f,d))
import os
old=json.load(open("/tmp/w/host.json")) if os.path.exists("/tmp/w/host.json") else {}
json.dump({**old,**{n:B+p.quote(f"physics/{n}/opus5.6-medium/{n}.mp4") for n in r if r[n]}},open("/tmp/w/host.json","w"),indent=1)
print("DONE",sum(r.values()),"of",len(r))
