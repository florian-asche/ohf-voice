<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/wyoming/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Wyoming protocol

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟡 | Partial transcripts | [Second check by transcript](../../improvements/wake-word/check-by-transcript.md) |
> | 🟡 | Timer lists (done for Wyoming), rest of the integrations open | [Timers on dashboards](../../improvements/timers/on-dashboards.md) |
> | 🔴 | Wyoming satellites are deprecated | [A leaner pipeline](../../improvements/architecture/leaner-pipeline.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


Protocol between Home Assistant and speech services.

| | |
|---|---|
| Repository | [OHF-Voice/wyoming](https://github.com/OHF-Voice/wyoming) |
| Latest release | v1.12.0 (2026-11-30) |

## Behavior

- TCP with one JSON header line per event, optional extra data and binary payload (usually PCM audio).
- Event groups cover audio, speech-to-text, text-to-speech, wake word, VAD, intent handling and satellites.
- `context` can carry `conversation_id`, `device_id`, `satellite_id`.
- **No authentication or encryption**; trusted networks only.

## Status

How far this page is documented and checked: deep dive [#85](https://github.com/florian-asche/ohf-voice/issues/85).
