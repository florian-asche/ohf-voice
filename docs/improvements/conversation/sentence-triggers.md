# Flexible sentence triggers

🔵 filed as issue · Epic: 💬 Conversation · Issues: [#133](https://github.com/OHF-Voice/backlog-issues/issues/133)

| Today | Wanted |
|---|---|
| Triggers match their sentences | The agent also understands similar wording |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  T["Sentence"]:::now --> P["Pipeline matches exact triggers"]:::now --> AU["Automation"]:::now
  T -.-> AG["Agent matches similar wording"]:::filed -.-> AU
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

Today the pipeline matches sentence triggers and the agent does not know them. If the agent matches them, "it's time for bed" also fires a trigger for "it's bedtime".

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-conversation)
