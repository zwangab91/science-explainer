// Draws the film page in Chrome, frame by frame.
//   node render.mjs stills f1,f2,..      writes st/<frame>.jpg  (frame numbers, 30 per second)
//   node render.mjs vid <from> <to> out  frames from..to-1 as an H.264 piece
import http from 'http';import fs from 'fs';import p from 'puppeteer-core';import{spawn}from'child_process';
const ty={js:'text/javascript',html:'text/html',json:'application/json'};
const srv=http.createServer((q,r)=>{try{const f=q.url=='/'?'/index.html':q.url;r.setHeader('content-type',ty[f.split('.').pop()]||'application/octet-stream');r.end(fs.readFileSync('.'+f))}catch{r.statusCode=404;r.end()}}).listen(0);
const b=await p.launch({executablePath:process.env.CHROME,args:['--no-sandbox','--font-render-hinting=none','--disable-lcd-text','--force-color-profile=srgb','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage'],protocolTimeout:600000});
const pg=await b.newPage();pg.on('console',m=>{const s=m.text();if(!/GPU stall|swiftshader/i.test(s))console.log(s.slice(0,1500))});pg.on('pageerror',e=>(console.log('ERR',e.message,e.stack?.slice(0,300)),process.exit(1)));
await pg.goto(`http://127.0.0.1:${srv.address().port}/`);await pg.waitForFunction('window.ready',{timeout:120000});
const [,,mode,a,c,o]=process.argv;const get=async(t,q)=>Buffer.from((await pg.evaluate((t,q)=>shot(t,q),t,q)).split(',')[1],'base64');
if(mode=='stills'){fs.mkdirSync('st',{recursive:true});for(const f of a.split(','))fs.writeFileSync(`st/${f}.jpg`,await get(+f/30,.97))}
else{const ff=spawn(process.env.FFMPEG||'ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-threads','1',o],{stdio:['pipe','inherit','inherit']});
 for(let i=+a;i<+c;i++){const d=await get(i/30,.97);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();const code=await new Promise(r=>ff.on('close',r));if(code)process.exit(code)}
await b.close();srv.close();
