# Fact-check: What Is a Bit?

**Film:** `what-is-a-bit/What Is a Bit.mp4` (3:36). Checked 31 December 2026 by a fresh Claude that did not make the film.

## Verdict

**One line to correct, a matter of one word.** Every number I recalculated is right, and so are the map, the Pope example, the letter game and Shannon's figures. The one problem is the closing answer at 3:20, "It isn't really a one, or a zero." A one or a zero is the standard meaning of "bit" in computing. Changing "really" to "just" fixes it.

## Real errors

1. **3:18 to 3:22, voice and subtitle: "So, what is a bit? It isn't really a one, or a zero."**
   - **Why it misleads.** "Bit" has two correct meanings: a digit that is 0 or 1, and a unit of information. The film explains the second very well, then denies the first. A viewer who repeats this line will be contradicted by the standard definition. The film also shows bits as ones and zeros itself at 1:18 ("1 answer = 1 bit", "yes = 1, no = 0").
   - **Sources.** The paper that introduced the word gives "bits" as short for "binary digits", and credits J. W. Tukey ([Shannon 1948, page 1](https://people.csail.mit.edu/dmoshkov/courses/codes/shannon1948.pdf)). The US standards institute defines a bit as "A binary digit: 0 or 1" ([NIST glossary](https://csrc.nist.gov/glossary/term/bit)). MacKay's textbook on information theory says "a binary digit (a one or zero, also known as a bit)" ([Cambridge excerpt, page 3](https://assets.cambridge.org/97805216/42989/excerpt/9780521642989_excerpt.pdf)).
   - **Fix.** "So, what is a bit? It isn't just a one, or a zero. It's a doubt, cut in half." No picture has to change.

## Optional polish

1. **2:37, "In nineteen fifty-one, Claude Shannon ... played this game with real people."** The paper came out in January 1951, but he had sent it in by 15 September 1950, so the game was played earlier. The table behind "0.6 to 1.3 bits" speaks of "the subject", one person, and a later study says the same ([Shannon 1951](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf); [Ren and others 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC7514546/)). Safer: "played this game with a volunteer". The conclusion holds: the 2019 study asked 683 people and got about 1.22 bits a letter.
2. **2:52, "At best, 42 would do."** This is the limit for a code that shares GPT-2's guesses, and another guesser would give another number. Ordinary zip programs save almost nothing on one short sentence: the best I tried went from 23 bytes to 22. Possible caption: "With GPT-2's guesses, 42 would do".
3. **3:14, "hundreds of millions of them."** Right for many streams, low for others. Published figures for YouTube give between 0.3 and 2 billion bits for a film this long, and the finished file itself is 2.3 billion. "Hundreds of millions of them, at least" is always safe.

## Acceptable simplifications (no change needed)

- **1:18, "Every one of those answers is called a bit."** True because each question splits the group in half. The film says so in the next sentence, and shows the uneven case with the Pope.
- **1:02 to 1:06, birthday, house number, age.** These split a crowd only roughly in half. "Before July" gives 49.6%.
- **0:58, exactly 989 people.** 8.3 billion halved 23 times is 989.4, but 8.3 billion is itself rounded.
- **The map holds 8.03 billion people (2023) and the counter starts at 8.3 billion.** The halves are still halves.
- **2:44, "each letter of English carries only about one bit."** Shannon's own words are "something of the order of one bit per letter", and the caption gives the range and the condition ("With plenty of context").
- **2:54, a monkey typing.** A stand-in for random letters, and labelled that way on screen.
- **3:05, "Shannon's great insight was that any message can be turned into bits."** Turning voice into digits was proposed by Alec Reeves in 1937 ([engineering history wiki](https://ethw.org/Pulse_Code_Modulation)), and Shannon's first sentence mentions the method. Shannon showed that one measure and one set of limits covers every kind of message. Robert Gallager, a colleague at MIT, describes his insight in nearly the film's words ([MIT Technology Review](https://www.technologyreview.com/2001/07/01/235669/claude-shannon-reluctant-father-of-the-digital-age/)). Sound and pictures are first rounded to a chosen fineness, as the maker's notes say.

## Could not verify

- The map lines after the tenth answer. I tested the first two lines and the boxes after three, four, seven and ten answers. The later boxes are smaller than my population data can resolve.
- The population figure on the UN's own site. I used two sites that reproduce the UN's 2024 tables.

## What I checked and recalculated

| Claim | Result |
|---|---|
| 8.3 billion people, 33 answers | UN projection for 1 July 2026: 8.30 billion ([Worldometer](https://worldometers.info/world-population/world-population-projections)). The US Census Bureau projects [8.2 billion](https://cdn.www.census.gov/newsroom/stories/world-population-day.html). Both need 33 answers. 33 stops being enough at 8.59 billion, around the end of 2030. |
| Counter: 4.2, 2.1 and 1.0 billion, 65 and 8.1 million, 63,000, 7,900, 4,000, 989 | All correct |
| 989, 495, 248, ... 31, 16, 8, 4, 2, 1 | Correct: ten more questions, 33 in all |
| First line: exactly half on each side (73.43° E) | 50.0% with the Kontur map, recalculated with my own code; 49.2% with a rough second source (country totals shared over towns) |
| Second line: half again (23.01° N) | 50.0% and 50.1% with the same two sources |
| The string of ones and zeros matches the answers given | Yes, for the first 23 map cuts and the three questions asked in the square |
| "hello" = 40 bits, and "m" = 01101101 | Correct, digit by digit |
| 10, 20, 60, 263 and 273 forks | 1,024; 1,048,576; 1.2 × 10^18; 1.5 × 10^79; 1.5 × 10^82. All as shown. |
| Fewer than 300 forks for one atom | From the measured density of ordinary matter I get 7 × 10^79 atoms, or 266 forks. The top of the film's range, 10^82 ([Live Science](https://www.livescience.com/how-many-atoms-in-universe.html)), needs 273. |
| "Is it the Pope?" No: 0.0000000002 bits; yes: 33 bits | 0.00000000017 and 32.95. Correct. |
| The Pope's light on the Apostolic Palace | He moved there on 14 March 2026 ([Vatican News](https://www.vaticannews.va/en/pope/news/2026-03/pope-leo-xiv-apostolic-palace-move-papal-apartment.print.html)). The light is within about 50 m of the palace's [listed position](https://en.wikipedia.org/wiki/Apostolic_Palace), just north of St Peter's Square. |
| Table: 1, 2, 10, 20 and 33 bits | 1, 2, 9.97, 19.93, 32.95. Correct. |
| A switch has room for one bit | Shannon 1948: a device with two stable positions "can store one bit of information" |
| GPT-2: A 56%, O 20%, 41.5 bits in all, 1.8 a letter | I wrote GPT-2 again from its published design: A 56%, O 21%, 41.5 bits, 1.8 a letter |
| Shannon 1951: 0.6 to 1.3 bits a letter | Exactly his table for 100 letters of context. His raw counts give 0.58 to 1.22. |
| 23 characters, 184 switches | Correct |
| Random letters: 4.8 bits each | log2(27) = 4.75, letters and space. Correct. |
| "Bits don't measure meaning" | Shannon 1948: the "semantic aspects of communication are irrelevant to the engineering problem" |

Check scripts: `fact-checks/scripts/what-is-a-bit/`.
