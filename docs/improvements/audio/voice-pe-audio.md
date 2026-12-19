# Better Voice PE audio

🟡 in progress · Epic: 🎚️ Audio and speech-to-text · Issues: [#145](https://github.com/OHF-Voice/backlog-issues/issues/145)

| Today | Wanted |
|---|---|
| "stop", echo and gain problems | Fixes in XMOS and ESPHome |

⬜ exists today · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  MIC["Microphones"]:::now --> X["XMOS: echo and gain"]:::now --> E["ESPHome"]:::now
  F1["Echo cancellation follows volume"]:::wip -.-> X
  F2["Gain no longer gets stuck"]:::wip -.-> X
  F3["Ignore own stop in playback"]:::wip -.-> E
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

| Problem | Fix | State |
|---|---|---|
| "stop" inside the device's own playback | [esphome#24359](https://github.com/esphome/esphome/pull/24359) | open |
| Echo cancellation ignores the volume | [xmos#13](https://github.com/esphome/voice-kit-xmos-firmware/pull/13), [voice-pe#682](https://github.com/esphome/home-assistant-voice-pe/pull/682) | first merged, second open |
| Automatic gain gets stuck | [xmos#14](https://github.com/esphome/voice-kit-xmos-firmware/pull/14) | merged 2026-12-16 |

Merged does not mean it is in a released Voice PE firmware.

[← All improvements](../../../README.md#epic-audio)
