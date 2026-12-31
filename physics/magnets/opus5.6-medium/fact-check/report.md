# Fact-check: Magnets and Phase Transitions

Film: `<project files>/magnets/magnets-and-phase-transitions.mp4` (3:55). Checked 2026-12-31 against the captions, frames every 2.5 s, frame-by-frame differences and the film's own code.

## Verdict: needs one correction (about 12 seconds of picture). The narration is right.

## Real error
**1:23.5 to 1:35.4: the picture contradicts the narration**

- **Said:** "Start hot. Noise wins. It looks like static on an old TV. Half up, half down, so the total is zero. Now, cool it down."
- **Shown:** a frozen picture that is already in large patches, with the thermometer low and blue. Frames at 1:28 and 1:34 are identical, and nothing changes from about 1:27 to 1:35.
- **Why it is wrong:** the held frame is a state at temperature 2.16 in the model's units, which is about 5% *below* the critical temperature of 2.27. So the viewer is told "hot, static" while looking at a cold crowd that is already agreeing in patches. The key contrast of the film, noise first and then order, is never shown, and "cool it down" has no visible effect for three seconds.
- **Source:** the exact critical temperature of the flat Ising model, 2 / ln(1 + sqrt 2) = 2.269, and the film's own temperature schedule.
- **Cause:** in `s_sim.py`, function `cool(t)`, the time map `np.interp(t,[95.4,111,114],[95.4,107.2,109])` holds every earlier moment at 95.4 s. The hot part was simulated (temperature 8 until 92.2 s) but never shown.
- **Fix:** add an early point: `np.interp(t,[82.9,95.4,111,114],[82.9,95.4,107.2,109])`. Then re-render about 1:23 to 1:36. The simulated cooling starts at 1:32.2, which matches the words "Now, cool it down" at 1:32.3. After the render, check that the thermometer reads hot and the picture flickers during "Start hot".

## What was checked and held up
| Time | Claim or picture | Result |
|---|---|---|
| 0:07 | At 600 C it glows red and still holds | Correct: very dark red at 600 C [1], and below the Curie point. |
| 0:12 | Lets go at about 770 C | Correct, 1043 K [2]. |
| 0:19 | Iron melts above 1,500 C | Correct, 1538 C [3]. |
| 1:20 | More than 200,000 atoms | 450 x 450 = 202,500. Correct. |
| 1:52 to 2:06 | Agreement holds, then falls off a cliff | Matches the exact solution: 0.90 at 90% of critical, 0.78 at 97%, 0.69 at 99%, zero above. |
| 2:14 | Cold iron settles into patches that cancel | Correct. |
| 2:31 | Each atom is still a tiny magnet when hot | Correct. A study of iron describes robust local moments above the Curie point [4]. |
| 2:38 to 3:02 | At the edge, islands within islands at every scale | Correct. |
| 3:03 to 3:20 | The same game in three dimensions describes water at 374 C | Correct. Critical point 647.096 K and 22.064 MPa, which is 218 atmospheres [5]. Fluids share the numbers of the 3D Ising model [6]. |

## Acceptable simplifications
- Iron itself is not in the same family as the coin model, because its atoms can point in any direction. The film says so on screen.
- The nail at 770 C is drawn orange-yellow. Real iron at that temperature is dark red [1]. Worth toning down if that scene is ever re-rendered.
- Some short-range agreement survives above the Curie point.
- Patches in the nail are drawn much larger than life. The film labels this.

## Could not verify
- The exact on-screen exponents were checked against theory [6], not against a laboratory measurement I opened.

## Sources opened
1. Red heat colour table: https://wikiwand.com/en/articles/Red_heat
2. Curie temperature table: https://en.wikipedia.org/wiki/Curie_temperature
3. Royal Society of Chemistry, iron: https://periodic-table.rsc.org/element/26/iron
4. Local magnetic moments in iron and nickel: https://arxiv.org/pdf/1707.03789
5. NIST reprint of the water standard: https://srd.nist.gov/jpcrdreprint/1.555926.pdf
6. Campostrini et al., 3D Ising exponents: https://arxiv.org/pdf/cond-mat/0201180.pdf
