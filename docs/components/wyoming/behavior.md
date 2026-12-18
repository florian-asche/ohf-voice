# Wyoming protocol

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
