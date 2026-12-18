# Piper

Local text-to-speech.

| | |
|---|---|
| Engine | [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl), v1.9.2 (2026-12-15) |
| Wyoming server | [OHF-Voice/wyoming-piper](https://github.com/OHF-Voice/wyoming-piper), v2.5.7 (2026-12-15) |
| App repository | [home-assistant/addons](https://github.com/home-assistant/addons/tree/master/piper), version 2.5.7 |

## Behavior

- Turns the response text into audio over Wyoming; voices per language, downloaded on demand.
- The app also offers the experimental backend `omnivoice` (slower, more languages, voice cloning).
- The engine uses espeak-ng for phonemes.
- The incubator brings its own Piper.
