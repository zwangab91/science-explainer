// when each shot starts; a shot ends where the next begins
export async function build(api,L,dur,only){const S=[];const t0=i=>L[i].t0,t1=i=>L[i].t1,at=(i,f)=>L[i].t0+(L[i].t1-L[i].t0)*f;
 const ST={pole:0,dive:t0(1)-.55,dom:t1(1)+.25,cosmos:t0(4)-.4,chance:t0(8)-.45,ice:t0(10)-.4,drill:t0(12)-.4,cube:t0(13)-.45,hit:t0(14)-.5,cone:t0(16)-.25,track:t0(17)-.4,rain:t0(18)-.45,earth:t0(19)-.4,bert:t0(21)-.4,count:t0(22)-.4,sky:t0(23)-.45,galaxy:t0(24)-.4,end:t0(26)-.4,endcore:at(27,.152),endearth:at(27,.476),endf:at(27,.755)};
 const X={api,L,dur,t0,t1,at,ST};const want=n=>!only.length||only.includes(n);
 for(const f of['./s1.js','./s2.js','./s3.js','./s4.js']){const m=await import(f).catch(e=>{if(!/Failed to fetch/.test(e.message))throw e;console.log('missing',f);return null});if(m)S.push(...await m.build(X,want))}
 for(const s of S)if(Math.abs(s.t-ST[s.n])>1e-6)console.log('start mismatch',s.n,s.t,ST[s.n]);
 for(const n in ST)if(!S.some(s=>s.n==n))S.push({n,t:ST[n],f:()=>null});
 S.sort((a,b)=>a.t-b.t);return S}
