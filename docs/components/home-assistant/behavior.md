<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/home-assistant/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Home Assistant (voice parts)

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟡 | Timer lists for all satellites, visible on dashboards | [Timers on dashboards](../../improvements/timers/on-dashboards.md) |
> | 🟡 | Audio processing moves out of the pipeline | [A leaner pipeline](../../improvements/architecture/leaner-pipeline.md) |
> | 🟡 | Partial transcripts in the pipeline | [Second check by transcript](../../improvements/wake-word/check-by-transcript.md) |
> | 🟡 | Internal URL for satellite media | [Reachable answer audio](../../improvements/transport/reachable-answer-audio.md) |
> | 🟡 | Clean-up of debug recordings | [Clean up debug recordings](../../improvements/other/debug-recordings.md) |
> | 🟢 | Conversation agents that hear and speak | [Audio in and out for conversation agents](../../improvements/conversation/audio-in-audio-out.md) |
> | 🔵 | Stop a ringing timer from the UI | [Stop the ringing from anywhere](../../improvements/timers/stop-ringing.md) |
> | 🔵 | Voice ID per person | [Set up your voice](../../improvements/voice-id/set-up-your-voice.md) |
> | 🔵 | Activity shows who spoke | [See who spoke](../../improvements/voice-id/see-who-spoke.md) |
> | 🔵 | Sentences and automations per person | [Personal commands](../../improvements/voice-id/personal-commands.md) |
> | 🔵 | Sentence triggers move to the conversation agent | [Flexible sentence triggers](../../improvements/conversation/sentence-triggers.md) |
> | 🔵 | Template function `exposed_entities` | [Template function for exposed entities](../../improvements/other/exposed-entities.md) |
> | 🔵 | Better setup wizard | [A better setup wizard](../../improvements/setup/setup-wizard.md) |
> | 🟣 | Timers and announcements leave Core for the voice app | [Timers and announcements move into the voice app](../../improvements/timers/timers-in-the-voice-app.md) |
> | 🟣 | Commands like "stop" handled by context | [Commands depend on the context](../../improvements/conversation/stop-by-context.md) |
> | 🔵 | Could include the fallback Sendspin server as a library | [Media player independent from voice](../../improvements/architecture/separate-media-player.md) |
> | 🟣 | Picks the best satellite instead of the first | [The nearest satellite answers](../../improvements/wake-word/satellite-selection.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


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
