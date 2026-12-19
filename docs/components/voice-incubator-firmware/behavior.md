<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/voice-incubator-firmware/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Voice Incubator firmware

> **What changes here:** nothing planned.


ESPHome firmware for incubator satellites.

| | |
|---|---|
| Repository | [OHF-Voice/firmware-voice-incubator](https://github.com/OHF-Voice/firmware-voice-incubator) |
| Install page | [Voice PE](https://ohf-voice.github.io/firmware-voice-incubator/voice-pe/) |
| Version | no versioned firmware release (the release `xmos-1.3.121` is XMOS firmware); `main` at 4769443 |

## Connections

One TCP server on port 6055 for **one** app at a time, announced as `_voice-incubator._tcp`. A frame is type (1 byte), length (2 bytes), payload (up to 4096 bytes); audio is 16-bit mono PCM, everything else JSON.

| Direction | Messages |
|---|---|
| Satellite → app | `HELLO`, `CALL_START`, `AUDIO_IN`, `AUDIO_IN_AEC`, `CALL_END`, `STATUS`, `PLAYBACK_DRAINED`, `MODEL_RESULT`, `DEVICE_EVENT`, monitoring audio and `WAKE_REPORT` |
| App → satellite | `AUDIO_OUT`, `AUDIO_OUT_END`, `EVENT`, `HANGUP`, `MONITOR`, `CONFIG`, `MODEL_START`/`DATA`/`END`/`CLEAR` |

## Inside

- The component `voice_incubator` replaces ESPHome's `voice_assistant`.
- Own **wake word detector** (`mixednet` executor) runs models the app pushed; none are compiled in.
- On the Voice PE: calls stream channel 0, wake words are detected on the echo-cancelled channel 1, which is also recorded for speaker identification.

## Life of a connection

```mermaid
sequenceDiagram
  participant S as Satellite
  participant A as App
  A->>S: connect
  S->>A: HELLO (abilities)
  A->>S: CONFIG, MODEL_CLEAR, models
  S->>A: MODEL_RESULT
  S->>A: CALL_START, audio
  A->>S: EVENT, AUDIO_OUT, HANGUP
```

## Behavior

- Music comes from Music Assistant through a Sendspin client on the device. It is lowered by 20 dB, not paused, during a call, a ringing timer, an announcement and the intercom.
- A call starts with a wake word, the button (`manual`), a follow-up or "stop".
- Pre-roll of 1.5 s ends at the detection.
- Without a hang-up the satellite ends the call itself after 30 s.
- A wake word during a call is ignored, except "stop" while a reply plays.
- The app's events drive the LED ring (listening, processing, timers, night mode, …).
- Extras: microphone monitoring for the app's test page, intercom.
- Built for the Voice PE; ESP32-S3-BOX-3 is planned, Linux is possible by protocol but does not exist yet.

Specification: [PROTOCOL.md](https://github.com/OHF-Voice/firmware-voice-incubator/blob/main/PROTOCOL.md).

## Status

How far this page is documented and checked: deep dive [#64](https://github.com/florian-asche/ohf-voice/issues/64), device protocol [#100](https://github.com/florian-asche/ohf-voice/issues/100).
