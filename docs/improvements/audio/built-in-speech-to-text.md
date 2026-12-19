# Built-in speech-to-text

🔵 filed as issue · Epic: 🎚️ Audio and speech-to-text · Issues: [#86](https://github.com/OHF-Voice/backlog-issues/issues/86)

| Today | Wanted |
|---|---|
| Separate speech apps | Embedded recognition and speech detection |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  A["Audio"]:::now --> APP["Separate speech app"]:::now --> T["Text"]:::now
  A -.-> EMB["Built-in recognition and speech detection"]:::filed -.-> T
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

Embedded [Speech-to-Phrase](../../components/speech-to-phrase/behavior.md) and voice activity detection.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-audio)
