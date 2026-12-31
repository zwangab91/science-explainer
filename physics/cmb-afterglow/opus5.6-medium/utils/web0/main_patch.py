s=open('main.js').read()
import re
s=s.replace("import * as S1 from './s_orchard.js';import * as S2 from './s_phone.js';import * as S3 from './s_room.js';import * as S4 from './s_space.js';import * as S5 from './s_map.js';import * as S6 from './s_sky.js';","import * as S1 from './s_horn.js';import * as S2 from './s_gas.js';import * as S3 from './s_micro.js';import * as S4 from './s_shell.js';import * as S5 from './s_data.js';import * as S6 from './s_hand.js';")
s=s.replace("{o:S1,p:S2,r:S3,s:S4,m:S5,k:S6}","{h:S1,g:S2,m:S3,s:S4,d:S5,k:S6}")
s=s.replace("const shots=[...S1.shots(L,api),...S2.shots(L,api),...S3.shots(L,api),...S4.shots(L,api),...S5.shots(L,api),...S6.shots(L,api)]","const shots=Object.keys(mods).filter(k=>!only||only.includes(k)).flatMap(k=>mods[k].shots(L,api))")
s=s.replace("const sf=/earth-arrows|^map|clocks|phone/.test(s.n)","const sf=!!s.soft")
s=s.replace("window.frame=async(t,qual=.96)=>{const n=grab(t)","window.frame=async(t,qual=.96)=>{let q=shots[0];for(const x of shots)if(x.t<=t+1e-6)q=x;if(q.pre)await q.pre(t);const n=grab(t)")
open('main.js','w').write(s)
