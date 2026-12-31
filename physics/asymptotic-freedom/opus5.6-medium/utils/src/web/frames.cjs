// node frames.cjs outdir n1 n2 ...   draws single frames, by their number in the film (30 per second), as film-<n>.jpg
const fs=require('fs'),P=require('./page.cjs');
(async()=>{const [,,d,...ns]=process.argv;fs.mkdirSync(d,{recursive:true});const b=await P.launch();
for(const n of ns.map(Number)){const i=n-Math.round(P.INTRO*30),g=await P.open(b);await P.draw(g,i/30);fs.writeFileSync(`${d}/film-${n}.jpg`,await P.draw(g,i/30));await g.close()}
await b.close()})().catch(e=>{console.error(e);process.exit(1)});
