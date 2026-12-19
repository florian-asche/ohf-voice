# Follow-up conversations

🟡 in progress · Epic: 💬 Conversation · Issues: [#2](https://github.com/OHF-Voice/backlog-issues/issues/2)

| Today | Wanted |
|---|---|
| Follow-up after a question | Talk and listen at the same time |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  U["User speaks"]:::now --> A["Assist answers"]:::now
  A -->|question| U
  A -.-> D["Talk and listen at the same time, interrupt"]:::wip
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

If the answer is a question, the satellite listens again ([flow 5](../../architecture/flows.md#5-follow-up-question)); automations can ask questions ([core#145233](https://github.com/home-assistant/core/pull/145233)).

Long term: a conversation like a phone call, where both sides can talk, listen and interrupt.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-conversation)
