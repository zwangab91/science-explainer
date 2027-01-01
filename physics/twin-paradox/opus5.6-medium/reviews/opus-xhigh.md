# Independent review: The Twin Paradox (12:17)

Reviewer: Claude Opus 5.6, xhigh effort. 1 January 2027.
File reviewed: `twin-paradox.mp4` (22,104 frames, 30 fps) with `twin-paradox.srt`. No film file was changed.
I did not read the other reviewers' reports or the earlier fact-check reports. I did see one line in the project's notes saying those checks found no errors, so I derived every number again rather than rely on it.

## Verdict

| What you asked about | Verdict |
|---|---|
| Scientific correctness | **Sound.** I derived every number again and found no error in the narration. One caption is imprecise, one picture suggests something false, and a few steps are asserted rather than shown. |
| Simplicity and clarity | **Good until 4:12, too heavy from 4:13 to 10:37.** The best ideas are there, but buried under almost 100 spoken numbers and crowded boards. |
| Narrative structure | **Strong opening and ending, weak middle.** The film never states the puzzle that its longest part solves. |
| Narration | **Needs replacing, and you are right about both problems.** It runs at nearly one speed throughout, and it stops every 1.3 seconds. |

**The one thing to take away:** a new voice alone will not fix the pace. The film already has more silence than your reference video (30% of the time against 16%). The silence is in the wrong places: many equal little stops inside each idea, and hardly any real pause after it. The script needs longer, flowing sentences, with a few long pauses where the viewer has to think.

---

## Findings, most important first

### 1. The narration is even, chopped and full of sums (whole film)

I measured the clean narration track, and then your reference (3Blue1Brown, 1:36 to 5:45) with the same method.

| | This film | Reference |
|---|---|---|
| Unbroken speech between pauses, typical | **1.3 s** | **2.1 s** |
| Longest unbroken stretches (top tenth) | over 2.2 s | over 3.7 s, up to 6.8 s |
| Typical pause | 0.50 s | 0.38 s |
| Share of time that is silent | 30% | 16% |

- 147 of the 241 pauses between sentences fall between 0.4 and 0.5 s. That regularity is a large part of what sounds mechanical.
- Talking speed barely changes: about 4.4 syllables a second, varying only 6% between segments. The hardest segments are spoken about as fast as the easy ones.
- The script causes much of it. "Ten for Ben. Three plus three. Six for Ada." would sound clipped from any voice.

**Fix**
- Use the more natural ElevenLabs voice you have chosen, and record whole paragraphs, not single lines, so the intonation carries across sentences.
- Rewrite the staccato passages as connected speech. Samples are in finding 2 and at the end.
- Add long pauses as silence in the edit, not in the voice prompt. ElevenLabs' newer models (v3 and v4) ignore timed break tags, and its older ones cap them at 3 s and can add noise when many are used ([ElevenLabs help](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-can-i-add-pauses)).
- Let the screen carry the arithmetic. The voice should say what a sum means, not read it out.
- Set the pace by segment, using the table below.

### 2. The real puzzle is never stated (6:06)

On Ada's outbound map, Ben ages 1.8 years. On her homebound map, he ages 1.8 again. That makes 3.6, yet he is 10 when they meet. **Where did the other 6.4 years go?** That question is the reason for everything from 6:06 to 10:53, and the film answers it at 8:51 without having asked it.

Instead, Map 3 opens with 7 seconds of title card, spoken at 234 words a minute. It is the fastest passage in the film, at its most important turning point.

**Fix.** Open Map 3 with the puzzle, over two bars of 1.8 and a gap up to 10:

> "Now for the hard part. What does Ada herself say, the whole way? On the way out, she says Ben ages one point eight years. The way home is just the same, so that's another one point eight. Three point six. *(pause)* But when she opens the door, he's ten. *(2 s)* So on her map, more than six years of Ben's life have gone missing. Let's find them."

### 3. The key moment goes by in 1.2 seconds, before the voice gets there (8:40 to 8:57)

The swing of Ada's "now" line from 1.8 to 8.2 is the climax. It runs from 8:40.3 to 8:41.4. The voice reaches "eight point two" at 8:49 and "a jump of six point four years" at 8:54, when nothing is moving any more. In the same second as the swing, a new panel with five lines of text appears on the right and pulls the eye away. By 8:47 the board holds about 17 separate pieces of text and three drawings.

**Fix**
- Make the swing last 4 to 5 s, timed to "the gap flips... from one point eight... to eight point two".
- Show only the left diagram at that moment. Move the small two-clock panel before the swing or cut it. The middle diagram is never explained by the voice and can go.
- Dim everything except the wedge for "Ben didn't jump 6.4 years. Her 'now' did." It is the best line in the film. Hold it for 2.5 s.

### 4. The middle is three derivations in a row (4:13 to 10:37)

The main answer is already given at 4:12 ("It put a corner in her path"). Six more minutes of working follow without a recap. The three maps are worth keeping. The load is not:

- **The chase (5:01 to 6:05):** nine sentences of algebra over a picture that barely moves for 30 s, then the clocks suddenly run about five times faster. From 5:39 to 5:45 both ages read the same (3.6 and 3.6, then 3.7 and 3.7) just as the voice says Ada's clock is the slow one. Cut from 166 words to about 100.
- **The two clocks on Ada's map (6:46 to 7:52):** 184 words, among the hardest in the film. Put the sums on screen and cut it to about 140.
- **One picture, two maps (9:22 to 10:36):** 26 spoken numbers straight after the climax, to reach 1.8 and 8.2 a second time. The idea is lovely: the same photo means two different ages, because the light was on its way for different times. Keep it, show the sums on screen only, and cut it from 206 words to about 120.
- **Recap (10:55 to 11:03):** "Three maps, one answer" is the best summary picture in the film and gets 7.5 s. Give it 12 to 15 s and say one sentence for each map.

### 5. The counting section stops before its own punchline (3:54 to 4:03)

The flashes are the simplest proof in the film. But the voice says only "Ada received ten, Ben received six", never why. The sum takes one breath:

> "So let's add it up. For Ada, it's three years of slow flashes, and then three years of fast ones. One, plus nine: she's seen ten birthdays. Ben gets the slow flashes for nine years, and the fast ones for only one. Three, plus three: he's seen six."

It also leads straight into "So what broke the tie?": Ada switches halfway, and Ben only hears about it in year nine.

### 6. Captions explain one thing while the voice explains another

- **1:15 to 1:36:** about 34 words of caption on the giant clock, up for 20 s over the narration.
- **1:38 to 1:49:** 31 words on why motion doesn't shorten things sideways.
- **2:04 to 2:18:** the heartbeat argument, over "the slant is the light's path".
- **3:12 and 3:35:** the caption gives the answer ("Her clock says 3", "3 flashes a year") before the picture or the voice does. At 3:12 it is 7.4 s early.
- **4:37:** the age 1.8 appears 6 s before its reason, 3 × 0.6.

**Fix.** Let the voice say the important ones (the heartbeat and "never sideways" arguments deserve a sentence each), and cut the rest to eight words or fewer. A number should appear when its reason does, never before.

### 7. The bead count suggests that Ada gets home early (11:12 to 11:14)

Birthdays light up in pairs: one for Ben, one for Ada, up to six. Ada's path is then finished and she is at the reunion, while Ben's beads are still at year six and carry on alone to ten. It looks as if she waits four years for him.

**Fix.** Sweep one level line up both paths, so her beads light up at Ben's years 1.67, 3.33, 5, 6.67, 8.33 and 10, and both paths finish together: 10 beads against 6.

### 8. The airliner table seems to contradict the lesson (11:31 to 11:38)

The voice has just said that every detour makes your trip through time shorter. Then the table shows that the westward clocks **gained** 273 billionths of a second. The figures are right, but the voice skips the surprise, and the only mention of Earth's spin is a small caption in the last 2 seconds.

**Fix.** Say it: "Flying east, the clocks lost time. Flying west, they gained it, because the ground is moving too, and because clocks run faster higher up. Both results matched the prediction."

### 9. Some steps are asserted where a reason would fit in one line

- **4:25, "Moving distances shrink to sixty percent."** The film has already earned this: "Her own clock says three years, and the star is coming at eighty percent of light speed. So for her, it only ever had two point four light years to come."
- **5:32, "The rule gives ninety seven point six percent."** Say what the viewer expects first: "Not a hundred and sixty percent, because speeds don't simply add up like that."
- **7:41, "There's a shortcut, and it always works."** No reason is given. Either say "we won't prove it here", or show that the long way and the shortcut give the same 3.2.
- **8:42, caption "his starts early, by the same 3.2".** Imprecise. On that map his clock starts 5.33 years early and, ticking at 60%, **reads** 3.2 ahead. Write "so his starts early, and reads 3.2 ahead".
- **1:51, √(5² − 4²) = 3.** Show 25 − 16 = 9 first.

### 10. Long stretches where nothing moves, and figures that are too small

An automatic comparison found 31 stretches of at least 3 s with no visible change, about two minutes in all. The longest still passages, where only text, a highlight or a faint glow changes:

- **2:00 to 2:24**
- **4:37 to 5:05**, through seven sentences
- **7:57 to 8:24**, with two clocks at the left edge and most of the frame empty
- **10:17 to 10:37**

Related layout points:
- On Map 2 (4:17 to 5:05) the three years being discussed fill under 1% of the frame. Zoom in, then pull back for the chase.
- The change from Map 1 to Map 2 (4:17.0 to 4:18.8) is the central visual idea of that part, and lasts 1.8 s with nothing said about what is changing. Give it 4 s.
- The two "races" (7:16 to 7:41) are squeezed into the right 40% of the frame.
- At 6:46, Ben's and the star's clocks are drawn 37% as far apart as on Ben's map, when 2.4 against 4 should be 60%. Keep one scale, so that the shrinking is what the viewer sees.
- The "bigger detour, less time" animation (11:19 to 11:22.5) deserves 6 s, not 3.5.

### 11. Small picture faults

| Time | Fault |
|---|---|
| **11:40.4** | One bad frame (21,012): the lighting of the CERN ring flashes blue. Automatic comparison found no other frame like it. |
| 11:29.9 to 11:30.8 | The airliner sinks into the Earth and disappears for almost a second. |
| 0:00 to 0:03, 0:21 to 0:39, 2:26 to 2:30, 11:23 to 11:39 | A bright one-pixel line along the top edge of every space shot. |
| 12:07.6 to 12:10.2 | A flickering mesh pattern on Ada's sweater. |
| 0:33.7 to 0:34.4 | The ship flips a second time and backs into Earth. That weakens "the turn", which should be unique. |
| 3:10.6, 3:42, 3:54, 10:43 | Labels run into each other. |
| 2:08, 2:11, 4:47, 5:32, 6:46, 8:24, 9:03, 10:37 | Old and new text, or two whole scenes, print over each other for 0.2 to 0.5 s. |
| 5:06 to 5:53 | Finished sums stay under ages that have moved on, so "3 × 0.6 = 1.8" sits under 2.5. |
| 11:47 | "64 millionths of a second" is dark text on an orange bar, and hard to read. |
| 0:09 to 0:21, 12:01 to 12:06 | Candle flames cover both twins' mouths. |

---

## Pace, segment by segment

"Now" is the measured talking rate with pauses included. "Aim" is my recommendation, not a measurement.

| Segment | Now (words/min) | Difficulty | Aim | Where a first-time viewer needs time |
|---|---|---|---|---|
| 0:03 Hook and trip | 166 | Easy | Keep, looser | 1.5 s after "How can one trip take two different amounts of time?" (now 0.7) |
| 0:39 Light clock | **180** | Medium | 150 | 1.5 s after "a longer path means a slower tick" (now 0.7) |
| 1:04 Giant-clock triangle | 160 | **Hard** | 130 | 1.5 s after "five years for Ben". 2 s after "five squared, minus four squared, is three squared" (now 0.5). 2 s after "sixty percent" |
| 2:26 Motion is relative | 170 | Medium | 150 | 2 s after "So what breaks the tie?" (now 0.9) |
| 2:53 Counting flashes | 165 | Medium | 145 | 1.5 s after "her slow clock says three" (now 0.4). 2 s after the new sum |
| 4:02 The turn | **182** | Key idea | 140 | 2.5 s after "It put a corner in her path" (now 0.8) |
| 4:13 Map 2, outbound | 165 | **Hard** | 135 | 2 s while Map 1 becomes Map 2. 1.5 s after "one point eight" |
| 5:01 The chase | 157 | **Hard** | 135, with 40% fewer words | 1.5 s after "ninety seven point six". 2 s after "six for Ada" |
| 6:06 Map 3 opening | **234** | Key question | 130 | 2 s after the new "he's ten" |
| 6:13 Two clocks, Ben's map | 173 | Medium | 150 | 1.5 s after "both clocks say five" |
| 6:46 Two clocks, Ada's map | 168 | **Hardest** | 120, with 25% fewer words | 2 s after "three point two" at 7:10. 1.5 s after each race. 2.5 s after the 3.2 at 7:41 |
| 7:53 Trip runs | 169 | Hard | 135 | 2 s after "Every map agrees that it says five". 2 s after "one point eight" |
| 8:24 The "now" line | 162 | **Hardest** | 120 | 4 to 5 s swing. 2.5 s after "six point four years" (now 0.8). 2.5 s after "which moment on Earth she calls now" (now 1.3) |
| 9:03 Telescope | **182** | Medium | 150 | 1.5 s after "he's still one" |
| 9:22 One picture, two maps | 168 | **Hard** | 135, with 40% fewer words | 2 s after the question at 9:27 (now 0.5). 1.5 s after "twelve years" |
| 10:37 Flight home | 163 | Medium | 145 | 2 s after "Ten." (now 0.8) |
| 10:55 Three maps, two roads | 179 | Easy | 155 | 2 s after "The straight path takes the most time" (now 0.4) |
| 11:23 Evidence | 166 | Easy | 160 | None |
| 11:50 Close | 149 | Easy | Keep | Good as it is |

**Running time.** With these aims and the cuts in finding 4, I estimate about 14 minutes, against 12:17 now. If that is too long, cut more words from 6:46 to 7:52 and 9:22 to 10:36. Don't take the time back from the pauses.

## Two more rewrites

**The chase (5:01), 166 words down to 99:**

> "Then Ada turns. But this map doesn't. It keeps coasting, like a second ship that never turned back. So on this map, Ada now has to chase Ben, and that makes her the fast one. Not a hundred and sixty percent of light speed, because speeds don't simply add up like that, but ninety seven point six. And at that speed, her clock barely moves. It's a long chase. By the time she catches him, Ben is eight point two years older. Ada is three. Add in the way out, and it's ten for Ben, and six for Ada."

**The jump (8:35):**

> "Now watch what she calls *now*, as she turns. The clock beside her doesn't care. It still says five. But on her new map, everything is moving the other way, so the gap flips over. Ben isn't three point two behind any more. He's three point two *ahead*. *(swing)* Eight point two. *(2 s)* And there they are: the missing years. Nothing happened to Ben. All that changed is which moment on Earth she calls now. *(2.5 s)*"

## What works and should stay

- The hook: twins, two cakes, ten candles against six.
- "Worked out, not seen." The difference is easy to blur, and the film keeps it clear.
- The force meter that jumps for Ada at the turn and stays still for Ben.
- "Starts early / starts late" (6:54 to 7:04), a very clear picture of why "now" depends on motion.
- The flight home (10:38 to 10:47): the best scene for matching voice and picture.
- "Every detour through space makes your trip through time shorter", with the path bending as the number falls.
- Honest captions: "Idealized", "Instant turn", "Real light would also change color".
- "Welcome home, little sister."

## Physics checked

I derived these from the trip alone (4 light-years at 80% of light speed), with the Lorentz transformation rather than the film's own steps. All agree with the film.

| Quantity | Result |
|---|---|
| Trip for Ben, trip for Ada | 10 years, 6 years |
| Distance to the star on Ada's maps | 2.4 light-years |
| Flash rate going away, coming together | 1/3 and 3 a year |
| Flashes counted | Ada sees 1 + 9 = 10, Ben sees 3 + 3 = 6 |
| Ben's age at the turn, outbound map and homebound map | 1.8 and 8.2, a jump of 6.4 |
| Star clock: head start and reading | 5.33 years, 3.2 |
| The flash on Ada's outbound map | 6 years before she leaves (2 on Ben's map) |
| Her speed on Map 2, and her clock rate | 97.56% of light speed, 21.95% |
| Length of the chase | 13.67 years (Ben 8.2, Ada 3) |
| How long the light took, on her two maps | 1.33 and 12 years |
| Time along other detours | 2√(25 − x²): 6 at 4 light-years, 2 at 4.9 |

Experiments, checked against web sources:
- **Airliner clocks:** measured −59 ± 10 and +273 ± 7, predicted −40 ± 23 and +275 ± 21 billionths of a second. They match [HyperPhysics](https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html).
- **CERN muons:** clocks slowed 29.3 times and a lifetime of about 64.4 millionths of a second, against 2.2 at rest. They match [arXiv:1508.02339](https://arxiv.org/pdf/1508.02339) and [arXiv:1807.07188](https://arxiv.org/pdf/1807.07188), and the second cites the same 1977 paper as the film.
- I read these secondary sources, not the original 1972 and 1977 papers.

## Exactly what was looked at

- **Every frame, none skipped:** frames 0 to 22,103, in 614 sheets of 36 consecutive frames, each frame at 320 × 180 pixels.
- **Larger views:** one frame a second (737 frames) at 640 × 360. Eight stills were taken at full 1920 × 1080 (frames 12300, 13700, 15816, 18700, 20200, 20850, 21240, 21858), and most of these were viewed somewhat reduced.
- **Limit of that size:** faults only a few pixels wide could be missed at 320 × 180. I ran automatic comparisons over all frames for single bad frames and for motionless stretches, to add to looking.
- **Sound:** I cannot listen. I transcribed the finished film's sound (it matches the script) and measured speed, pauses and pitch on the clean narration. My remarks on how the voice sounds come from those measurements and the script, not from hearing it. I did not judge the music.
- **Reference video:** measured from 1:36 to 5:45 and read as a full transcript. I did not hear it either.
