# Personal commands

🔵 filed as issue · Epic: 🧑 Voice ID · Issues: [#130](https://github.com/OHF-Voice/backlog-issues/issues/130), [#131](https://github.com/OHF-Voice/backlog-issues/issues/131)

| Today | Wanted |
|---|---|
| The same for everyone | Sentences and automations depend on the speaker |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  S["Sentence"]:::now --> M["Assist"]:::now --> A["Action"]:::now
  R["Recognized person"]:::filed -.-> CS["Sentences per person"]:::filed -.-> M
  R -.-> AU["Automations per person"]:::filed -.-> A
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

Builds on [Set up your voice](set-up-your-voice.md).

- Custom sentences that react to who said them.
- Automations that react to who is talking to a satellite.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-voice-id)
