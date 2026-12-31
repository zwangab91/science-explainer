# Fact check: What If You Were a Proton in a Collider?

**Verdict: one small correction needed.** One number is given as a fixed value when it is the top of a range. It needs the words "up to". Everything else checked out, including the central claim that a fast ball measures flat but looks round.

**Update, 31 December 2026, 20:15 UTC: no further correction needed.** The corrected film now says "up to fifty times hotter" and the label reads "glows like up to 290,000 K", so error 1 is fixed. I also checked the film against CERN's long shutdown, described below.

## The shutdown
The collider stopped at the end of June 2026, its magnets have been at room temperature since September, and it restarts in mid 2030. I went through all the narration and every label in the corrected film for lines that this makes untrue.

- **0:27 to 0:34, "The Large Hadron Collider: a ring, twenty-seven kilometers around, buried under the border":** still true. The machine is there, and nothing says it is running now.
- **0:35, "At full power, you are very nearly as fast as light":** still true. It states its own condition.
- **1:05 to 1:10, "a steel pipe, near absolute zero", and 1:28 to 1:33, "the walls are within twenty degrees of absolute zero":** these are the only lines that differ from the machine as it stands today. They describe what a circulating proton meets, and protons circulate only when the ring is cold. Inside the film's story they are right.
- **Labels:** none says the collider is running now. "Walls: 5 to 20 K" belongs to the same cold, running ring.

Checked 31 December 2026 by a Claude (Opus 5.6) that did not make the film. I read the full narration, looked at a frame every 3 seconds, and recalculated the relativity, the light and the collision numbers with my own code.

## Real errors

### 1. "Fifty times hotter than the surface of the Sun"
- **When:** narration 1:33.0 to 1:37.9; label "Glows like 290,000 K" on screen from about 1:33 to 1:38.
- **Said:** "Around most of the ring, the walls are within twenty degrees of absolute zero. Yet to you, they would glow like something fifty times hotter than the surface of the Sun."
- **Why it is wrong:** fifty times holds only for the warmest walls (20 K), seen exactly straight ahead. CERN runs these walls at 5 to 20 K. Straight ahead, that gives 72,000 to 290,000 K, or 13 to 50 times the Sun's surface. Walls beside you look half as hot as those ahead, yet the label sits under a picture that includes "beside you" and "behind you". The film's own notes give the full range, but the film shows only the maximum.
- **Source:** CERN vacuum system review ("operates from 5 K to 20 K"), https://arxiv.org/abs/1705.09499 , and the Doppler factor 2 x 7,247 for light from straight ahead.
- **Suggested fix, narration:** "Yet to you, they would glow like something up to fifty times hotter than the surface of the Sun."
- **Suggested fix, label:** "Glows like up to 290,000 K".

## What I recalculated or confirmed
| In the film | Result |
|---|---|
| Three meters behind light after one second | 2.85 m. Correct. |
| Light gets most of the way to the Moon | 78%. Correct. |
| A lap is less than four meters, like a hula hoop | 3.68 m, a hoop 1.17 m wide. Correct. |
| Ten hours last five seconds | 4.97 s. The clocks on screen match (9:39:13 against 4.8 s). |
| A hundred million times thinner; Earth-size gives 12 cm | 1.05e8, and 12.1 cm. Correct. |
| Everything crowds into one bright point | Correct. My estimate of its visible light is about 0.3 to 2 times sunlight, so "blazing" is fair. |
| A ball at any speed still looks round | Correct. My own light-delay calculation at 95% of light speed gives an outline as wide as the ball at rest. |
| How far the ball seems to turn at 50%, 80% and 95% | The dividing line sits where theory puts it in the frames I measured. |
| Penrose and Terrell, 1959; Vienna, 2025 | Correct. The Vienna team used short laser flashes and a fast camera to mimic a light speed under 2 m/s. |
| Main quarks squeezed, slowest gluons a haze | Correct: these slow particles "contribute a cloud which does not Lorentz contract". |
| About 60 collisions per crossing | CERN gives about 60 for normal running. Correct. |
| Billions of crossings before a hit | 160 billion protons / 60 = 2.7 billion. Correct for that bunch size. |
| One Higgs boson in about a billion collisions | 58.2 pb out of about 78 mb is 1 in 1.3 billion. Correct. |

## Acceptable simplifications
- Billions of crossings take longer than one ten-hour stay, since a proton makes about 0.8 billion at the two main experiments in that time. Most protons are never used. "Usually, you don't meet it at all" covers this.
- Anton Lampa described part of the effect in 1924, before Penrose and Terrell.
- A few parts of the ring are at room temperature and would look hotter still. The film says "most of the ring".
- Most collisions are gentler than the head-on one shown, and not all of the energy becomes new particles.
- Eyes on a proton are imagined, and the film says so on screen.

## Optional polish
- A line in the video description, or a small caption at 0:27 to 0:34: "Shown as it ran until June 2026. It restarts in 2030 after an upgrade." The maker's notes already say this.

## Not verified
- The bunch size of 160 billion protons in 2026: CERN's report would not load. "More than a hundred billion" is safe either way.

## Sources I opened
- CERN Courier on the shutdown, 13 November 2026 (magnets warm since September, no beam until 2030): https://cerncourier.com/a/a-shutdown-in-name-only/
- CERN, 31 August 2026 (restart in mid 2030): https://home.cern/all-cern-accelerators-now-on-the-road-to-hilumi/
- LHC vacuum system and beam screen: https://arxiv.org/abs/1705.09499
- Vienna experiment: https://arxiv.org/abs/2409.04296 and https://www.tuwien.at/en/tu-wien/news/news-articles/news/spezielle-relativitaetstheorie-sichtbar-gemacht
- Slow particles do not contract, Susskind, section 2: https://arxiv.org/abs/hep-th/9409089
- CERN on 2025 running: https://home.cern/lhc-delivers-record-number-particle-collisions-2025/
- CERN on the end of the Run 3 proton program: https://home.cern/accelerator-report-from-protons-to-ions-the-lhc-and-its-injectors-prepare-for-the-run-3-finale/
- ATLAS, Higgs production at 13.6 TeV: https://atlas.cern/Updates/Briefing/Run3-Higgs
