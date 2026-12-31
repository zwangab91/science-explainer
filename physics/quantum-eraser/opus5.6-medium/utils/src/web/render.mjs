// S=scale node render.mjs stills t1,t2 dir | node render.mjs vid f0 f1 out fps
import http from 'http';import fs from 'fs';import p from 'puppeteer-core';import{spawn}from'child_process';
const ty={js:'text/javascript',html:'text/html',json:'application/json'};
const srv=http.createServer((q,r)=>{try{const u=q.url.split('?')[0],f=u=='/'?'/index.html':u;r.setHeader('content-type',ty[f.split('.').pop()]||'application/octet-stream');r.end(fs.readFileSync('.'+f))}catch{r.statusCode=404;r.end()}}).listen(0);
const b=await p.launch({executablePath:'/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage'],protocolTimeout:600000});
const pg=await b.newPage();pg.on('console',m=>{const s=m.text();if(!/GPU stall|swiftshader/i.test(s))console.log(s.slice(0,1500))});pg.on('pageerror',e=>(console.log('ERR',e.message,e.stack?.slice(0,400)),process.exit(1)));
await pg.goto(`http://127.0.0.1:${srv.address().port}/?s=${process.env.S||1}`);await pg.waitForFunction('window.ready',{timeout:90000});
const [,,mode,a,c,o,fps=30]=process.argv;const get=async(t,q)=>Buffer.from((await pg.evaluate((t,q)=>shot(t,q),t,q)).split(',')[1],'base64');
if(mode=='stills'){for(const t of a.split(',')){const t0=Date.now();fs.writeFileSync(`${c}/${String((+t).toFixed(1)).padStart(5,'0')}.jpg`,await get(+t,.9));if(process.env.V)console.log(t,Date.now()-t0)}}
else{const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-threads','1',o],{stdio:['pipe','inherit','inherit']});
 for(let i=+a;i<+c;i++){const d=await get(i/fps,.97);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close();srv.close();
