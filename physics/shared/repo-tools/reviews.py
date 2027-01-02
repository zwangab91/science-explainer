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
        w(D+'/README.md','# Independent reviews of "The Twin Paradox"\n\nFour reviewers, in two rounds. Each time they judged an earlier cut than the one published here.\n\n'+ROUND2+'\n## First round: the 12:17 cut\n\nOn 1 January 2027, four separate Claudes reviewed the 12:17 cut, each without reading the others\' reports. They looked at every one of its 22,104 frames and measured the sound. **The reports describe that earlier cut.** They led to a new script, a new voice and a split into two films: [The Twin Paradox](..) tells the story, and [The Twin Paradox: The Numbers](../../../twin-paradox-the-numbers/opus5.6-medium) works through the sums. A day later the second round led back to one film.\n\n| Report | Reviewer |\n|---|---|\n'+''.join(f'| [{n}.md]({n}.md) | {t} |\n' for n,t in NAMES)+'\n- **[What was done about every finding](what-was-done.md)**, in which film, and what was left as it is, with the reason.\n- [Pictures of the main faults](opus-max-evidence.jpg) that go with the Opus max report.\n- [Measurements](fable-max-data) and [tools](fable-xhigh-tools) used by the two Fable reviewers. Paths in them need changing before they run elsewhere.\n\nAfter that, a fifth Claude checked both new films. See the [fact-check](../fact-check/report.md).\n\n### What the reviewers were asked in the first round\n\n'+owner('HTQzzQNAeRHfLVx95KiGBY')+'\n'+owner('4FE3y5dT2neWB78ANNzbod')+'\nThe coordinating Claude passed on the second message to all four with this note, shortened by a name:\n\n'+quote('The new requirement is attached: cover every frame of the film, start to finish, with none skipped (about 22,100 frames at 30 per second). Packing consecutive frames into contact sheets is fine if each frame stays readable. An automatic frame comparison can help, but it doesn\'t replace looking. In your report, state exactly which frames you looked at and at what size, and say plainly if any part was not covered.')+'\n'+br)
        w(B+'/script/outline-two-films.md',scrub('# Earlier outline: two films, and the script of the main one\n\nWritten on 1 January 2027 for the 11:08 and 11:33 cuts. On 2 January the film was rewritten to explain everything by itself: see [one-film-plan.md](one-film-plan.md) and [one-film-script.md](one-film-script.md). The final words are in [narration.md](narration.md).\n\n'+outline()))
        w(B+'/script/earlier-long-script.md',scrub('# Earlier script with its pace plan\n\nThe first rewrite after the reviews, as one long film. It was never released: the sums were then moved into a second film. "Caleb" is a voice that was considered before Miles was chosen.\n\n'+re.sub(r'^# .*\n','',open(NC+'/new-script.md').read())))
        w(B+'/script/voice.md',VOICE)
        round2(D+'/round-2',B,w,scrub,quote,owner)
    if f==N:
        w(B+'/script/narration-by-part.md',scrub('# Narration of "The Twin Paradox: The Numbers", part by part\n\nThe script by question, as first recorded. One line and some pauses changed afterwards. The final words are in [narration.md](narration.md).\n\n'+re.sub(r'^# .*\n','',open(NC+'/numbers-film/narration.md').read())))
def outline():
    x=open('/tmp/w/docs2/outline.md').read(); x=x[x.index('The main film is now six parts'):]
    return x
ROUND2='''## Second round: the 12:49 cut

On 2 January 2027 the same four reviewers looked at every frame of a 12:49 cut. They were asked whether it reaches the clarity and simplicity of Richard Feynman, and whether Feynman would explain it this way. All four found the physics right and the film not yet simple enough. That led to the film published here, 11:44 long.

- The reports: [Opus 5.6, max](round-2/opus-max.md), [Opus 5.6, xhigh](round-2/opus-xhigh.md), [Fable 5.2, max](round-2/fable-max.md), [Fable 5.2, xhigh](round-2/fable-xhigh.md).
- **[What was done about every finding](round-2/what-was-done.md)**, and what was left as it is, with the reason.
- [The questions they were given](round-2/brief.md).
- [Pictures of the main faults](round-2/opus-max-evidence.jpg) and [sketches of simpler pictures](round-2/opus-max-sketches.png), both from the Opus max report.
- [Measurements](round-2/fable-max-data) and [tools and viewing notes](round-2/fable-xhigh-tools) of the two Fable reviewers. Paths in them need changing before they run elsewhere.
'''
def round2(D,B,w,scrub,quote,owner):
    V2=V+'/round-2'; O1=NC+'/one-film'
    def t2(x):
        x=x.replace('`PROJECT_FILES/twin-paradox/next-cut/with-mechanical-clock/twin-paradox-12m49s.mp4`','the 12:49 cut').replace('`twin-paradox/next-cut/with-mechanical-clock/twin-paradox-12m49s.mp4`','the 12:49 cut')
        x=x.replace("- I played nothing on OWNER_NAME's Mac and changed no film file.\n",'').replace(" Nothing was played aloud on OWNER_NAME's Mac: all the work was done on a cloud copy.",'')
        for d in('fable-max-data','fable-xhigh-tools'): x=x.replace(f'`PROJECT_FILES/reviews/twin-paradox/round-2/{d}/`',f'[{d}]({d})')
        x=re.sub(r'/home/user/\w+','WORK_FOLDER',x)
        assert ' Mac' not in x,x[x.index(' Mac')-90:][:150]
        return tidy(x,scrub)
    for n,_ in NAMES: w(f'{D}/{n}.md',t2(open(f'{V2}/{n}.md').read()))
    for a in('opus-max-evidence.jpg','opus-max-sketches.png'): shutil.copy(f'{V2}/{a}',f'{D}/{a}')
    for d in('fable-max-data','fable-xhigh-tools'):
        for a in sorted(os.listdir(f'{V2}/{d}')): w(f'{D}/{d}/{a}',t2(open(f'{V2}/{d}/{a}').read()))
    x=open(O1+'/review-checklist.md').read(); i=x.index('\n## Still open'); assert 'The recheck of the corrected 11:44 cut.' in x[i:]
    x=x[:i]+'\n## After that\n\nThe corrected 11:44 cut passed its recheck on 2 January 2027. See the [fact-check](../../fact-check/report.md).\n'
    w(D+'/what-was-done.md',scrub(x.replace('| your fix plan |',"| coordinator's fix plan |").replace('the plan you approved','the plan the project owner approved')))
    b=open('/tmp/w/docs2/review-brief-2.md').read(); b1,b2=b.split('\n=====\n')
    w(D+'/brief.md','# What the reviewers were asked in the second round\n\n'+owner('DHPCrqrhpLXC2wo9Kf6FTy')+'\nThe coordinating Claude passed this on with the following note, as the Opus xhigh reviewer received it. The others may have had small differences. The name of the project owner and the storage paths are replaced, and half a sentence about a private computer is left out.\n\n'+quote(scrub(b1))+'\n\nDuring the review, the project owner pointed out a source:\n\n'+owner('NEfdFJ8hxiLgn3wb9tXAEo')+'\nThe reviewers still working were told (wording from the Opus max review):\n\n'+quote(scrub(b2))+'\n')
    w(B+'/script/one-film-script.md',scrub(open(O1+'/script.md').read()))
    w(B+'/script/one-film-plan.md',scrub('# From two films to one: what came in and what stayed out\n\nAn early draft from 2 January 2027, before the second round of reviews was in. The map that Ada keeps the whole way was later left out. The final script is in [one-film-script.md](one-film-script.md).\n\n'+re.sub(r'^> Out of date.*\n','',open(O1+'/plan-and-draft.md').read()).replace('# One film: what comes in from "The Numbers"','').replace('\nSketch: race-after-feynman-sketch.png. The ball','\nThe ball').replace('Status: draft, 2 January 2027. Nothing is recorded yet. The four','The four').lstrip()))
VOICE='''# Choosing the voice

The earlier cuts were read by Kokoro, a free synthetic voice. The project owner found it mechanical and asked for a natural voice with natural pauses, like the human narrator of a [3Blue1Brown film](https://www.youtube.com/watch?v=j2OwxOGwadU).

The film-maker recorded the same 40-second passage with a shortlist of 15 voices from the ElevenLabs library, and the project owner listened to them and chose **Miles** ("Miles - Clear Explainer Narrator", model `eleven_v4`). The film-maker can't hear, so it measured the samples:

| | Kokoro, earlier cut | Miles, sample | Miles, in the 11:08 cut | 3Blue1Brown, human |
|---|---|---|---|---|
| Phrases that end on a falling pitch | 77% | 56% | 56% | 55% |
| Similarity of one phrase's melody to the next (lower is more natural) | 0.35 | 0.01 | 0.11 | 0.11 |
| Average phrase length | 1.5 s | 3.1 s | 2.3 s | 2.9 s |

What made the difference besides the voice itself:

- **Script:** connected, spoken sentences instead of runs of eight words.
- **Recording:** whole passages in one take, never sentence by sentence.
- **Pace:** passages are slowed by 3.5 to 10% by difficulty, a few key sentences a little more, and longer pauses follow the key results only.
- **Numbers:** each one appears on screen on its spoken word, from the letter times that come with the recording.

The recorded takes are in the rebuild package, so making the film again needs no ElevenLabs account. The voice samples are not published.
'''
