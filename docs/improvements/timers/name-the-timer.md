# Say which timer finished

🔵 filed as issue · Epic: ⏱️ Timers · Issues: [voice-pe#676](https://github.com/esphome/home-assistant-voice-pe/issues/676)

| Today | Wanted |
|---|---|
| A finished timer only plays a sound | The device says the timer's name |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  F["Timer finished"]:::now --> R["Ring sound"]:::now
  F -.-> N["Say the name of the timer"]:::filed
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

Further idea: [Timers and announcements move into the voice app](timers-in-the-voice-app.md).

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-timers)
