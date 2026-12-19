# Smarter local understanding

🔵 filed as issue · Epic: 💬 Conversation · Issues: [#85](https://github.com/OHF-Voice/backlog-issues/issues/85), [#92](https://github.com/OHF-Voice/backlog-issues/issues/92)

| Today | Wanted |
|---|---|
| Sentence templates | Local models matching the hardware |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  T["Command"]:::now --> ST["Sentence templates"]:::now --> A["Action"]:::now
  T -.-> TR["Sentence transformers, small machines"]:::filed -.-> A
  T -.-> LM["Local language model, Pi 5 and up"]:::filed -.-> A
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

Today: [sentence templates](../../components/intents/behavior.md), optionally another agent.

| Hardware | Wanted |
|---|---|
| Small machines | Templates and sentence transformers |
| Pi 5 and up | Templates and a local language model |

Research: a fine-tuned small model as local intent engine ([#92](https://github.com/OHF-Voice/backlog-issues/issues/92)).

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-conversation)
