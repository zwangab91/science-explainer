# Resonance: sources and accuracy

Every moving thing in the film is computed, not drawn by hand. This sheet gives the source or the calculation for each claim, and lists every simplification.

## Swing (0:20 to 1:27)
- Solved: nonlinear pendulum, 2.4 m from pivot to the rider's centre of mass, so 3.1 s there and back. Rider 25 kg.
- A push is a steady 8 N (the weight of 0.8 kg) for 0.8 s, starting as she turns to come forward. From rest this gives a swing of 11 cm ("about ten centimetres").
- Loss of 5% per swing is an assumed, typical value (air drag alone gives roughly 3% at 1 m amplitude). The film says "here, five percent".
- With these numbers the 20th push gives 1.1 m each way (1.12 m forward, 1.09 m back), and growth levels off at about 1.66 m.
- Wrong rhythm: one push every 2.2 s. She never passes about 0.14 m. The words "helps" and "undoes" follow the sign of force times velocity in the same calculation. Shown at 2x speed. The film says "out of rhythm with her", not "any other rhythm", because a push on every second swing also works: it would take her to about 0.9 m.
- "Set mostly by the length of its ropes": the period also grows slightly with the size of the swing (about 2.7% at 37 degrees), which the calculation includes.
- The bar on the ground shows each push's share, each 0.95 of the one before, scaled to her actual reach. Strictly, shares add like this only for small swings.

## Row of pendulums (1:28 to 1:56)
- 21 pendulums, 24 cm to 1.17 m long, natural rhythms from 1.02 to 0.46 swings a second, each solved with the full sine force. Bar moves 5 mm each way. Each has quality factor 40 (assumed; a heavier ball would ring longer and be even pickier).
- The matching ball reaches about 18 cm; its neighbours about 6 cm; distant ones about 1 cm or less. Shown at 3x speed.
- Radio tuning is electrical resonance in the same sense. The inner ear sorts frequency by position along the basilar membrane; the mechanism includes a travelling wave and active amplification, hence "in much the same way".

## Wine glass (0:00 to 0:16, 1:57 to 2:36)
- Measurements: K. D. Skeldon, V. J. Nadeau and C. Adams (University of Glasgow), "The resonant excitation of a wineglass using positive feedback with optical sensing", American Journal of Physics 66, 851 (1998). Wineglasses near 630 Hz with quality factor 3,500 to 4,200, brandy glasses near 460 Hz with 1,800 to 2,500. The rim of one glass moved about 4 mm from side to side (2 mm each way) just before it broke; some glasses broke at little more than 2 mm, others survived almost 1 cm from side to side. Thin glasses typically broke at about 125 dB. A brandy glass stored about 0.1 J just before breaking. Copy hosted by Rose-Hulman: https://www.rose-hulman.edu/~moloney/Ph425/ejp_projects_0708/resonant%20wineglass%20excitation%20n%20measurement%20AJP000851.pdf
- With Q = 3,500: a steady push of the same strength would bend the rim 0.6 thousandths of a millimetre; each timed push adds pi times that, 1.8 thousandths; the glass holds about Q/pi = 1,100 pushes; growth takes about 1.8 s per factor e, so "a few seconds".
- "Weight of a sheet of paper": the peak push that holds a swing of size A is 2E/(A x Q), where E is the stored energy. With 0.1 J at 2 mm each way, that is 0.040 to 0.056 N for the brandy glass (Q 1,800 to 2,500), the weight of 4 to 6 g, and 0.029 N, about 3 g, for a glass that rings as long as a wineglass (Q 3,500). An A4 sheet weighs 5 g. An estimate, hence "about".
- Left out of the film: the glass's own pitch falls by 1 to 2 Hz as the swing nears breaking (same paper), so the note must slide down very slightly, by 3 to 6 hundredths of a semitone, to stay on time. A note held exactly still would reach only about 40% of the full swing.
- One percent flat: 1/(2 x 0.01 x 3,500) = 1/70 of the peak.
- The shape is the glass's lowest mode (round to oval and back). The view from above is slowed and enlarged about 2.5 times, and says so. The shatter is a 74-frame slow-motion simulation of about 170 rigid shards; the crack pattern is illustrative.
- Unaided voices have done it: https://www.scientificamerican.com/article/fact-or-fiction-opera-singer-can-shatter-glass/ (not claimed in the film).

## London Millennium Bridge (2:37 to 3:50)
- Opened 10 June 2000, closed two days later, reopened February 2002; up to 2,000 people at once; up to about 70 mm of sway; 37 viscous dampers (plus tuned mass dampers, mainly for vertical motion). https://ingenia.org.uk/articles/stabilising-the-london-millennium-bridge/ , https://en.wikipedia.org/wiki/Millennium_Bridge,_London , https://www.taylordevices.com/wp-content/uploads/66-Damper-Retrofit-of-London.pdf (damping 0.5% to about 20% of critical; peak acceleration 0.25 g to 0.006 g; final test with 2,000 people).
- About 160 people as the threshold: https://news.cornell.edu/node/281741 (Strogatz and co-workers, Nature 2005, and the bridge tests).
- The older account says walkers fell into step with the bridge. The film follows the later finding that this is not needed and that average "negative damping" is the trigger: Belykh, Bocian, Champneys, Daley, Jeter, Macdonald and McRobie, Nature Communications 2021, https://pmc.ncbi.nlm.nih.gov/articles/PMC8664840/
- Checked independently (walk.py): a balancing walker, modelled as an inverted pendulum with standard foot placement, gives +180 to +260 N s/m per person at 0.48 Hz and +45 to +270 at 1.03 Hz, the same size as the engineers' measured value of about 300. At 0.48 Hz the answer has the opposite sign if the walker judges speed relative to the deck, so how people sense the motion matters.
- The arrows under the single walker come from that model at 4.5 cm sway, with two steps a second. The walker's body motion is a motion-capture walk with the sway added.
- The growth graph solves the sway equation with damping that falls to zero at 160 people and small random forcing; people join steadily. Sway is capped at 70 mm.
- Soldiers: the order to break step followed the Broughton bridge collapse of 1831 (74 men; a badly made bolt failed). https://en.wikipedia.org/wiki/Broughton_Suspension_Bridge
- The bridge, crowd and skyline are simplified models. The sway in the crowd shot is true to scale.

## Tacoma Narrows (3:30 to 3:39)
- The final twisting was self-excited flutter, not simple resonance: Journal of Fluid Mechanics 2022, https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C2CFEF100A9D081515C09310070BEEEB/S0022112022007480a.pdf/ ; Billah and Scanlan, American Journal of Physics 1991.
- Reconstruction: 853 m span, two half-waves along the deck, 0.2 cycles a second, up to 38 degrees of twist (up to about 45 degrees was recorded).
