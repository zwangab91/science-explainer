import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';const root=import.meta.dirname;
const sv=http.createServer((q,r)=>{const f=path.join(root,q.url.split('?')[0]);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript'}[path.extname(f)]||'application/octet-stream'});r.end(d)}})}).listen(0);
const b=await chromium.launch({executablePath:process.env.CHROME,args:['--enable-unsafe-swiftshader']});const p=await b.newPage();p.setDefaultTimeout(0);p.on('console',m=>console.log(m.text().slice(0,900)));p.on('pageerror',e=>{console.log('ERR',e.message)});
await p.goto(`http://127.0.0.1:${sv.address().port}/bake.html`);await p.waitForFunction(()=>window.ready,null,{timeout:200000});
const meta=[];for(let v=0;v<8;v++){const o=await p.evaluate(v=>out[v],v);const P=Buffer.from(o.pos,'base64'),N=Buffer.from(o.nor,'base64'),U=Buffer.from(o.uv,'base64');fs.writeFileSync(`${root}/a/p${v}.bin`,Buffer.concat([P,N,U]));meta.push({n:o.n,T:o.T,dir:o.dir,hand:o.hand,h:o.h})}
fs.writeFileSync(root+'/a/people.json',JSON.stringify(meta));await b.close();sv.close();
