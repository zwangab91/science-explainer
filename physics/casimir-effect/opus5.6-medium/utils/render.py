import sys,base64,json,subprocess,time
from playwright.sync_api import sync_playwright
i,n,fps=int(sys.argv[1]),int(sys.argv[2]),30
dur=json.load(open('cues.json'))['END'][0];N=int(dur*fps);a,b=N*i//n,N*(i+1)//n
ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f image2pipe -c:v mjpeg -r {fps} -i - -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -threads 2 ../out/seg{i:02d}.mp4'.split(),stdin=subprocess.PIPE)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path="/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell",args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    g=br.new_page();g.goto('http://localhost:8123/index.html');g.wait_for_function('window.ready',timeout=90000)
    for f in range(a,b):
        ff.stdin.write(base64.b64decode(g.evaluate(f'grab({f/fps},.96)')))
        if f%100==0:print(f-a,b-a,time.time(),flush=True)
    br.close()
ff.stdin.close();ff.wait();print('DONE')
