<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/architecture/connections.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Applications and their connections

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟡 | Voice Support takes over more audio work and becomes required | [A leaner pipeline](../improvements/architecture/leaner-pipeline.md) |
> | 🟡 | Partial transcripts from speech-to-text | [Second check by transcript](../improvements/wake-word/check-by-transcript.md) |
> | 🔴 | Streaming wake word detection in Home Assistant (openWakeWord); only verification stays | [A leaner pipeline](../improvements/architecture/leaner-pipeline.md) |
> | 🔵 | Sendspin owns the media player, with a fallback server without Music Assistant | [Media player independent from voice](../improvements/architecture/separate-media-player.md) |
> | 🔵 | Stop a ringing timer over the satellite connection | [Stop the ringing from anywhere](../improvements/timers/stop-ringing.md) |
> | 🔵 | A separate Voice V2 alpha app | [Voice V2 alpha](../improvements/architecture/voice-v2-alpha.md) |
> | 🔵 | Voice ID in the voice app | [Set up your voice](../improvements/voice-id/set-up-your-voice.md) |
> | 🔵 | Audio streams both ways between satellite and Home Assistant | [New ESPHome voice component](../improvements/architecture/new-esphome-voice-component.md) |
> | 🟣 | Voice app synchronizes timers with Core and proxies announcements | [Timers and announcements move into the voice app](../improvements/timers/timers-in-the-voice-app.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


The **satellite** is the device in the room. Home Assistant is the hub for most applications; the Voice Incubator app talks to its satellites directly.

## Map

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  subgraph Room["In the room"]
    PE["Voice PE / ESPHome"]
    LVA["Linux Voice Assistant"]
    LPC["LVA Peripheral Controller"]
    IS["Incubator satellite"]
  end
  HA["Home Assistant"]
  subgraph Apps["Apps next to Home Assistant"]
    VS["Voice Support<br/>verification, later audio processing and Voice ID"]
    VI["Voice Incubator"]
    STT["Whisper / Speech-to-Phrase<br/>partial transcripts"]
    TTS["Piper"]
    WW["openWakeWord<br/>streaming detection"]
    SA["Script Agent"]
    SS["Sendspin<br/>playback and ducking"]
    V2["Voice V2 alpha app"]
    LA["Local Audio player"]
  end
  MA["Music Assistant"]
  PE <-->|"ESPHome API: stop ringing, timer list"| HA
  LVA <-->|"ESPHome API: stop ringing"| HA
  LPC <-->|peripheral API v2| LVA
  LPC <-->|ESPHome API| HA
  HA <-->|"websocket /run"| VS
  HA <-->|Wyoming| STT
  HA <-->|Wyoming| TTS
  HA <-->|Wyoming| WW
  HA <-->|Wyoming| SA
  IS <-->|own TCP protocol| VI
  VI <-->|websocket API| HA
  HA <-->|Wyoming| VI
  PE -.->|voice activity| SS
  LVA -.->|voice activity| SS
  V2 -.-> HA
  LVA <-->|control socket| LA
  MA <-->|Sendspin| LA
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class LPC,IS,HA,VI,TTS,SA,PE,LVA,LA,MA now
  class VS,STT wip
  class SS,V2 filed
  class WW gone
```

The Assist Satellite app is Linux Voice Assistant running on the Home Assistant machine.

## Every connection

| From → to | Protocol | Listens on | Found by | What goes over it |
|---|---|---|---|---|
| Home Assistant → ESPHome satellite, LVA | ESPHome native API | satellite, 6053 | mDNS | audio, events, wake word selection, timers, announcements, entities |
| Home Assistant → LPC | ESPHome native API | LPC, 6054 | mDNS | LEDs, buttons, sensors, child lock |
| LPC → LVA | peripheral API v2 (websocket) | LVA, 6055 | configured host and port | assistant state to LPC, button commands to LVA |
| Home Assistant → Voice Support | HTTP `/info`, websocket `/run` | app, 10900 | Supervisor or mDNS `_voice-support._tcp` | one run's audio, verdict and command boundaries |
| Home Assistant → Speech-to-Phrase, Whisper | Wyoming | app, 10300 | Supervisor discovery | audio in, text out |
| Home Assistant → Piper | Wyoming | app, 10200 | Supervisor discovery | text in, audio out |
| Home Assistant → openWakeWord | Wyoming | app, 10400 | Supervisor discovery | audio in, detection out |
| Home Assistant → Script Agent | Wyoming | app, 10500 | Supervisor discovery | sentence in, answer out |
| Speech-to-Phrase, Script Agent → Home Assistant | Home Assistant API | Home Assistant | Supervisor | names, sentences, scripts |
| Voice Incubator → satellite | own TCP protocol | **satellite**, 6055 | mDNS `_voice-incubator._tcp` | wake word models, call audio, playback, events |
| Voice Incubator → Home Assistant | websocket API | Home Assistant | Supervisor, or URL and token | names, actions, intents, TTS, conversation |
| Home Assistant → Voice Incubator | Wyoming | app, 10800 | Supervisor discovery | STT, TTS, conversation for other satellites |
| Linux Voice Assistant → [Local Audio](../components/local-audio/behavior.md) | Unix control socket, same host | `/run/sendspin-cli/socket/control.sock` | configured directory | player state, play/pause, volume; ducking |
| Music Assistant → Local Audio | Sendspin | player, 8928 | mDNS | music |

Ports are the defaults; apps run by the Supervisor may not publish them on the host.

Port 6055 appears twice with different meanings: LVA's peripheral API and the incubator satellite's protocol.

## Authentication

| Connection | Protection |
|---|---|
| ESPHome API | optional encryption key |
| Wyoming | none |
| LVA peripheral API | none; LVA listens on localhost by default, the Assist Satellite app on all addresses (`peripheral_host: 0.0.0.0`) |
| Voice Incubator web UI and Wyoming, standalone | none |

## ESPHome API: the voice messages

| Message | Purpose |
|---|---|
| `SubscribeVoiceAssistantRequest` | Home Assistant subscribes; flags say for example whether it wants the audio from before the wake word |
| `VoiceAssistantRequest` | the satellite starts a run: wake word phrase, audio settings |
| `VoiceAssistantAudio` | audio, optionally a second channel |
| `VoiceAssistantEventResponse` | events to the satellite |
| `VoiceAssistantAnnounceRequest` / `…Finished` | announcements, start conversation |
| `VoiceAssistantTimerEventResponse` | timers |
| `VoiceAssistantConfiguration…`, `…SetConfiguration` | wake words: available, active, downloadable |

## Protocol specifications

- [Voice Support PROTOCOL.md](https://github.com/OHF-Voice/app-voice-support/blob/main/voice_support/PROTOCOL.md)
- [Voice Incubator PROTOCOL.md](https://github.com/OHF-Voice/firmware-voice-incubator/blob/main/PROTOCOL.md) (its introduction says protocol 2, its `HELLO` table and `CONFIG` section say 3)
- [LVA peripheral API](https://github.com/OHF-Voice/linux-voice-assistant/tree/main/docs/peripheral_api)
- [Wyoming](../components/wyoming/behavior.md)

## Status

How far this page is documented and checked: architecture [#103](https://github.com/florian-asche/ohf-voice/issues/103), ESPHome voice API [#91](https://github.com/florian-asche/ohf-voice/issues/91), hardware check [#107](https://github.com/florian-asche/ohf-voice/issues/107), media playback [#109](https://github.com/florian-asche/ohf-voice/issues/109).
