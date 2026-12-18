# Voice Incubator integration

Home Assistant side of the incubator: a device and timers per satellite.

| | |
|---|---|
| Repository | [OHF-Voice/integration-voice-incubator](https://github.com/OHF-Voice/integration-voice-incubator) |
| Latest release | 0.3.2 (2026-12-16) |
| User guide | [GUIDE.md](https://github.com/OHF-Voice/integration-voice-incubator/blob/main/GUIDE.md) |

## Behavior

- Set up automatically when the app connects (single instance).
- Gives each satellite a device and its timers.
- Runs Assist's intents for the app, so the app does not reimplement them.
- Provides actions such as `voice_incubator.ask_question`.
- Depends on `conversation`, `intent`, `timer_list`, `tts`, `websocket_api`.
