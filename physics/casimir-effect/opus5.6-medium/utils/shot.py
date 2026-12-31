import sys,base64,json,time,io
from playwright.sync_api import sync_playwright
from PIL import Image
cues=json.load(open('cues.json'))
def T(s):
    if s[0].isalpha():
        k,*o=s.split('+');v=cues[k][0];return v+(float(o[0]) if o else 0)
    return float(s)
out=sys.argv[1];ts=[T(a) for a in sys.argv[2:]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell",args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    g=b.new_page(viewport={'width':1920,'height':1080});g.on('console',lambda m:print('C',m.text[:400]) if m.type in('error','warning') and 'ReadPixels' not in m.text else None);g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://localhost:8123/index.html');g.wait_for_function('window.ready',timeout=90000)
    ims=[]
    for t in ts:
        s=time.time();d=g.evaluate(f'grab({t},.92,.4)');print(round(t,2),round(time.time()-s,2));ims.append(Image.open(io.BytesIO(base64.b64decode(d))))
    b.close()
w,h=ims[0].size;n=3 if len(ims)>2 else len(ims);W=Image.new('RGB',(w*n,h*((len(ims)+n-1)//n)))
for i,m in enumerate(ims):W.paste(m,(i%n*w,i//n*h))
W.save(out,quality=88)
