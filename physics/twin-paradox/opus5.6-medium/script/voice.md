# Choosing the voice

The earlier cuts were read by Kokoro, a free synthetic voice. The project owner found it mechanical and asked for a natural voice with natural pauses, like the human narrator of a [3Blue1Brown film](https://www.youtube.com/watch?v=j2OwxOGwadU).

The film-maker recorded the same 40-second passage with a shortlist of 15 voices from the ElevenLabs library, and the project owner listened to them and chose **Miles** ("Miles - Clear Explainer Narrator", model `eleven_v4`). The film-maker can't hear, so it measured the samples:

| | Kokoro, earlier cut | Miles, sample | Miles, in the 11:08 cut | 3Blue1Brown, human |
|---|---|---|---|---|
| Phrases that end on a falling pitch | 77% | 56% | 56% | 55% |
| Similarity of one phrase's melody to the next (lower is more natural) | 0.35 | 0.01 | 0.11 | 0.11 |
| Average phrase length | 1.5 s | 3.1 s | 2.3 s | 2.9 s |

What made the difference besides the voice itself:

- **Script:** connected, spoken sentences instead of runs of eight words.
- **Recording:** whole passages in one take, never sentence by sentence.
- **Pace:** passages are slowed by 3.5 to 10% by difficulty, a few key sentences a little more, and longer pauses follow the key results only.
- **Numbers:** each one appears on screen on its spoken word, from the letter times that come with the recording.

The recorded takes are in the rebuild package, so making the film again needs no ElevenLabs account. The voice samples are not published.
