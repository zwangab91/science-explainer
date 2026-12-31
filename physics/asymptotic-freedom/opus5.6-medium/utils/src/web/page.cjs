// Opens the film page in Chrome without a window. Used by chunk.cjs and frames.cjs.
const p=require('puppeteer-core');
const chrome=process.env.CHROME||require('path').join(__dirname,'../../chrome-linux64/chrome');
exports.L=6; exports.INTRO=3.2;                       // seconds per piece; length of the title opening (scene time -3.2 to 0)
exports.launch=()=>p.launch({executablePath:chrome,protocolTimeout:600000,args:['--no-sandbox','--disable-background-networking','--disable-component-update','--enable-unsafe-swiftshader','--ignore-gpu-blocklist',...(process.env.CHROME_ARGS||'').split(' ').filter(Boolean)]});
// Each piece gets a fresh page, so that no picture depends on what was drawn before it.
exports.open=async b=>{const g=await b.newPage();g.on('pageerror',e=>{console.error('PAGE ERROR',e.message);process.exit(1)});await g.goto('file://'+__dirname+'/index.html');g.D=await g.evaluate(()=>window.ready);return g};
exports.draw=async(g,t)=>Buffer.from((await g.evaluate(t=>window.renderAt(t,.98),t)).split(',')[1],'base64');
