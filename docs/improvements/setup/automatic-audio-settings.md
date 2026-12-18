# Audio settings set themselves

🟣 idea · Epic: 🔧 Device setup · Idea by florian-asche

| Today | Wanted |
|---|---|
| Gain and filters chosen by hand | Setup measures and sets gain, echo cancellation and more |

⬜ exists today · 🟡 in progress · 🔵 filed as issue · 🟣 idea

```mermaid
flowchart LR
  N["New satellite"]:::now --> W["Setup"]:::now
  W -.-> M["Measures device and room"]:::idea
  M -.-> C["Sets gain, echo cancellation, noise suppression"]:::idea
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

Setting up a satellite measures the device and its room and sets the audio settings itself: microphone gain, echo cancellation, noise suppression and more.

- Today: [LVA](../../components/linux-voice-assistant/behavior.md) has mic volume, noise suppression and auto gain as settings to choose by hand; on [Voice PE](../../components/voice-pe/behavior.md) the XMOS chip does this in fixed firmware.
- Related: setup wizard ([backlog#140](https://github.com/OHF-Voice/backlog-issues/issues/140)), audio pipeline ([backlog#88](https://github.com/OHF-Voice/backlog-issues/issues/88)), Voice PE audio fixes ([backlog#145](https://github.com/OHF-Voice/backlog-issues/issues/145)).
- To consider: [backlog#144](https://github.com/OHF-Voice/backlog-issues/issues/144) removes the gain and noise suppression settings in Home Assistant, so this would live on the device or in a voice app.

[← All improvements](../../../README.md#epic-setup)
