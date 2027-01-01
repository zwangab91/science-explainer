# reviews.py : the four independent reviews of the 12:17 Twin Paradox, what was done about them, and the planning papers of the two films. Run after build.py (build.py calls it).
import os,re,shutil,glob
PF='PROJECT_FILES'; V=PF+'/reviews/twin-paradox'; NC=PF+'/twin-paradox/next-cut'
T='twin-paradox'; N='twin-paradox-the-numbers'
NAMES=[('opus-max','Claude Opus 5.6, max effort'),('opus-xhigh','Claude Opus 5.6, xhigh effort'),('fable-max','Claude Fable 5.2, max effort'),('fable-xhigh','Claude Fable 5.2, xhigh effort')]
def checklist(scrub):
    x=open(NC+'/review-checklist.md').read()
    a="\nLeft: in Numbers, the same light crosses the two race maps at two screen speeds (9:31 and 9:51). The years are counted beside it."
    b=" Left: in Numbers the light in the two races moves at two speeds, with the years counted beside it"
    assert x.count(a)==1 and x.count(b)==1; x=x.replace(a,'').replace(b,'')  # out of date: the fact-check measured one speed in the final cut
    return scrub(x)
def tidy(x,scrub):
    x=x.replace('`PROJECT_FILES/twin-paradox/twin-paradox.mp4`','`twin-paradox.mp4` (the 12:17 cut)')
    x=x.replace('`PROJECT_FILES/reviews/twin-paradox/fable-max-data/`','[fable-max-data](fable-max-data)').replace('`PROJECT_FILES/reviews/twin-paradox/fable-xhigh-tools/`','[fable-xhigh-tools](fable-xhigh-tools)')
    x=x.replace('`PROJECT_FILES/fact-checks/`','the fact-check folder')
    x=re.sub(r"opened it in the Claude app's built-in browser on OWNER_NAME's computer",'played it in a browser',x)
    x=re.sub(r' Two things to know: the video played aloud for about 77 seconds before I paused it, and the same-routine',' One thing to know: the same-routine',x)
    x=re.sub(r'\n- Cost: 5 vidIQ credits\.[^\n]*','',x)
    return scrub(x)
def extra(f,B,w,scrub,quote,owner):
    if f==T:
        D=B+'/reviews'
        for n,_ in NAMES: w(f'{D}/{n}.md',tidy(open(f'{V}/{n}.md').read(),scrub))
        shutil.copy(V+'/opus-max-evidence.jpg',D+'/opus-max-evidence.jpg')
        for d in('fable-max-data','fable-xhigh-tools'):
            for a in sorted(os.listdir(f'{V}/{d}')): w(f'{D}/{d}/{a}',tidy(open(f'{V}/{d}/{a}').read(),scrub).replace('/home/user/rev/','WORK_FOLDER/'))
        w(D+'/what-was-done.md',checklist(scrub))
        bf=PF+'/github-repo/notes/review-brief.md'
        br=('\nThe coordinator\'s starting instruction, as the Opus xhigh reviewer received it (the others may have had small differences). Its name for the project owner and the storage paths are replaced:\n\n'+quote(scrub(open(bf).read().split('UTC)\n',1)[1].split('\n## ')[0]))+'\n') if os.path.exists(bf) else '\nThe coordinator\'s longer starting instructions to each reviewer are not included here.\n'
        w(D+'/README.md','# Four independent reviews of "The Twin Paradox"\n\nOn 1 January 2027, four separate Claudes reviewed the 12:17 cut, each without reading the others\' reports. They looked at every one of its 22,104 frames and measured the sound. **The reports describe that earlier cut.** They led to a new script, a new voice and a split into two films: [The Twin Paradox](..) tells the story, and [The Twin Paradox: The Numbers](../../../twin-paradox-the-numbers/opus5.6-medium) works through the sums.\n\n| Report | Reviewer |\n|---|---|\n'+''.join(f'| [{n}.md]({n}.md) | {t} |\n' for n,t in NAMES)+'\n- **[What was done about every finding](what-was-done.md)**, in which film, and what was left as it is, with the reason.\n- [Pictures of the main faults](opus-max-evidence.jpg) that go with the Opus max report.\n- [Measurements](fable-max-data) and [tools](fable-xhigh-tools) used by the two Fable reviewers. Paths in them need changing before they run elsewhere.\n\nAfter that, a fifth Claude checked both new films. See the [fact-check](../fact-check/report.md).\n\n## What the reviewers were asked\n\n'+owner('HTQzzQNAeRHfLVx95KiGBY')+'\n'+owner('4FE3y5dT2neWB78ANNzbod')+'\nThe coordinating Claude passed on the second message to all four with this note, shortened by a name:\n\n'+quote('The new requirement is attached: cover every frame of the film, start to finish, with none skipped (about 22,100 frames at 30 per second). Packing consecutive frames into contact sheets is fine if each frame stays readable. An automatic frame comparison can help, but it doesn\'t replace looking. In your report, state exactly which frames you looked at and at what size, and say plainly if any part was not covered.')+'\n'+br)
        w(B+'/script/outline-two-films.md',scrub('# Outline of the two films, and the script of the main one\n\nWritten on 1 January 2027, before the new cut was made. A few lines and the lengths changed afterwards. The final words are in [narration.md](narration.md).\n\n'+outline()))
        w(B+'/script/earlier-long-script.md',scrub('# Earlier script with its pace plan\n\nThe first rewrite after the reviews, as one long film. It was never released: the sums were then moved into a second film. "Caleb" is a voice that was considered before Miles was chosen.\n\n'+re.sub(r'^# .*\n','',open(NC+'/new-script.md').read())))
        w(B+'/script/voice.md',VOICE)
    if f==N:
        w(B+'/script/narration-by-part.md',scrub('# Narration of "The Twin Paradox: The Numbers", part by part\n\nThe script by question, as first recorded. One line and some pauses changed afterwards. The final words are in [narration.md](narration.md).\n\n'+re.sub(r'^# .*\n','',open(NC+'/numbers-film/narration.md').read())))
def outline():
    x=open('/tmp/w/docs2/outline.md').read(); x=x[x.index('The main film is now six parts'):]
    return x
VOICE='''# Choosing the voice

The earlier cuts were read by Kokoro, a free synthetic voice. The project owner found it mechanical and asked for a natural voice with natural pauses, like the human narrator of a [3Blue1Brown film](https://www.youtube.com/watch?v=j2OwxOGwadU).

The film-maker recorded the same 40-second passage with a shortlist of 15 voices from the ElevenLabs library, and the project owner listened to them and chose **Miles** ("Miles - Clear Explainer Narrator", model `eleven_v4`). The film-maker can't hear, so it measured the samples:

| | Kokoro, earlier cut | Miles, sample | Miles, in the film | 3Blue1Brown, human |
|---|---|---|---|---|
| Phrases that end on a falling pitch | 77% | 56% | 56% | 55% |
| Similarity of one phrase's melody to the next (lower is more natural) | 0.35 | 0.01 | 0.11 | 0.11 |
| Average phrase length | 1.5 s | 3.1 s | 2.3 s | 2.9 s |

What made the difference besides the voice itself:

- **Script:** connected, spoken sentences instead of runs of eight words.
- **Recording:** whole passages in one take, never sentence by sentence.
- **Pace:** hard passages are slowed by 7 to 10%, and longer pauses follow the key results only.
- **Numbers:** each one appears on screen on its spoken word, from the letter times that come with the recording.

The recorded takes are in the rebuild package, so making the film again needs no ElevenLabs account. The voice samples are not published.
'''
