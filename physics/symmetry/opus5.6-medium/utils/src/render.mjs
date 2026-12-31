import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';import{spawn}from'child_process';
const[mode,out,w,...a]=process.argv.slice(2);const root=process.cwd();
const srv=http.createServer((q,s)=>{const p=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(q.url.startsWith('/index')){s.setHeader('content-type','text/html');return s.end('<script type="importmap">{"imports":{"three":"/node_modules/three/build/three.module.js"}}</script><script type="module" src="/src/main.js"></script>')}
 fs.readFile(p,(e,d)=>{if(e){s.statusCode=404;return s.end()}s.setHeader('content-type',p.endsWith('.js')?'text/javascript':p.endsWith('.json')?'application/json':'application/octet-stream');s.end(d)})}).listen(0);
await new Promise(r=>srv.once('listening',r));
const b=await chromium.launch({executablePath:process.env.CHROME,args:['--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();
p.on('console',m=>{const s=m.text();if(!/GPU stall|swiftshader/i.test(s))console.log('>',s.slice(0,900))});p.on('pageerror',e=>console.log('ERR',e.stack?.slice(0,600)));
await p.goto(`http://127.0.0.1:${srv.address().port}/index?w=${w}`);await p.waitForFunction('window.ready',null,{timeout:60000});
const shot=async t=>Buffer.from((await p.evaluate(t=>window.frame(t),t)).split(',')[1],'base64');
if(mode=='stills'){for(const t of a.map(Number)){const d=Date.now();fs.writeFileSync(`${out}/${t.toFixed(2).padStart(6,'0')}.jpg`,await shot(t));console.log(t,Date.now()-d,'ms',JSON.stringify(await p.evaluate(()=>info())))}}
else if(mode=='frames'){for(const f of a.map(Number)){if(f)await shot((f-1)/30);fs.writeFileSync(`${out}/${f}.jpg`,await shot(f/30))}} // one run-up frame each
else{const[f0,f1,fps]=a.map(Number);const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-threads','2',out],{stdio:['pipe','inherit','inherit']});
 for(let f=f0;f<f1;f++){const d=await shot(f/fps);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r));if(f%50==0)console.log(f)}ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close();srv.close();
