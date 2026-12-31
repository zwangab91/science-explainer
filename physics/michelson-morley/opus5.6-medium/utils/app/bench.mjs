import puppeteer from 'puppeteer-core';
const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage();await p.setContent('<canvas id=c width=1920 height=1080>');
console.log(await p.evaluate(()=>{const g=c.getContext('webgl2');const e=g.getExtension('WEBGL_debug_renderer_info');return [g.getParameter(e.UNMASKED_RENDERER_WEBGL),g.getParameter(g.VERSION),!!g.getExtension('EXT_color_buffer_float')]}));
await b.close();
