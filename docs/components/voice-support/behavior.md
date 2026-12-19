<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/voice-support/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Voice Support app

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟡 | Out of preview, tested with Voice PE | [Wake word verification for everyone](../../improvements/wake-word/verification-rollout.md) |
> | 🟡 | Takes over splitting and end of speech from Home Assistant | [A leaner pipeline](../../improvements/architecture/leaner-pipeline.md) |
> | 🟡 | Second check by partial transcript | [Second check by transcript](../../improvements/wake-word/check-by-transcript.md) |
> | 🟢 | Only verifies the wake word for such agents | [Audio in and out for conversation agents](../../improvements/conversation/audio-in-audio-out.md) |
> | 🔵 | Gain and noise filtering | [Audio processing in the app](../../improvements/audio/processing-in-app.md) |
> | 🔵 | Voice ID | [Set up your voice](../../improvements/voice-id/set-up-your-voice.md) |
> | 🔵 | Could include the fallback Sendspin server as a library | [Media player independent from voice](../../improvements/architecture/separate-media-player.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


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

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  R[run socket] --> B[audio buffer]
  B --> AR["Arbitration<br/>(several satellites)"]
  AR --> K["Kaldi verifier<br/>4 decodes"]
  K --> P["Parakeet second opinion<br/>and command start"]
  B --> V["Silero VAD + microVAD<br/>command end"]
  B -.-> AP["Gain and noise filtering"]
  B -.-> ID["Who is speaking"]
  P -.-> PT["Check by partial transcript"]
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class R,B,AR,K,P now
  class V,PT wip
  class AP,ID filed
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
