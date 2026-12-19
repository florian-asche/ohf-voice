# Your own wake word

🔵 filed as issue · Epic: 🗣️ Wake word and transcripts · Issues: [#87](https://github.com/OHF-Voice/backlog-issues/issues/87)

| Today | Wanted |
|---|---|
| A fixed set of words | Custom words, verification, streaming detection |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  W["Fixed set of wake words"]:::now --> D["Detection on the satellite"]:::now
  C["Your own wake word"]:::filed -.-> D
  D -.-> V["Verification"]:::filed
  ST["Streaming detection"]:::filed -.-> D
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

Custom wake words, verification and streaming detection for Voice V2. Not worked on immediately. Note that [#144](https://github.com/OHF-Voice/backlog-issues/issues/144) removes streaming detection in Home Assistant, see [architecture](../architecture/leaner-pipeline.md).

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-wake-word)
