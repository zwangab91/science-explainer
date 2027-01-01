# Twin paradox film: independent review (Opus 5.6, max effort)

Film reviewed: the current cut, 12:17 long, 22,104 frames (sha256 af69cfdd…c2d6f2). 1 January 2027. I changed nothing in the film.

## The short answer

**The physics is right.** I worked out every number and diagram again by hand. One spoken sentence is wrong (7:12) and two numbers are taken on trust (4:25 and 5:32). The first four minutes and the ending are very good.

**What holds the film back is the narration and the middle.**

1. The narration sounds mechanical partly because of the script, not only the voice. It is 244 short sentences of 8 words on average. Your reference video averages 20. A better voice reading the same lines will still sound like a list.
2. The pace never changes with the difficulty. Almost every scene runs at 157 to 174 words a minute, the easiest and the hardest alike.
3. The moment the whole film builds up to, the swing of Ada's "now" from 1.8 to 8.2, lasts about one second (8:40).
4. After 4:12 the paradox is answered, and nothing pulls the viewer through the next 6 minutes 40 of maps. The question that would do it is never asked: **if Ben's clock is the slow one on Ada's maps, where do his other 6.4 years come from?**
5. The number 8.2 is used for two different things, and 1.8 for four.

| You asked about | My verdict |
|---|---|
| Scientific rigor | Strong. One sentence to correct, two numbers to justify or label as borrowed. |
| Simplicity and clarity | Very good to 4:12. From 4:13 to 10:55 there are too many numbers, names and small labels at once. |
| Narrative structure | Strong opening and ending. The middle has no driving question, and the best intuition arrives in minute 11. |
| Narration: pace | Not too fast on average. Too dense, and no room to think at the hard places. |
| Narration: naturalness | Mechanical by most measures I have: short even sentences, short even phrases, the same size of melody each time. |

**One limit to keep in mind:** I cannot hear. I measured the sound and transcribed it. Where I call something mechanical, I say what I measured.

Pictures of the main faults are in [opus-max-evidence.jpg](opus-max-evidence.jpg).

---

## A. Fix these first

### 1. The script makes the voice sound mechanical (whole film)

I measured the film and your reference (3Blue1Brown) in the same way.

| | This film | Your reference |
|---|---|---|
| Words per minute, overall | 163 | 193 |
| Words per minute while speaking, pauses left out | about 240 | about 240 |
| Average sentence | 8 words; a third have 5 or fewer | 20 words; 4% have 5 or fewer |
| Speech between two pauses, typical | 1.2 s | 1.7 s |
| Pauses longer than 0.8 s | 6 a minute | 2 a minute |
| Spoken numbers | 13 a minute; 17 to 23 from 7:00 to 11:00 | 7 a minute |
| Size of the melody in a phrase, middle half | 5.6 to 8.2 semitones | 4.4 to 9.6 semitones |
| Spread of pitch from phrase to phrase | 1.8 to 2.4 semitones | 3.1 to 3.7 semitones |

What this means:

- The film is slower than your reference and still feels faster, because it says twice as many numbers and never lingers on one.
- The voice rushes a short line, stops, and rushes the next one. I believe that stop and start is most of what you hear as robotic.
- The reference has few long pauses. It sounds human because a thought runs on for a whole sentence and the melody keeps changing. So slowing the whole track, or adding the same silence after every line, would make this film more mechanical, not less.
- Loudness is equally even in both, so that is not the cause.
- Pronunciation is mostly fine. A speech recognizer followed almost every line. It slipped on "Ada" (heard twice as "Aida", 4:14 and 9:03), "by Ada's clock" (heard as "8 o'clock", 7:56) and "he's still one" (heard as "he still won", 9:20).

**Fix**

- Rewrite for the ear before recording. Join lines with because, so, but, which means. Keep very short lines for punches only ("The turn."). Aim for 14 to 18 words on average. Examples are in section D.
- Record whole scenes in one take, never line by line.
- Mark the one word that carries each sentence. Let questions sound like questions.
- Add the long holds as silence in the edit. ElevenLabs says that its newest models (v3 and v4) do not support break tags, and that narrative-style writing shapes the pacing ([their guide](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices)).
- Test the new voice on the hardest minute (6:46 to 7:41), not on the opening. If it sounds natural there, the rest will be easy.

### 2. The pace does not follow the difficulty (whole film)

- 18 of the 21 scenes run at 157 to 174 words a minute.
- The light clock, on which everything rests, is the fastest explanation in the film (0:40, 180 words a minute, no pause longer than half a second).
- The hardest idea, two clocks that start at different times, runs at 170 (6:47). That is faster than the opening.
- Counting the flashes takes 26 sentences in 69 seconds, and no pause inside it is longer than 0.6 s (2:53 to 4:02).
- "So what broke the tie?" is the question of the first half. The answer, "The turn", comes 0.35 s later (4:04).
- Sums are treated the same way: "Two point four, divided by one point eight" is followed by the answer after 0.35 s (9:57).

**Fix:** set the pace scene by scene with the table in section C, and hold at the places listed there. Research points the same way: [breaks in an animation help newcomers, partly by giving them time to think](https://cris.maastrichtuniversity.nl/en/publications/explaining-the-segmentation-effect-in-learning-from-animations-th/), while in a large study of online courses [viewers mostly stayed longer with faster speakers](https://www.cs.rochester.edu/hci/pubs/pdfs/edX-MOOC-video-production-and-engagement_LAS-2014.pdf).

### 3. The climax is over in one second (8:24 to 9:02)

- The white "now" line swings from 1.8 to 8.2 between 8:40.3 and 8:41.4. This is the picture you asked for, and a viewer who is looking at the other chart misses it.
- 8.2 is already on screen about six seconds before the voice works it out, so the sum has no suspense.
- During that same second, a second small animation and several captions fade in on the right.
- At 8:53 there are 28 separate pieces of text on screen, two charts and the small animation.
- Then the picture hardly moves for 21 seconds.

**Fix:** one chart, large, in the middle. Build it in this order:

1. The line stops at Ben 1.8. Hold 1.5 s.
2. Ada turns. Her clock and the star's clock stay at 3 and 5.
3. The voice says the gap flips, and works out 5 + 3.2 = 8.2.
4. Only now the line swings, slowly, 4 to 5 s, with no words. Ben's counter runs with it.
5. The wedge fills in: 6.4 years. Then the heading "Ben didn't jump 6.4 years. Her 'now' did.", which is the best line in the film.

Move the second chart ("Ada's own map") and the small flash animation to a separate beat, or drop them here.

### 4. The second half has no question (4:13 to 10:55)

At 4:12 the film has answered its own question. What follows is more than half of the running time, introduced only by "What would Ada draw?". A newcomer does not know why they need two more maps.

The missing question is the real paradox for Ada, and an attentive viewer will think of it:

> On Ada's maps, Ben's clock is the slow one. Three years out gives him 1.8. Three years home gives him 1.8 more. That makes 3.6. So how can he be ten? Where are the other 6.4 years?

The film already has the perfect answer at 8:51 ("A jump of six point four years"), worked out from speed times distance and not backwards from ten. The viewer was just never told to wait for it.

**Fix**

- Ask this right after the turn. Then Map 2 is the first way to find the missing years (on that map the trip home takes 13.7 years, not 3), and the switch of maps is the second (they sit in the change of "now").
- At 8:56 say it: "There are the missing six point four years." At 10:48 the sum 1.8 + 6.4 + 1.8 = 10 closes the case.
- Move the two roads and the detour picture (11:03 to 11:22) forward, to directly after "It put a corner in her path". It is the idea a viewer will repeat to a friend, and now it comes after six minutes of sums. The ending still echoes it ("Ada took a detour through space").

Suggested order: hook, trip, light clock, motion is relative, counting flashes, the turn, **two roads and detour**, **the missing 6.4 years**, Map 2, switching maps, telescope, one picture two maps, flies home, planes and muons, tell a friend.

### 5. One number, several meanings (5:03 to 10:47)

- **8.2** at 5:53 is how many years Ben *gains* during the chase. At 8:49 it is what his clock *reads* after the turn. The film never says so.
- It is worse in the picture. At 5:55 his large counter passes 8.2 on its way to 10 exactly while the voice says "Ben ages eight point two".
- **1.8** is Ben's age at the turn (4:46), a closing speed (7:20, 9:48), what the star's clock gains (8:02), and Ben's ageing on the way home (10:41).
- **0.8** is the speed and also how much Ben ages while his light travels (10:00).

**Fix:** on Map 2 say "that takes him from one point eight to ten" and keep +8.2 on screen only. Never speak the closing speeds 1.8 and 0.2. Say "they rush together" and "it gains on him slowly", and leave the sums on screen. Stop the big counters while a sum is being read.

---

## B. Important

### 6. One sentence is wrong (7:12)

"From the middle, the light has one point two light years to go, each way." On Ada's map the light travels 0.67 light years to the star's clock and 6 to Ben's. 1.2 is only the distance at the start. Taken literally, the sentence says that both clocks start together, which is the very idea this scene is meant to correct.
**Fix:** "Each clock starts out one point two light years from the flash." The caption "1.2 each way" needs the same change, and the picture should show the flash at the start, not the finished clocks at 0 and 3.2.

### 7. Two numbers are taken on trust (4:25 and 5:32)

- **"Moving distances shrink to sixty percent" (4:25)** is announced, then used. The film can derive it from what it has already shown. When the star arrives, Ada's clock reads 3, and every map agrees because the two are side by side. The star comes at 80% of light speed. So it started 0.8 × 3 = 2.4 light years away, which is 60% of 4.
- **"The rule gives ninety seven point six percent" (5:32)** does not say whose rule or why. Deriving it would take too long. Say openly that it is borrowed: "Einstein's rule for adding speeds gives…", with a note "borrowed here, not derived".
- Smaller: "it always works" (7:43) is a promise without a reason. It is true for any speed v and distance L: on her map the clocks are L/γ apart, the head start is γvL, and a clock ticking at 1/γ then shows vL. Put that line in the description, or drop the phrase.

### 8. Good answers appear only in small grey text

- **2:04 to 2:18:** "Ada's heartbeat and every clock aboard keep step with this one. If they didn't, she could tell that she was moving." This is the first thing a newcomer asks (why would her *body* slow down?), and it is never spoken. Say it.
- **1:38 to 1:49:** a 31-word caption about two poles has to be read in ten seconds while the voice says something else.
- **7:30:** "The flash is 6 years early here, 2 on Ben's map. Both are right: each map keeps its own time." Never spoken.
- **8:52:** "Instant turn. A gentler one would sweep through those years gradually." This answers the objection that nobody can turn in an instant. Say it after the swing.

**Fix:** speak the first and the last. Show the other two when the voice is silent.

### 9. Too many numbers in the third derivation (9:22 to 10:36)

The opening question is excellent ("How can the same picture mean one point eight on one map, and eight point two on the other?"). Then 26 numbers are spoken in 75 seconds. By now 1.8 and 8.2 have been found twice.
**Fix:** keep every sum on screen and speak only the cause and the result (section D, example 5). That leaves about 10 spoken numbers instead of 26 and saves about 10 seconds, even with the pauses. Draw the gap between Ben and his light as a growing bracket that reaches 2.4 as the light reaches Ada. That link is now missing in the voice.

### 10. Map names, and a false start (6:06 to 6:31)

- "Map 3: always with Ada" is announced at 6:07. Then the film goes back to Ben's map, then to "Ada's outbound map (the same as Map 2)". Map 3 appears at 8:25.
- The same map is called Map 2, outbound map and Ada's own map.
- The film waits seven seconds on an almost empty card here, while it hurries at hard places.

**Fix:** name maps by owner and direction: **Ben's map, Ada's map going out, Ada's map coming home.** Use nothing else. Cut the card, and cut "We didn't work that out. It's simply the trip we chose at the start", which sounds like a reply to a reviewer.

### 11. The best intuition flashes by, and contradicts its heading (11:19 to 11:22.5)

The detour shrinks to nothing and then grows, all in 3.5 s. "Bigger detour, less time" appears while the detour is getting *smaller* and Ada's clock runs *up* from 6 to 10.
**Fix:** 8 to 10 seconds. Start with the straight line at 10, then pull the detour out slowly: 9, 8, 6, 2.

### 12. Screen time contradicts the numbers

- **6:53 to 7:04:** the clocks and the light go about four times faster at the end of the shot than at the start, in a scene about light having one fixed speed.
- **7:17 to 7:29:** the 0.67-year race and the 6-year race both take about four seconds, at different scales. They look equal.
- **9:41 to 10:17:** the 1.33-year trip takes about 11 seconds, and the 12-year trip about 7.

**Fix:** one scale and one time rate inside each comparison. The long wait for the light to catch Ben's clock is the argument, so let the viewer wait for it.

### 13. Render faults

| Time | What is visible | Fix |
|---|---|---|
| 12:07.3 to 12:10.0 | Ada's shoulder (the left one as we see it) flickers between orange and a dark mesh, during "Welcome home, little sister". 48 of 82 frames. | It looks as if her portrait and Ben's lie at the same depth where they overlap. Move one slightly forward. |
| 11:40.40 (frame 21,012) | One odd frame in the muon ring: blue light floods the floor, the orange glow vanishes. | Render that frame again. |
| 0:00 to 0:03, 0:22 to 0:39, 2:26 to 2:29.6, 11:22.9 to 11:38.9 | A bright line, 1 to 2 pixels high, along the top edge of these space scenes. | Redraw or crop the top two rows. |
| 3:10.6 to 3:12, 3:26 to 3:27.4 | "on Ben's map" is printed over "Faces age a little faster than real ones." | Move one caption. |
| 8:40.5 to 8:40.7 | "Ben 3.1" runs over "3.2"; "star's clock: 5" runs over "1.8". | Solved by finding 3. |
| 2:08.2, 4:46.8, 4:54.8, 4:55.2, 11:01.0 | Two captions cross-fade on the same line and are unreadable for about 0.3 s. | Fade one out before the other comes in. |
| 6:46.2, 10:37.1, 10:55.6 | Two scenes with labels dissolve into each other. | Short dip to dark. |

### 14. The part being discussed is small

- **4:19 to 5:02:** Ada's three years are drawn in the bottom fifth of the chart, 48 pixels a year, while the faint rest of the trip is already visible above. Zoom in, hide what has not happened, and zoom out at the chase.
- **7:16 to 9:02 and 9:41 to 10:36:** small drawings with much empty space around them. The smallest captions have capitals about 23 pixels high, a little over one millimetre on a phone held sideways.

### 15. Smaller points

- **1:04** "How much slower?" is answered with the length of the trip. Add a bridge: "Let's use the trip itself to find out."
- **3:02** "Across is distance. Up is time." Under three seconds for the first spacetime chart most viewers have ever seen. Give it 5 to 6 s and draw each path separately.
- **3:52.9** The rush of three birthdays lasts 1.4 s. It is a lovely moment; give it 3 to 4 s with three clear pings.
- **4:16.8** The change from Ben's map to Ada's takes 1.8 s. Give it 4 to 5 s, in silence.
- **5:03 to 5:54** The counters run on (2.9 and 3.4) above old sums that say 1.8 and 3. Dim the old sums.
- **5:49 to 5:57** Ben's counter races from 4 to 10 exactly while three sums are read out. Sums first, then the race.
- **9:20** "he's still one" was heard as "he still won". Say "he's still at year one".
- **11:31** The westbound clocks *gained* time, which looks like a contradiction. One spoken sentence helps: "Flying east adds to the Earth's spin, flying west works against it."
- **9:50** "1 years".
- **Music** comes up by about 4 dB in the long pauses. Keep it level or lower, so that a pause feels like a pause.

---

## C. Pace, scene by scene

"Now" gives words a minute, spoken numbers a minute, and the longest pause inside the scene. The suggested pace includes the pauses. It is my judgement, not a measurement, so please check it by ear.

| Scene | Now | How hard for a newcomer | Aim for | What to do |
|---|---|---|---|---|
| 0:00 Title, cakes | 131, 11, 0.5 s | Easy | Keep | 1 s after "Ada has had six." |
| 0:21 The trip | 164, 19, 0.5 s | Easy | Keep | 1.5 s after "two different amounts of time?" |
| 0:40 Light clock | 180, 3, 0.5 s | Medium, and everything rests on it | 145 | 1 s after "longer path", 1.5 s after "same speed of light" and "slower tick" |
| 1:04 Tall clock, triangle | 157, 15, 1.2 s | Hard | 140 | 2 s after "five squared, minus four squared, is three squared" |
| 2:26 Motion is relative | 162, 7, 0.5 s | Hard: this is the paradox | 145 | 1.5 s after "they're both right" and after "what breaks the tie?" |
| 2:53 Counting flashes | 163, 10, 0.6 s | Hard: first spacetime chart | 140 | Let one flash cross in silence. 1.5 s after "only one of Ben's flashes" and after "three every year" |
| 4:02 The turn | 164, 0, 0.6 s | Easy words, biggest idea | 100 | 1.5 s after the question, 1 s after "The turn.", 2.5 s after "a corner in her path" |
| 4:13 Ada's map, going out | 162, 14, 1.1 s | Hard | 135 | Silent change of map, then 1.5 s after 2.4 and after "worked out, not seen" |
| 5:02 The chase | 162, 15, 1.3 s | Hard | 135 | 1.5 s after "she isn't on that ship any more" and after each result |
| 6:07 Card, two clocks | 162, 8, 1.1 s | Easy | 170 | Cut about 10 s |
| 6:47 The same flash, Ada's map | 170, 5, 0.7 s | Hardest idea in the film | 115 | Play it once without words, then again with words |
| 7:10 Why 3.2 | 166, 18, 1.3 s | Hard | 130 | Let the light chase Ben's clock for 4 to 5 s. Closing speeds on screen only |
| 7:53 Run the trip | 159, 21, 1.2 s | Medium | 140 | One counter at a time; 1 s before each answer |
| 8:25 Her "now" | 158, 14, 1.2 s | Hardest, and the climax | 110 | Finding 3 |
| 9:03 Telescope | 174, 16, 0.8 s | Easy to medium | 160 | 2 s after "he's still one" |
| 9:22 One picture, two maps | 165, 21, 1.2 s | Hard | 140 | Speak about 10 numbers, not 26 |
| 10:37 Flies home | 157, 23, 0.9 s | Medium | 145 | 1.5 s after "Ten." |
| 10:55 Two roads, detour | 171, 13, 0.8 s | Easy, most memorable | 140 | 1.5 s after "the most time", then the slow detour |
| 11:23 Planes, muons | 158, 4, 0.4 s | Easy | Keep | |
| 11:50 Tell a friend, reunion | 105, 5, 1.1 s | Easy | Keep | 1 s between the four short lines, 2 s before "Welcome home" |

With these targets and the new lines I expect a little over 15 minutes. If that is too long, shorten 9:22 to 10:36 first, to its question and its two results. That saves about 40 seconds more.

---

## D. Sample rewrites

These show the kind of sentence I mean. They keep the film's facts and numbers.

**1. Light clock (0:51)**
> The mirrors keep moving while the light is on its way, so it can't just go up and down. It has to travel on a slant, and a slant is longer. *[1 s]* You'd think the light could hurry to make up for that. But it can't, because everyone who measures the speed of light gets the same number, Ben on Earth and Ada on her ship. *[1.5 s]* So if the path is longer and the speed is the same, then measured from Earth every tick takes longer. *[1.5 s]*

**2. The turn, and the new question (4:02)**
> So what broke the tie? *[1.5 s]* The turn. *[1 s]* Ada feels it. Ben feels nothing at all. But it isn't that the turn did something to her clock. It put a corner in her path. *[2.5 s]*
>
> *(two roads, detour)*
>
> But Ada could object. On her maps it's Ben's clock that runs slow, all the way. Three years out gives him one point eight, and three years home gives him one point eight more. That's three point six. *[1.5 s]* So how can he be ten? Where are the other six point four years? *[2 s]*

**3. Why the star is 2.4 light years away (4:23)**
> And the star comes to her, at the same eighty percent. When it arrives, her clock will say three. We know that already, and every map has to agree, because the star and her clock are side by side at that moment. *[1 s]* But in three years, at eighty percent of light speed, it can only have come two point four light years. Not four. *[1.5 s]* So on her map the whole distance has shrunk, to sixty percent.

**4. The switch (8:34)**
> Then she turns. *[1 s]* The clock beside her still says five, and nothing can change that, because it's right there. But on her new map everything moves the other way, and so the gap flips. A moment ago Ben's clock was three point two behind. Now it's three point two ahead. *[1 s]* Five, plus three point two, is eight point two. *[the line swings, 4 to 5 s, no words]* There are the missing six point four years. *[1 s]* And nothing happened to Ben. All that changed is which moment on Earth she calls now. *[2.5 s]*

**5. One picture, two maps (9:38)**
> On her map going out, Ben is moving away from his own light. They separate fast, so the light hasn't been travelling for long, about a year and a third. Ben has aged only a little since then, and that makes him one point eight. *[1.5 s]* On her map coming home, Ben follows right behind his own light. It pulls ahead of him so slowly that it must have been travelling for twelve years. In that time he has aged a lot, and that makes him eight point two. *[1.5 s]* Same light, same picture. The two maps only disagree about how long it was on its way. And Ada's own clock never counted those twelve years. They belong to a map she has only just joined. *[2 s]*

---

## E. Physics check

Everything here was worked out again from speed 0.8 and distance 4, without using the film's results.

| In the film | My result | |
|---|---|---|
| 4 ÷ 0.8 = 5 years; clock height √(25 − 16) = 3; 60% | The same | Right |
| Flashes: 1 in three years going out, three a year coming home; Ben gets slow ones to year 9, then a rush | Doppler factors 1/3 and 3, arrivals at years 3, 6, 9, then 9⅓, 9⅔, 10 | Right |
| Ada's map going out: 2.4 light years, 3 years, Ben 1.8 | The same | Right, but see finding 7 |
| 97.6%, 22%, 13.7 years, +8.2, +3 | 40/41, 9/41, 13.67, 8.2, 3 | Right, but the rule is borrowed |
| The flash: 0.67 and 6 years, head start 5.33, × 0.6 = 3.2 = 0.8 × 4 | The same, and true for any speed and distance | Right |
| "1.2 light years to go, each way" | The light travels 0.67 and 6 | **Wrong wording** |
| After the turn: 5 + 3.2 = 8.2, jump 6.4 | The same. On the way home Ben's clock is the rear one, so it is ahead | Right |
| Telescope: 1.33 years gives 1.8; 12 years gives 8.2 | The same | Right |
| 1.8 + 6.4 + 1.8 = 10 and 1 + 0 + 9 = 10 | The same | Right |
| Planes: −59 ± 10 and +273 ± 7, predicted −40 ± 23 and +275 ± 21 | [Same values here](https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html) | Right |
| Muons "nearly thirty times longer", 64 millionths of a second | [Factor 29.33; 64.4 and 64.4](https://ebusca.uv.mx/Record/cern-878581/Details) | Right |

The charts are drawn to scale. Seen and worked out are kept apart throughout.

---

## F. Keep these

- The opening with the two cakes. The problem is clear in 20 seconds.
- Counting flashes, and "both of them agree". It settles who is younger without any formula.
- "Worked out, not seen" and the telescope scene (9:03). It is the clearest scene in the second half: one picture, one idea, large.
- "Ben didn't jump 6.4 years. Her 'now' did."
- The places where the picture stands still while the totals are added up (3:55, 5:57, 10:48).
- The honest notes about what is simplified.
- "Same goodbye. Same reunion. Ten years for him. Six years for her."
- All three maps. Nothing you asked for needs to go.

---

## G. What I looked at, and how

- **Every frame was looked at, in order, with none skipped:** frames 0 to 383 at 320 × 180 pixels each, and frames 384 to 22,103 at 240 × 135 pixels each, on sheets of 48 or 80 consecutive frames.
- Before that, I looked at one frame every two seconds at 640 × 360 (369 frames), to read the captions. At 240 × 135 the smallest captions cannot be read, so a caption that was up for less than two seconds may have been seen but not read.
- About 100 frames at the flagged moments were pulled at full size (1920 × 1080) and checked whole, cropped or reduced.
- A program also compared every frame with its neighbours. That is how the single odd frame at 11:40 was confirmed.
- **No part of the picture was left out. The sound was not heard.** The whole track was measured (pauses, level, pitch) and transcribed with a speech recognizer, then compared with the subtitles.
- The reference video: YouTube's captions for the whole video (their full stops are automatic, so its sentence length is approximate), and the sound of its first seven minutes, measured with the same program. Music under a voice disturbs such measurements a little, so small differences mean nothing. The ones I rely on came out the same in the first and second half of each recording.
- The two sources for the plane and muon figures are secondary pages that quote the original papers. I did not open the 1972 and 1977 papers themselves.
- I did not read the other reviewers' reports, the earlier fact-check, or any earlier verdict on this film. From the project's notes I used only your own requests.
