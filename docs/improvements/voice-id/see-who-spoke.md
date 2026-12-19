# See who spoke

🔵 filed as issue · Epic: 🧑 Voice ID · Issues: [#129](https://github.com/OHF-Voice/backlog-issues/issues/129)

| Today | Wanted |
|---|---|
| Activity shows what happened | Activity also shows who asked for it |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  C["Voice command"]:::now --> D["Device is controlled"]:::now --> A["Activity"]:::now
  R["Recognized person"]:::filed -.-> A
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

Builds on [Set up your voice](set-up-your-voice.md): the Activity of a controlled device names the person who spoke.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-voice-id)
