import sys; sys.path.insert(0,'/tmp/w/tools')
from reword import reword
import reviews; Y='MESSAGE_ID'
import json,re,os,sys,shutil,hashlib,html,glob
sys.path.insert(0,'/tmp/w'); from meta import M,HOLD
R='/home/user/science-explainer/physics'; PF='PROJECT_FILES'; S='/tmp/w/src'
AL={'rotated-objects':'why-fast-objects-look-rotated','why-there-is-something':'why-something'}  # published name: project folder
P=json.load(open('/tmp/w/prompts.json')); D=json.load(open('/tmp/w/th.json')); X=json.load(open('/tmp/w/extra.json')); TST=json.load(open('/tmp/w/tested.json'))
T=D['th']; HOST=json.load(open('/tmp/w/host.json')) if os.path.exists('/tmp/w/host.json') else {}
def un(x):
    x=x.replace('\\n','\n').replace('\\"','"')
    for _ in range(2): x=html.unescape(x)
    return re.sub(r'\s*<reactions>.*?</reactions>\s*','',x,flags=re.S).strip()
def scrub(x):
    x=re.sub(r'!?\[([^\]]+)\]\(<?(?:PROJECT_FILES|https://PRIVATE_LINK|#MESSAGE)[^)]*\)',r'\1',x)
    x=re.sub(r'PROJECT_FILES/fact-checks/([\w-]+)\.md',r'physics/\1/opus5.6-medium/fact-check/report.md',x)
    x=re.sub(r'MOUNT/(?:attach/)?project-files',r'<project files>',x)
    x=re.sub(r' ?\(?https://PRIVATE_LINK/(?:code/)?artifact/[\w-]+\)?','',x)
    x=re.sub(r'(youtu[^\s?]*)\?si=[\w-]+',r'\1',x)
    x=re.sub(r'[^\n]*@OWNER_NAME[^\n]*\n','31 December 2026\n',x)
    x=re.sub(r"OWNER_NAME",'the project owner',x)
    x=re.sub(r'(^|\n(?:- |> )*|[.!?] |\| )the project owner',r'\1The project owner',x)
    x=re.sub(r'`?MESSAGE_\w+`?','',x)
    x=re.sub(r'[^.\n]*\bOTHER_STORAGE\b[^.\n]*\.\s?','',x) if 'OTHER_STORAGE' in x else x
    x=x.replace('physics/why-something/','physics/why-there-is-something/'); x=x.replace('physics/why-fast-objects-look-rotated/','physics/rotated-objects/'); x=x.replace('vidIQ credits','paid credits'); return x.strip()+'\n'
HUM={k:(t,un(x)) for k,(t,x) in P['hum'].items()}
def human(i):
    t,x=HUM[i]
    if i.endswith('VDNWDE'):
        a=x.index('Explain the most crucial'); b=x.rfind('I\'m thinking',0,a)
        x='[Opening sentence about an unrelated project removed.]\n\n'+x[b:]
    if i.endswith('oHTfym'): x+='\n\n[A screenshot of the film was attached.]'
    if i.endswith('waa8m2'): x+=''
    return t,scrub(x)
quote=lambda x:'\n'.join('> '+l if l else '>' for l in x.strip().split('\n'))
hm=lambda t:t[11:16]+' UTC'+(f', {int(t[8:10])} January 2027' if t>'2027' else '')
COORD={'RKaZ6XCqaQvQfGWtukmFRy':None}
coord_ans=open('/tmp/w/coordans.md').read()
DOCS={}
MAP={'Time Dilation':'muon-time-dilation','Least action':'least-action','Pauli exclusion':'pauli-exclusion','Twin paradox':'twin-paradox','Gradient and curl':'gradient-and-curl','Life as a molecule':'molecule','Nash equilibrium':'nash-equilibrium','General relativity':'general-relativity','What if you were an atom':'atom-film','You are an electron':'electron-film','Falling into a black hole':'black-hole-horizon','Quantum fluctuations':'quantum-fluctuations','Asymptotic freedom':'asymptotic-freedom','E=mc':'emc2','near light speed':'light-speed','Gravitational waves':'gravitational-waves','Casimir':'casimir-effect','Michelson':'michelson-morley','Science Explainer':'_topics'}
for f in glob.glob('/tmp/w/docs/*.md'):
    x=open(f).read(); h=x.split('\n')[0]
    k=[v for a,v in MAP.items() if a.lower() in h.lower()]
    assert len(k)==1,(h,k); DOCS[k[0]]=x
def w(p,x):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(x if x.endswith('\n') else x+'\n')
TXT={'.py','.js','.mjs','.cjs','.sh','.json','.md','.txt','.cpp','.c','.h','.html','.conf','.srt','.glsl','.csv'}
def srt(p):
    out=[]
    for b in re.split(r'\n\s*\n',open(p,encoding='utf-8-sig').read().replace('\r','')):
        L=[l for l in b.split('\n') if l.strip()]
        i=[n for n,l in enumerate(L) if '-->' in l]
        if i: out.append((L[i[0]].split('-->')[0].strip(),' '.join(L[i[0]+1:]).strip()))
    # join captions into sentences
    r=[];st=None;buf=''
    for t,x in out:
        if st is None: st=t
        buf=(buf+' '+x).strip()
        if re.search(r'[.!?…]["”\']?$',buf): r.append((st,buf)); st=None;buf=''
    if buf: r.append((st,buf))
    return r
def mmss(t): h,m,s=re.split('[:]',t.replace(',','.')); return f'{int(h)*60+int(m)}:{int(float(s)):02d}'
def summary(ti):
    return ''
TWO=('twin-paradox','twin-paradox-the-numbers')
VO='| Voice | Miles, a synthetic voice from the ElevenLabs library (all other films use the free Kokoro voice) |\n'
COST={'twin-paradox':'about $100 at list prices for this film, all its earlier cuts and The Numbers together, excluding the reviews and the fact-check','twin-paradox-the-numbers':'included in the figure for [The Twin Paradox](../../twin-paradox/opus5.6-medium)'}
ROW={'twin-paradox':'| [reviews](reviews) | Two rounds of four independent reviews of earlier cuts, and [what was done about every finding](reviews/README.md) |\n','twin-paradox-the-numbers':'\nThis film was made as a companion to [The Twin Paradox](../../twin-paradox/opus5.6-medium), after [four independent reviews](../../twin-paradox/opus5.6-medium/reviews) found too many numbers in one film. Since 2 January 2027 that film explains everything on its own. This one remains for anyone who wants to see the longer arithmetic step by step.\n'}
def film(f):
    th,title,cost=M[f]; B=f'{R}/{f}/opus5.6-medium'
    shutil.rmtree(B,ignore_errors=True)
    if f in HOLD:
        w(f'{B}/README.md',f'# {title}\n\nThe independent fact-check found errors in this film and it is being corrected. Everything will be added here once the corrected cut is ready.\n'); return
    if not os.path.exists(f'/tmp/w/media/{f}.json'): print('no media',f); return
    md=json.load(open(f'/tmp/w/media/{f}.json'))
    if f in TWO: md['dur']=round(md['dur'])
    tid=[k for k,v in T.items() if v['title']==th][0]; v=T[tid]
    last=max([x[0] for x in D['rep'].get(tid,{}).values()],default='2026'); dt='1 January 2027' if v['t']>'2027' else '31 December 2026 to 2 January 2027' if last>'2027-01-02' else '31 December 2026' if max([x[0] for x in D['rep'].get(tid,{}).values()],default='2026')<'2027' else '31 December 2026 to 1 January 2027'  # from the last reply
    # research
    if f in DOCS or f=='twin-paradox-the-numbers': w(f'{B}/research/science-notes.md',scrub(DOCS['twin-paradox' if f=='twin-paradox-the-numbers' else f]))
    for n in ['sources-and-accuracy.md','physics-and-sources.md','sources-and-derivations.md','sources.md']:
        if os.path.exists(f'{PF}/{AL.get(f,f)}/{n}'): w(f'{B}/research/{n}',scrub(open(f'{PF}/{AL.get(f,f)}/{n}').read()))
    assert os.path.isdir(f'{B}/research'),f
    nt=f'{PF}/github-repo/notes/{f}.md'
    if not os.path.exists(nt): nt=f'{PF}/github-repo/notes/{AL.get(f,f)}.md'
    if os.path.exists(nt):
        x=re.sub(r'^---\n.*?\n---\n','',open(nt).read(),flags=re.S); x=re.sub(r'^# .*\n','',x.lstrip())
        w(f'{B}/research/working-notes.md',scrub(f'# Working notes for "{title}"\n\nWhat the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.\n\n'+x))
    # prompts
    o=[f'# Prompts for "{title}"\n','Every instruction given to the Claude that made this film, in order, word for word. **Project owner** is the person who commissioned the films. **Coordinator** is a second Claude that split the work up and passed messages on.\n','Removed: internal message ids, private links and storage paths, and lines about private file copies. The built-in system prompt of the product is not included. Times are UTC, '+dt+'.\n',f'- Model: Claude Opus 5.6 (`claude-opus-5-6`)\n- Effort: medium\n']
    n=1; o.append(f'## {n}. Start ({hm(v["t"])})\n')
    seen=set()
    def att(ids):
        for c in ids or []:
            if c in HUM:
                t,x=human(c)
                if c in seen: o.append(f'*(The project owner\'s message from {hm(t)}, above, was attached again.)*\n'); continue
                seen.add(c); o.append(f'**Project owner** (written {hm(t)}):\n\n{quote(x)}\n')
            elif c.endswith('RKaZ6XCqaQvQfGWtukmFRy'): o.append(f'**Coordinator\'s earlier answer to the project owner**, attached:\n\n{quote(coord_ans)}\n')
    if v['note']: o.append(f'**Coordinator:**\n\n{quote(scrub(v["note"]))}\n')
    att(v['ctx'])
    fix=[]
    for t,nm,i,_ in P['out']:
        if nm!='message_thread' or i['thread_id']!=tid: continue
        tx=scrub(i.get('text') or ''); n+=1
        o.append(f'## {n}. Follow-up ({hm(t)})\n')
        if tx.strip(): o.append(f'**Coordinator:**\n\n{quote(tx)}\n')
        att(i.get('context_message_ids'))
        if 'fact-check' in tx: fix.append(tx)
    w(f'{B}/prompts/prompts.md','\n'.join(o))
    # replies
    rep=sorted([tuple(x) for x in D['rep'].get(tid,{}).values()]+[tuple(x) for x in X.get(th,[])])
    pre=[r for r in rep if r[0]<'2026-12-31T16:45']; post=[r for r in rep if r[0]>='2026-12-31T16:45' and 'limit of sessions' not in r[1] and "haven't been able to make" not in r[1]]
    if v['t']>'2026-12-31T17:05' or f=='bose-einstein-condensate':  # made after the first fact-check round
        ft=min([t for t,nm,i,_ in P['out'] if nm=='message_thread' and i['thread_id']==tid and 'fact-check' in (i.get('text') or '')],default='9'); pre=[r for r in rep if r[0]<ft]; post=[r for r in rep if r[0]>=ft]
    d=[f'# Director\'s notes: "{title}"\n','What the Claude that made the film wrote when it delivered each version, word for word apart from removed private links. Lengths and times refer to the version delivered at that moment.\n']
    for t,x in pre: d.append(f'## Delivered {hm(t)}\n\n{scrub(un(x))}')
    if pre: w(f'{B}/script/directors-notes.md','\n'.join(d))
    # narration
    ss=[x for x in glob.glob(f'{PF}/{AL.get(f,f)}/*.srt') if not re.search(r'-v\d+\.srt$',x)]
    assert len(ss)==1,(f,ss)
    w(f'{B}/script/narration.md',f'# Narration of "{title}"\n\nThe words of the finished film, with the time each sentence starts.\n\n| Time | Narration |\n|---|---|\n'+''.join(f'| {mmss(t)} | {x.replace("|","/")} |\n' for t,x in srt(ss[0])))
    shutil.copy(f'/tmp/w/media/{f}-sheet.jpg',f'{B}/script/contact-sheet.jpg')
    # film
    os.makedirs(f'{B}/film',exist_ok=True); shutil.copy(ss[0],f'{B}/film/captions.en.srt'); shutil.copy(f'/tmp/w/media/{f}-poster.jpg',f'{B}/film/poster.jpg')
    url=HOST.get(f); mm=f'{int(md["dur"]//60)}:{int(md["dur"]%60):02d}'
    W,H,fps=md['stream'].split(',')[:3]; fps=round(eval(fps.replace('/','/')),2)
    link=f'[Watch or download the film]({url})' if url else 'The video file is larger than GitHub allows in a repository (100 MB), or close to it, so it is hosted separately. **The link will be added here shortly.**'
    PC=''; sa=f'{PF}/{AL.get(f,f)}/sources-and-accuracy.md'  # pictures by others whose licence asks for a visible credit
    pcm=re.search(r'## Picture credit[^\n]*\n(.+?)\n\n',open(sa).read(),re.S) if os.path.exists(sa) else None
    if pcm: PC='\n## Picture credit\n\n'+pcm[1].strip()+'\n'
    w(f'{B}/film/README.md',f'# {title}: the film\n\n![Still from the film](poster.jpg)\n\n{link}\n\n| | |\n|---|---|\n| Length | {mm} |\n| Picture | {W}×{H}, {fps:g} frames per second |\n| Size | {md["size"]/1e6:.0f} MB |\n| SHA-256 | `{md["sha"]}` |\n| Captions | [captions.en.srt](captions.en.srt) |\n'+PC)
    # fact-check
    fc=f'{PF}/fact-checks/{AL.get(f,f)}.md'
    if os.path.exists(fc): w(f'{B}/fact-check/report.md',re.sub(r'\]\(scripts/[\w-]+/',r'](calculations/',scrub(open(fc).read())))
    else: print('no report',f)
    if post:
        w(f'{B}/fact-check/corrections.md',f'# Corrections to "{title}"\n\n'+('The checks were repeated after each round, and the newest result is at the top of the fact-check report. The published film includes all corrections.' if f in TWO else 'The fact-check report describes the film **before** these corrections. The published film includes them.')+'\n\n## What the film-maker was asked to fix\n\n'+'\n'.join(quote(x) for x in fix)+'\n\n## What was changed\n\n'+'\n'.join(scrub(un(x)) for t,x in post)); st='corrected'
    else: st='passed'; assert not fix,f
    # the checker's own calculations
    cs=f'{PF}/fact-checks/scripts/{AL.get(f,f)}'
    if os.path.isdir(cs):
        for r,ds,fs in os.walk(cs):
            ds[:]=[x for x in ds if x!='__pycache__']
            for a in fs:
                q=os.path.join(r,a); w(f'{B}/fact-check/calculations/{os.path.relpath(q,cs)}',open(q,encoding='utf-8').read())
    # utils
    base=f'{S}/{f}'; ex=[]
    for r,ds,fs in os.walk(base):
        ds[:]=[x for x in ds if x not in('node_modules','__pycache__','.git')]
        for a in sorted(fs):
            p=os.path.join(r,a)
            if os.path.islink(p): continue
            rel=os.path.relpath(p,base); e=os.path.splitext(a)[1].lower(); z=os.path.getsize(p)
            if os.path.islink(p) or e=='.pyc': continue
            bad=e not in TXT or 'whisper' in rel or z>200_000
            if not bad:
                try: x=open(p,encoding='utf-8').read()
                except UnicodeDecodeError: bad=True
            if bad: ex.append((rel,z,hashlib.sha256(open(p,'rb').read()).hexdigest())); continue
            y=x.replace('PROJECT_FILES','PROJECT_FILES').replace('PROJECT_FILES','PROJECT_FILES')
            if rel=='BUILD.md': y=reword(y)
            if rel=='BUILD.md' and f in TST and not TST[f].startswith('an earlier'): y=y.replace('This film has not been rebuilt in full on a second machine.','This film was later '+TST[f]); y=y.replace('The rest lay in or just after those two pieces.','The rest lay in or just after those two pieces. With that file, this film was '+TST[f])
            w(f'{B}/utils/{rel}',y)
            if re.match(r'(script|story)[\w-]*\.(py|json|txt|md)$',a): w(f'{B}/script/source-{a}',y)
    KIND={'.ttf':'font','.woff2':'font','.fbx':'3D model','.glb':'3D model','.npy':'cached array (regenerated by the scripts)','.npz':'cached array (regenerated by the scripts)','.wav':'sound (generated by the scripts)','.exr':'rendered picture data','.jpg':'picture','.png':'picture','.bin':'binary data','.json':'large data file','.log':'log'}
    RB=json.load(open('/tmp/w/rbhost.json')).get(f) if os.path.exists('/tmp/w/rbhost.json') else None
    if RB:
        u=f"""# Rebuild "{title}"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [{f}-rebuild.tar.gz]({RB['url']}) ({RB['size']/1e6:,.0f} MB, SHA-256 `{RB['sha']}`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).
"""
        EX=json.load(open('/tmp/w/rbextra.json')).get(f) if os.path.exists('/tmp/w/rbextra.json') else None
        if EX: u+='\n## More downloads for this film\n\nThese are too large for the main package. Save each one under the name in the first column. BUILD.md says where to put them.\n\n| Save as | Size | SHA-256 | Purpose |\n|---|---|---|---|\n'+''.join(f"| [{e['name']}]({e['url']}) | {e['size']/1e6:,.0f} MB | `{e['sha']}` | {e['why']} |\n" for e in EX)
        for k in('BUILD.md','INPUTS.md','versions.txt'): assert os.path.exists(f'{B}/utils/{k}'),(f,k)
        if ex: u+='\n## Files that are only in the download\n\n| File | Kind | Size | SHA-256 (first 16) |\n|---|---|---|---|\n'+''.join(f'| `{a}` | {KIND.get(os.path.splitext(a)[1].lower(),"other")} | {z/1e3:,.0f} kB | `{h[:16]}` |\n' for a,z,h in ex)
    else:
        u=f'# Utility scripts for "{title}"\n\nThe code used for the calculations, narration, pictures, sound and final edit. It is published as it was used, as a record: it expects the folders and tools of the cloud machine it ran on, so paths need changing before it runs elsewhere. `PROJECT_FILES` stands for the shared storage folder.\n'
        if ex:
            u+='\n## Files left out\n\nFonts, 3D models, textures, caches and rendered images are not included, either because they belong to other people or because the scripts make them. See [CREDITS](../../../../CREDITS.md).\n\n| File | Kind | Size | SHA-256 (first 16) |\n|---|---|---|---|\n'+''.join(f'| `{a}` | {KIND.get(os.path.splitext(a)[1].lower(),"other")} | {z/1e3:,.0f} kB | `{h[:16]}` |\n' for a,z,h in ex)
    w(f'{B}/utils/README.md' if not os.path.exists(f'{B}/utils/README.md') else f'{B}/utils/ABOUT.md',u)
    reviews.extra(f,B,w,scrub,quote,lambda s:(lambda t,x:f'**Project owner** ({hm(t)}):\n\n{quote(x)}\n')(*human(Y+s)))
    first=[x for t,x in srt(ss[0])][:3]
    rs=sorted(os.listdir(f'{B}/research'))
    w(f'{B}/README.md',f'# {title}\n\n![Still from the film](film/poster.jpg)\n\n> {" ".join(first)}\n\n**{link if url else "[Film details and link](film/README.md)"}** · {mm}\n\nThis film was made by an AI: Claude Opus 5.6 did the research, script, pictures, voice direction, music and edit. A separate Claude Opus 5.6 at extra-high effort (xhigh) then checked it. No human expert has reviewed it.\n\n| Folder | What is in it |\n|---|---|\n| [research](research) | {", ".join(f"[{x}](research/{x})" for x in rs)}: sources, derivations and known simplifications |\n| [prompts](prompts/prompts.md) | Every instruction the film-maker was given |\n| [script](script) | Timed narration, director\'s notes, script files and a contact sheet of the finished film |\n| [film](film) | The film, captions and a still |\n| [fact-check](fact-check) | Independent report'+(', [calculations](fact-check/calculations) behind it' if os.path.isdir(cs) else '')+(', and what was corrected because of it' if post else ' (no correction was needed)')+f' |\n| [utils](utils) | The code that made it |\n'+ROW.get(f,'')+f'\n## How it was made\n\n| | |\n|---|---|\n| Model | Claude Opus 5.6 (`claude-opus-5-6`) |\n| Effort | medium |\n| Date | {dt} |\n'+(VO if f in TWO else '')+f'| Estimated model cost | '+COST.get(f,f'about ${cost:.2f} at list prices, including corrections, excluding the fact-check')+' |\n'+PC)
    return dict(title=title,dur=mm,st=st,cost=cost)
if __name__=='__main__':
    want=sys.argv[1:] or list(M)
    res=json.load(open('/tmp/w/res.json')) if os.path.exists('/tmp/w/res.json') else {}
    for f in want:
        r=film(f)
        if r: res[f]=r
    json.dump(res,open('/tmp/w/res.json','w'))
    w(f'{R}/topic-list.md',scrub(DOCS['_topics']))
