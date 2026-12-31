// node shot.mjs frames t1 t2 ... | node shot.mjs video a b out.mp4
import {chromium} from 'playwright-core';import srv from './srv.mjs';import fs from 'fs';import{spawn}from'child_process';
const s=await srv();const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--force-color-profile=srgb']});
const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('console',m=>/error|warn/i.test(m.type())&&!/GPU stall|fallback|GL Driver/i.test(m.text())&&console.log(m.text().slice(0,400)));p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,500)));
await p.goto(`http://127.0.0.1:${s.address().port}/index.html`);await p.waitForFunction('window.ready',null,{timeout:120000});
const get=t=>p.evaluate(t=>{draw(t);return document.getElementById('F').toDataURL('image/jpeg',.95).slice(23)},t).then(x=>Buffer.from(x,'base64'));
const[,,m,...a]=process.argv;
if(m=='frames'){fs.mkdirSync('s',{recursive:true});for(const t of a){const t0=Date.now();fs.writeFileSync(`s/${String((+t).toFixed(2)).padStart(6,'0')}.jpg`,await get(+t));console.log(t,Date.now()-t0+'ms')}}
else if(m=='events'){fs.writeFileSync('events.json',JSON.stringify(await p.evaluate('({...events(),KN})')))}
else{const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','1',a[2]]);f.stderr.on('data',d=>console.log(''+d));
 for(let i=+a[0];i<+a[1];i++){const d=await get(i/30);if(!f.stdin.write(d))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r));console.log('done',a[2])}
await b.close();s.close();
