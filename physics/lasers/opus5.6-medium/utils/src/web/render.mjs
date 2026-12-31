// node render.mjs out=../fr frames=0-299 [tl=timeline-a.json] [n=4 k=0] [plate=0|1] [force=1]   (CHROME = browser to use)
import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const a=Object.fromEntries(process.argv.slice(2).map(x=>x.split('=')));const root=path.dirname(fileURLToPath(import.meta.url));
const mt={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
const sv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)}})}).listen(0);
const port=sv.address().port;
const b=await chromium.launch({executablePath:process.env.CHROME,args:['--enable-unsafe-swiftshader','--ignore-gpu-blocklist',...(process.env.CHROME_FLAGS||'').split(' ').filter(Boolean)]});
const p=await b.newPage({viewport:{width:1920,height:1080}});p.setDefaultTimeout(0);p.on('console',m=>{const s=m.text();if(!/GPU stall|GL Driver/.test(s))console.log('LOG',s.slice(0,600))});p.on('pageerror',e=>console.log('ERR',e.message,e.stack?.slice(0,300)));
await p.goto(`http://127.0.0.1:${port}/?w=${a.w||1920}${a.tl?'&tl='+a.tl:''}`);const T0=Date.now();
while(!(await p.evaluate(()=>window.ready))){await new Promise(r=>setTimeout(r,300));if(Date.now()-T0>150000){console.log('init timeout');process.exit(1)}}
console.log('init',(Date.now()-T0)/1e3);if(a.shots)console.log(JSON.stringify(await p.evaluate(()=>window.SHOTS)));
fs.mkdirSync(a.out,{recursive:true});
// frames=0-299,560-3294 : frame numbers at 24 a second, both ends included. n workers share them, this one is number k.
// plate=0 or 1 : only the shots without, or with, photoreal stills. Finished frames are skipped unless force=1.
const SH=await p.evaluate(()=>window.SHOTS);const isP=t=>{const i=SH.findIndex(s=>t<s[1]);const s=SH[i],n=SH[i+1];return !!(s?.[2]||(n&&t>n[0]-.33&&n[2]))};
const n=+(a.n||1),k=+(a.k||0);
for(const r of a.frames.split(',')){const [s,e]=r.split('-').map(Number);for(let i=s;i<=(e??s);i++){if(i%n!=k)continue;if(a.plate!=null&&isP(i/24)!=(a.plate=='1'))continue;const f=`${a.out}/${String(i).padStart(6,'0')}.jpg`;if(fs.existsSync(f)&&!a.force)continue;const d=await p.evaluate(t=>window.frame(t),i/24);fs.writeFileSync(f+'.tmp',Buffer.from(d,'base64'));fs.renameSync(f+'.tmp',f)}}
await b.close();sv.close();
