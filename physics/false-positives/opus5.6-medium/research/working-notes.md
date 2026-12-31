# Working notes for "False Positives"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


- Length 3:50, 1080p24, captions track inside the mp4.
- Story: a 99% accurate test says positive; the 1978 Harvard puzzle; 10,000 people in a night square, 10 sick; the test sweeps over them, 110 light up; they step forward; only 10 are really sick (9%). Why: the healthy group is so big. Two different questions; smoke alarm; the test is not useless (1 in 1,000 becomes 1 in 11, or 1 in 100,000 after a negative); a walk along a ruler where every positive is the same step (odds times 99); second test 91%; symptoms 92%; mammograms 116 called back, 5 cancers, 111 false alarms.
- Reusable (web/): crowd.js draws 10,000 people walking and standing (posed Microsoft Rocketbox people, full meshes near the camera, baked picture cards far away), a square with lit buildings, a sweeping light, a halo per person. plate.js puts smoke, fire and a blinking light on Blender pictures. bl/ has a kitchen with a smoke alarm and a test cassette.
- Physics and statistics traps: "99% accurate" must mean both sensitivity and specificity, and the film says so. The second-test answer (91%) needs independent errors. The Harvard answer (2%) assumes the test never misses, because the original question gave no sensitivity. 60 people were asked in 1978, 11 were right, 27 said 95%. The smoke alarm poll let people name several causes, so use the survey's own wording.
- Health films: say on screen that a positive still needs checking, so nobody reads the film as advice to skip a test.
- Check on screen: when a number is announced for a crowd, count how many of those people the camera really shows (render.mjs ... chk=1 prints it). Wide shots had cut off some of the 10, and later some of the 116.
- Render traps: the cloud's own browser adds --font-render-hinting=none --disable-lcd-text --force-color-profile=srgb, and the public Chrome build does not, so lettering shifted by a pixel or two in the rebuild until render.mjs passed these flags itself. ffmpeg -shortest with a captions track cut off the film at the last caption: give the length with -t. Making mipmaps on every draw into a texture atlas took 80 s: make them once at the end. Paths with a space need decodeURIComponent on import.meta.url.
- Frames: about 45 min for 5,525 with 4 workers. rend.sh skips frames that exist, so delete only the shot you changed.
