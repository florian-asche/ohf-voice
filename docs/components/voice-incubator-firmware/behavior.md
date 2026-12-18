# Voice Incubator firmware

ESPHome firmware for incubator satellites.

| | |
|---|---|
| Repository | [OHF-Voice/firmware-voice-incubator](https://github.com/OHF-Voice/firmware-voice-incubator) |
| Install page | [Voice PE](https://ohf-voice.github.io/firmware-voice-incubator/voice-pe/) |
| Version | no versioned firmware release (the release `xmos-1.3.121` is XMOS firmware); `main` at 4769443 |

## Behavior

- The satellite listens on TCP 6055, serves one app at a time and announces itself over mDNS.
- It has no built-in wake word models; the app pushes them after `HELLO` on every connection.
- On detection (or button) it opens a *call*, sends 1.5 s pre-roll and live audio in two captures (AGC and AEC), plays what the app sends and hangs up when told.
- It shows the app's events on the LED ring (listening, processing, timers, night mode, …).
- Extras: stop word while armed, microphone monitoring, intercom between satellites.
- Built for the Voice PE; ESP32-S3-BOX-3 is planned, Linux is possible by protocol but does not exist yet.
