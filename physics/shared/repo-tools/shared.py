# Writes the shared folders of the repo: working notes, the fact-checkers' shared tools, and the scripts that build the repo.
import os,re,glob,shutil
A='/home/user/science-explainer/physics/shared/'; N='PROJECT_FILES/github-repo/notes/'; F='PROJECT_FILES/fact-checks/scripts/_shared/'
def w(p,t): os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(t if t.endswith('\n') else t+'\n')
r=lambda n: open(N+n+'.md').read()
w(A+'production-pipeline.md','# How the films were made: working notes\n\nWhat the film-makers learned and passed on to each other. Each film also has its own working notes in its `research` folder.\n\n## The rigor standard\n\n'+r('_rigor')+'\n## Pipeline\n\n'+r('_pipeline').replace('- Kokoro (pip kokoro-onnx,','- All films except the final cuts of the two Twin Paradox films: Kokoro (pip kokoro-onnx,').replace('- Proofread by transcribing:','- The two Twin Paradox films: Miles from ElevenLabs. Whole passages in one take, connected sentences, slower where it is hard, and long pauses only after key results. See [how the voice was chosen](../twin-paradox/opus5.6-medium/script/voice.md).\n- Proofread by transcribing:'))
L=open('/tmp/w/lessons.md').read().rstrip(); w(A+'fact-check-lessons.md',L+'\n\n## Later lessons, by subject\n\n'+r('_lessons'))
shutil.rmtree(A+'fact-check-tools',ignore_errors=True)
for d,ds,fs in os.walk(F):
    for a in fs:
        q=os.path.join(d,a)
        if a.endswith(('.py','.sh','.md','.txt')): w(A+'fact-check-tools/'+os.path.relpath(q,F),open(q).read())
T=A+'repo-tools/'; shutil.rmtree(T,ignore_errors=True)
SUB=[]  # the list of private words to replace is left out here
for q in ['add.py','build.py','top.py','shared.py','reword.py','extra.py','reviews.py','media.sh','fetch.sh','rebuild.sh','publish.sh','pushall.sh']+['../../..PROJECT_FILES/github-repo/upload/put.py']:
    p='PROJECT_FILES/github-repo/upload/put.py' if q.endswith('put.py') else '/tmp/w/tools/'+q
    t=open(p).read()
    if q=='shared.py': t=re.sub(r'SUB=\[.*?\)\]\n','SUB=[]  # the list of private words to replace is left out here\n',t,flags=re.S)
    for a,b in SUB: t=re.sub(a,b,t)
    w(T+os.path.basename(p),t)
w(T+'README.md','''# Scripts that build and check this repository

Published as a record. They ran on the cloud machine where the films' files were collected, so the paths in them need changing before they run elsewhere, and private details (names, message ids, private links) are replaced by words in capitals.

| Script | What it does |
|---|---|
| fetch.sh | collects a finished film: unpacks its code, makes the still and contact sheet, uploads the video |
| media.sh | still, contact sheet, length and checksum of a film |
| rebuild.sh, extra.py | check a film's rebuild package for private details and upload it |
| reword.py | sorts the untested and the missing items in BUILD.md under separate headings |
| add.py | registers a new film: its title, instructions and the maker's replies |
| build.py | writes a film's folder: research, prompts, script, film page, fact-check, code |
| reviews.py | adds the reviews and planning papers of the two Twin Paradox films |
| top.py, shared.py | write the front page and the shared pages |
| publish.sh, pushall.sh | check for private details and broken links, commit and push |
| put.py | uploads films through one-time addresses opened by [open_film_uploads.py](../utils/open_film_uploads.py), and compares checksums |
''')
