import fs from 'fs';let s=fs.readFileSync('render.mjs','utf8').replace("window.frame(+t,.9)","(window.FACE=1,window.frame(+t,.95))");fs.writeFileSync('render_face.mjs',s)
