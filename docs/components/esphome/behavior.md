<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/esphome/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# ESPHome voice assistant

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟣 | Timers come from the voice app | [Timers and announcements move into the voice app](../../improvements/timers/timers-in-the-voice-app.md) |
> | 🔴 | UDP audio is deprecated (state Streaming) | [A leaner pipeline](../../improvements/architecture/leaner-pipeline.md) |
> | 🔴 | Answer audio for `speaker:` is deprecated (state Responding) | [A leaner pipeline](../../improvements/architecture/leaner-pipeline.md) |
> | 🟡 | Wake words from the device's own playback are ignored | [Better Voice PE audio](../../improvements/audio/voice-pe-audio.md) |
> | 🔵 | Stop a ringing timer, both directions | [Stop the ringing from anywhere](../../improvements/timers/stop-ringing.md) |
> | 🟣 | Load timers after connecting | [Timers survive a restart](../../improvements/timers/survive-restart.md) |
> | 🔵 | Answer audio over the open connection (state Responding) | [Stream the answer](../../improvements/transport/stream-the-answer.md) |
> | 🔵 | A second voice component: audio both ways, flexible events | [New ESPHome voice component](../../improvements/architecture/new-esphome-voice-component.md) |
> | 🔵 | Music playback can be removed from the ESPHome protocol | [Media player independent from voice](../../improvements/architecture/separate-media-player.md) |
> | 🟣 | Sends a score with every run | [The nearest satellite answers](../../improvements/wake-word/satellite-selection.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


Components that turn an ESP32 device into an Assist satellite.

| | |
|---|---|
| Repository | [esphome/esphome](https://github.com/esphome/esphome) |
| Components | `voice_assistant`, `micro_wake_word` |
| Client library | [aioesphomeapi](https://github.com/esphome/aioesphomeapi) v46.35.1 (2026-12-17) |
| Latest release | 2026.12.1 (2026-12-16) |

## Connections

| With | How | Data |
|---|---|---|
| Home Assistant | ESPHome native API | run requests and audio out; events, announcements, timers, wake word selection in |
| Other components on the device | microphone, speaker or media player, `micro_wake_word` | audio and detections |

Only **one** API client can subscribe to the voice assistant; a second one is refused.

## The two components

**`micro_wake_word`** runs wake word models on the device in its own task. Each model has a probability cutoff and a sliding window: it fires when the average over the window reaches the cutoff. An optional voice activity model must also hear speech. Models can be enabled and disabled at runtime (used for "stop").

**`voice_assistant`** is a state machine that runs one interaction and fires triggers that the device's YAML reacts to.

## State machine

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> StartMicrophone: wake word, button or continuous
  StartMicrophone --> StartPipeline: microphone runs
  StartPipeline --> Starting: request sent
  Starting --> Streaming: Home Assistant accepts
  StartPipeline --> Streaming: with wake word audio, at once
  Streaming --> AwaitingResponse: end of speech
  AwaitingResponse --> Responding: answer arrives
  Responding --> ResponseFinished: playback done
  ResponseFinished --> Idle
  ResponseFinished --> StartMicrophone: follow-up question
  Streaming --> Idle: stop, error or rejected
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class Streaming wip
  class Responding idea
```

State names are simplified.

## Behavior

- **Request:** carries the conversation id, flags (use Home Assistant's wake word engine, use voice activity detection), audio settings and the wake word phrase.
- **Audio:** over the API connection, two channels if the device has them; over UDP (to be deprecated) only one.
- **Wake word audio:** with `wake_word_audio` configured the device keeps a ring buffer while idle, sends it with the request when Home Assistant asked for it, streams at once and waits for the verdict. No verdict in time ends the run with `wake-word-verification-timeout`.
- **Response:** played by a media player (URL) or speaker (audio data). The microphone stays closed until the own response has finished.
- **Errors:** wake word timeouts are ignored; a missing wake word engine stops listening until started again; an error during an answer the media player already has is ignored.
- **Conversation id:** kept for follow-ups and reset after a timeout.
- **Timers:** the component keeps the list sent by Home Assistant and ticks it locally.
- **Triggers** for YAML include `on_listening`, `on_stt_vad_start`/`_end`, `on_intent_progress`, `on_tts_start`, `on_end`, `on_error`, `on_wake_word_rejected`, `on_timer_*`.

## Status

How far this page is documented and checked: deep dive [#43](https://github.com/florian-asche/ohf-voice/issues/43).
