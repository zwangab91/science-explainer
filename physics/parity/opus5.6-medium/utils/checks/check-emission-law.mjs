import fs from 'fs';const B=JSON.parse(fs.readFileSync(new URL('../src/beta.json',import.meta.url)));let k=fs.readFileSync(new URL('../src/kit.js',import.meta.url),'utf8');
const hash=eval('('+k.match(/export const hash=(n=>\{.*\});/)[1]+')');const cosW=eval('('+k.match(/const cosW=(.*);/)[1]+')');
let d=0,m=0,m2=0,N=400000;for(let i=0;i<N;i++){const b=B[hash(i*7+3)*256|0],c=cosW(-b,hash(i*7+1));d+=c<0;m+=c;m2+=b}
console.log('down',d/N,'mean cos',m/N,'expected',-B.reduce((a,b)=>a+b*b/3/b,0)/256,'mean beta',m2/N);
for(const[a,b]of[[116.9,126.7],[176.9,189.2]]){let u=0,n=0;for(let i=Math.ceil(a*60);i<b*60;i++){n++;u+=cosW(-B[hash(i*7+3)*256|0],hash(i*7+1))<0}console.log('on screen',u/n,n)}
