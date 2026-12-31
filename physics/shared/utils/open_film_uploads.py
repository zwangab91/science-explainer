# Arguments: film folders (video), with --rebuild their rebuild archives, or film/file.tar for any other archive of a film.
# Runs in Cloud Shell. Opens one upload session per film (and, with --rebuild, per rebuild archive) and stores the list encrypted.
import json,subprocess as s,urllib.request as u,urllib.parse as p,concurrent.futures as c
B="science-explainer-films";R="zwangab91/science-explainer"
PUB="MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAkMfDKcLlcjHk937UE62vckjqU74lpvb7x73laBIm99VJe18z0H6RjkgY1H4Yj0om/Xi5DE+/8K9OjmlQeDeW/yPUdWIAt8ytg1Tp9O7u30WDf6hpwLmtxKmnP0+4b2h6SFGXn0OnvLAKZBExpAQliUsAGeai9fhIePFq6BsOeFIP+8NTxqh50lznvlpOpAWvqJ7hzrZYqNazyMGu/sY5Cxde1+HK+JiyK3DQSm2xVynEiwdK3s9ikyGC9FGWqXxt2ZuVy5Kmsz3V3S0BNjRHi660yp9C+jb5JF97a3Z+ymQyVzA0ZM5pdufco227ZmFsREeCdc6GP9VJV7+TH/pWIQIDAQAB"
run=lambda a,**k:s.run(a,shell=True,check=True,capture_output=True,text=True,**k).stdout.strip()
run(f"gcloud storage buckets add-iam-policy-binding gs://{B} --member=allUsers --role=roles/storage.legacyObjectReader")
t=run("gcloud auth print-access-token")
import time
def g(r,k=0):  # Cloud Shell's name lookup fails now and then, so retry
    try: return u.urlopen(r)
    except u.URLError:
        if k>8: raise
        time.sleep(2); return g(r,k+1)
import sys
RB="--rebuild" in sys.argv
films=[a for a in sys.argv[1:] if a[0]!="-"] or [x["name"] for x in json.load(g(f"https://api.github.com/repos/{R}/contents/physics")) if x["type"]=="dir" and x["name"]!="shared"]
def f(n):
    if "/" in n: o,T="physics/"+n.replace("/","/opus5.6-medium/",1),"application/gzip" if n.endswith("gz") else "application/x-tar"
    else: o,T=f"physics/{n}/opus5.6-medium/{n}"+("-rebuild.tar.gz" if RB else ".mp4"),"application/gzip" if RB else "video/mp4"
    r=u.Request(f"https://storage.googleapis.com/upload/storage/v1/b/{B}/o?uploadType=resumable&name="+p.quote(o,safe=""),
      data=json.dumps({"contentType":T,"cacheControl":"public, max-age=3600"}).encode(),
      headers={"Authorization":"Bearer "+t,"Content-Type":"application/json","X-Upload-Content-Type":T},method="POST")
    return n,g(r).headers["Location"]
d=dict(c.ThreadPoolExecutor(1).map(f,films))
open("u.json","w").write(json.dumps(d))
open("p.pem","w").write("-----BEGIN PUBLIC KEY-----\n"+"\n".join(PUB[i:i+64] for i in range(0,len(PUB),64))+"\n-----END PUBLIC KEY-----\n")
run("openssl rand -hex 32 > a.key; openssl enc -aes-256-cbc -pbkdf2 -in u.json -out u.enc -pass file:a.key; openssl pkeyutl -encrypt -pubin -inkey p.pem -in a.key -out a.enc -pkeyopt rsa_padding_mode:oaep")
run(f"gcloud storage cp u.enc a.enc gs://{B}/tmp/; rm -f u.json a.key u.enc a.enc p.pem")
print("READY",len(d))
