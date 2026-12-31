// node render.mjs out=DIR ver=A|B|C fps=24 from=FRAME to=FRAME n=WORKERS k=WORKER   or   frames=N,N,N   or   list=SEC,SEC (smaller previews: w=960)
import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const a=Object.fromEntries(process.argv.slice(2).map(x=>{const i=x.indexOf('=');return[x.slice(0,i),x.slice(i+1)]}));const root=path.dirname(fileURLToPath(import.meta.url));
const mt={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg','.png':'image/png'};
const sv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)}})}).listen(0);
const port=sv.address().port;
const b=await chromium.launch({executablePath:process.env.CHROME,args:(process.env.CHROME_ARGS||'--enable-unsafe-swiftshader --font-render-hinting=none --disable-lcd-text --force-color-profile=srgb').split(' ')});
const p=await b.newPage({viewport:{width:1920,height:1080}});p.setDefaultTimeout(0);p.on('console',m=>{const s=m.text();if(!/GPU stall|GL Driver/.test(s))console.log('LOG',s.slice(0,600))});p.on('pageerror',e=>console.log('ERR',e.message,e.stack?.slice(0,300)));
await p.goto(`http://127.0.0.1:${port}/?w=${a.w||1920}${a.x||''}${a.ver?'&ver='+a.ver:''}${a.only?'&only='+a.only:''}`);const T0=Date.now();
while(!(await p.evaluate(()=>window.ready))){await new Promise(r=>setTimeout(r,300));if(Date.now()-T0>90000){console.log('init timeout');process.exit(1)}}
console.log('init',(Date.now()-T0)/1e3);if(a.shots)console.log(JSON.stringify(await p.evaluate(()=>window.SHOTS)));
fs.mkdirSync(a.out,{recursive:true});
if(a.list){for(const t of a.list.split(',')){const s=Date.now();const d=await p.evaluate(t=>window.frame(+t,.9),t);fs.writeFileSync(`${a.out}/t${(+t).toFixed(2).padStart(6,'0')}.jpg`,Buffer.from(d,'base64'));console.log(t,Date.now()-s)}}
else if(a.frames){for(const n of a.frames.split(',').map(Number)){await p.evaluate(t=>window.frame(t),Math.max(0,n-1)/24);const d=await p.evaluate(t=>window.frame(t),n/24);fs.writeFileSync(`${a.out}/${String(n).padStart(6,'0')}.jpg`,Buffer.from(d,'base64'))}} // one frame of run-up each
else{const fps=+a.fps,s=a.from?+a.from:Math.round(+a.start*fps),e=a.to?+a.to:Math.round(+a.end*fps);const n=+(a.n||1),k=+(a.k||0);if(s>0)await p.evaluate(t=>window.frame(t),(s-1)/fps); // run-up
 for(let i=s;i<e;i++){if(i%n!=k)continue;const f=`${a.out}/${String(i).padStart(6,'0')}.jpg`;if(fs.existsSync(f)&&!a.force)continue;const d=await p.evaluate(t=>window.frame(t),i/fps);fs.writeFileSync(f+'.tmp',Buffer.from(d,'base64'));fs.renameSync(f+'.tmp',f)}}
await b.close();sv.close();
