<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/components/home-assistant/behavior.md">🎯 Target (proposals)</a></p>

# Home Assistant (voice parts)

The hub: connects satellites and speech services.

| | |
|---|---|
| Repository | [home-assistant/core](https://github.com/home-assistant/core) |
| Latest release | 2026.12.2 (2026-12-10) |

## Connections by integration

| Integration | Connects to |
|---|---|
| `esphome` | ESPHome satellites, LVA, LPC |
| `wyoming` | Whisper, Speech-to-Phrase, Piper, openWakeWord, Script Agent, Voice Incubator |
| `voice_support` (preview) | Voice Support app |
| `voice_incubator` (custom) | Voice Incubator app |

## Inside

- `assist_pipeline` runs an interaction: wake word (if not on the satellite), speech-to-text, intent, text-to-speech, using the engines configured for that assistant.
- `assist_satellite` is the entity for each satellite: announcements, starting a conversation, asking questions from automations.
- `conversation` hands the text to the built-in agent ([intents](../intents/behavior.md)) or another one.
- The `esphome` integration starts a run when the satellite asks, sends it events, manages wake word selection and timers.
- If several satellites hear one wake word, the first one wins.

## Status

How far this page is documented and checked: deep dive [#46](https://github.com/florian-asche/ohf-voice/issues/46).
