# Fact-check: Twin Paradox

**Film:** `twin-paradox/twin-paradox.mp4` (12:17, the current cut). Checked 1 January 2027 by a fresh Claude that did not make the film. The checks of the earlier 11:31, 10:01, 4:59 and 4:30 cuts are kept below. Their timestamps belong to those cuts.

# Current cut (12:17), 1 January 2027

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
