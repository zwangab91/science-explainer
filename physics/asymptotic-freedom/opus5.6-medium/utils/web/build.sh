cd ~/af/web && npx esbuild main.js --bundle --format=iife --outfile=bundle.js --log-level=warning
python3 - <<'P'
import base64
f=''.join("@font-face{font-family:Jost;font-weight:%d;src:url(data:font/woff2;base64,%s)}"%(w,base64.b64encode(open(f'node_modules/@fontsource/jost/files/jost-latin-{w}-normal.woff2','rb').read()).decode()) for w in(300,400,500))
open('index.html','w').write('<style>body{margin:0;background:#000}'+f+'</style><body><script src=bundle.js></script>')
P
