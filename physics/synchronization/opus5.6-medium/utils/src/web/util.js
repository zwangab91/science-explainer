import * as THREE from 'three';import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export {RoundedBoxGeometry,mergeGeometries};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*x*(x*(6*x-15)+10)},mix=(a,b,t)=>a+(b-a)*t,win=(a,b,x,f=.5,g=f)=>sm(a,a+f,x)*(1-sm(b-g,b,x));
export const V=(x,y,z)=>new THREE.Vector3(x,y,z),mv=(a,b,t)=>a.map((q,i)=>mix(q,b[i],t));
export const rng=s=>()=>((s=Math.imul(s^s>>>15,2246822519)+0x6D2B79F5|0)>>>0)/4294967296;
// recorded motion: 240 rows a second
export async function track(name,w){const a=new Float32Array(await(await fetch('/sim/'+name+'.bin')).arrayBuffer()),n=a.length/w;const f=(t,k)=>{const u=cl(t*240,0,n-1.001),i=Math.floor(u),r=u-i;return a[i*w+k]*(1-r)+a[(i+1)*w+k]*r};f.end=n/240;f.raw=a;return f}
