# Whisper

General speech-to-text.

| | |
|---|---|
| Repository | [OHF-Voice/wyoming-faster-whisper](https://github.com/OHF-Voice/wyoming-faster-whisper), v3.13.0 (2026-12-15) |
| App repository | [home-assistant/addons](https://github.com/home-assistant/addons/tree/master/whisper), version 3.10.0 |

## Behavior

- Open-vocabulary speech-to-text over Wyoming, based on faster-whisper; for some languages the app picks other models.
- Model `auto`: `tiny-int8` on ARM, `base-int8` otherwise (where Whisper is used).
- By default it transcribes after the audio ends, so Home Assistant finds the end of the command. With `--vad-endpointing` the server ends it itself.
