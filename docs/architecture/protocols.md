# Protocols

| Protocol | Between | Transport |
|---|---|---|
| ESPHome native API | Satellite ↔ Home Assistant | TCP 6053, protobuf, optional encryption |
| Wyoming | Home Assistant ↔ speech services | TCP, JSON lines + PCM, no authentication |
| Voice Support | Home Assistant ↔ Voice Support app | HTTP `GET /info`, websocket `/run`, port 10900, mDNS `_voice-support._tcp` |
| Voice Incubator | Incubator satellite ↔ app | TCP 6055, mDNS `_voice-incubator._tcp` |
| LVA peripheral API | LPC or own scripts ↔ LVA | Websocket, no authentication, localhost by default |

## ESPHome native API

Voice messages (`api.proto`):

| Message | Purpose |
|---|---|
| `SubscribeVoiceAssistantRequest` | Home Assistant subscribes; flags say for example whether it wants wake word audio |
| `VoiceAssistantRequest` | Satellite starts a run: wake word phrase, audio settings, size of the wake word audio |
| `VoiceAssistantAudio` | Audio, optionally a second channel |
| `VoiceAssistantEventResponse` | Pipeline events to the satellite |
| `VoiceAssistantAnnounceRequest` / `…Finished` | Announcements, start conversation |
| `VoiceAssistantTimerEventResponse` | Timers |
| `VoiceAssistantConfiguration…`, `…SetConfiguration` | Wake words: available, active, downloadable |

Feature flags of a device: voice assistant, speaker, API audio, timers, announce, start conversation, multi-channel audio, wake word audio.

## Other protocols

- Wyoming: [component page](../components/wyoming/behavior.md)
- Voice Support: [PROTOCOL.md](https://github.com/OHF-Voice/app-voice-support/blob/main/voice_support/PROTOCOL.md)
- Voice Incubator: [PROTOCOL.md](https://github.com/OHF-Voice/firmware-voice-incubator/blob/main/PROTOCOL.md). Its introduction says protocol 2, its `HELLO` table and `CONFIG` section say 3.
- Peripheral API: [LVA docs](https://github.com/OHF-Voice/linux-voice-assistant/tree/main/docs/peripheral_api)
