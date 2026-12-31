// node render.mjs out=dir w=1920 fps=24 start=0 end=262.9 n=4 k=0 | list=seconds,seconds | frames=100,2000 (each after two run-up frames of the same worker)
import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';
const a=Object.fromEntries(process.argv.slice(2).map(x=>x.split('=')));const root=import.meta.dirname;
const mt={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
const sv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)}})}).listen(0);
const port=sv.address().port;
// The film was made with a browser that is started with the last three switches; CHROME_ARGS replaces the whole list.
const b=await chromium.launch({executablePath:process.env.CHROME,args:process.env.CHROME_ARGS?process.env.CHROME_ARGS.split(' '):['--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--font-render-hinting=none','--disable-lcd-text','--force-color-profile=srgb']});
const p=await b.newPage({viewport:{width:1920,height:1080}});p.setDefaultTimeout(0);p.on('console',m=>{const s=m.text();if(!/GPU stall|GL Driver/.test(s))console.log('LOG',s.slice(0,600))});p.on('pageerror',e=>console.log('ERR',e.message,e.stack?.slice(0,300)));
await p.goto(`http://127.0.0.1:${port}/?w=${a.w||1920}${a.fast?'&fast=1':''}${a.only?'&only='+a.only:''}`);const T0=Date.now();
while(!(await p.evaluate(()=>window.ready))){await new Promise(r=>setTimeout(r,300));if(Date.now()-T0>90000){console.log('init timeout');process.exit(1)}}
console.log('init',(Date.now()-T0)/1e3);if(a.shots)console.log(JSON.stringify(await p.evaluate(()=>window.SHOTS)));
fs.mkdirSync(a.out,{recursive:true});
if(a.list){for(const t of a.list.split(',')){const s=Date.now();const d=await p.evaluate(t=>window.frame(+t,.9),t);fs.writeFileSync(`${a.out}/t${(+t).toFixed(2).padStart(6,'0')}.jpg`,Buffer.from(d,'base64'));console.log(t,Date.now()-s)}}
else if(a.frames){for(const i of a.frames.split(',').map(Number)){let d;for(const j of[i-8,i-4,i])if(j>=0)d=await p.evaluate(t=>window.frame(t),j/24);fs.writeFileSync(`${a.out}/${String(i).padStart(6,'0')}.jpg`,Buffer.from(d,'base64'))}}
else{const fps=+a.fps,s=Math.round(+a.start*fps),e=Math.round(+a.end*fps);const n=+(a.n||1),k=+(a.k||0);for(let i=s;i<e;i++){if(i%n!=k)continue;const f=`${a.out}/${String(i).padStart(6,'0')}.jpg`;if(fs.existsSync(f)&&!a.force)continue;const d=await p.evaluate(t=>window.frame(t),i/fps);fs.writeFileSync(f+'.tmp',Buffer.from(d,'base64'));fs.renameSync(f+'.tmp',f)}}
await b.close();sv.close();
