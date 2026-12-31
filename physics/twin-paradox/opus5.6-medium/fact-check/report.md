# Fact-check: Twin Paradox

**Film:** `twin-paradox/twin-paradox.mp4` (4:59, the current cut). Checked 31 December 2026 by a fresh Claude that did not make the film. The check of the earlier 4:30 cut is kept at the end.

# Current cut (4:59), 31 December 2026

## Verdict

**Two corrections needed.** Every number is right in all three frames, including 1.8, 6.4 and 8.2, and the spoken derivation is sound. One picture puts Ada in the wrong place, and the road comparison lost the sentence that makes it true.

## Real errors

1. **3:24 to 3:36, Ada stands in the wrong place on her own map.**
   - *Shown:* Ada stays at the right. The star's clock slides past her at 3:27, reading less than 0.5. Ben's clock starts at about 3:31, far away at the left edge.
   - *Why it is wrong:* Ben's clock should start as she leaves him, so it should be right beside her at that moment. The star's clock should reach her last, reading 5, which is what the narration says at 3:36. As drawn, Ben's clock starts about six light-years from her, on the picture's own scale. The caption "both clocks fly past" is also untrue, because Ben's clock never passes her.
   - *Source:* the film's own story, and my [calculation](scripts/twin-paradox/three_maps.py). The timing and motion of the clocks are right. Only Ada is misplaced.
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

The numbers come from [three_maps.py](scripts/twin-paradox/three_maps.py), which does not use the film's code.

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
