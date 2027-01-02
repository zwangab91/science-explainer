# Fact-check: Twin Paradox

**Film:** `twin-paradox/twin-paradox.mp4` (11:33, the current cut). Checked 1 January 2027 by a fresh Claude that did not make the film. A new cut that is meant to replace it (11:44) passed its recheck on 2 January 2027 and comes first below, followed by the first check of that cut. Two trial cuts from before it (12:49 and 12:09) follow. The checks of the earlier 11:08, 12:17, 11:31, 10:01, 4:59 and 4:30 cuts are kept below. Their timestamps belong to those cuts.

# New cut as one film (11:44), corrected, 2 January 2027

**Film:** `twin-paradox/next-cut/one-film/twin-paradox-11m44s.mp4`, the corrected version. Rechecked by the same Claude that checked the first version (next section) and did not make the film.

## Verdict

**Passed. This cut can replace the published 11:33 film.** All the faults found in the first version are fixed, nothing else moved, and I found no new error. The physics, the words and the numbers are as they were: right.

## The light, measured in the finished film

I followed the flash frame by frame. The numbers are pixels a second along its path, at 1920 wide.

| Scene | One twin | The other twin | Ratio |
|---|---|---|---|
| 1:43, two clocks, first run | Ben's clock 131.6 | Ada's clock 131.5 | 0.999 |
| 1:54, two clocks, five against three | Ben's clock 258.9 | Ada's clock 258.9 | 1.000 |
| 3:24 and 3:41, the ball and the light | on her ship 121.2 | for Ben 121.1 | 0.999 |

Before, the last two ratios were 1.07 and 1.055. The faster ball (3:56) and the heart (4:01) are deliberately played faster, and a caption says so now in both places. The light moves at one steady speed there too, with the right slant: four across for every three up. The other scenes with light have not changed since the first check, where they were right.

## The other changes

| Time | Change | In the film |
|---|---|---|
| 1:54 to 2:01 | "5 against 3" stays longer | Done. Both counts stand from 1:59.4 to 2:00.9, and the voice says "three" just as they appear. |
| 3:56 | The caption says "Played faster." | Done, and it fits on the screen. |
| 9:47 and 10:03 | No captions on top of each other | Done at both places. The old one is gone before the new one comes. |
| 8:20 | "3 years × 60% = 1.8" moved | Done. It no longer reads as one line with "1.8". |
| 10:52 | The number is hidden during the gentler turn | Done. The line still sweeps steadily through the years. |
| 7:18 | "1 year" | Done, for both clocks. |
| 6:57 to 7:03, 7:24, 10:47 | Key sentences slowed | Done. They ran at 211 to 229 words a minute and now run at 196, 209, 195 and 199. Speech recognition hears every word, and the numbers and words on screen still come in on time. |
| 10:18 | Ada slides across the picture | Left as it is. That is fine: the ruler moves with her, and a caption says that the picture follows the clocks. |

Of the 51 "Fixed" rows of `review-checklist.md`, 50 hold now. The one on captions that fade over each other holds with five short exceptions, listed below.

## Did anything else move?

No. I compared all 21,134 frames and the whole soundtrack with the first version.

- **Pictures:** they differ only at the places above. In a few other frames between 8:38 and 10:40, a moving line or number is a fraction of a frame earlier or later.
- **Sound:** new only at the slowed sentences and the ticks at 1:54. Loudness is the same (−14.3 LUFS, peaks at −1.4 dBFS).
- **Restarts:** I looked at every frame around 2:01, 3:41, 3:55 and 4:01. They fade cleanly, without a flicker. A program found no flash or foreign frame anywhere in the film.
- **Captions:** the same words, 200 of them, none overlap, and the ones inside the film match the separate file.

## Trifles, no reason to render again

- In five places the old words are still fading while new ones appear over them, each for less than half a second: 1:54.1 ("a slower tick" and "0 ticks"), 3:07.2 (the question and the plates), 4:38.5 ("4 light-years, in 3 years?" and Ada's map), 4:50.4 ("the star comes to her" and "only 2.4 light-years") and 10:52.1 ("her now" and "6.4 years"). Only the one at 1:54 is new. I missed the other four in the first check.
- At 1:54 to 2:01, Ada's ticks 1 and 3 are written on her path but tick 2 is not. The counter below shows all three.

# First check of the 11:44 cut, 2 January 2027

The faults listed here are fixed in the corrected version above. The checks of the argument, the numbers and the sources still apply.

**Film:** `twin-paradox/next-cut/one-film/twin-paradox-11m44s.mp4`. It is meant to replace the published 11:33 film and to stand alone, without The Numbers. Checked by a fresh Claude that did not make the film.

## Verdict

**The physics is right, and the film stands alone. It should not replace the published film yet, because one fault is left in the pictures: in two scenes the light for Ben is still drawn faster than the light for Ada.** That is the one thing the film says can't happen. The fix is two small numbers in the drawing code, and nothing needs recording again. I would fix points 2 and 3 in the same render. After that, only 1:43 to 2:01, 3:04 to 4:10 and the changed captions need another look.

I found no wrong statement in the voice, the captions or the numbers.

## To fix first

| # | Time | What is shown | Why it is wrong | Suggested fix |
|---|---|---|---|---|
| 1a | 1:43 to 2:01, five ticks against three | At 1920 wide, the light in Ben's clock moves 278 pixels a second and the light in Ada's clock 298. That is 7% faster, under the caption "the same speed of light". | The equal speed of light is the fact the scene rests on, and the film states it at 1:10. The cause is the same as in the 12:49 cut. The sideways step is 4/3 of the distance between the plates, but the light turns 14 pixels before each plate, so it climbs less than that distance. | In `main.js`, the clock scene, make the sideways step 4/3 of the height the light travels: `(h-28)*4/3` = 349 instead of `h*4/3` = 387. |
| 1b | 3:41 to 4:10, the ball and the light for Ben (also the faster ball and the heart) | The light moves 121 pixels a second on Ada's ship and 128 for Ben: 5.5% faster. | The same cause. The slanted path is 1.76 times the upright one, and it should be 1.67. | In `ballRace`, `4/3*(H-20)` = 313 instead of `4/3*H` = 340. |

Everywhere else the light is drawn at one speed: the ship at 1:33, the steps of the triangle at 2:07 and 2:55, and both scenes with two clocks, where Ada's 0.8 of light speed is right too.

## Worth fixing in the same render

| # | Time | What happens | Suggested change |
|---|---|---|---|
| 2 | 2:00.7 | The counts reach 5 and 3, the result of the whole scene, and 0.2 seconds later the scene starts to fade. | Finish the run a little earlier, or hold the last picture for about 1.5 seconds. |
| 3 | 9:47.4 and 10:02.8 to 10:03.1 | Two captions fade over each other. At 9:47 "behind" lies under "5 − 1.8 = 3.2 behind". At 10:03 the heading of the way out lies under the heading of the way home, and "1.8" under "?". Each lasts a fraction of a second. | Fade the old one out before the new one comes in. |

## Optional

| # | Time | What happens | Suggested change |
|---|---|---|---|
| 4 | 10:52 to 10:58, the gentler turn | The voice says "those same years", just after 1.8 to 8.2. The number on screen runs from 1.5 to 8.5. That is right for the turn drawn here, which starts earlier and lasts 1.8 years on Ben's map, but it looks like a contradiction. Her path also turns a little before the star. | Hide the number during the sweep. |
| 5 | 8:20 to 8:25 | "1.8" and "3 years × 60% = 1.8" stand so close that they read as one line: "1.8 3 years × 60% = 1.8". | Move the sum a little to the right. |
| 6 | 6:57 to 7:03, 7:24, 10:47 | Four key sentences still run above 200 words a minute: "But the turn didn't do anything to her clock" (216), "What it did was put a corner in her path" (229), "Through space and time, it's the straight path that takes the most time" (211), "All that changed is which moment on Earth she calls now" (213). | Slow these four, if the sound is touched again. |
| 7 | 10:18 to 10:23 | Ada slides left across the picture under the heading "she stands still", because the picture follows the clocks. The ruler moves with her, and a small caption says so, so it is correct. | Keep her fixed, as on the way out, if there is room. |
| 8 | 7:18 | The counter shows "1 years" for a moment. | "1 year". |

## The ball and the light (3:04 to 4:10)

This is Feynman's own argument (Lectures I, section 16-3, Fig. 16-1), and the credit on screen is right. A particle bounces inside the light clock at a fraction of light speed. Its clicks coincide with every second, third or later click of the light. A coincidence is a coincidence for everyone, so the particle has to slow down in the same ratio as the light.

| Step in the film | Check |
|---|---|
| On her ship the light goes there and back twice while the ball goes once. They meet at the middle plate. | Right for a ball at half the speed of light. |
| "So it has to happen for Ben, too." | Right. Two things that meet at one place and one moment meet for everyone. |
| For Ben each trip of the light is longer, so each trip of the ball is longer too. | Right. The light keeps its speed, the ship takes 0.8 of it, and 0.6 is left for the way up and down. Each trip takes 5/3 as long. |
| "For Ben, the ball goes up and down at 60% of the speed Ada measures." | Right. The words "up and down" matter: as a whole the ball moves faster for Ben (0.85 of light speed), because the ship carries it along. |
| "Pick another speed for the ball, and only the counts change." The faster ball makes two trips while the light makes three. | Right. This ball moves at 2/3 of light speed. The times are 6 for Ada and 10 for Ben, so the ratio is 3 to 5 again. |
| "Any speed works. If the counts don't fit exactly, they fit as closely as you like." | Right. Each return of the ball to the middle plate falls between two returns of the light to the same place. The order of events at one place is the same for everyone. So the count is never off by more than one trip of the light. After 10 trips the ratio is known to lie between 1.59 and 1.70, after 1,000 trips between 1.6663 and 1.6674, and it closes in on 5/3. |
| "Everything on her ship runs slow together, and so she doesn't notice anything at all." | Right, and it comes as the result. |

**Is it circular?** No. It uses three things that the film has already given: light has the same speed for everyone (1:10), the height is the same for both (2:28, the poles), and a meeting is a fact. The slow ball comes out at the end.

## Ada's shorter distance (from 4:30)

Right. The star comes to her at 0.8 of light speed for 3 years, and 0.8 × 3 = 2.4 light-years. That is 60% of 4. So she never beats light: on her own map light would need 2.4 years for that distance, and she needs 3. The caption at 4:57 says that lengths along the motion shrink and that her ship does too on Ben's map. This also explains the squashed ship at 1:34.

## The two clocks on Ada's maps (8:45 to 10:25)

I calculated every event on both maps with the Lorentz transformation and compared it with the film. The unit is years.

| On Ada's map | Going out | Coming home |
|---|---|---|
| The two clocks are apart | 2.4 light-years | 2.4 light-years |
| The flash from the middle reaches the first clock after | 0.67 (the star's) | 0.67 (Ben's) |
| and the second clock after | 6 (Ben's) | 6 (the star's) |
| At the turn, the star's clock reads | 5 | 5 |
| At that same moment on her map, Ben's clock reads | 1.8 | 8.2 |
| Difference | 3.2 behind | 3.2 ahead |

All of this is right in the film. The light, the clocks and Ada run on one scale of time. That one flash starts both clocks fairly is Einstein's and Feynman's own way of setting two clocks (Lectures I, section 15-6). "They never agreed on which moments happen at the same time" is the right reason why both twins can call the other one's clock slow.

## The gentler turn (from 10:50)

Right. I calculated her "now" on Earth for a rounded turn with the same speed before and after it. It moves forward all the time and never jumps. For the turn drawn here it sweeps from 1.48 to 8.52, and the film shows 1.5 and 8.5. A sharper turn gives 1.8 and 8.2. See point 4 for the number on screen.

## Other numbers

| Shown or said | Check |
|---|---|
| 10 years for Ben, 6 for Ada | Right: 8 light-years at 0.8, and 60% of it. |
| 3 ÷ 5 = 60% from the triangle with sides 3, 4 and 5 | Right. |
| Ada sees 1 slow flash and 9 fast ones, Ben sees 3 and 3 | Right. Ada gets Ben's first flash at her year 3, and the other nine on the way home. Ben gets Ada's at his years 3, 6, 9, 9⅓, 9⅔ and 10. |
| 1.8 + 6.4 + 1.8 = 10 | Right. |
| Muons: 2.2 and 64 millionths of a second, "nearly thirty times longer" | Right, 29.3. |
| "about a billion billion times harder than gravity pulls us" | Right. I get 1.1 × 10¹⁸ for a ring of 7 metres radius, and the literature gives 10¹⁸. |
| "Their speed alone accounts for the longer life, to within 0.2%" | Right. Measured and expected lifetimes differ by 0.14% and 0.02%. |

## Do the "Fixed" rows hold?

I checked all 51 rows of `review-checklist.md` in the finished film. 47 hold. These four don't, or only partly:

| Row | In the film |
|---|---|
| "Ben's light in the race drawn 9% too fast": redrawn at the same speed for both twins | **Does not hold.** It is 5.5% too fast now, and 7% in the clock scene (point 1). |
| "The two light clocks restart six times": two long runs, and in the second "you count five ticks against three" | **Partly.** There are two long runs, and the ticks can be counted. But the final 5 and 3 pass in 0.2 seconds (point 2). |
| "Captions fade in over each other": redrawn | **Mostly.** Two short places are left (point 3). |
| "Key sentences are the fastest": now at about 200 words a minute | **Mostly.** Four run at 211 to 229 (point 6). The ball scene does run at 151, as the checklist says. |

Ben's ten candles can all be counted at 11:33. The two on the far left stand almost behind each other.

## Does it stand alone?

Yes. Every number in the film (5, 3, 60%, 10, 6, 2.4, 1.8, 3.2, 8.2 and 6.4) gets its reason in the film, before or as it appears. The two facts from experiment are stated at 0:57, before they are used. The puzzle is asked at 0:44 and answered at 6:53 ("Coasting is relative. Turning is not."). Nothing points to The Numbers any more.

## Pictures, sound and captions

- **Pictures:** I looked at stills from the whole film, one every 1.5 seconds, and at every frame or every second frame around the restarts and the fades named above. A program compared all 21,134 frames. There is no flicker, no single bright frame and no leftover from another scene. The long still moments are deliberate pauses.
- **Clocks:** they run until the star reaches Ada, and then hold at the moment the voice talks about.
- **Sound:** speech recognition of the finished film gives the script back. Loudness is −14.3 LUFS, with peaks at −1.3 dBFS. I can't judge tone or pronunciation by ear.
- **Pace:** 1,722 words, about 147 a minute over the whole film.
- **Captions:** 200, none overlap, and the ones inside the film match the separate file.

## Simplifications that are fine

- The turn is instant until 10:50, and then the gentler one is shown.
- At 80% of light speed the faces would change colour and the picture would be distorted. The film shows only how fast they age.
- The muons turn all the time and not once. The point holds: a clock that leaves and comes back.
- Earth's own motion and gravity are left out. They change the result far less than a year.

## Sources

- R. P. Feynman, *The Feynman Lectures on Physics*, volume I, [sections 15-4 and 15-6](https://www.feynmanlectures.caltech.edu/I_15.html), and [sections 16-2 and 16-3 with Fig. 16-1](https://www.feynmanlectures.caltech.edu/I_16.html).
- A. Einstein, "On the Electrodynamics of Moving Bodies", 1905.
- J. Bailey and others, "Measurements of relativistic time dilatation for positive and negative muons in a circular orbit", *Nature* 268, 301 (1977). I could not open the paper itself. The lifetimes come from a [later paper that quotes it](https://arxiv.org/pdf/1807.07188), and the 10¹⁸ from [Wikipedia](https://en.wikipedia.org/wiki/Experimental_testing_of_time_dilation) and my own calculation.

# Earlier trial cut with the ball and the flash of light (12:49), 2 January 2027

This cut was replaced by the 11:44 cut above.

**Film:** `twin-paradox/next-cut/with-mechanical-clock/twin-paradox-12m49s.mp4`. It is the 11:33 film with one new scene, 3:18 to 4:35. A ball races a flash of light between two plates, to show why a clock that isn't made of light runs slow too.

## Verdict

**The argument is right and complete, and it is not circular. The cut is not ready yet, because of three small faults in and just before the scene.** They are a flicker, one sentence that still gives the old argument, and light drawn at two speeds. The rest of the film is unchanged. Once these are fixed, only 3:10 to 4:35 and the sound need another look.

## To fix first

| # | Time | What is said or shown | Why it is a problem | Suggested fix |
|---|---|---|---|---|
| 1 | 3:58.5 to 3:58.6 | Four frames before the second race starts, the ball and the light light up again at their old places on Ada's side. Then they vanish and fade in at the bottom. At the same moment Ben's plates and ball drop from full to almost invisible in one frame, and fade in again. | A visible flicker, at the moment the key picture begins. | Keep Ada's ball and light hidden until the new race starts, and don't fade Ben's plates in a second time. |
| 2 | 3:12 to 3:17 | "Everything on board has to keep step with it, even her heartbeat, or else she could tell that she was moving." | This is the side-by-side argument that the new scene was made to replace. It is correct, but it says that the clocks must agree without showing how. Right after it the film asks why a ball should slow down, as if nothing had been said. | State only the claim, and let the race give the reason: "And it isn't only this clock. Everything on board runs slow with it, even her heartbeat." |
| 3 | 3:59 to 4:26 | The same flash crosses Ada's picture at 121 pixels a second and Ben's at 132 (at 1920 wide). | "Light has the same speed for both" is the one fact the scene rests on. The cause: the plates are drawn 270 pixels apart, the light turns 16 pixels before each of them, but the sideways step is still 4/3 of 270. So the slanted path is 1.81 times the upright one, and it should be 1.67. | Make the sideways step 4/3 of the height the light really travels: 317 pixels instead of 360. |

## Should be better

| # | Time | What happens | Suggested change |
|---|---|---|---|
| 4 | 3:28 | "A ball has no fixed speed, so why would it go any slower for Ben?" For Ben the ball is faster as a whole (0.82 of light speed, against 0.33 for Ada), because the ship carries it along. Only its climb is slower, as the film says correctly at 4:12. | "so why would it tick any slower for Ben?" |
| 5 | 4:25.3 | The faster ball meets the light for Ben after the sentence "the answer comes out just the same" has ended, and the picture fades a second later. | Hold the scene about one second longer. |
| 6 | 3:32 to 3:38.7 | The label "a flash of light" stands beside the plates for six seconds before there is any light. | Show the label when the light starts. |
| 7 | 4:20.8 to 4:21.2 | Before the faster ball, the plates, lines and bars are all gone for 0.4 seconds, with only the titles and the 60% caption left. Then "3 to 5, just like the light clock" is back at once, four seconds before the meeting that shows it. | Keep Ada's plates on screen, as at 4:10, and bring "3 to 5" back when the ball meets the light for Ben. |

## The argument, step by step

| Step in the film | Check |
|---|---|
| The ball and the flash leave the bottom together. For Ada the light goes up, down and up, and meets the ball at the top. | Right for a ball at 1/3 of light speed: three light trips, one climb. |
| "Now, that meeting is a fact." It has to happen for Ben too. | Right. Two things that touch at one place and one moment touch for everyone. The film uses the same rule later, at the star ("Same place, same moment: every map agrees"). |
| For Ben, every light trip is slanted and takes longer. | Right. The light keeps its speed, and the ship takes 0.8 of it. So √(1 − 0.64) = 0.6 is left for the climb, and every trip takes 5/3 as long. |
| So the ball's climb takes longer too, over "the very same height". | Right. That the height is the same for both was shown before, with the two poles (2:20). |
| "For Ben, the ball climbs more slowly, at just sixty percent of the speed that Ada measures." | Right: the same height in 5/3 of the time. |
| "Take a faster ball, and it meets the light sooner, but the answer comes out just the same." | Right. At 0.6 of light speed it meets the light on its way down, at three quarters of the height, after 1.25 light trips for Ada. For Ben that takes 1.25 ÷ 0.6 = 2.08. The ratio is 3 to 5 again. |
| "You can time anything against light like this: springs, and gears, and even her own heart." | Right for anything that rides along. Each tick happens at one place on the ship, and the plates can always be set so that a flash arrives there at that moment. |

**Is anything missing?** No. The argument uses three things: light has the same speed for Ben, the height is the same for Ben, and a meeting is a meeting for everyone. All three are in the film before they are needed.

**Is it circular?** No. The slower ball comes out at the end and is never assumed. Nothing is ruled out by "otherwise she could tell that she was moving". It is a direct derivation from the speed of light, and it gives the climbing speed for Ada and for Ben. N. David Mermin derives Einstein's rule for adding speeds in the same way, from a race between a particle and a flash of light on a train, without the Lorentz transformation. The older argument is in Feynman's Lectures (section 15-4). It is valid, but it rests on a principle and does not show the ball slowing.

## Worked out separately

I calculated the meetings in two ways. First from the speed of light alone, with 0.6 left for the climb. Then with the Lorentz transformation, t = (t' + 0.8 x') ÷ 0.6 with x' = 0. I did this for six ball speeds from 0.05 to 0.999 of light speed, and for every meeting during 40 light trips, not only the first. Both ways agree, and Ben's time is always 5/3 of Ada's. The maker's own check (`check-race.py`) is correct as well.

With the slower ball, the light also passes the ball once halfway up, at 3:41.7, and the film does not mention it. That is fine, because this meeting gives the same 3 to 5.

## The bars and captions

- "Ada's time for the climb" and "Ben's time for the climb" are drawn 336 and 560 pixels long: exactly 3 to 5. Each bar has three parts, one for each light trip. They fill at one pace, and each is full when its own meeting happens.
- For the faster ball the bars are 1.25 and 2.08 units long: 3 to 5 again, and the label changes to "until they meet".
- "They meet at the top.", "They meet for Ben, too.", "For Ben, the ball climbs at 60% of the speed Ada measures." and "For Ben, all of it runs at 60%." are all right.

## Can a first-time viewer follow it?

Yes. There is one picture, no formula, and only two numbers: "3 to 5" and 60%. The passages run at 146 to 168 words a minute with pauses, slower than the light clock before them. The pauses of about two seconds come after the right sentences: after the meeting, after "every one of its trips takes longer", and after "the very same height". The answer to the question is now spoken, which was missing in the 12:09 cut. The densest part is the faster ball (see point 5).

## Movement, and the rest of the film

- **No clock freezes any more.** The ball and the light move all the time. I looked at every frame around the three restarts: those at 4:10 and 4:21 fade cleanly, and the one at 3:58 has the flicker in point 1.
- **Before the scene:** the picture is identical, pixel for pixel, up to 3:16, and the same up to the crossfade at 3:18. The narration is the same recording.
- **After the scene:** the same pictures and the same recordings, 76.2 s later. I compared every frame with the published film. Only timing below one frame, blinks, and the positions of some moving dots and clock hands differ.
- **Joins:** clean at 3:18 and at 4:35. Apart from point 1 there is no flash, no foreign scene and no cut word.
- **Sound:** the music is mixed again from the first second on, at the same level. Speech recognition hears every new line correctly.
- **Captions:** 19 new ones. All others have the same words, 76.2 s later after the scene. None overlap, and the captions inside the film match the separate file.

## Sources

- A. Einstein, "On the Electrodynamics of Moving Bodies", 1905.
- N. D. Mermin, "Relativistic addition of velocities directly from the constancy of the velocity of light", in *Boojums All the Way Through*, Cambridge University Press, 1990, pages 243 to 246: https://www.cambridge.org/core/books/abs/boojums-all-the-way-through/relativistic-addition-of-velocities-directly-from-the-constancy-of-the-velocity-of-light/CDE6CE7CEE648AE635126E48DB773904 (I could read the summary, not the whole chapter.)
- R. P. Feynman, *The Feynman Lectures on Physics*, volume I, section 15-4: https://www.feynmanlectures.caltech.edu/I_15.html

# Earlier trial cut with a mechanical clock (12:09), 2 January 2027

*The scene checked here was replaced in the 12:49 cut above. It is kept for the record.*

**Film:** `twin-paradox/next-cut/with-mechanical-clock/twin-paradox-12m09s.mp4`. It is the 11:33 film with one new scene, 3:18 to 3:55, about a clock made of springs and gears.

## Verdict

**Not ready to replace the 11:33 film yet, but close.** The argument is right, every caption is true, and the rest of the film is unchanged. Two things in the new scene should be fixed first: both clocks stand still twice, and the answer to the question is never spoken. Three smaller points can be fixed in the same pass.

## To fix first

| # | Time | What is said or shown | Why it is a problem | Suggested fix |
|---|---|---|---|---|
| 1 | 3:24.4 to 3:27.7, and 3:37.8 to 3:39.6 | Both clocks stop. The light hangs still in the light clock for 3.3 s, later for 1.9 s. Then, from one frame to the next, the light jumps to the lower mirror and the hand jumps back to 12 (from 5, later from 9). | The voice says "suppose only the light clock ran slow", and the picture shows both clocks stopped. Light that stands still also goes against the rest of the film. | Keep both clocks running all the time. Slow down only the light clock when the voice says so, and start new tick rows at that moment. If a restart is needed, fade the clocks out and in. |
| 2 | 3:45 to 3:55 | Voice: "So her two clocks have to stay together, tick for tick." Then: "We only picked the light clock because it's the easy one to work out." | The question was whether a mechanical clock breaks the argument. The answer, that it runs slow too, is only in the caption "Measured from Earth, both run at 60%", while the voice talks about something else. The film has just rejected "only the light clock ran slow", so a first-time viewer can take "stay together" to mean that neither runs slow. | One more spoken sentence after "tick for tick", for example: "So if one runs slow for Ben, the other does too." Show the caption with it. |

## Should be better

| # | Time | What happens | Suggested change |
|---|---|---|---|
| 3 | 3:45 | Caption "Steady motion can't be felt, so the two must agree." True, but "felt" is too weak for the "so": a clock could notice what a person can't feel. | "Steady motion can't be detected from inside, so the two must agree." |
| 4 | 3:38 to 3:39.6 | Caption "No experiment has ever seen this." The tick rows fade out at 3:38.0, so "this" points at two empty rows for more than half of the caption's time. | Keep the rows until the caption goes. |
| 5 | 3:18 to 3:55 | Both tick rows are labelled "its ticks". Only the colour, pale yellow or tan, says which clock is meant. | "light clock" and "springs and gears". |

Also worth a try: the question at 3:18 is spoken at 244 words a minute. Only one very short line in the opening is faster. Everything in the scene depends on this question, so it could be a tenth slower.

## The argument, step by step

| Step in the film | Check |
|---|---|
| If only the light clock slowed, the two clocks would drift apart on her ship. | Right. How many ticks each clock makes between two meetings is a count, and everyone agrees on it. |
| That would tell her that she is moving, without looking out. | Right. At rest the two agree, so a drift would show motion, and its size would give the speed. |
| "But nobody has ever managed that." | Right for steady motion in a straight line, which is what the scene is about. Turning and speeding up can be noticed from inside, and the film shows that itself at the turn (6:18, force meter). |
| "On a smooth flight, with the blinds down, everything works just as it does at home." | Right. It is Galileo's ship cabin in a modern form. |
| So the clocks stay together. | Right. This is the standard argument (Einstein's first postulate). John Norton's course at the University of Pittsburgh gives the same one: all clocks must slow, "not just light clocks". |
| "We only picked the light clock because it's the easy one to work out." | Right. |

I also worked out two mechanical clocks directly, for a ship at 80% of light speed. Both come out at 60%, without using the argument above:

- **A mass on a spring that swings sideways to the motion.** Seen from Earth, its inertia is 5/3 as large and the spring is 3/5 as stiff. The rate is the square root of (3/5 ÷ 5/3), which is 0.6.
- **A ball bouncing sideways at 0.9 of light speed.** Seen from Earth, its sideways speed is 0.9 × 0.6 = 0.54, so it also ticks at 60%.

## The captions

| Caption | Check |
|---|---|
| "They drift apart, so she could tell she was moving." (3:32) | Right, under the heading "Suppose only the light clock ran slow". |
| "No experiment has ever seen this." (3:37) | Right, and it has been tested closely. A clock that runs on waves trapped in a crystal was compared with an atomic clock for six years, while Earth's speed through space changed. No drift linked to that motion was found. The limit is about two parts in 10 million of the effect that a slowing of only one of the clocks would give (Tobar and others, 2010). Quartz crystals that vibrate mechanically show no effect either (Lo and others, 2016). These tests use Earth's own speeds, not 80% of light speed. |
| "Steady motion can't be felt, so the two must agree." (3:45) | True. See point 3. |
| "Measured from Earth, both run at 60%." (3:50) | Right: 3 ÷ 5 = 0.6, as in the triangle just before. |

## The tick rows

The gear clock ticks every 1.2 s. The supposed slow light clock ticks every 2.0 s, which is 60% of the pace. Before the rows fade there are 8 ticks against 5, and the third light tick stands exactly above the fifth gear tick. In the two other parts both clocks tick together, and the lines between the rows join the right ticks. The tick sounds fit the picture. The gears mesh, and neighbours turn in opposite directions at the right speeds.

## Does it answer the question?

Mostly. The scene asks the question in a viewer's own words, shows one clear picture, and uses no spoken number. The step from "she can't tell" to "they stay together" can be followed. What is missing is the last step, said aloud: the mechanical clock runs slow too (point 2).

## The rest of the film

- **Before the scene:** the picture is identical, pixel for pixel, up to 3:16, and the same up to the crossfade at 3:18. The narration is the same recording.
- **After the scene:** the same pictures and the same recordings, 36.4 s later. I compared every frame with the published film. What differs is timing below one frame, blinks, and the positions of a few moving dots and clock hands.
- **Joins:** the scene fades in at 3:18 and out at 3:55, over the triangle, cleanly. "The way home is just the same again" follows as before. No one-frame flash, no foreign scene and no cut word. The dips to black are the same as before.
- **Sound:** the music is mixed again from the first second on, at the same level. The new lines are as loud as their neighbours, and speech recognition hears them correctly.
- **Captions:** eight new ones. All others have the same words, and after the scene they come 36.4 s later. None overlap, and the captions inside the film match the separate file.

## Sources

- A. Einstein, "On the Electrodynamics of Moving Bodies", 1905, section 2 (the two postulates).
- J. D. Norton, "Special relativity: clocks and rods", University of Pittsburgh: https://sites.pitt.edu/~jdnorton/teaching/HPS_0410/chapters/Special_relativity_clocks_rods/index.html
- M. E. Tobar and others, Physical Review D 81, 022003 (2010): https://arxiv.org/abs/0912.2803
- A. Lo and others, "Acoustic tests of Lorentz symmetry using quartz oscillators", Physical Review X 6, 011018 (2016): https://arxiv.org/abs/1412.2142

# Current cut (11:33), 1 January 2027

## Verdict

**Ready to publish.** All six findings of the check of the 11:08 cut are fixed. I found no wrong number, no wrong sentence and no new fault. The changes that are not on the maker's list do no harm.

## Each finding, checked in the new film

| # | Finding in the 11:08 cut | In the new film | Result |
|---|---|---|---|
| 1 | The title jumps in size. | 0:02 to 0:03.7: the letters spread by at most one pixel a frame (at 960 pixels wide), and their size stays the same. | Fixed |
| 2 | The detour shrinks under "Bigger detour, less time". | The path opens to its widest at 6:28.7, holds on 2 years until 6:31.3, and the scene ends there. | Fixed |
| 3 | The poles' arrows point the wrong way. | 2:20 to 2:29: each arrow points the way its pole moves. | Fixed |
| 4 | 2.4 light-years, and "measures shorter", have no reason. | Ben's map carries "4 light-years" (7:20 to 7:43). Ada's map says "The star reaches her in 3 years, at 0.8: 3 × 0.8 = 2.4 light-years away" (7:44 to 7:50). At 0:58 the caption points to "The Numbers". | Fixed |
| 5 | The recap maps have different scales. | 10:14: one year has the same height on all of them. | Fixed |
| 6 | The light clock is spoken fast. | See the pace table. | Better |

Smaller points, also fixed:

- The ship and the flash fly on.
- The same flash crosses Ben's map and Ada's map at one speed: 132.5 and 132.3 pixels a second at 1920 wide, with a light-year drawn equally long.
- The two clocks on her map move from the first frame of that map, at 7:43.5, while the voice says "where it's the clocks that are moving".
- The small clock picture at 1:44 comes with the voice, and labels no longer lie on lines.

## The new sentences

| Time | Said or shown | Check |
|---|---|---|
| 6:10 | "It's the triangle again: whatever you spend on distance, comes out of your time." | Right. The small triangle beside it has the sides Ben's time, distance and her time, so 10² = 8² + 6² for the whole trip. The sentence gives the direction, not a plain subtraction. That is acceptable, because the triangle is on screen. |
| 7:26 and 7:44 (captions, nothing new is spoken) | "4 light-years", then "3 × 0.8 = 2.4 light-years away" | Right: 2.4 is also 60% of 4. |
| 8:56 | "The way home is just the mirror image of the way out, so now, he must be exactly as far ahead." | Right. Ben is 3.2 years behind on one map and 3.2 years ahead on the other. |
| 10:14 | "Ada turns, so to stand still on her own map, she needs two." | Right, and no longer too strong. Any single map can describe the whole trip. She just does not stand still on it. |

All other lines are the same recordings as before. Speech recognition hears the new lines correctly, and the subtitles match them.

## Pace, measured

Words a minute, pauses included.

| Part | 11:08 cut | 11:33 cut |
|---|---|---|
| Light clock, first lines (0:45) | 179 | 167 |
| Light clock, the moving ship (0:54) | 228 | 198 |
| Light clock, the longer path (1:10) | 187 | 167 |
| Giant clock (1:28) | 170 | 160 |
| Triangle (2:43) | 177 | 169 |
| Roads and detour (6:10) | 181 | 158 |
| Whole film | 151 | 149 |

The passage at 0:54 is still the fastest of these. It now has a pause of 1.3 s at 1:02.8, and it can be followed.

## What else changed

I lined up all 20,776 frames with the old cut and looked at every stretch that differs.

- **First seconds:** three black frames, then Earth, the ship and the title. No frame of another scene.
- **Joins:** the picture dips to black for 2 to 7 frames, and only at scene changes. No one-frame flash and no word cut off.
- **Not on the maker's list, harmless:** at 3:50 to 3:57 Ben no longer has a light beard, so the twins look equally young, which suits the question asked there. "Ben sees" is now hidden while the years run back (4:36 and 5:00), which is better. Blinks and a few moving dots differ by a frame or two.

## Left as it is

One optional point: the "3 years" in the caption at 7:44 count from the goodbye, while the two clocks are still on their way in the picture. The caption is right, and very few viewers will stumble over it.

# Earlier cut (11:08), 1 January 2027

The timestamps in this section belong to the 11:08 cut. Everything under "To fix" has been fixed in the 11:33 cut.

## Verdict

**The science is right: no wrong number and no wrong sentence.** Removing the derivations left one number without a reason (2.4 light-years, 7:22). Most of what the four reviews asked for is really in the film. Some of it is not, or only partly. Three visible faults should be fixed before release: the title jumps in size at 0:02.5, two arrows point the wrong way at 2:12, and the detour at 6:12 shrinks under the heading "Bigger detour, less time" and is cut off.

## To fix

| # | Time | What is said or shown | Why it is a problem | Suggested fix |
|---|---|---|---|---|
| 1 | 0:02.5 | The title "The Twin Paradox" grows by a third from one frame to the next. | A visible jolt in the third second. The text routine enlarges any text whose letter spacing is above 3, and the title's spacing grows from 0 to 5. | Keep the title's size fixed while the letters spread. No other text in the film has animated spacing. |
| 2 | 6:12.2 to 6:12.7 | The path stops on the widest detour (2 years). It then starts back toward Ada's path, and the counter climbs from 2 to about 4 as the scene fades out. The heading still says "Bigger detour, less time". | The detour gets smaller and the time grows, the opposite of the heading. Two reviews asked for this to be fixed. The maker's checklist says the scene "ends on 6", but it is cut off on the way. | Hold the scene about 1.5 s longer and remove the heading before the path returns, or end on the widest detour and do not return. |
| 3 | 2:12.5 to 2:22.4 | Two equal poles fly past each other. Each has an arrow for its direction. | Both arrows point the wrong way: Ada's pole moves right with an arrow to the left, Ben's moves left with an arrow to the right. | Turn both arrows around. The same scene is in the companion film at 2:19. |
| 4 | 7:22, also 0:57 | Captions "2.4 light-years, drawn to the same scale" and "the moving ship also measures shorter". | The star is 4 light-years away everywhere else. Nothing says why it is 2.4 here, or that the reason is in the other film. Two reviews had asked for it. | 7:22: "3 years × 0.8 = 2.4 light-years, to the same scale", with "4 light-years" on the bar of Ben's map just before. 0:57: drop the caption, or add "(why: see The Numbers)". |
| 5 | 9:52 | Ben's ten-year map and Ada's six-year maps stand side by side at the same height. | One year is drawn 46 pixels tall on the left and 70 on the right, without a note, so 6 years look as long as 10. The checklist says "one scale wherever two things are compared". | Draw both at one scale, or add "not to the same scale". |
| 6 | 0:53 to 1:21, and 1:24 to 3:13 | The light clock and the triangle. | This is the basis of everything, and it is the one part that did not get slower (see the pace table). | Give the first passage the "hard" pace too, and a pause of about a second at 1:01.5, now 0.3 s. |

## Pace and pauses, measured

Words a minute include the pauses. The earlier values are from the reviews of the 12:17 cut.

| Part | Before | Now | Longest pauses inside or after it |
|---|---|---|---|
| Light clock, 0:44 | 180 | **187** (228 at 0:53 to 1:05) | 1.3 s, 1.5 s, 1.9 s |
| Giant clock and triangle, 1:24 | 160 | **168** | 2.6 s after "three light years", 2.2 s after "less time goes by for her" |
| Both right, the tie, 3:15 | 170 | 173 | 1.7 s, 2.1 s after "what breaks the tie?" |
| Counting flashes, 3:47 | 165 | 155 | 2.0 s at each change of viewpoint, 3.3 s before the sum |
| The turn, 5:25 | 182 | 147 | 1.6 s, 1.3 s, 2.7 s after the corner |
| Roads and detour, 5:42 | 183 | 170 | 1.8 s after "the most time", 4.1 s at the end |
| The missing years, 6:13 | (new) | 148 | 2.2 s after the question |
| "Now", 6:46 to 8:03 | 173 to 180 | 148 to 161 | 2.6 s, 2.7 s |
| The swing, 8:05 | 162 | **134** | 7.2 s without a word while the line swings |
| Telescope, 9:07 | 182 | 154 | 2.5 s, 2.0 s after "ten" |
| One map, two maps, 9:47 | 188 | 186 | 2.1 s |
| **Whole film** | **160 to 163** | **151** | 49 pauses of 1.5 s or more inside the narration; before, none. 82 of a second or more; before, 37 |

The voice does not speak more slowly than before (about 225 words a minute without the pauses). The extra time is in the pauses, and they now sit after the key lines.

| Rhythm | 12:17 cut | This cut | Human reference in the reviews |
|---|---|---|---|
| Stops of 0.45 s or more, per minute | 18.1 | 11.6 | 6.5 |
| Typical unbroken stretch of speech | 1.35 s | 1.83 s | 2.52 s |
| Pitch range | 9.8 semitones | 14.5 | 13.4 |
| Change of pitch from phrase to phrase | 1.38 | 2.1 | 2.05 |

So the voice is much closer to a person on every measure. It still stops more often than the reference, partly on purpose.

## Review findings, checked in the film

| Finding | Reviews | In the film now | Dealt with? |
|---|---|---|---|
| Pace ignores difficulty, no time to think | all four | Second half yes, light clock and triangle no (tables above) | Mostly |
| Mechanical voice | all four | See the rhythm table | Yes, as far as it can be measured |
| Too many spoken numbers | all four | About 30 quantities are spoken, against 127 before | Yes |
| The real question is missing | all four | "So what breaks the tie?" 3:44, "So where did the rest of his years go?" 6:42, answered at 8:49 | Yes |
| The key moment lasts a second, before the voice | all four | The line swings from 8:40.5 to 8:45.2 in silence. "Eight point two" comes at 8:46.5, and the sum appears on those words | Yes |
| The answer "the turn" is too brief | Fable max | 13.8 s, before 9.9 s | Yes |
| The change of map is too quick | Opus xhigh, both Fable | In this film Ben's map becomes Ada's at 7:21 in a 0.7 s dissolve. I did not find the checklist's "5 s map change" in this film | No, but less needed: both maps show the same two clocks |
| Roads and detour: rushed, and against the heading | Opus max, both Fable | 31 s, with stops at 10, 8, 6 and 2, and the heading appears only once the detour grows. The end is wrong (no. 2 above) | Partly |
| Reasons only in small captions | all four | Poles 2:12, heartbeat 2:59, why the gap flips 8:24, gentler turn 9:00: all spoken | Yes |
| Shrinking to 60% taken on trust | all four | Gone from the argument, but 2.4 is still shown (no. 4 above) | Partly |
| One number with several meanings | Opus max, Fable xhigh | 1.8 is spoken only as Ben's age at the turn | Yes |
| Map names, an empty card, a defensive line | Opus max | "Ben's map", "Ada's map going out", "on her map coming home". Card and line are gone | Yes |
| Light at three speeds in the giant clock | both Fable | Measured at 118 pixels a second in all three flights | Yes |
| Scales and screen speeds that disagree | Opus max, both Fable | The two clock maps share one scale, but the same light crosses it at 64 pixels a second at 7:08 and 132 at 7:27. The recap has two scales (no. 5 above) | Partly |
| Ada seems to get home early | all four | A level line sweeps both paths, and both arrive together at 5:58 | Yes |
| The count stops before its punchline | Opus xhigh | "She's counted ten ... he's counted six ... they both agree", 5:12 to 5:23 | Yes |
| The westbound clocks gain time | Opus xhigh, Fable max | The reason is spoken at 10:08, and it is right | Yes |
| The recap leaves out the turn and the gap | both Fable | "6.4 years, where the maps join" at 9:55, "Ada turned" at 10:46 | Yes |
| Blue flash, bright top edge, flickering shoulder, plane inside the Earth, ship flying tail first | several | All gone. No one-frame flash in any of the 20,045 frames | Yes |
| Small type, colliding labels, dark text on orange | several | Smallest captions are about a third larger. Left: "6.4 years" touches its line at 9:55, and "her now" crosses Ada's path from 8:50 | Mostly |
| Hook without a beat, title too short | both Fable | 2.1 s after the hook, title 3.9 s. The title now jumps (no. 1 above) | Yes, with a new fault |
| A beard before the answer | Fable max | No beard. A faint shadow remains on Ben's chin at 3:41, next to "younger?" | Nearly |
| Force at launch and landing | Fable max | Caption "Launch and landing are left out" | Yes |
| Music close to the voice | both Fable | 16 to 20 decibels below it, depending on the measure | Yes |
| Subtitles spelled out | Fable max | "80%", "1.8", "8.2", "1971". One line each, no overlaps | Yes |

Left on purpose by the maker, and harmless: candle flames in front of faces, no progress strip, no westbound plane. The findings given to the companion film (the sentence "1.2 each way", the speed rule, the twelve years, the third derivation) are checked with that film.

## Steps that could still lose a viewer

1. **5:59, "it's the straight path that takes the most time".** Right, but no reason is given, and it is the message of the film. It is the triangle again: distance takes away from time. One more sentence would do: "Remember the triangle: the more of it you spend on distance, the less is left for time."
2. **9:52, "Ada turns, so she needs two".** With the old third map gone, this is a little too strong. One map that never turns gives the same ages. She needs two only if she is to stand still on her own map. Suggested caption: "Ada turns, so to stand still on her own map she needs two".
3. **8:36, "So now, he must be exactly as far ahead".** Right, because the way home is the mirror image of the way out: same speed, same distance. The word "mirror image" would make the "must" clear.
4. **7:21 to 7:27.** The caption says both clocks move left, and the voice says "it's the clocks that are moving", while they stand still. They set off at 7:27.2. Start them at 7:24.7.
5. **1:03.9 to 1:06.8.** The ship and the flash freeze in mid-flight, in a scene about light that never changes speed.
6. **6:13 to 6:16 and 6:46 to 6:49.** Nothing but background while the voice speaks.

## Acceptable simplifications (no change needed)

- The turn is instant. A gentler turn sweeps through nearly the same years, as the film says at 9:00.
- "Every experiment finds the same speed of light ... for Ada on her ship" (1:10): no ship has flown at this speed, but the statement is what all experiments support.
- "In the telescope, nothing happens" (9:24) is about Ben's age. His color and size would change, and the color is mentioned in a caption.
- The muons turn all the time, not once. The point, a clock that leaves and comes back, holds.

## First seconds and joins

- **First frames:** four black frames, then Earth and the ship. No frame from another scene.
- **Joins:** all 17 that dip to black are clean, and no word is cut off. There is no brightness jump anywhere in the film.

## Could not verify

How the voice sounds. I measured it and compared it with the script by speech recognition (1,650 words, none missing or wrong), but I cannot hear it. I did not measure how many phrases fall in pitch, so the maker's figure for that (56%) is unchecked.

## What I checked and recalculated

I looked at all 20,045 frames, in order, as small pictures (128 pixels wide), once more at one frame a second at 480 pixels, and at doubtful spots at 640 to 960 pixels. A program also compared every frame with its neighbors.

| Claim | Result |
|---|---|
| 5 years, clock 3 light-years tall, 3 years, 60%, 10 and 6 | Right, from 4 light-years and 80% alone |
| One flash, two clocks: the star's starts early, Ben's late | Right. Worked out from light alone: 0.67 and 6 years, a head start of 3.2 on the clock |
| Star's clock 5 beside Ada, Ben 1.8, behind by 3.2 | Right |
| After the turn 8.2, a step of 6.4, then 10 | Right, and the same with the Lorentz transformation. 10 is never put in |
| Flashes: Ada sees 1 at the turn and 10 in all, Ben sees slow ones until year 9 | Right |
| Telescope: 1 at the turn, no jump, 10 at the end | Right |
| Detour counter 10, 8, 6, 2 | Right |
| Ten ages read off the screen | All right |
| 1971 flights: lost 59 ± 10 (predicted 40 ± 23), gained 273 ± 7 (275 ± 21), and why westbound clocks gain | Right ([HyperPhysics](https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html)) |
| Muons: 2.2 and 64 millionths of a second, "nearly thirty times" | Right, 29.3 ([CERN experiments](https://arxiv.org/pdf/1807.07188)) |
| The poles, and the heartbeat that must keep step | Right, the standard arguments ([Feynman Lectures, chapter 15](https://www.feynmanlectures.caltech.edu/I_15.html)) |

Calculation: [restructured_cut.py](calculations/restructured_cut.py).

# Earlier cut (12:17), 1 January 2027

## Verdict

**The new scene (1:13 to 2:17) is right, and it answers why the times fit Pythagoras.** No number or picture needs correcting. One caption could be misread, and one further question deserves a caption: why a clock made of light should decide how fast Ada ages.

The rest of the film is the cut checked below, 46 seconds later. The captions I had suggested for that cut are in.

## Real errors

None found.

## The four points of the new scene

| Point | Result |
|---|---|
| Straight up on the ship, slanted for Ben | Right. I carried the start and end of the flash over from Ben's view to the ship's, and it goes straight up, 3 light-years in 3 years. It reaches the top just as Ada reaches the star. The drawing is to scale. |
| "Motion shortens things along the way they move, never across it" (1:39), and the two poles | Right. This is the standard argument, also used in the [Feynman Lectures, chapter 15](https://www.feynmanlectures.caltech.edu/I_15.html). |
| A small clock's many triangles add up to this one (1:15) | Right. Every small triangle has the same shape, so all three sides add up in step: 5, 4 and 3. |
| The order of the steps | Right, and it does not go in a circle. 4 ÷ 0.8 gives Ben's 5 years. Light then goes 5 and the ship 4, so the clock is 3 light-years tall. Only then does "light has the same speed for her" turn 3 light-years into 3 years. |

## Would a viewer still wonder?

The main question is answered: the triangle is made of distances, and light turns two of its sides into times. Three small points remain.

1. **2:03, "So that takes three years."** (recommended)
   - *Why:* this shows how long the flash takes. The film then uses it as Ada's age, without saying why her body should keep step with a flash between mirrors.
   - *Source:* the same [Feynman chapter](https://www.feynmanlectures.caltech.edu/I_15.html). Any other clock, "operating on any principle whatsoever", and also a person's pulse, must slow "in the same proportion", or the traveler could tell that the ship is moving.
   - *Fix:* a caption at 2:05: "Ada's heartbeat and every clock aboard keep step with this one. If they didn't, she could tell that she was moving."
2. **1:09 to 2:26, caption "for Ben, to travel 4 light-years".** (recommended)
   - *Why:* it reads as if Ben does the traveling.
   - *Fix:* "Ben's time, while the ship goes 4 light-years".
3. **1:38, the two poles.** (optional)
   - *Why:* a careful viewer may ask why the same argument does not forbid shortening along the motion. The difference is that the tips of the poles meet at one place, so both sides must agree which is shorter.
   - *Fix:* "Let two equal upright poles fly past each other. Their tips meet, so both sides must agree which is shorter. But if motion shortened them, each would be the shorter one. Impossible."

## Joins and first frames

- **First frames:** clean. The film fades in from black to the title. The 11:31 cut showed almost a second of the birthday scene before the title. I missed that in my last check, and it is fixed now.
- **Joins of the new scene:** clean. At 1:13 the line to the star fades into the clock, and at 2:14 the scene runs on into "3 ÷ 5 = 60%". The voice is not cut off at either join, and the music continues.
- **The rest:** I compared every frame with the 11:31 cut, at reduced size. Apart from tiny moving dots, such as stars and muons, and a slightly later camera move at 0:21, only the changes below differ.

## Changes since the 11:31 cut, also checked

| Change | Result |
|---|---|
| 7:30: "The flash is 6 years early here, 2 on Ben's map. Both are right: each map keeps its own time." | Right. "6 years before they part" would be clearer than "6 years early". |
| 8:40: "Now Ben's clock runs into the flash, so his starts early, by the same 3.2", with a small picture of the race | Right. Both clocks move right, and Ben's meets the light. |
| 7:17 and 7:25: arrows under the racing clocks | Fixed, they have heads again. |

## Could not verify

I read the narration from the captions. I checked only the sound level at the joins, and did not listen to the recording.

## Calculation

[triangle.py](calculations/triangle.py) repeats the film's steps and checks them in a second, independent way.

# Earlier cut (11:31), 1 January 2027

From 1:14 on, add 46 seconds to get the times in the current cut.

## Verdict

**No correction needed. Every new number is right, and every earlier finding is fixed.** Two steps could still lose a viewer, and each needs only one caption. The more important one is at 7:54, where the film says "the gap flips" but not why.

## Real errors

None found.

## Earlier findings, checked again

| Finding in the 10:01 cut | Now |
|---|---|
| The printed sum did not give 13.7 | Fixed at 5:03. It uses 0.9756, which gives 13.67. |
| The twins had not aged at their reunion | Fixed at 2:02. Ben is bearded, and Ada looks a little older. |
| "Ada didn't live through those twelve years" | Fixed at 9:44. "Ada's own clock never counted twelve years. Twelve belongs to a map she has only just joined." |
| 97.6% and 22% came without a reason | Fixed at 4:33 to 4:58. Both sums are shown, and the voice says why 80% and 80% do not make 160%. |
| The 3.2 rule came without a reason | Fixed at 6:24 to 7:07. |
| "60% of its length" came too early | Fixed at 0:52. It now says "the moving ship also measures shorter". |
| "Four light-years" was explained in a circle | Fixed at 5:34. "It's simply the trip we chose at the start." |
| The way home was never counted | Fixed at 1:32, in words and on screen: 5 + 5 = 10 and 3 + 3 = 6. |
| The story rewound without saying so | Fixed at 2:38 and 2:56, in words and on screen. The candles that are not being counted are dimmed. |
| When the flash goes off | Fixed at 5:48. "The flash goes off 2 years before Ada leaves." |
| A gap that grows faster than light | Fixed at 9:03. "Nothing here beats light. They're just heading opposite ways." |
| Two different 1.8s | Improved. The speed is now always "1.8 light-years a year". |
| "Watch it from Earth" | Fixed at 0:47. "Follow it from Earth." |

## Steps that could still lose a viewer

1. **7:54, "But now everything moves the other way, so the gap flips."** (recommended)
   - *Why:* 8.2 and the 6.4-year jump rest on this sentence, and it gives only half of the reason. A viewer who was shown why the star's clock is ahead will ask why Ben's is ahead now. The film has just built the picture that answers this.
   - *Fix:* a caption at 7:54, or one spoken sentence: "Now it's Ben's clock that runs into the flash, so his starts early." The same two races then give the same 3.2 years.
2. **6:39 to 6:44, "That takes six years."** (optional)
   - *Why:* at 5:48 the screen said the flash goes off 2 years before Ada leaves. Here it goes off 6 years before. Both are right, because the two maps time the same flash differently, but an attentive viewer will think one is a mistake.
   - *Fix:* a caption at 6:44: "2 years on Ben's map, 6 on this one. Each map has its own time."

One small drawing fault: at 6:31 to 6:43 the arrows under the two small racing clocks have no heads, so they look like stray dashes. The arrows matter here, because they show that one clock comes to meet the light and the other runs away from it.

## Acceptable simplifications (no change needed)

- **4:46, "The rule gives 97.6%."** The rule for adding speeds is shown, not derived. It agrees with a separate calculation from the turn and the reunion themselves. *Source:* the [Physics FAQ on adding velocities](https://www.desy.de/user/projects/Physics/Relativity/SR/velocity.html).
- **6:55, the shortcut "always works".** True for two clocks that stand still on Ben's map and are started together there, which is the case here. I tested it at five speeds and three distances.
- The points listed for the 10:01 cut below still apply.

## Could not verify

I read the narration from the captions and did not listen to the recording.

## What I checked and recalculated

The numbers come from [head_start.py](calculations/head_start.py), which starts from 4 light-years and 80% of light speed and does not use the film's code. I also looked through the whole film again.

| Claim | Result |
|---|---|
| 4:46: Ada goes home at 97.6% on her outbound map | 0.9756, both from the printed rule and from the two events themselves |
| 4:54: her clock runs at 22% | √(1² − 0.9756²) = 0.220. The small triangle is drawn to scale. |
| 4:58: Ben's head start is 2.4 light-years | 3 years × 0.8 |
| 5:03: the chase takes 13.7 years | 13.67 |
| 5:07: Ben ages 8.2, Ada 3 | 8.200 and 3.000 |
| 5:40 to 5:58: one flash from halfway starts both clocks at 0, and both say 5 when she arrives | Right |
| 6:09 to 6:20: on her map the star's clock starts early and reads 3.2 as they part | Right |
| 6:30 to 6:44: 1.2 ÷ 1.8 = 0.67 years and 1.2 ÷ 0.2 = 6 years | Right |
| 6:46 to 6:55: head start 5.33 years, × 0.6 = 3.2 | Right |
| 7:03: 0.8 × 4 = 3.2 | Right |
| 7:09 to 7:36: the star's clock reads 5 beside Ada, Ben's reads 1.8 | Right |
| 7:58 to 8:10: 8.2, and a jump of 6.4 | Right |
| 8:45 to 9:44: 1.33 years and 12 years of light travel | Right |
| 21 ages read off the screen between 4:25 and 10:00 | All agree, to the rounding shown |
| 6:01 to 6:20: the clocks are drawn to scale | Yes. They are 2.4 light-years apart, and Ben's clock reaches Ada as it starts. |

# Earlier cut (10:01), 31 December 2026

## Verdict

**The story and its physics are right. Three small corrections are needed, and three numbers need a reason on screen.** Nothing is worked back from 10. What Ada sees and what she works out are kept apart throughout. Both errors from the 4:59 cut are gone.

| Test | Result |
|---|---|
| The numbers follow in order | Yes for 3, 5, 6, 10, 1.8, 6.4, 8.2, 1.33 and 12. Three helper numbers (97.6%, the 3.2 rule and an early 60%) appear without a reason. |
| Nothing is worked back from 10 | Yes. Only 4 light-years and 80% of light speed go in. |
| "Sees" is kept apart from "works out" | Yes, in every scene. |
| Faces match the stated ages | Yes, in all 30 pairs of ages I read off the three maps. One scene without stated ages does not fit (correction 2). |
| Ada's position on her own map | Fixed. Ben's clock starts beside her at 5:29, and the star's clock reaches her at 5:50 reading 5. |
| The road comparison | Fixed. The twist is spoken at 8:59 and shown as "Straight path, most time" and "Bigger detour, less time". |

## Real errors (all small)

1. **4:26 to 4:40, the printed sum does not give the printed answer.**
   - *Shown:* "Ben's head start 2.4 ÷ (her speed 0.976 − his 0.8) = 13.7 years".
   - *Why it is wrong:* with those figures a calculator gives 13.6. The true answer is 13.67, and it needs her speed to four digits, 0.9756.
   - *Fix:* print 0.9756 in the sum. The label "97.6%" can stay.

2. **1:52 to 1:58, the twins have not aged at their reunion.**
   - *Said:* "when they stand side by side again".
   - *Shown:* Ben has no beard and both look as they did at the goodbye. At every other reunion, Ben is bearded at ten and Ada is at six.
   - *Fix:* draw them at 10 and 6, as in the opening. If that gives away the answer too early, draw both in silhouette.

3. **8:15, "Ada didn't live through those twelve years."**
   - *Why it is wrong:* on her homebound map she was traveling during those years, at 97.6% of light speed, so she did live through them. Her own clock counted only 2.6 of the twelve.
   - *Source:* my [calculation](calculations/telescope.py), using the same slow-clock rule as the film.
   - *Fix:* "Ada's own clock never counted twelve years. Twelve belongs to a map she has only just joined."

## Numbers that arrive before their reason

1. **4:19, "Ada: 97.6%", and 4:26, "a clock runs at 22%".** Neither is explained, and 13.7, the +8.2 and the +3 on Map 2 all rest on them. A viewer may expect 80% and 80% to make 160%. *Fix:* two captions: "Speeds near light don't simply add: (0.8 + 0.8) ÷ (1 + 0.8 × 0.8) = 0.976", and "Same triangle as before: √(1 − 0.976²) = 0.22". *Source:* the [Physics FAQ on adding velocities](https://www.desy.de/user/projects/Physics/Relativity/SR/velocity.html).
2. **5:34, "There's a simple rule for that gap."** The rule gives 3.2 correctly, but the film never says why it works, and 5, 1.8, 6.4 and 8.2 all rest on it. The picture already holds the reason. *Fix:* a caption at 5:30: "The light needs 1.2 ÷ 1.8 = 0.67 years to the star's clock and 1.2 ÷ 0.2 = 6 to Ben's. That is 5.33 years' head start, × 0.6 = 3.2." These are the same divisions that the telescope scene uses later.
3. **0:52, "60% of its length".** This caption comes 36 seconds before 60% is worked out at 1:28. *Fix:* write only "the moving ship also measures shorter".

Two smaller steps:

- **4:53 to 5:03, "Five times point eight is four light years."** This goes in a circle, because the 5 came from 4 ÷ 0.8 at 1:05. Ada's dot also reaches the star while its clock still reads 0, although the film later says it reads 5 when she arrives. *Fix:* "Four light years away, as we said at the start", without the moving dot.
- **1:28, from one leg to the whole trip.** Ben's map gives 5 and 3 for the way out, but never says that the way home is the same. *Fix:* a caption: "The way home is the same: 10 for Ben, 6 for Ada."

## Where a viewer could still be confused

1. **2:30 and 2:45, the story rewinds and the faces grow younger.** Ben drops from 5 to 0, and later from 10 to 5, while the same years are counted again from his side. Nothing says so. At 2:45 the screen also shows "Ben: year 10" beside only one of Ada's six candles. *Fix:* a caption "The same years again, from Ben's side", and dim the row of candles that is not being counted.
2. **5:03 to 5:14, when does the flash go off?** On Ben's map the clocks start at the moment Ada leaves, so the flash is set off two years earlier. The film says this only at 5:27, on the other map. *Fix:* "They both start at zero as Ada leaves".
3. **7:33 to 7:51, two different 1.8s.** The gap grows by 1.8 light-years a year, and Ben's age comes out at 1.8 years. This is a coincidence of the chosen speed. *Fix:* keep the units on screen: "1.8 light-years each year".
4. **7:36, a gap that grows faster than light.** Some viewers will object. It is allowed, because nothing moves faster than light: Ben goes one way at 0.8 and his light the other way at 1. *Source:* the same [Physics FAQ page](https://www.desy.de/user/projects/Physics/Relativity/SR/velocity.html).
5. **0:47, "watch it from Earth".** The caption says "as measured from Earth", which is right. "Follow it from Earth" would avoid suggesting that this is what an eye would see.

## Acceptable simplifications (no change needed)

- **The turn is instant.** The caption at 6:46 says so.
- **The telescope picture.** Real light would also change color, as the caption says. Its brightness and size would change too.
- **Faces age faster than real ones.** The caption at 2:20 says so.
- **"Moving distances shrink to sixty percent" (3:26)** is stated, not derived. It follows from the film's own numbers: three years at 80% of light speed is 2.4 light-years.
- **Earth's gravity is left out for Ben.** Its effect is tiny here.

## Could not verify

- I read the narration from the captions and did not listen to the recording.
- The original papers on the 1971 flights and the CERN muons, as before. The figures on screen agree with [HyperPhysics](https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html) and a [later paper that quotes the CERN results](https://arxiv.org/pdf/1807.07188).

## What I checked and recalculated

The numbers come from [telescope.py](calculations/telescope.py), which starts from 4 light-years and 80% of light speed and does not use the film's code.

| Claim | Result |
|---|---|
| 1:05 to 1:29: 5 years, 3 years, 60% | Right. 4 ÷ 0.8, √(5² − 4²), 3 ÷ 5. |
| 2:16 to 3:02: flashes at years 3, 6, 9, then a rush; ten against six | Right. |
| 2:16 to 3:02: "Ada sees" and "Ben sees" ages in the small telescopes | Right. For example, in Ben's year 7.4 he sees Ada at 2.5 while she is at 4.4. |
| 3:26 to 3:47: star 2.4 light-years away, 3 years, Ben 1.8 | Right. |
| 4:19 to 4:40: 97.6%, 22%, 13.7 years, +8.2 and +3 | Right, except for the printed sum (correction 1). |
| 5:17 to 5:58: star's clock 3.2 when Ben's starts, 5 when it reaches Ada | Right. The rear clock is ahead by speed × distance, as in the [University of Virginia lecture](https://galileoandeinstein.phys.virginia.edu/lectures/synchronizing.html). |
| 6:08 to 6:46: 1.8 before the turn, 8.2 after, a jump of 6.4 | Right. 5 − 3.2, 5 + 3.2, 2 × 3.2. The [Physics FAQ](https://math.ucr.edu/home/baez/physics/Relativity/SR/TwinParadox/twin_gap.html) explains the jump the same way. |
| 7:00 to 7:14: the telescope shows Ben at 1 before and after the turn | Right. The light left in year 1 and took four years on Ben's map. |
| 7:23: Ben is 2.4 light-years away on both of her maps | Right. |
| 7:30 to 7:51: outbound map, light under way 1.33 years, Ben 1.8 | Right. 2.4 ÷ 1.8, then 1 + 1.33 × 0.6. |
| 7:54 to 8:13: homebound map, light under way 12 years, Ben 8.2 | Right. 2.4 ÷ 0.2, then 1 + 12 × 0.6. |
| 8:23 to 8:35: 1.8 + 6.4 + 1.8 = 10, and in the telescope 1 + 0 + 9 = 10 | Right. |
| 8:59 to 9:05: "Every detour through space makes your trip through time shorter" | Right, where gravity can be ignored. |
| 9:18: the 1971 clocks, "speed and gravity together" | Right. The caption adds Earth's spin, which explains why east and west differ. |
| 9:27: muons lived nearly thirty times longer | Right. 64.4 against 2.2 millionths of a second, a factor of 29.3. |

---

# Earlier cut (4:59), 31 December 2026

**Film:** `twin-paradox/twin-paradox-v4.mp4` (4:59, since replaced). Checked by the same Claude. The 10:01 cut fixed both real errors below.

## Verdict

**Two corrections needed.** Every number is right in all three frames, including 1.8, 6.4 and 8.2, and the spoken derivation is sound. One picture puts Ada in the wrong place, and the road comparison lost the sentence that makes it true.

## Real errors

1. **3:24 to 3:36, Ada stands in the wrong place on her own map.**
   - *Shown:* Ada stays at the right. The star's clock slides past her at 3:27, reading less than 0.5. Ben's clock starts at about 3:31, far away at the left edge.
   - *Why it is wrong:* Ben's clock should start as she leaves him, so it should be right beside her at that moment. The star's clock should reach her last, reading 5, which is what the narration says at 3:36. As drawn, Ben's clock starts about six light-years from her, on the picture's own scale. The caption "both clocks fly past" is also untrue, because Ben's clock never passes her.
   - *Source:* the film's own story, and my [calculation](calculations/three_maps.py). The timing and motion of the clocks are right. Only Ada is misplaced.
   - *Fix:* put Ada where Ben's clock is when it starts, and label that moment "she leaves Ben: his clock starts". Better still, let the picture run for three more of her years. The star's clock then arrives beside her reading 5 while Ben's reads 1.8. At about 165 pixels per light-year instead of 212, the whole motion fits on screen.

2. **4:10 to 4:21, the road comparison now points the wrong way.**
   - *Said:* "Drive the longer one, and your car shows more miles. A clock is like that."
   - *Shown:* Ada's line is visibly longer, yet her clock stops at 6 and Ben's reaches 10. No caption explains it.
   - *Why it is misleading:* a viewer who follows the comparison expects the longer line to show more years. Space and time combine with a minus sign (5² − 4² = 3²), so a detour through space makes the clock show less. The earlier cut said this. The new cut dropped it. Two captions that would help, "Straight path, most time" and "Bigger detour, less time", are still in the film's code but never appear on screen.
   - *Source:* the [Physics FAQ's spacetime analysis](https://math.ucr.edu/home/baez/physics/Relativity/SR/TwinParadox/twin_spacetime.html), where moving through space makes the traveler's total smaller.
   - *Fix:* after "through space and time", add "But with a twist: a detour through space makes the time shorter." If there is no room for speech, show "Longer on the map, but less time on the clock" from 4:19.

## Where a first-time viewer could still mix up the frames

Most important first.

1. **1:56 to 2:07, whose clock is slow?** The narration says "clocks run slow, and every flash has to chase". The picture is Ben's map, where Ben's clock is *not* slow. There, his flash catches Ada in year 5, and *her* slow clock says 3. "Slow clock plus chase" explains Ben's flashes only on Ada's map. *Fix:* caption it "On Ben's map, his first flash catches her in year 5. Her clock runs slow, so it says 3."
2. **3:13 to 3:24, which map is this?** The title says "Map 3: always with Ada", the next picture is "Ben's map", and the one after is "Ada's map". Nothing says that this is her outbound map, the same as Map 2. *Fix:* label it "Ada's outbound map (same as Map 2)".
3. **3:36, why does the star's clock say five?** Ada has aged three, and she has just learned that moving clocks run slow. Five looks like a contradiction. *Fix:* caption "3.2 head start + 3 × 0.6 = 5".
4. **2:00 to 2:30, "Ben: year 5, Ada: year 3".** These are the same moment only on Ben's map, but the "Map 1" title has gone. Map 2 then pairs Ada's 3 with Ben's 1.8. *Fix:* add "the same moment, on Ben's map", to match the good caption on Map 2 at 2:55.
5. **The same number means different things.** On Map 2, 8.2 is how many years Ben ages during the chase. On Map 3 it is his age just after the turn. Likewise 1.8 is his age before the turn, and later the years he ages on her way home. The small captions tell them apart, but the narration does not. *Fix:* write "+8.2 years" and "+1.8 years" for amounts, and "age 8.2" for ages.
6. **3:37 onward, two diagrams side by side.** The slanted white line on the left and the level white line on the right are the same "now". *Fix:* label both.

## Where "sees" and "works out" could still get mixed up

1. **2:02 against 2:52.** First, "Ada sees only one of Ben's flashes in three years". Then, "when she has aged three years, he has aged ... one point eight". Both are right: she *sees* him at 1 and *works out* 1.8. The film explains this only at 3:45, almost a minute later. *Fix:* at 2:54 add the caption "Worked out, not seen. So far she has seen only his first birthday."
2. **0:46 and 1:25, "watch it from Earth" and "measures".** Sixty percent is what each works out after allowing for the light's travel time. On the way out, each would *see* the other's clock run at one third speed. *Fix:* at 1:25 add "after allowing for the light's travel time".
3. **3:52, just after the turn.** The caption "Worked out, not seen" is right. It could add that she still sees Ben at 1, so nothing she sees jumps.

Already clear: the caption at 3:46, "What she sees: Ben at 1, in old light. What she works out for 'now': 1.8." The suggestions above bring the same idea in earlier.

## Optional polish

- **3:06, "at 98% it runs at 22%".** Exactly 98% would give 20%. Her speed is 97.6% of light speed, which gives 22%. Write 97.6%.
- **2:00, "Ben: year 1, Ada: year 1".** The readout drops decimals, so the twins look the same age when Ben is almost at 2 and Ada is at 1.2. One decimal, as in the other scenes, would show the difference.
- **4:22, the 1971 clocks.** The narration no longer mentions gravity. Only a small caption at 4:31 does. The westward clocks came home *older*, which will puzzle a viewer who has just learned that travelers age less.

## Acceptable simplifications (no change needed)

- **The turn is instant.** The caption at 3:57 says so, and that a gentler turn would sweep through those years gradually.
- **The trip is idealized and not to scale.** The caption at 0:25 says so.
- **Earth's gravity is left out for Ben.** Its effect is tiny here.

## Could not verify

- The original papers on the 1971 flights, as for the earlier cut. The figures on screen agree with [HyperPhysics](https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html).

## What I checked and recalculated

The numbers come from [three_maps.py](calculations/three_maps.py), which does not use the film's code.

| Claim | Result |
|---|---|
| 0:25 to 0:33: the year counters | Right. |
| 1:03: light goes five, the ship four, "that leaves three" | Right. √(5² − 4²) = 3, so 60%. |
| 1:56 to 2:35: one flash in three years, then three a year; Ben waits until year nine | Right. Ten flashes against six. |
| 2:52: Ben 1.8 when Ada is 3, on her map | Right. 3 × 0.6. |
| 3:00 to 3:12: the chase takes 13.7 years on that map | Right. Ben ages 8.2 and Ada 3, which gives 10 and 6. |
| 3:24 to 3:36: the star's clock says 3.2 when Ben's starts | Right. It starts after 0.67 years and Ben's after 6, and it runs at 60%. This is speed × distance, as in the [University of Virginia lecture](https://galileoandeinstein.phys.virginia.edu/lectures/synchronizing.html): the rear clock is ahead. |
| 3:36: the star's clock says 5 when she arrives | Right. 3.2 + 3 × 0.6. |
| 3:45: the light reaching her shows Ben at 1 | Right. It left four years before year 5. |
| 3:48 to 3:55: 8.2 just after the turn, a jump of 6.4 | Right. 5 + 3.2, and 2 × 3.2. The [Physics FAQ](https://math.ucr.edu/home/baez/physics/Relativity/SR/TwinParadox/twin_gap.html) explains the jump the same way: only her "now" changes. |
| 3:58: 1.8 more on the way home makes ten | Right. |
| 4:28: the 1971 table | Right. Lost 59 ± 10 against 40 ± 23 predicted, gained 273 ± 7 against 275 ± 21, in billionths of a second. |
| What each twin sees against what each works out | Right, and in line with the [Physics FAQ's Doppler analysis](https://math.ucr.edu/home/baez/physics/Relativity/SR/TwinParadox/twin_doppler.html). |

---

# Earlier cut (4:30), 31 December 2026

**Film:** `twin-paradox/twin-paradox-v3.mp4` (4:30, since replaced). Checked 31 December 2026 by a fresh Claude that did not make the film.

## Verdict

**No correction needed.** Every number agrees with my own calculation. The film also handles the hard part correctly: what breaks the tie is the corner in Ada's path, and the turn does not damage her clock.

## Real errors

None found.

## Optional polish

1. **0:56 to 1:02, the two light clocks side by side.** Ben's flash reaches the top first, as it should, but then waits there until Ada's arrives. A real clock would already be on its way back down. Letting Ben's flash keep bouncing would show the slower tick more strongly.
2. **3:12, two titles overlap for a moment** during a crossfade. This is cosmetic.

## Acceptable simplifications (no change needed)

- **The turn is instant.** A real ship would need time to turn, and the ages would change slightly. The conclusion would not.
- **2:35, "Ben feels no change at all."** True for the turn. The film leaves out Earth's gravity, which has a tiny effect here.
- **3:43, the 1971 clocks "by about as much as Einstein's theories predict".** Fair. Eastward, 59 ± 10 billionths of a second were lost against 40 ± 23 predicted. Westward, 273 ± 7 were gained against 275 ± 21.

## Could not verify

- I could not open the original papers on the 1971 flights and the CERN muons. The figures come from [HyperPhysics](https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html), [Wikipedia](https://en.wikipedia.org/wiki/Hafele%E2%80%93Keating_experiment) and a [later paper that quotes the CERN results](https://arxiv.org/pdf/1807.07188).

## What I checked and recalculated

| Claim | Result |
|---|---|
| Four light years at 80% of light speed: ten years for Ben, six for Ada | Right. |
| Ship measures 60% of its length | Right. |
| Both light flashes move at the same speed on screen | Right. When Ben's is 95% of the way up, Ada's is 57% along a path 1.67 times as long. |
| Ada sees one of Ben's flashes in three years, then three a year | Right. Her flashes arrive in years 3, 3.33, 3.67 and so on to 6: ten in all. |
| Ben gets slow flashes until year nine, then a rush | Right. Years 3, 6, 9, 9.33, 9.67 and 10: six in all. |
| News of the turn takes four years to reach Ben | Right. The turn is in year 5, and he sees it in year 9. |
| The corner stays in Ada's path on every map | Right. |
| The seam skips more than six years | Right. From 1.8 to 8.2, which is 6.4 years. |
| The straight path takes the most time | Right, where gravity can be ignored. |
| Muons at CERN lived nearly thirty times longer | Right. The factor was 29.3: about 64.4 millionths of a second against 2.2 at rest. |
