// node render.mjs out w fps start end [step worker nworkers | list t,t,t] only
import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const a=Object.fromEntries(process.argv.slice(2).map(x=>x.split('=')));const root=path.dirname(fileURLToPath(import.meta.url));
const mt={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
const sv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)}})}).listen(0);
const port=sv.address().port;
const b=await chromium.launch({executablePath:process.env.CHROME,args:(process.env.CHROME_ARGS||'--font-render-hinting=none --disable-lcd-text --force-color-profile=srgb --enable-unsafe-swiftshader --ignore-gpu-blocklist').split(' ')});
const p=await b.newPage({viewport:{width:1920,height:1080}});p.setDefaultTimeout(0);p.on('console',m=>{const s=m.text();if(!/GPU stall|GL Driver/.test(s))console.log('LOG',s.slice(0,600))});p.on('pageerror',e=>console.log('ERR',e.message,e.stack?.slice(0,300)));
await p.goto(`http://127.0.0.1:${port}/?w=${a.w||1920}${a.only?'&only='+a.only:''}`);const T0=Date.now();
while(!(await p.evaluate(()=>window.ready))){await new Promise(r=>setTimeout(r,300));if(Date.now()-T0>90000){console.log('init timeout');process.exit(1)}}
console.log('init',(Date.now()-T0)/1e3);if(a.shots)console.log(JSON.stringify(await p.evaluate(()=>window.SHOTS)));
fs.mkdirSync(a.out,{recursive:true});
if(a.list){for(const t of a.list.split(',')){const s=Date.now();const d=await p.evaluate(t=>window.frame(+t,.9),t);fs.writeFileSync(`${a.out}/t${(+t).toFixed(2).padStart(6,'0')}.jpg`,Buffer.from(d,'base64'));console.log(t,Date.now()-s)}}
else{const fps=+a.fps,s=Math.round(+a.start*fps),e=Math.round(+a.end*fps);const n=+(a.n||1),k=+(a.k||0);let first=true;for(let i=s;i<e;i++){if(i%n!=k)continue;const f=`${a.out}/${String(i).padStart(6,'0')}.jpg`;if(fs.existsSync(f)&&!a.force)continue;
  // Two things carry over from earlier pictures: one lamp's shadow is drawn only on the first picture after the page opens (the closed box),
  // and the glowing speck keeps the colour it had at the end of the shot 'chain-show'. So a start later in the film first draws those two pictures of this worker, then one picture of run-up.
  if(first){first=false;const h=await p.evaluate(()=>window.SHOTS.find(x=>x[1]=='hour')[0]);let c=Math.ceil(h*fps)-1;while((c-k)%n)c--;for(const j of new Set([k,c,i-n]))if(j>=k&&j<i)await p.evaluate(t=>window.frame(t),j/fps)}
  const d=await p.evaluate(t=>window.frame(t),i/fps);fs.writeFileSync(f+'.tmp',Buffer.from(d,'base64'));fs.renameSync(f+'.tmp',f)}}
await b.close();sv.close();
