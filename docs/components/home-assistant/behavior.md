# Home Assistant (voice parts)

| | |
|---|---|
| Repository | [home-assistant/core](https://github.com/home-assistant/core) |
| Integrations | `assist_pipeline`, `assist_satellite`, `esphome`, `wyoming`, `conversation`, `voice_support` |
| Latest release | 2026.12.2 (2026-12-10) |

## Behavior

- **Assist pipeline:** a named set of language, STT, conversation agent, TTS and optionally a wake word engine. It runs the stages and emits events, see [standard pipeline](../../architecture/standard-pipeline.md).
- **Assist satellite:** each satellite is an `assist_satellite` entity; it supports announcements, starting a conversation and asking a question from an automation.
- **ESPHome integration:** subscribes to the satellite's voice assistant, starts pipeline runs on its request, returns events, handles wake word selection and timers.
- **Wyoming integration:** adds speech services (STT, TTS, wake word, conversation agent) found by discovery or by address.
- **Voice support integration:** preview feature; sends run audio to the Voice Support app, see [verification pipeline](../../architecture/verification-pipeline.md). With the Supervisor it sets the app up itself; otherwise the app is found by mDNS or entered by address.
- **Conversation:** the built-in agent or any other (LLM, app, custom integration).
