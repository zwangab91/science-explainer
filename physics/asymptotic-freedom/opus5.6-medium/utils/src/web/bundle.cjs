// node bundle.cjs : packs the scenes, three.js and the Jost font into one page, index.html
const {buildSync}=require('esbuild'),fs=require('fs'),path=require('path');process.chdir(__dirname);
buildSync({absWorkingDir:__dirname,entryPoints:['main.js'],bundle:true,format:'iife',outfile:'bundle.js',logLevel:'warning'});
const f=[300,400,500].map(w=>`@font-face{font-family:Jost;font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(__dirname,`../../fonts/jost-latin-${w}-normal.woff2`)).toString('base64')})}`).join('');
fs.writeFileSync('index.html','<style>body{margin:0;background:#000}'+f+'</style><body><script src=bundle.js></script>');
