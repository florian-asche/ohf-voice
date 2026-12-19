<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/architecture/connections.md">🎯 Target (proposals)</a></p>

# Applications and their connections

The **satellite** is the device in the room. Home Assistant is the hub for most applications; the Voice Incubator app talks to its satellites directly.

## Map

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
    VS["Voice Support"]
    VI["Voice Incubator"]
    STT["Whisper / Speech-to-Phrase"]
    TTS["Piper"]
    WW["openWakeWord"]
    SA["Script Agent"]
    LA["Local Audio player"]
  end
  MA["Music Assistant"]
  PE <-->|ESPHome API| HA
  LVA <-->|ESPHome API| HA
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
  LVA <-->|control socket| LA
  MA <-->|Sendspin| LA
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
