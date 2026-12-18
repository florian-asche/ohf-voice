# Linux Voice Assistant (LVA)

Voice satellite for Linux that speaks the ESPHome protocol.

| | |
|---|---|
| Repository | [OHF-Voice/linux-voice-assistant](https://github.com/OHF-Voice/linux-voice-assistant) |
| Latest release | v2.2.1 (2026-12-10) |
| Upstream behavior guide | [docs/behavior.md](https://github.com/OHF-Voice/linux-voice-assistant/blob/main/docs/behavior.md), authoritative for details |

## Connections

| With | How | Direction of data |
|---|---|---|
| Home Assistant | ESPHome API server on port 6053, announced by mDNS | microphone audio out; events, replies, media, timers in |
| Peripherals (usually [LPC](../lva-peripheral-controller/behavior.md)) | websocket server on 6055, localhost by default | state out; commands in |
| Sound server (PulseAudio/PipeWire) | microphone and three players | audio |
| Sendspin player | Unix control socket | play, pause, volume, status |

## Inside

```mermaid
flowchart LR
  M[Microphone] --> V[Mic volume] --> P["Noise suppression /<br/>auto gain (optional)"]
  P --> W[Wake word models]
  P --> S[Stop word]
  P --> C[Conversation handling]
  W --> C
  C <--> A[ESPHome API server] <--> HA[Home Assistant]
  C --> O["Players: music,<br/>assistant, alarm"]
  C <--> X[Peripheral API]
```

- One **audio loop** records blocks of 1024 samples, applies mic volume and optionally WebRTC noise suppression and gain, then feeds conversation handling, wake words and stop word.
- **Wake word models** run only while no conversation is active and are reset afterwards.
- **Conversation handling** is one of several variants: standard, one that also sends the last 1.5 s before the wake word so Home Assistant can verify it, and a not yet implemented incubator variant that falls back to standard.
- **Satellite** code translates between ESPHome messages and these parts, including entities (media player, mute, sensitivities, wake word selection).
- **Timers** are an own list, stored on disk, merged with Home Assistant's after a reconnect.
- **State** that survives restarts is in `preferences.json`: volume, mute, wake words, sensitivities, timers.

## Behavior

- Appears in Home Assistant as an ESPHome device.
- Up to two wake words (microWakeWord or openWakeWord), each with its own sensitivity and assistant.
- Music is ducked (or paused) during a conversation or ringing timer, never ended by the assistant.
- The stop word counts only while a reply, announcement or timer is audible.
- Timers ring also without Home Assistant.
- If the microphone fails or stalls, LVA tries to reopen it or exits so Docker or systemd restarts it.
