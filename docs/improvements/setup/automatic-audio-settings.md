# Audio settings set themselves

🟣 idea · Epic: 🔧 Device setup · Idea by florian-asche

| Today | Wanted |
|---|---|
| Gain and filters chosen by hand | Setup measures and sets gain, echo cancellation and more |

## 1. Current state

Audio settings are chosen by hand or fixed: [LVA](../../components/linux-voice-assistant/behavior.md) has mic volume, noise suppression and auto gain as settings; on [Voice PE](../../components/voice-pe/behavior.md) the XMOS chip does this in fixed firmware.

```mermaid
flowchart LR
  N["New satellite"] --> W["Setup wizard"] --> D["Done, default audio settings"]
  D -.-> M["User adjusts gain and filters by hand"]
```

## 2. What changes

| Part | Change |
|---|---|
| Setup | Measures the device and its room |
| Setup | Sets microphone gain, echo cancellation, noise suppression and more from the result |

Related: setup wizard ([backlog#140](https://github.com/OHF-Voice/backlog-issues/issues/140)), audio pipeline ([backlog#88](https://github.com/OHF-Voice/backlog-issues/issues/88)), Voice PE audio fixes ([backlog#145](https://github.com/OHF-Voice/backlog-issues/issues/145)).

To consider: [backlog#144](https://github.com/OHF-Voice/backlog-issues/issues/144) removes the gain and noise suppression settings in Home Assistant, so this would live on the device or in a voice app.

## 3. Target state

⬜ exists today · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  N["New satellite"]:::now --> W["Setup wizard"]:::now
  W --> M["Measures device and room"]:::idea
  M --> C["Sets gain, echo cancellation, noise suppression"]:::idea
  C --> D["Done"]:::now
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

A new satellite sounds right without manual tuning.

[← All improvements](../../../README.md#epic-setup)
