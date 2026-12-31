// The finished film was drawn in several passes, and three small settings were not the same in every pass.
// This file writes them down per frame, so that one pass gives exactly the pictures that are in the film.
// f = frame number (24 per second).
export const frameNo=t=>Math.floor(t*24+1e-3);
const later=f=>(f>=2496&&f<3086)||(f>=4489&&f<4986); // drawn last, after the cloud map was allowed to wrap round
// 1. Cloud map: wrap round at the date line (true), or stretch its last column (false; not visible in those shots)
export const cloudWrap=f=>later(f);
// 2. Glow: soft threshold in the arrow, map, clock and phone shots, except clock frames 3086 to 3287
export const softGlow=(name,f)=>/earth-arrows|^map|clocks|phone/.test(name)&&!(f>=3086&&f<3288);
// 3. Clouds drift during the "earth-arrows" shot. Later shots keep the last value that the same worker had drawn
//    (worker = frame number modulo 4). The GPS and Moon shots were drawn by a fresh start, at zero drift, and so were
//    the frames of worker 3 in two passes that held no arrow frame for it.
export const drift=(f,arrowStart,arrowEnd)=>{if((f>=4489&&f<4986)||(f%4==3&&((f>=2499&&f<3086)||f>=5323)))return 0;let i=Math.ceil(arrowEnd*24-1e-3)-1;while(i%4!==f%4)i--;return(i/24-arrowStart)*.0006};
