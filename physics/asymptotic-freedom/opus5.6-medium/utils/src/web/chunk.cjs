// node chunk.cjs outdir fps [pieces]   e.g. node chunk.cjs r 30        or   node chunk.cjs r 30 -1,0,43
// Draws the film in 6-second pieces. Start several at once: each takes the next piece nobody has started (lock files).
// Piece -1 is the title opening, piece 0 starts at scene time 0. Scene time = film time - 3.2 s.
const fs=require('fs'),{spawn}=require('child_process'),P=require('./page.cjs');
(async()=>{const [,,d,fps,list]=process.argv,F=+fps;fs.mkdirSync(d,{recursive:true});const b=await P.launch();
const D=(await P.open(b)).D,N=Math.ceil(D/P.L),cs=list?list.split(',').map(Number):[...Array(N+1).keys()].map(i=>i-1);
for(const c of cs){const id=c<0?'opening':String(c).padStart(3,'0'),lock=`${d}/${id}.lock`;try{fs.writeFileSync(lock,'',{flag:'wx'})}catch{continue}
const g=await P.open(b);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',fps,'-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',`${d}/${id}.mp4`],{stdio:['pipe','inherit','inherit']});
const done=new Promise((r,x)=>ff.on('close',k=>k?x(new Error('ffmpeg failed on '+id)):r()));
const a=c<0?Math.round(-P.INTRO*F):c*P.L*F,e=c<0?0:Math.min(Math.round(D*F),(c+1)*P.L*F),z=process.env.FRAMES?Math.min(e,a+ +process.env.FRAMES):e;
await P.draw(g,a/F);                                  // run-up: the first picture on a new page can differ by a hair, so draw it twice
for(let i=a;i<z;i++)if(!ff.stdin.write(await P.draw(g,i/F)))await new Promise(r=>ff.stdin.once('drain',r));
ff.stdin.end();await done;await g.close();fs.writeFileSync(`${d}/${id}.done`,'');console.log('piece',id,'done')}
await b.close()})().catch(e=>{console.error(e);process.exit(1)});
