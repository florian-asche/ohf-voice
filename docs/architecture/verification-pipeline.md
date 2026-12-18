# Verification pipeline (beta): second wake word verification

The standard pipeline, plus the [Voice Support app](../components/voice-support/behavior.md), which answers three questions: was it really the wake word, where does the command begin, and where does it end.

## Requirements

| Part | Needed |
|---|---|
| Home Assistant | 2026.12, preview feature `next_generation_voice`, integration `voice_support` |
| App | Voice Support 0.4.0 |
| Satellite | Can send wake word audio (`WAKE_WORD_AUDIO`): ESPHome 2026.12.1, Voice PE firmware 26.12.0 (pre-release), Linux Voice Assistant with voice pipeline *Second-verification* |
| Wake words | **Every** active wake word must be known to the app (`Okay Nabu`, `Hey Jarvis`, `Hey Mycroft`); otherwise nothing is verified |

Home Assistant tells the satellite on subscribing whether it wants wake word audio, and subscribes again when the answer changes.

## Sequence

```mermaid
sequenceDiagram
  participant S as Satellite
  participant HA as Assist pipeline
  participant V as Voice Support
  participant STT
  S->>S: Wake word detected, no wake sound
  S->>HA: start + 1.5 s pre-roll + live audio
  HA->>V: websocket /run: run-start, audio
  alt accepted
    V->>HA: wake-word-end (wake_word_audio_ms)
    HA-->>S: wake word accepted
    HA->>STT: audio from where the wake word ended
    V->>HA: stt-vad-start, stt-vad-end
    HA-->>S: forwards both, then intent and TTS as in standard
  else rejected
    V->>HA: wake-word-rejected (reason)
    HA-->>S: wake word rejected, run ends silently
  end
```

## What changes compared to standard

- The satellite sends the audio from **before** the detection.
- No wake sound, so the command can follow the wake word directly. Music is ducked only on acceptance.
- The satellite waits up to 2 s for the verdict.
- The command starts where the app places the end of the wake word.
- The app, not Home Assistant, ends the command (it gets the audio of **every** run, also without a wake word to check, such as button or follow-up).
- If someone says only the wake word and pauses, the app can report `stt-vad-waiting`; Home Assistant may then play a short sound and listen again (prototype).
- Several satellites with the same wake word: the one that heard it clearest answers.

## Failing open

No app, no verdict, no model, or a crash: the detection counts as the satellite reported it. Only a verifier that said no rejects, or another satellite that heard it better. If the app is unreachable, Home Assistant finds the end of the command itself.

## Code state

On Home Assistant's `dev` branch the audio handling sits in `assist_pipeline/audio_input.py`; release 2026.12.2 does not have this file yet, its verification code is in `default_pipeline.py`. Behavior described here follows the app's protocol and the default branches.
