# Twin paradox film, 12:17 cut: independent review

Reviewer: Claude Fable 5.2, xhigh effort. Review only: no film file was changed.
Film reviewed: `twin-paradox.mp4` (the 12:17 cut) (736.8 s, 22,104 frames, 1920×1080, 30 frames a second) and its subtitle file.

## The short version

The physics is right. I re-derived every number in the narration and read every number and label on the screen, and found no scientific error. The film's weakness is not correctness. A first-time viewer gets no time to think, the voice is metronomic, and the hardest ideas are shown small, sometimes ahead of the voice, and partly in grey captions that are never spoken. Most fixes are in timing and staging, not in the physics.

| The project owner's point | Verdict |
|---|---|
| 1. Scientific correctness and rigor | Strong. No error in the narration, and no wrong number or label on screen. Five pictures say something slightly different from the physics (finding 11), one frame is a render glitch (finding 12), and four claims are asserted where the film could derive them (finding 10). |
| 2. Simplicity and clarity | The weak point. About 95 spoken numbers between 4:13 and 10:55, one every 4 seconds. The central idea gets the least room. Results appear on screen before their reasons in a dozen places. Six steps of reasoning exist only as small grey captions. |
| 3. Narrative structure | The opening, the "what Ada sees" turn and the ending are good. The middle (4:13 to 10:55, 55% of the film) is three separate calculations with no roadmap and no driving question. The answer to the film's own question takes 10 seconds at 4:02. The take-away at 10:55 is the most compressed part of the film. |
| 4. Narration | The project owner's impression is confirmed by measurement, with one correction. The voice is not fast: it is relentless. It never pauses longer than 1.4 s in 12 minutes, and its pace does not follow the difficulty. It measures as mechanical on every count I could take against the reference video. |

## What I looked at, and what I could not do

**Picture: every frame, none skipped.** I built 737 contact sheets, one for each second of the film, each holding the 30 consecutive frames of that second (the last sheet holds 24). Every frame is shown at 400×225 pixels, which is 4.8 times smaller than the film, with its frame number and time printed above it. I looked at all 737 sheets in order: frames 0 to 22,103, 0:00.00 to 12:16.77. At that size captions down to about 20 pixels tall in the film stay readable. Where a small label mattered, I read it again on a full-size frame (0:00 to 0:03.5, 0:54, 1:42, 1:44, 4:28, 7:37, 8:47.5, 10:30, 11:00, 11:40.37 to 11:40.43, 12:05.5, 12:14). For two stretches (0:40 to 1:04 and 1:21 to 1:31) a program also tracked the light flash through every frame at half size, to measure its speed. No part of the picture was left uncovered.

**Automatic comparison, as a second net.** A program compared each of the 22,104 frames with the one before it. It flagged three candidates. Two are normal (a fade at 2:29.6 and the start of an animation at 11:19.0). The third is a real glitch, which I confirmed by eye at full size (finding 12).

**Sound: I cannot hear.** Everything about the sound below is measured, not heard. I measured:
- a speech-recognition transcript of the film's own soundtrack, compared with the subtitles (they match throughout, so no word is missing, cut off or replaced; a transcript cannot judge tone or stress);
- the length and position of every pause, the pitch, and the phrase shapes, taken from the clean narration in the rebuild package (I checked that it is the voice in the film: its loudness curve matches the soundtrack's, correlation 0.86 to 0.90);
- the same measurements, with the same code, on the whole of the reference video the project owner linked (3Blue1Brown, 17:17), played in a browser;
- loudness of voice and of music.

Someone with ears should listen to the new narration before it is locked. My numbers say where to listen.

**Independence.** I did not read the other reviewers' reports or the earlier fact-check reports. Project notes that are shown to me automatically mention earlier verdicts on this film, and I did not rely on them. After this report was written I opened the project's note on narration voice to add my measurements, and saw that it already held another session's pause figures. Nothing in this report comes from them.

## Findings, ranked by importance

### 1. There is no thinking time anywhere in the film (narration: pace)

- The narration has 361 pauses in 12 minutes, 30 a minute. The median pause is 0.44 s. Nine in ten are shorter than 0.95 s. The longest pause in the whole film is 1.37 s (2:25).
- Silence is 24% of the narration, but it is cut into equal slivers. About 4 in 10 pauses are one of two lengths (0.38 to 0.40 s, or 0.44 to 0.46 s): the synthesizer's fixed gaps.
- Pace does not follow difficulty. The fastest segments (178 to 180 words a minute) are the light-clock idea (0:40), the answer to the paradox (4:02), the set-up of Map 3 (6:06), the telescope (9:03) and the take-away (10:55). The slowest (147) is the ending.
- Between 4:13 and 10:55 the voice says about 95 numbers in 6 minutes 42 seconds. That is a new number every 4 seconds, with never more than 1.4 s to take one in.

**Fix.** Do not slow the speaking rate across the board. Change where the silence goes. Inside one thought, use natural gaps of 0.15 to 0.3 s. After each step that needs thought, leave 2 to 4 s in which the picture finishes the step and no new words arrive. The table in the next section says where, segment by segment. These pauses add about 3 to 3.5 minutes. Shortening the roughly 300 equal 0.4-second gaps gives back 1 to 1.5 minutes. Expect a film of about 14:15 to 14:45.

### 2. The voice measures as mechanical, and the script is half the reason (narration: naturalness)

Measured with the same code on both voices (details in the voice section):

| | Film | Reference |
|---|---|---|
| Words a minute, overall | 163 | 196 |
| Words a minute while actually speaking | about 215 | about 220 |
| Pauses a minute | 29 | 18.5 |
| Share of time silent | 24 to 27% | 11% |
| Length of one spoken stretch between pauses | 1.5 s on average, nearly all alike | 2.9 s on average, widely varied |
| Pitch range | 10.4 semitones | 15.2 semitones |
| Phrases that end lower than they began | 77% | 55% |
| How alike the melody is from phrase to phrase (0 to 1) | 0.35 | 0.11 |

The human narrator speaks faster overall and is still easier to follow, because his phrases are long and varied, his pauses are short and irregular, and a few are long. The film's voice speaks in 1.5-second pieces that all fall the same way, with a fixed gap after each.

The script causes part of this. It has 244 sentences with an average of 8 words. 40% have six words or fewer ("Three out of five. Sixty percent."). Every one ends in a falling tone. Any voice, human or synthetic, sounds choppy reading that.

**Fix.** The new voice the project owner chose will help only if the script and the method change too. The recipe is in the voice section: rewrite the staccato runs for the ear, record by paragraph, put thinking pauses on the timeline, and measure the result against the targets given there.

### 3. The central idea gets the least room (clarity), 6:06 to 7:52

The whole resolution rests on one idea: two clocks that start together for Ben do not start together for Ada. The film gives it:
- "And a new map means a new now" at 6:11, 2.4 s, over a title card;
- "Now watch that same flash on Ada's outbound map" (6:46 to 7:10), the clearest new picture in the film, but with no readout of the map's own time and no "2.4 light-years" label;
- "Why three point two?" (7:10 to 7:41): 14 numbers in 66 s, and the five-step sum spoken in 27 s with gaps of 1.3 s or less. The working sits in the right half in type of about 30 pixels, while the left half holds two clock faces. Screen and voice disagree in form: the screen says 0.67 and 5.33, the voice says "two thirds" and "five and a third". The whole working is wiped 3.4 s after its last line (7:41).
- One step that a careful viewer needs is only a small caption: "The flash is 6 years early here, 2 on Ben's map. Both are right: each map keeps its own time." (7:30).

**Fix.** Give this stretch about two minutes instead of 66 seconds, in three beats with a rest after each.
1. The idea in words, with no numbers: she sees both clocks moving, one runs into the flash and one runs away from it, so for her they cannot start together. Hold 3 s.
2. The sum, full width, one line at a time, each line appearing on the word that says it, each followed by 2 s. Keep the finished working on screen for 6 s.
3. The shortcut (0.8 × 4), then 3 s.

### 4. The climax picture comes ten seconds before its explanation and lasts 1.3 seconds (clarity), 8:40

At 8:40.2 the white "now" line swings from Ben 1.8 to Ben 8.2. The swing takes 1.3 s (8:40.2 to 8:41.5), while the voice is saying "so the gap flips". "8.2" and "+6.4" are then on screen 7 s before the voice reaches them (8:48.8 and 8:53.8). The reason for the flip is only a caption ("Now Ben's clock runs into the flash, so his starts early, by the same 3.2."). By the time the voice says "A jump of six point four years", the event is 13 s old.

**Fix.** Hold the line at 1.8 through "Five plus three point two. Eight point two." Mark 8.2 on Ben's line on that word. Then let the line swing slowly, over 4 to 5 s, on "From one point eight to eight point two", with the 6.4-year wedge opening as it goes and Ben's portrait visibly unchanged. Leave 3 to 4 s of quiet after "A jump of six point four years" and again after "which moment on Earth she calls now" (now 1.2 s before the next question).

### 5. The middle has no roadmap and no driving question (structure), 4:02 to 10:55

- "So what broke the tie? The turn." (4:02 to 4:13) is the answer to the film's own question. It takes 10 s, at the fastest pace in the film, and the next line is "But that was Ben's map." A viewer cannot tell whether the film just ended or just began.
- What follows is 6 minutes 42 seconds with three full derivations of Ben's 8.2: the chase on Map 2 (5:53), the clock offset on Map 3 (8:48), and the light's travel time (10:26). No sentence says that three are coming, or why a second and a third are needed.
- Map 2's job is never stated. Its lesson ("any map that just keeps coasting gives ten and six, even one where Ben is the one moving") arrives only at 10:57.
- The sharpest form of the puzzle is never asked out loud: on Ada's own maps Ben ages 1.8 going out and 1.8 coming home, which is 3.6, yet he had ten birthdays.

**Fix.**
1. After "It put a corner in her path", rest 3 s, then bridge: Ada could object that on her map Ben's clock is the slow one, all the way out and all the way home. So let us draw her maps.
2. At 4:13 show a 10-second roadmap (Ben's map; a map that coasts with Ada and never turns; Ada's own two maps) and keep a small three-step progress strip on screen to the end of the middle.
3. Say at the start of Map 2 what it is for, and at its end what it showed.
4. At 6:06 ask the driving question: 1.8 out, 1.8 back, that is 3.6. Where are the other 6.4 years? Then 8:53 lands as the answer. The derivation stays independent (0.8 × 4, twice), so "we never had to assume it" stays true.
5. After each map, a 5-second card: "Map 1: Ben 10, Ada 6", and so on.

### 6. Results appear before their reasons in a dozen places (clarity)

| Time | On screen | Ahead of the voice by |
|---|---|---|
| 3:11.8 | headline "Ben's first flash catches her in year 5. Her clock says 3." | 3.3 s |
| 4:36.9 | "Ben 1.8" | 6 s |
| 5:36.5 | the small triangle | 3.5 s |
| 5:57.6 | final counters 10 and 6 | 3.6 s |
| 7:20.8 | "1.2 ÷ 1.8 = 0.67 years" | 1.8 s |
| 7:57.3 | the 3-year trip has already run (in 3.5 s) and "Ben 1.8" is showing | 25 s before the voice derives 1.8 (8:22) |
| 8:41.5 | "8.2" and "+6.4" | 7 s |
| 9:43.0 and 10:10.5 | "gap grows by ..." lines | 1.5 to 2 s |
| 9:52.6 | "Ben 1.8" | 7 to 11 s |
| 10:13 | "12 years" | 3 s |
| 10:16 | "Ben 8.2" | 10 s |

A viewer who reads the answer first hears the derivation as repetition, and the film's claim to work each number out is weakened.

**Fix.** Take word timings from the new recording and start every reveal on the word that names it. Run each animated step for the length of its sentence.

### 7. Six steps of the reasoning exist only as small grey captions (clarity and rigor)

| Time on screen | Caption | Why it matters |
|---|---|---|
| 1:15 to 1:35 | "An imaginary giant clock; every length is in light-years. A real clock is small and ticks many times: each tick makes a small triangle of this same shape, and they all add up to this one." | Why one huge triangle may stand for a real clock |
| 1:39 to 1:48 | "Why not across? Let two equal upright poles fly past each other. If motion shortened them, each would have to be shorter than the other as they pass. That is impossible." | The only reason given for "never across it", on which the square corner rests |
| 2:04 to 2:18 | "Ada's heartbeat and every clock aboard keep step with this one. If they didn't, she could tell that she was moving." | Why a light clock says anything about ageing |
| 7:30 to 7:41 | "The flash is 6 years early here, 2 on Ben's map. Both are right: each map keeps its own time." | Answers "why 6, when Ben's map said 2?" |
| 8:40 to 8:50 | "Now Ben's clock runs into the flash, so his starts early, by the same 3.2." | The reason for "the gap flips" |
| 8:52 to 9:00 | "Instant turn. A gentler one would sweep through those years gradually." | The objection every viewer raises |

They are set at about 30 pixels (capital letters about 22 pixels tall), in grey, and they compete with the voice, which is saying something else at the time.

**Fix.** Speak all six, in short form, and let the picture act them out (two poles passing is a two-second animation). This adds about 45 s and removes about 150 words of reading. The other small notes ("Idealized ...", the red-shift notes, "different scales") are fine as captions.

### 8. The take-away is the most compressed part, and one of its pictures contradicts its own title (structure and clarity), 10:55 to 11:23

- 178 words a minute, longest pause 0.85 s.
- The three-map recap, a good idea, is on screen 7.6 s (10:55.6 to 11:03.2). The three maps are drawn at three different scales, without axes, and the dashed gap in Map 3 is not labelled.
- The road analogy lasts 6.2 s.
- The detour animation lasts 3.5 s (11:19.0 to 11:22.5) with no stops. The title "Bigger detour, less time" appears at 11:19.3, while the picture shows the detour shrinking and Ada's clock rising from 6 to 10. The scene then ends on "ADA'S CLOCK 2.0 years", a number from a different trip, 0.1 s before the fade.
- In the "odometer" diagram the two counters tick at the same rhythm (1/1, 2/2 ... 6/6 at 11:13.4, then Ben alone to 10 at 11:14.4). Ada's sixth tick is the reunion, so for one second it looks as if Ada arrives first.

**Fix.** Give this section 55 to 60 s. Hold the three maps for 12 s and label the gap ("6.4 years of Ben's clock she skips when she changes maps"). Light the year ticks in the order of Earth time, with a level line sweeping up, so that both paths reach the top together showing 10 and 6. In the detour animation stop for 1.5 s each at straight (10 years), at the story's path (6) and at the big detour (2), show the title only while the detour grows, and end on 6.

### 9. Diagrams are small in an empty frame, and the type is too small (clarity)

- Map 1 (3:00 to 4:02): the map where all the reasoning happens is about 380 of 1,920 pixels wide. The two faces are each as large as the map.
- Map 2 (4:18 to 5:01): the outbound story sits in a patch of about 160×150 pixels in one corner. The triangle at 5:36 is about 365×86 pixels.
- The 3-4-5 triangle (1:50): about 500 pixels wide, with the lower 45% of the frame empty.
- The "odometer" diagram (11:10) and the final recap diagram (11:57): about 17% of the frame width.
- Up to 16 text items on screen at 7:38 and about 24 at 8:47.
- Captions and notes are set at about 30 pixels, with capital letters about 22 pixels tall (measured on full-size frames at 1:44, 2:11, 7:37 and 10:30). On a phone held sideways that is about 1.5 mm.

**Fix.** Three house rules: the diagram being discussed fills at least 60% of the frame width; nothing that must be read set under about 40 pixels at 1080p (capitals 30 pixels tall); no more than about six text items at once, with older lines dimmed.

### 10. Four claims are asserted where the film could derive them (rigor)

The narration contains no false statement. These are places where it leans on authority, against the standard the project owner set for this film.

1. **"Moving distances shrink to sixty percent"** (4:25, also 1:39 and 9:31). The film then uses 2.4 to get "that takes three years" (4:33). It can go the other way and derive the shrinking: every map agrees that her clock says 3 when the star is beside her, and on her map the star comes at 80% of light speed, so it started 0.8 × 3 = 2.4 light-years away. That is 60% of 4, with nothing assumed. It also brings in, early, the rule the film leans on at 8:06: what a clock reads at one place and moment is the same on every map.
2. **"The rule gives ninety seven point six percent"** (5:32). The formula is on screen with no reason. Either say plainly that the rule is borrowed, and show its one check (put light itself in: (1 + 0.8) ÷ (1 + 0.8) = 1, still light speed), or spend ten seconds on why.
3. **"everything moves the other way, so the gap flips"** (8:40). The reason is in a caption (finding 7). Speak it.
4. **"Everyone always measures the same speed of light"** (0:58). Say once that this is a measured fact and Einstein's starting point.

### 11. Five pictures say something slightly different from the physics (rigor)

1. **1:22 to 1:29, the two light flashes do not move at the same speed.** Measured frame by frame: the upright flash moves at a steady 160 pixels a second for 2.2 s. The slanted flash starts at 56, speeds up to 302 and slows to 54 pixels a second, and takes 3.2 s. At equal speed it should take 3.6 s, five thirds of the upright one. On screen the ratio is about 1.5 instead of 1.67, and in mid-flight Ben's light is almost twice as fast as Ada's. This is the scene that rests on "light has the same speed for her". The earlier scene at 0:47 to 0:56 does it correctly (364 pixels a second both aboard and from Earth, tick ratio 1.65). Fix: one constant speed for both, and run the two flashes at the same time, so the viewer sees the upright one arrive first.
2. **11:12 to 11:14, the two clocks tick in step** (see finding 8).
3. **10:08 to 10:37, the two rows use scales that differ by a factor of 4** (440 and 108 pixels per light-year). The 12-year light path is drawn only 2.2 times as long as the 1.33-year path, when it is 9 times as long. The contrast that carries the argument is flattened, and only a small grey footnote says so. Fix: one scale for both rows, or a scale bar on each and a spoken line.
4. **8:25 to 9:02, Ada's own map is drawn as tall as Ben's ten-year map** though it spans six years, and at 6:46 Ada's outbound map appears at a different scale from Ben's map just before it. Neither is said. Fix: the same pixels per year on neighbouring maps, or a visible scale.
5. **0:51, the caption "the moving ship also measures shorter"** is true but is not explained there or later, and the ship is visibly squashed. Remove it here, or bring it back where shrinking is introduced.

I found no case where a counter, a position or a printed sum is numerically wrong. I checked the flash arrival years on Map 1, every printed sum, the Hafele and Keating table (lost 59 ± 10 against 40 ± 23, gained 273 ± 7 against 275 ± 21) and the muon bar (2.2 and 64 millionths of a second).

### 12. One frame is a render glitch (defect), 11:40.40

Frame 21,012: for a single frame the floor inside the CERN ring is lit bright blue with a hard diagonal edge. Frames 21,011 and 21,013 are normal. Average brightness jumps from 28.5 to 36.6 and back. At normal speed it is a flicker. Fix: render that frame again, and check the first frame of every render chunk.

### 13. The same number means different things, and voice and screen use different forms (clarity)

- 1.8 is Ben's age (4:43), a closing speed in light-years per year (7:19 and 9:44), and years gained by the star's clock (7:58). 0.8 is a speed and, at 9:59, years. 3, 3.2, 2.4 and 0.2 are reused the same way.
- The voice says "two thirds", "five and a third", "one and a third"; the screen shows 0.67, 5.33, 1.33. The voice says "aged point eight" and "aged seven point two"; the screen shows 1.33 × 0.6 and 12 × 0.6 without those results.

**Fix.** Say and show the same form. Always say the unit. Give each kind of quantity its own colour or tag (years on Ben's clock, years on a map, light-years).

### 14. The opening is clipped, and one question waits 70 seconds for its answer (structure)

- The title is fully visible for about 2 s, and the rocket crosses its last letters (0:02.8).
- Only 0.27 s separates the last line of the hook ("And all she did was take a trip.") from "Here's the trip." The picture starts to fade before the line ends.
- "How much slower?" is asked at 1:04 and answered at 2:14. Repeat the question just before the answer.

**Fix.** Title 3 to 4 s with nothing crossing it. 1.5 to 2 s of quiet after the hook.

### 15. Staging details on Map 1 and Map 2 (clarity)

- 4:17.0 to 4:18.6: the change from Ben's map to Ada's is animated as a smooth shear of the whole diagram. It is the most instructive animation in the film and it lasts 1.6 s. Give it 5 to 6 s and a pause.
- 4:37.0 to 5:01.5: the picture is frozen for 24.5 s while the voice makes the point that each finds the other's clock slow. Show Map 1 and Map 2 side by side, each with its own level "same moment" line.
- 3:24.7 and 3:42.6: the map visibly rewinds and the faces grow younger. The voice says so ("the same years again"), which is enough for sense. A rewind mark on screen would help.
- 3:53.0 to 3:54.3: the last three flashes land in 1.3 s. Too fast to count. Give them 3 to 4 s.
- 5:05.8: the lines "3 × 0.6 = 1.8" and "2.4 ÷ 0.8 = 3" stay under counters that have moved on to other values.

### 16. The recap leaves out the answer (structure), 11:49

"So here's what to tell a friend" is a good close, but it does not restate what broke the tie. Add one line: Ada turned and had to change maps; Ben never did. Let the shot of many clocks stay 3 s (now about 1.5 s at full brightness).

### 17. Music is close to the voice (narration, measured only)

The music and effects sit about 6 dB under the voice in the pauses and about 10 dB under it during speech. In the reference video the bed is about 27 dB under the voice. The pauses where a viewer should be thinking are where the music is loudest. Overall loudness is −17.8 LUFS, a little under the level YouTube plays at (about −14). Fix: bed at least 18 dB under the voice, and close to silent under the derivations; master to about −15.

### 18. Small things

- Subtitles split in mid-clause at 1:13.7, 2:29.9, 7:02.6, 7:16.5, 9:22.3, 11:24.9, 11:30.7 and 11:39.2 ("so tall, the | light crosses", "just as he and | Ada part").
- 10:37: the counter reads "1 years for Ben".
- 11:45: "64 millionths of a second" is dark type inside the orange bar.
- 11:23 to 11:38: the table gives eastward and westward results, but only an eastward flight is drawn.
- 0:47 to 0:56: the ship's outline reads as a fish.
- 11:57 to 12:00: Ada's whole path is drawn in 1.5 s and the finished diagram is held 0.2 s.
- "Same goodbye" (12:00.9) is spoken over the reunion picture.

## Pace, segment by segment

"Now" gives words a minute and the longest pause inside the segment, from the clean narration. Pauses named in the last column are thinking pauses: the voice stops and the picture finishes the step.

| Time | Segment | Load on a first-time viewer | Now | What it needs |
|---|---|---|---|---|
| 0:00 to 0:21 | Title and hook | Light | 161, 0.66 s | Pace is right. Hold the title 3 s. Leave 1.5 to 2 s after the last line. |
| 0:21 to 0:39 | The trip | Light | 172, 0.56 s | Fine. Let the trip animation last as long as its description (it ends in 9.6 s). |
| 0:40 to 1:04 | Light clock: the idea | Medium, first real idea | 179, 0.47 s | Too brisk. 2 s after "the same speed of light", 2 to 3 s after "a slower tick", with both clocks ticking side by side. |
| 1:04 to 2:25 | How much slower: the 3-4-5 triangle | Heavy | 159, 1.04 s | Speak the poles and heartbeat captions. 2 to 3 s after "The same for both of them", "three light years tall" and "Sixty percent". About +20 s. |
| 2:27 to 2:55 | The paradox | Medium, and the hinge of the film | 169, 0.48 s | Needs weight. 3 s after "they can't both be the younger one". 2 s after "So what breaks the tie?" (now 0.8 s). |
| 2:55 to 4:02 | Map 1: counting flashes | Medium to heavy, first space-time map | 165, 0.58 s | 36 pauses and none reaches 0.6 s. 2 s once the axes are named (3:05). 2 s after "her slow clock says three", "Perfectly fair", "three every year". 3 s on the final count (4:00). About +10 s. |
| 4:02 to 4:13 | What broke the tie | Light words, the key moment | 180, 0.56 s | Fastest pace of the film on its main answer. Slow to about 150. 3 s after "a corner in her path", then the bridge (finding 5). About +8 s. |
| 4:13 to 5:01 | Map 2, before the turn | Heavy | 165, 1.13 s | Slow the map change to 5 or 6 s. 2 to 3 s after "two point four light years away", "three years", "one point eight". About +8 s. |
| 5:01 to 6:06 | Map 2, the chase | Heaviest arithmetic | 157, 1.05 s | Five new numbers in 32 s. 3 s after "ninety seven point six percent", "twenty two percent", "thirteen point seven years". 3 s after "Six for Ada", then the recap card. About +20 s. |
| 6:06 to 6:46 | Map 3 set-up: two clocks and one flash | Medium to heavy | 179, 0.96 s | Too fast for the set-up of the central idea. About 160. 3 s after "a new now". 2 s after "for Ben, they start together". About +8 s. |
| 6:46 to 7:52 | The same flash on Ada's map; why 3.2 | Heaviest idea in the film | 168, 1.22 s | Needs about twice the time (finding 3). 3 to 4 s after "already says three point two". 2 s after each line of the sum. 3 s after the shortcut. About +45 s. |
| 7:53 to 8:24 | The trip runs: 5, then 1.8 | Heavy, a number every 2.5 s | 168, 1.04 s | Run the three years in 8 s, not 3.5 s. 2 s after "is five". 3 s after "Every map agrees that it says five". 3 s after "One point eight". About +10 s. |
| 8:24 to 9:02 | The "now" line and the 6.4-year jump | The climax | 161, 1.19 s | See finding 4. Slow swing of 4 to 5 s, and 3 to 4 s of quiet twice. About +12 s. |
| 9:03 to 9:22 | What Ada actually sees | Medium | 180, 0.88 s | Too brisk. About 160. 3 s after "he's still one". |
| 9:22 to 10:37 | One picture, two maps: 1⅓ years and 12 years | Heavy, 23 numbers in 74 s | 167, 1.22 s | 2 s after each division. 3 s after "he's at one point eight" and "he's at eight point two". 3 to 4 s after "a map she has only just joined" (now 1.2 s). About +25 s. |
| 10:37 to 10:55 | Flying home; the sum | Medium | 162, 0.88 s | Good. 2 to 3 s after "Ten." |
| 10:55 to 11:23 | Three maps; the roads; the twist | Light words, the take-away | 178, 0.85 s | About 150, and twice the time (finding 8). About +25 s. |
| 11:23 to 11:49 | The experiments | Light | 165, 0.67 s | Fine. |
| 11:49 to 12:17 | Recap and ending | Light | 147, 1.06 s | Good. |

## The voice: what was measured, and how to get a natural one

### Measurements

Same analysis code for both. The film's figures come from its clean narration. The reference figures come from the whole video played at normal speed.

| Measure | Film (Kokoro, "af_heart") | Reference (human narrator) |
|---|---|---|
| Words a minute, overall | 163 | 196 |
| Pace over 20-second windows (speech-recognition words) | 117 to 189, spread 0.11 | 165 to 228, spread 0.08 |
| Words a minute while speaking, pauses removed | about 215 | about 220 |
| Pauses a minute | 29 | 18.5 |
| Share of time silent | 24 to 27% | 11% |
| Median pause | 0.45 s | 0.31 s |
| Longest pause | 1.4 s | 2.0 s |
| Spoken stretch between pauses: mean | 1.5 s | 2.9 s |
| Spoken stretch: the longest tenth exceed | 2.4 s | 4.8 s |
| Spoken stretch: spread (standard deviation ÷ mean) | 0.40 | 0.72 |
| Median pitch | 200 Hz | 113 Hz |
| Pitch range, 5th to 95th percentile | 10.4 semitones | 15.2 semitones |
| How much the pitch level moves from phrase to phrase | 1.2 semitones | 2.3 semitones |
| Phrases ending more than 2 semitones lower than they start | 77% | 55% |
| Phrases that rise | 3% | 10% |
| Melody alike from phrase to phrase (average correlation) | 0.35 | 0.11 |
| Music under the voice | 6 to 10 dB | about 27 dB |

Three things to note. Over stretches of 20 seconds the two voices are about equally steady, so the film's "even pace" is not a matter of words a minute: the sameness is in the single phrase and the single pause. These numbers describe rhythm and melody, and cannot say whether a voice is pleasant or warm. And the reference narrator is explaining in his own words, which no read script fully matches.

### How to get there with the voice the project owner chose

I checked the current ElevenLabs documentation on 1 January 2027 ([best practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices), [speech with timing](https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps)).

1. **Rewrite for the ear before recording.** Join the staccato runs into spoken sentences and keep the very short sentence for punch lines. Two examples:
   - 2:05 to 2:17, now: "That's why their times fit in one triangle. The slant is the light's path for Ben. The upright is the same light's path for Ada. Three out of five. Sixty percent." Possible: "So both of their times sit in this one triangle: the slant is how far the light went for Ben, and the upright is how far that same light went for Ada. Three against five. Her clock runs at sixty percent of his."
   - 8:40 to 8:54, now six sentences of two to ten words. Possible: "But on this map everything moves the other way. Now it's Ben's clock that runs into the flash, so his is the one that started early: three point two years ahead, not behind. (pause) So at this very moment her new map puts Ben at five plus three point two: eight point two. (slow swing, in silence) One point eight a moment ago. Eight point two now. Her 'now' on Earth has jumped six point four years."
2. **Record by paragraph, not by sentence.** One thought of two to five sentences for each request, with the neighbouring text passed as `previous_text` and `next_text`, and the same model and settings throughout. That is what lets the melody carry across sentences.
3. **Do not build thinking pauses with break tags.** The documentation says break tags are limited to 3 s, are not supported by the two newest models (v3 and v4), and make the output unstable when there are many. Put every pause of a second or more on the timeline, between clips. Let punctuation make the short ones.
4. **Write numbers as words** ("one point eight", "two thirds") and show the same form on screen.
5. **Ask for timings with the audio.** The "with-timestamps" call returns the time of every character. Drive each reveal from those times (finding 6), and rebuild the cue file from them so cuts never fall inside a line.
6. **Record two or three takes of the fifteen or so key lines** and choose by ear. This needs a listener.
7. **Measure the new narration before picture lock**, with the same code (see "Tools" below). My suggested targets, set between the two voices and nearer the reference: spoken stretches averaging 2.5 s or more with a spread of 0.6 or more; fewer than 65% falling endings; melody likeness under 0.2; pitch range of 13 semitones or more; no single pause length making up more than a tenth of the pauses; and 35 to 45 pauses of 2 to 4 s at the places named in the pace table.

## What works and should be kept

- The hook: two cakes, ten candles and six, "Nobody miscounted. No clock was broken."
- The honesty about seeing and working out: "after allowing for the light's travel time" (2:35), "worked out, not seen" (4:55), and the telescope scene with its "jumps / no jump" contrast (9:03 to 9:22).
- "But the turn didn't damage her clock. It put a corner in her path." and the force-meter picture (4:02 to 4:11).
- Setting two clocks with a flash from the midpoint (6:26 to 7:10). The animation is exact in both maps.
- "The clock is right beside her, in the same place at the same moment. So there's nothing to argue about." (8:06).
- The 6.4-year wedge with the headline "Ben didn't jump 6.4 years. Her "now" did." (8:51 to 9:02).
- The question "How can the same picture mean one point eight on one map, and eight point two on the other?" and "Nothing here beats light. They're just heading opposite ways." (9:22 to 9:51).
- The two sums side by side, 1.8 + 6.4 + 1.8 and 1 + 0 + 9 (10:47), and "we never had to assume it".
- The roads and the odometer, and the idea of morphing Ada's path to show a family of trips.
- The 1971 table with its error bars and the hedge "speed and gravity together", and the label "schematic, slowed down enormously" on the CERN ring.
- The struck-out single clock and the many clocks (11:50 to 11:56), and "Welcome home, little sister."
- Picture and voice are closely in step almost everywhere. The cases in finding 6 stand out because the rest is so exact.
- Every animation I measured is quantitatively right apart from the flash speeds in finding 11: the 0.8 slopes, the 3-4-5 geometry, the flash arrival years, the counters, the 78 and 60 on the odometers.

## Tools

The scripts I used are in [fable-xhigh-tools](fable-xhigh-tools), with a short README: the every-frame contact sheets, the frame-by-frame comparison, the pause and pace table, and the voice analyzer. The film's thread can run the voice analyzer on the new narration and compare with the two columns above.

## Sources for the physics checks

- J. C. Hafele and R. E. Keating, "Around-the-World Atomic Clocks: Observed Relativistic Time Gains", Science 177, 168 (1972): eastward −59 ± 10 ns against −40 ± 23 ns predicted; westward +273 ± 7 ns against +275 ± 21 ns.
- J. Bailey and others, "Measurements of relativistic time dilatation for positive and negative muons in a circular orbit", Nature 268, 301 (1977): lifetime stretched by a factor of 29.3, from 2.2 to about 64 millionths of a second.
- Every other number follows from 4 light-years and 80% of light speed: 5 and 3 years each way, 60%, 2.4 light-years, 97.56%, 22%, 13.67 years, the 3.2-year clock offset (0.8 × 4), 1.8 and 8.2, the 6.4-year jump, and light travel times of 1⅓ and 12 years. I worked each one out independently and all agree with the film.
