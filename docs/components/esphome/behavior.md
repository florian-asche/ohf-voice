<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/components/esphome/behavior.md">🎯 Target (proposals)</a></p>

# ESPHome voice assistant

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
