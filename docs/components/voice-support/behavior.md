<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/components/voice-support/behavior.md">🎯 Target (proposals)</a></p>

# Voice Support app

A second opinion on what satellites hear: was it the wake word, and where does the command begin and end.

| | |
|---|---|
| Repository and app source | [OHF-Voice/app-voice-support](https://github.com/OHF-Voice/app-voice-support) |
| Installed from | official Home Assistant app repository |
| Latest release | 0.4.0 (2026-12-15) |
| Needs | Home Assistant 2026.12, preview feature `next_generation_voice` |

## Connections

| With | How | Data |
|---|---|---|
| Home Assistant (`voice_support` integration) | `GET /info`, one websocket `/run` per interaction, port 10900 | in: `run-start`, 16 kHz audio; out: `wake-word-end` or `-rejected`, `stt-vad-start`, `-waiting` (not yet released), `-end` |
| Browser | web page through ingress | settings, recordings for debugging |

It never talks to satellites directly. Home Assistant asks a satellite for the audio from before the wake word only if the app knows **every** active wake word.

## Inside

```mermaid
flowchart LR
  R[run socket] --> B[audio buffer]
  B --> AR["Arbitration<br/>(several satellites)"]
  AR --> K["Kaldi verifier<br/>4 decodes"]
  K --> P["Parakeet second opinion<br/>and command start"]
  B --> V["Silero VAD + microVAD<br/>command end"]
```

- **Server** reads audio and analyzes it in separate tasks.
- **Arbitration:** runs with the same wake word within 1 s are one utterance; the satellite that heard it clearest is verified and answers.
- **Kaldi** decodes the 1.4 s before the detection as wake phrase, free speech, phrase without its last word, and similar sounding phrases.
- **Parakeet** can overturn a refusal, and for Okay Nabu and Hey Jarvis veto an acceptance. It also places the end of the wake phrase.
- **End of command:** the louder of two voice detectors counts.
- **Debug mode** keeps what satellites heard, for tagging and export.

## Behavior

- Answers within 1.5 s; on any failure the detection stands.
- Sensitivity: *Fewer false wakes*, *Balanced*, *Fewer misses*, also per wake word (not yet released).
- Knows Okay Nabu, Hey Jarvis, Hey Mycroft.
- First start downloads about 174 MB of model.
- Also available as standalone container.

Measurements and details: [upstream README](https://github.com/OHF-Voice/app-voice-support/blob/main/voice_support/README.md).

## Status

How far this page is documented and checked: deep dive [#55](https://github.com/florian-asche/ohf-voice/issues/55), protocol [#97](https://github.com/florian-asche/ohf-voice/issues/97).
