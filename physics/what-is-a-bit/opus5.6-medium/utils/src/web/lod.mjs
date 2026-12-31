// lighter versions of the baked people for the far rows: index lists into the same baked points
import {MeshoptSimplifier as S} from 'meshoptimizer';import fs from 'fs';await S.ready;const M=JSON.parse(fs.readFileSync('a/people.json'));const F=32;
for(let v=0;v<8;v++){const n=M[v].n,b=fs.readFileSync(`a/p${v}.bin`),k=n*3*(F+1),pos=new Float32Array(b.buffer,b.byteOffset,k).slice(F*n*3),uv=new Float32Array(b.buffer,b.byteOffset+k*8,n*2);
 const m=new Map(),ix=new Uint32Array(n);for(let i=0;i<n;i++){const q=[0,1,2].map(e=>Math.round(pos[i*3+e]*20)).join()+','+Math.round(uv[i*2]*300)+','+Math.round(uv[i*2+1]*300);if(!m.has(q))m.set(q,i);ix[i]=m.get(q)}
 const [r,e]=S.simplify(ix,pos,3,1100*3,.06,['Permissive']);const[r2]=S.simplify(ix,pos,3,3200*3,.02,['Permissive']);fs.writeFileSync(`a/l${v}.bin`,Buffer.from(new Uint32Array(r).buffer));fs.writeFileSync(`a/m${v}.bin`,Buffer.from(new Uint32Array(r2).buffer));console.log(v,n/3,r.length/3,r2.length/3,e)}
