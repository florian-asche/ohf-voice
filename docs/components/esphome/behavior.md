# ESPHome voice assistant

Components that turn an ESP32 device into an Assist satellite.

| | |
|---|---|
| Repository | [esphome/esphome](https://github.com/esphome/esphome) |
| Components | `voice_assistant`, `micro_wake_word` |
| Client library | [aioesphomeapi](https://github.com/esphome/aioesphomeapi) v46.35.1 (2026-12-17) |
| Latest release | 2026.12.1 (2026-12-16) |

## Behavior

- `micro_wake_word` runs the wake word model on the device. Further models, such as "stop", can be loaded.
- `voice_assistant` streams the microphone to Home Assistant after a wake word or button and reacts to pipeline events (LEDs, sounds, automations in YAML).
- States: idle, start microphone, wait for VAD, start pipeline, stream microphone, await response, stream response.
- Audio goes over the API connection, or over UDP on devices without API audio.
- With `wake_word_audio` configured, the device keeps a ring buffer (Voice PE: 1500 ms) and sends it with the run when Home Assistant asks, waiting up to 2 s for the verdict.
- What the device does on each event is up to the device's YAML, so products behave differently on the same component.
