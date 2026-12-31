// Draws film frames as JPEG files: node render.mjs out=<folder> start=<first> end=<last+1> [n=<workers> k=<worker>] [frames=5,900,...]
// CHROME = the headless shell; CHROME_ARGS replaces the graphics switches
import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const a=Object.fromEntries(process.argv.slice(2).map(x=>x.split('=')));const root=path.dirname(fileURLToPath(import.meta.url));
const mt={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg','.png':'image/png'};
const sv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)}})}).listen(0);
const port=sv.address().port;
const b=await chromium.launch({executablePath:process.env.CHROME,args:[...(process.env.CHROME_ARGS||'--enable-unsafe-swiftshader').split(' '),'--font-render-hinting=none','--disable-lcd-text','--force-color-profile=srgb']});
const p=await b.newPage({viewport:{width:1920,height:1080}});p.setDefaultTimeout(0);p.on('console',m=>{const s=m.text();if(!/GPU stall|GL Driver/.test(s))console.log('LOG',s.slice(0,600))});p.on('pageerror',e=>console.log('ERR',e.message,e.stack?.slice(0,300)));
await p.goto(`http://127.0.0.1:${port}/?w=${a.w||1920}${a.only?'&only='+a.only:''}`);const T0=Date.now();
while(!(await p.evaluate(()=>window.ready))){await new Promise(r=>setTimeout(r,300));if(Date.now()-T0>90000){console.log('init timeout');process.exit(1)}}
console.log('init',(Date.now()-T0)/1e3);if(a.shots)console.log(JSON.stringify(await p.evaluate(()=>window.SHOTS)));
fs.mkdirSync(a.out,{recursive:true});
const fps=30,n=+(a.n||1),k=+(a.k||0),todo=a.frames?a.frames.split(',').map(Number):Array.from({length:a.end-a.start},(_,i)=>i+ +a.start).filter(i=>i%n==k);
for(let q=0;q<todo.length;q++){const i=todo[q],f=`${a.out}/${String(i).padStart(6,'0')}.jpg`;if(fs.existsSync(f)&&!a.force)continue;
  if(!q)await p.evaluate(t=>window.frame(t),Math.max(0,i-1)/fps); // run-up: the first picture after a start can differ by a hair
  const d=await p.evaluate(t=>window.frame(t),i/fps);fs.writeFileSync(f+'.tmp',Buffer.from(d,'base64'));fs.renameSync(f+'.tmp',f)}
await b.close();sv.close();
