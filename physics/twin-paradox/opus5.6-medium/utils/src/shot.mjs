// Draws frames of the film in headless Chrome and saves them.
//   node shot.mjs v2|new frames n1 n2 ...      single frames, s/<timeline>-<n>.jpg
//   node shot.mjs v2|new video first last out  frames first..last-1 piped to ffmpeg
//   node shot.mjs new events                   times of the sound effects, events.json
import {chromium} from 'playwright-core';import srv from './srv.mjs';import fs from 'fs';import{spawn}from'child_process';
const[,,tl,m,...a]=process.argv,args=['--enable-unsafe-swiftshader','--force-color-profile=srgb'];
if(process.getuid?.()===0)args.push('--no-sandbox');
const s=await srv(),b=await chromium.launch({executablePath:process.env.CHROME,args});
const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>{console.log('ERR',e.stack.slice(0,500))});
await p.goto(`http://127.0.0.1:${s.address().port}/index.html`+(tl=='v2'?'?t=v2':''));await p.waitForFunction('window.ready',null,{timeout:120000});
const get=n=>p.evaluate(t=>{draw(t);return document.getElementById('F').toDataURL('image/jpeg',.95).slice(23)},n/30).then(x=>Buffer.from(x,'base64'));
// frames 4362 to 4673 of the v2 timeline are replaced in the final cut, so they are not drawn (the last picture is repeated)
const skip=n=>tl=='v2'&&n>=4362&&n<4674;let last=null;
if(m=='frames'){fs.mkdirSync('s',{recursive:true});for(const n of a)fs.writeFileSync(`s/${tl}-${n}.jpg`,await get(+n))}
else if(m=='events'){fs.writeFileSync('events.json',JSON.stringify(await p.evaluate('({...events(),KN})')))}
else{const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','1',a[2]]);f.stderr.on('data',d=>console.log(''+d));
 for(let i=+a[0];i<+a[1];i++){const d=last&&skip(i)?last:last=await get(i);if(!f.stdin.write(d))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r));console.log('done',a[2])}
await b.close();s.close();
