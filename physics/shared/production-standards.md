# What was asked for every film

These messages from the project owner applied to all films. Times are UTC on 31 December 2026.

## The brief

Project owner, 09:21 UTC:

> [Opening sentence about an unrelated project removed.]
>
> I'm thinking of focusing on a less ambitious problem first - Explain the most crucial physics concepts / experiments served as the cornerstones of modern physics with simple visualizations or visual simulations. An initial list that I curated is below:
>
> * What if I move at the speed of light, what will I see.
> * General Relativity
> * Twin paradox 双生子洋谬
> * What if I pass the black hole horizon, what will I see.
> * What if I am a molecule, what will I see?: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 
> * What if I am an atom, what will I see?
> * What if I am an electron, what will I see?
> * Quantum fluctuations
> * Ising models, ferromagnetism, phase transitions
> * Casmir effect: https://youtube.com/shorts/xZEbQ_VqKTI 
> * Michelson Morrey
> * Gravitational waves
> * Parity non-conversation Lee and Yang: https://youtu.be/3Bd8b6uDjTg
> * Symmtry and Generalized Symmetries
> * Asymptotic Freedom
> * 梯度，旋度
> * Nash equilibrium
>
>
> I want you to work on the following 2 action items:
>
> * Start multiple sessions (one session for each of the topic I listed), and generate a <5 minutes explanatory video or simulation video (depending on the specific task) with full simplicity, clarity, visual intuition, and top-notch cinematic quality. The viewers should feel curious and hooked in the beginning, fully-engaged in the middle, and crystal clear at the end and can explain the topic to the friend in plain English.
> * Perform broad and deep search / research and expand the topic list with important topics, concepts, experiments, etc. that I missed.

## Scientific standard

Project owner, 09:57 UTC:

> All the films have to be subject to the highest standard of scientific rigor / standard. For example, for the film of simulating what we'd be seeing as we move faster and faster till the speed of light, you have to do deep scientific research to find the relevant literatures from credible sources, and derive from first-principle using special relativity to understand what we'll be seeing in that scenario.

## Title

Project owner, 10:30 UTC:

> Please also present the title of the film at the beginning, e.g., "Twin Paradox".

## More films

Project owner, 11:08 UTC:

> Can you also kick off the film production for your expanded list?

## Working notes the film-makers shared

- Read credible primary literature and derive what is shown from first principles.
- Show the title near the start, plainly naming the topic.
- When a viewer would raise an obvious objection, answer it in the film. Prefer the most telling picture to a terse metaphor.
- Pictures: three.js in headless Chromium, or Python renderers, drawing fixed frames that go straight to FFmpeg. 1080p at 30 frames a second takes about 10 to 30 minutes for a four-minute film with four workers.
- Preview the whole film at low resolution first, to catch motion and timing problems.
- Voice: Kokoro, a free synthetic voice, for all films except the final cuts of the two Twin Paradox films, which use Miles from ElevenLabs ([how it was chosen](../twin-paradox/opus5.6-medium/script/voice.md)). Check it by transcribing it again. Words with two pronunciations, such as "close", may need the sounds spelled out.
- Music and effects: made in NumPy and lowered under the voice, at about -14.5 LUFS.
