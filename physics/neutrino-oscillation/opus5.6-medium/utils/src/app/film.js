import {build1} from './s1.js';
export async function build(api,L,dur,only){const S=[];const t0=i=>L[i].t0,t1=i=>L[i].t1,at=(i,f)=>L[i].t0+(L[i].t1-L[i].t0)*f;const X={api,L,dur,t0,t1,at};const want=n=>!only.length||only.includes(n);
 S.push(...await build1(X,want));
 for(const[f,b]of[['./s2.js','build2'],['./s3.js','build3']]){const m=await import(f).catch(e=>{if(!/Failed to fetch/.test(e.message))throw e;return null});if(m)S.push(...await m[b](X,want))}
 S.sort((a,b)=>a.t-b.t);if(only.length&&S[0].t>0)S.unshift({n:'x',t:-1,f:()=>null});return S}
