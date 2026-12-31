// node render.mjs out=DIR w=1920 fps=24 start=0 end=239.7 n=4 k=0   |   out=DIR frames=12,13,50
import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const a=Object.fromEntries(process.argv.slice(2).map(x=>x.split('=')));const root=path.dirname(fileURLToPath(import.meta.url));
const mt={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg','.png':'image/png'};
const sv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)}})}).listen(0);
const port=sv.address().port;
// stock Chrome headless shell; the first three switches give the same lettering and colours as the browser the film was made with
const b=await chromium.launch({executablePath:process.env.CHROME,args:(process.env.CHROME_ARGS||'--font-render-hinting=none --disable-lcd-text --force-color-profile=srgb --enable-unsafe-swiftshader --ignore-gpu-blocklist').split(' ')});
const p=await b.newPage({viewport:{width:800,height:600}});p.setDefaultTimeout(0);p.on('console',m=>{const s=m.text();if(!/GPU stall|GL Driver/.test(s))console.log('LOG',s.slice(0,600))});p.on('pageerror',e=>console.log('ERR',e.message,e.stack?.slice(0,300)));
await p.goto(`http://127.0.0.1:${port}/?w=${a.w||1920}${a.only?'&only='+a.only:''}`);const T0=Date.now();
while(!(await p.evaluate(()=>window.ready))){await new Promise(r=>setTimeout(r,300));if(Date.now()-T0>90000){console.log('init timeout');process.exit(1)}}
console.log('init',(Date.now()-T0)/1e3);if(a.shots)console.log(JSON.stringify(await p.evaluate(()=>window.SHOTS)));
fs.mkdirSync(a.out,{recursive:true});
// q=.9 sets the JPEG quality (default .95). frames=12,13,50 draws just those; otherwise frames start*fps to end*fps, every n-th beginning with the k-th. Frames already there are kept.
const fps=+a.fps||24,n=+(a.n||1),k=+(a.k||0);let L=a.frames?a.frames.split(',').map(Number):[];
if(!a.frames)for(let i=Math.round(+a.start*fps);i<Math.round(+a.end*fps);i++)if(i%n==k)L.push(i);
for(const i of L){const f=`${a.out}/${String(i).padStart(6,'0')}.jpg`;if(fs.existsSync(f)&&!a.force)continue;const d=await p.evaluate(t=>window.frame(...t),[i/fps,+(a.q||.95)]);fs.writeFileSync(f+'.tmp',Buffer.from(d,'base64'));fs.renameSync(f+'.tmp',f)}
await b.close();sv.close();
