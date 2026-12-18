# Audio and speech-to-text

Issues: [#42](https://github.com/OHF-Voice/backlog-issues/issues/42), [#86](https://github.com/OHF-Voice/backlog-issues/issues/86), [#88](https://github.com/OHF-Voice/backlog-issues/issues/88), [#145](https://github.com/OHF-Voice/backlog-issues/issues/145). Today: [Voice PE](../components/voice-pe/behavior.md), [LVA](../components/linux-voice-assistant/behavior.md), [Speech-to-Phrase](../components/speech-to-phrase/behavior.md).

## Voice PE audio fixes ([#145](https://github.com/OHF-Voice/backlog-issues/issues/145))

| Problem | Fix | State |
|---|---|---|
| "stop" inside the device's own playback | [esphome#24359](https://github.com/esphome/esphome/pull/24359) | open |
| Echo cancellation ignores the volume | [xmos#13](https://github.com/esphome/voice-kit-xmos-firmware/pull/13), [voice-pe#682](https://github.com/esphome/home-assistant-voice-pe/pull/682) | first merged, second open |
| Automatic gain gets stuck | [xmos#14](https://github.com/esphome/voice-kit-xmos-firmware/pull/14) | merged 2026-12-16 |

Merged does not mean it is in a released Voice PE firmware.

## Epics

- Audio pipeline ([#88](https://github.com/OHF-Voice/backlog-issues/issues/88)): fixed gain, WebRTC gain control and noise filtering, as LVA does; speaker identification and beamforming later.
- Speech-to-text ([#86](https://github.com/OHF-Voice/backlog-issues/issues/86)): embedded Speech-to-Phrase and voice activity detection.
- [#42](https://github.com/OHF-Voice/backlog-issues/issues/42): evaluate the XMOS XVF3800 audio chip.
