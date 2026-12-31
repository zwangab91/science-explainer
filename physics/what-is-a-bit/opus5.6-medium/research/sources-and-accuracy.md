# What Is a Bit? Sources and accuracy

Length 3:36, 1080p, 24 frames a second. Everything on screen is computed; no stock footage.

## What the film claims, and where it comes from

| Claim | Basis |
|---|---|
| 33 yes-or-no answers are enough to single out anyone alive | About 8.3 billion people (UN World Population Prospects 2024: 8.30 billion on 1 July 2026). 2^33 = 8.59 billion, so log2(8.3 billion) = 32.95, which rounds up to 33 answers when every question splits the group in half. |
| Each line on the map has half of the remaining people on either side | Calculated from the Kontur world population map (33 million hexagons about 400 m wide, 8.03 billion people, November 2023). At every step the median longitude or latitude of the remaining people is found. The first line is 73.43° E, the second 23.01° N. |
| One bit is what you learn when the possibilities are cut in half | Shannon 1948, "A Mathematical Theory of Communication": information is log2(1/p). He gives "bits" as short for "binary digits", a word suggested by J. W. Tukey, and writes that a device with two stable positions can store one bit. |
| "hello" usually takes 40 bits | Five letters at eight bits each in ASCII or UTF-8. The 40 ones and zeros shown are the real code. |
| 10 forks reach a thousand places, 20 a million, fewer than 300 every atom we can see | 2^10 = 1,024; 2^20 = 1,048,576. Rough estimates of the atoms in the observable universe run from 10^78 to 10^82, as shown on screen; 2^273 = 1.5 × 10^82. Even an estimate a million times higher would need only 293 forks. |
| "Is it the Pope?" "No" is worth almost nothing; "yes" is worth 33 bits | log2(1/(1 − 1/8.3 billion)) = 0.00000000017 bits, shown rounded to 0.0000000002. log2(8.3 billion) = 33.0. |
| A letter of English carries about one bit | Shannon 1951, "Prediction and Entropy of Printed English": between 0.6 and 1.3 bits a letter when 100 letters of context are known (27 symbols, letters and space). The paper came out in January 1951 and describes the guesses of one person at a time, so the film says he "reported playing this game with a volunteer". A 2019 study with 683 people found about 1.22 bits (Ren and others, https://pmc.ncbi.nlm.nih.gov/articles/PMC7514546/). |
| How surprising each letter of "The cat sat on the moon" is | Calculated with GPT-2 (124M), adding up the chances of all vocabulary entries that begin with the letters so far. After "the m", A has a 56% chance (0.8 bits) and O 20% (2.3 bits). Total 41.5 bits for 23 characters, 1.8 each. |
| Random letters carry more than a poem | log2(27) = 4.75 bits for each of 27 equally likely symbols, shown as 4.8. |
| Bits do not measure meaning | Shannon 1948: the "semantic aspects of communication are irrelevant to the engineering problem". |
| "This film reached you as hundreds of millions of them, at least" | 216 seconds at a usual 1080p streaming rate of 2 to 5 million bits a second is 430 million to 1 billion bits. The finished file itself is 2.3 billion. |

## Simplifications to know about

- "Bit" has two correct meanings: a digit that is 0 or 1, and the unit of information that the film explains. The ending says a bit "isn't just a one, or a zero" for that reason.
- "Half" is exact on the map but only assumed for the questions in the square. If a question splits a group unevenly, its answer carries less than one bit on average, and more than 33 questions may be needed.
- The counter starts from 8.3 billion and halves. The map itself holds 8.03 billion people, because it is from 2023, so the fractions are exact but the map's own head count is about 3% lower.
- The spot in Istanbul was picked for the film. It is not a real person's address. Inside each 400 m hexagon the population map gives only a total; the film places those people at random inside real buildings, more of them in larger and taller ones. Within about 10 km of the two close-ups each light is one person; farther out a light stands for more.
- The square, its 989 people and their answers are invented. 8.3 billion halved 23 times is 989.
- The light for the Pope is placed on the Apostolic Palace, his home since March 2026. It is drawn larger than the other lights so that it can be seen.
- A letter's surprise depends on who is guessing. GPT-2 is a small model and the sentence is short, so 1.8 bits a letter is higher than Shannon's figure for people who had 100 letters of context.
- "184 switches: with GPT-2's guesses, 42 would do" is a limit for a perfect code that shares GPT-2's guesses. Real zip programs find repeated pieces and do much worse on a sentence this short.
- "Any message can be turned into bits": sound and pictures are first rounded to a chosen fineness.
- The lamp wall uses one lamp per dot, on or off. Real video uses more bits per dot and then squeezes out what is predictable.
- The road shape of the forks is decorative. The numbers of forks and places are exact, and during the fast flight the view passes every one of the 273 forks.

## Sources

- C. E. Shannon, "A Mathematical Theory of Communication", Bell System Technical Journal 27 (1948). https://people.csail.mit.edu/dmoshkov/courses/codes/shannon1948.pdf
- C. E. Shannon, "Prediction and Entropy of Printed English", Bell System Technical Journal 30 (1951). https://www.nokia.com/bell-labs/publications-and-media/publications/prediction-and-entropy-of-printed-english/
- "Large language models and the entropy of English" (2025), agrees with Shannon's bounds at 100 letters and finds a slow further fall with longer context. https://arxiv.org/abs/2512.24969
- World population: UN World Population Prospects 2024, as given at https://countries.world/world-population/
- Atoms in the observable universe: https://www.universetoday.com/36302/atoms-in-the-universe/ (the range) and https://www.livescience.com/how-many-atoms-in-universe.html (10^82)
- Pope Leo XIV's move to the Apostolic Palace, March 2026: https://www.vaticannews.va/en/pope/news/2026-03/pope-leo-xiv-apostolic-palace-move-papal-apartment.print.html

## Data and assets

- Population: Kontur Population 20231101, CC BY 4.0. https://data.humdata.org/dataset/kontur-population-dataset
- Buildings and water: Overture Maps release 2026-12-16.0, including © OpenStreetMap contributors (ODbL).
- Coastlines, lakes, borders: Natural Earth (public domain). Relief picture: npm package three-globe (MIT).
- People: Microsoft Rocketbox avatars (MIT). Language model: OpenAI GPT-2 (MIT).
- Voice: Kokoro (Apache 2.0). Fonts: Fraunces, Inter (OFL). Music and sound effects were synthesized for this film.
