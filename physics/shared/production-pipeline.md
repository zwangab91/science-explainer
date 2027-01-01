# How the films were made: working notes

What the film-makers learned and passed on to each other. Each film also has its own working notes in its `research` folder.

## The rigor standard

- Research credible literature and derive what is shown from first principles, not from an artist's impression.
- How the symmetry film met it: solve the physics for each scene (equations of motion, Maxwell, London), test conservation laws and field equations numerically, measure on-screen numbers from the geometry, and ship a sources sheet that lists simplifications.
- Drive every moving marker or gauge from the same formula as the number shown next to it, and label a measured distance by what it was measured between.
- Show the film's title at the beginning, plainly naming the topic.

## Pipeline

**Render**
- three.js in headless Chrome with software drawing (SwiftShader): 1080p30, 4 parallel workers, about 5 frames/s, so 10 to 30 min for a four-minute film. Heavy 3D (grass, shadows, bloom, motion blur) runs near 1 frame/s, so preview the whole film at 640 px and 8 fps first (about 5 min).
- moderngl with EGL on the CPU is often faster: 0.15 to 3 s a 1080p frame per core.
- Photoreal stills: `pip install bpy` (Blender, Cycles). 1 to 3 min per 1080p frame, so render plates with separate light passes and composite the animation. Far too slow for whole films.
- UnrealBloomPass with split-screen: reset the render target viewport to full size before bloom, or ghost images appear.
- Earth textures: npm package three-globe. Fonts: npm @fontsource.

**Voice and sound**
- All films except the final cuts of the two Twin Paradox films: Kokoro (pip kokoro-onnx, model files from its GitHub releases), voice af_heart, speed about 0.94. It misreads names and years: spell years out and pass phonemes for names.
- The two Twin Paradox films: Miles from ElevenLabs. Whole passages in one take, connected sentences, slower where it is hard, and long pauses only after key results. See [how the voice was chosen](../twin-paradox/opus5.6-medium/script/voice.md).
- Proofread by transcribing: pip sherpa-onnx with the whisper-base.en archive from its GitHub releases.
- Music and effects: synthesized in numpy, ducked under the voice, about -14.5 LUFS.

**Exact rebuilds**
- The cloud machine's google-chrome is a launcher that drops --use-angle=swiftshader. Stock Chrome for Testing 159.0.8154.112 matches it byte for byte only with --enable-unsafe-swiftshader and WITHOUT --use-angle=swiftshader.
- Inter and JetBrains Mono came from system fonts, unhinted: ship the files plus a fonts.conf that turns hinting off.
- The first frame after launch can differ slightly, so draw one run-up frame.
- Kokoro, numpy sound and single-threaded or crf x264 were bit-identical on the same type of machine. x264 with a bitrate cap and several threads is not.
- For films with compiled C, name the processor type (-march) instead of "native".
- Storing an mp4 in some cloud folders adds a small provenance (C2PA) block, so compare streams (`ffmpeg -c copy -f streamhash`), not files.
