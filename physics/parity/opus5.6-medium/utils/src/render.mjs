// node render.mjs frames out_prefix n1,n2,..  (single film frames, each with one frame of run-up)
// node render.mjs still out_prefix t1,t2,..  |  node render.mjs seq out.mp4 f0 f1 fps   (scale via S=)
import http from 'http';import fs from 'fs';import path from 'path';import {spawn} from 'child_process';import puppeteer from 'puppeteer-core';
const [,,mode,out,...a]=process.argv,root=import.meta.dirname,MT={'.html':'text/html','.js':'text/javascript','.json':'application/json','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/,'/index.html'));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':MT[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);
const b=await puppeteer.launch({executablePath:process.env.CH||'/usr/bin/google-chrome',headless:true,args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader',...(process.env.GLARGS||'').split(' ').filter(Boolean)],protocolTimeout:600000});
const p=await b.newPage();p.on('console',m=>/error|warn/i.test(m.type())&&!/GPU stall|GL Driver/.test(m.text())&&console.log(m.text().slice(0,900)));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:${srv.address().port}/?s=${process.env.S||1}`);await p.waitForFunction('window.ready',{timeout:120000});
const get=async t=>Buffer.from((await p.evaluate(t=>grab(t),t)).split(',')[1],'base64');
if(mode=='still'){for(const t of a[0].split(',')){const s=Date.now();fs.writeFileSync(`${out}_${String(t).padStart(6,'0')}.jpg`,await get(+t));if(process.env.V)console.log(t,Date.now()-s)}}
else if(mode=='frames'){for(const f of a[0].split(',')){await get(Math.max(0,f-1)/30);fs.writeFileSync(`${out}-${f}.jpg`,await get(+f/30))}}
else{const[f0,f1,fps]=a.map(Number);const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
 for(let f=f0;f<f1;f++){if(!ff.stdin.write(await get(f/fps)))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close();srv.close();
