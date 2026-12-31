"""Draws frames of the film with headless Chrome.
  render.py <timeline> video <out.mp4> <first> <end>     frames first..end-1 as one H.264 part
  render.py <timeline> frames <folder> <n> [<n> ...]      single frames as JPEG, <folder>/<timeline>-<n>.jpg
<timeline>, explained in BUILD.md: final (main.js, cues.json), first (main_first.js, cues_old.json) or bright (final with the first flash).
Frame n is the picture at n/30 seconds on that timeline."""
import base64,functools,http.server,os,subprocess,sys,threading,time
from playwright.sync_api import sync_playwright
FPS=30;HERE=os.path.dirname(os.path.abspath(__file__));tl,mode,out=sys.argv[1:4];nums=[int(x) for x in sys.argv[4:]]
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=HERE));threading.Thread(target=srv.serve_forever,daemon=True).start()
# the switches that were in force when the film was drawn
ARGS=["--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--font-render-hinting=none","--disable-lcd-text","--force-color-profile=srgb"]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=os.environ['CHROME'],args=ARGS)
    g=br.new_page();g.goto(f'http://127.0.0.1:{srv.server_port}/index.html?{tl}');g.wait_for_function('window.ready',timeout=180000)
    draw=lambda f:base64.b64decode(g.evaluate(f'grab({f/FPS},.96)'))
    if mode=='video':
        a,b=nums
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-threads','2',out],stdin=subprocess.PIPE)
        for f in range(a,b):
            ff.stdin.write(draw(f))
            if (f-a)%200==0:print(os.path.basename(out),f-a,'of',b-a,flush=True)
        ff.stdin.close()
        if ff.wait():sys.exit('ffmpeg failed')
    else:
        os.makedirs(out,exist_ok=True)
        for f in nums:
            draw(max(0,f-1))  # one run-up frame: the first picture after a start can differ by a hair
            open(f'{out}/{tl}-{f}.jpg','wb').write(draw(f))
    br.close()
