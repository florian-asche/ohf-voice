# Home Assistant Voice Preview Edition

Reference satellite: ESP32-S3 with an XMOS audio processor.

| | |
|---|---|
| Repository | [esphome/home-assistant-voice-pe](https://github.com/esphome/home-assistant-voice-pe) |
| Latest release | 26.9.0 (2026-09-17) |
| Pre-release | 26.12.0 (2026-12-18) |
| Alternative firmware | [OHF-Voice/voice-pe-alt-firmware](https://github.com/OHF-Voice/voice-pe-alt-firmware) (experimental) |

## Behavior

- Audio from the XMOS chip in two channels; the second has no automatic gain and is raised before sending.
- Wake words on the device: Okay Nabu, Hey Jarvis, Hey Mycroft; plus "stop" (internal) and a VAD model. Sensitivity has three steps.
- Wake word detected: if a timer rings, it is stopped; if a run or announcement is active, it is stopped; otherwise a run starts.
- Standard: optional wake sound, then streaming after 300 ms.
- With wake word verification (firmware 26.12.0): no wake sound, 1.5 s pre-roll is sent, the ring shows "waiting for command"; the detector runs more sensitive.
- `duplicate_wake_up_detected` and `stt-no-text-recognized` show no error.
- A mute switch disables listening; the software mute also blocks a detection.
