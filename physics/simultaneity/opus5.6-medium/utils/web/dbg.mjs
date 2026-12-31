import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';
const root=process.cwd();const mt={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg','.png':'image/png'};
const sv=http.createServer((q,r)=>{const f=path.join(root,q.url.split('?')[0].replace(/^\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)}})}).listen(0);
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage();p.setDefaultTimeout(60000);p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`http://127.0.0.1:${sv.address().port}/?w=960`);while(!(await p.evaluate(()=>window.ready)))await new Promise(r=>setTimeout(r,200));
console.log(await p.evaluate(()=>{const o=[],c=window.ctx,t=274/30,px=()=>Array.from(c.X.getImageData(380,390,1,1).data).slice(0,3).join();const go=(n)=>{frame(t);o.push(n+' '+px())};go('base');frame(273/30);o.push('273 '+px());
 const L=[];c.wd.scene.traverse(x=>{if(x.isLight)L.push(x)});for(const l of L){const i=l.intensity;l.intensity=0;go(l.type+' '+l.position.toArray().map(v=>v.toFixed(1)));l.intensity=i}
 const M=[];c.wd.train.children.forEach((m,i)=>{if(m.isMesh){m.visible=false;frame(t);const v=px();m.visible=true;M.push([i,v,m.material.color?.getHexString(),m.position.toArray().map(v=>v.toFixed(2)).join(' ')])}});const base=o[0].slice(5);o.push(JSON.stringify(M.filter(m=>m[1]!=base)));return o.join('\n')}));
await b.close();sv.close();
