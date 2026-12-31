import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';const root=path.dirname(decodeURIComponent(new URL(import.meta.url).pathname));process.chdir(root);
const CH=process.env.CHROME||'/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
const sv=http.createServer((q,r)=>{const f=path.join(root,q.url.split('?')[0]);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript'}[path.extname(f)]||'application/octet-stream'});r.end(d)}})}).listen(0);
const b=await chromium.launch({executablePath:CH});const meta=[];
const go=async v=>{const p=await b.newPage();p.setDefaultTimeout(0);p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`http://127.0.0.1:${sv.address().port}/bake.html`);await p.waitForFunction(()=>window.ready);const o=await p.evaluate(v=>bake(v),v);
 fs.writeFileSync(`a/p${v}.bin`,Buffer.concat(['pos','nor','uv','idx'].map(k=>Buffer.from(o[k],'base64'))));for(const k of['pos','nor','uv','idx'])delete o[k];meta[v]=o;console.log(v,'verts',o.n,'tris',o.ni/3,'top',o.top.toFixed(2),'step',o.step.toFixed(2),o.T.toFixed(2));await p.close()};
const q=[...Array(16).keys()];await Promise.all([0,1,2].map(async()=>{while(q.length)await go(q.shift())}));
fs.writeFileSync('a/people.json',JSON.stringify(meta));await b.close();sv.close();
