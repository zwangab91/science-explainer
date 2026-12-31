# Working notes for "Antimatter"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: a banana makes antimatter; the electron's twin; Dirac's equation gives two answers (square room, 3 or -3); full staircase and the "hole"; Anderson's 1932 track and the lead plate; PET scan; antihydrogen; anti-banana; back to the fruit bowl.
- Reusable: Blender plates (kitchen with banana, palm-up hand, 1928 desk, PET room, light bulb on/off), handwriting on paper (gfx.py), staircase of balls (stairs.py), cloud chamber with computed curves, simulated PET scan (phys_pet.py).
- Picture trap: a marker that glides with a moving gap crosses the ball sliding the other way. Fade it and jump to the new gap.
- Physics traps: the banana rate is one positron per 2 to 4.5 hours, depending on which potassium-40 branch is used, so say "every few hours" (the popular "every 75 minutes" is too fast). Body: one per 22 to 49 s. Anderson was not guided by Dirac. His particle went UP through the lead. Dirac first hoped the hole was a proton. The Dirac sea is only a historical picture; modern theory does not need it. Annihilation usually gives two gammas, sometimes three. The bomb figure (5 megatons) is total energy, not all blast. Nobody has made an anti-banana, so say "as far as we know".
- CERN's antimatter source has been off since 31 August 2026 and restarts from 2028, so never say CERN "makes" antihydrogen "today"; say "has made".
- Trick: to change a narration line without touching the picture, pad it to the old line's slot (SLOT in vo.py) and copy the video stream.
