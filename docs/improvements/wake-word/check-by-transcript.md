# Second check by transcript

🟡 in progress · Epic: 🗣️ Wake word and transcripts · Issues: [#113](https://github.com/OHF-Voice/backlog-issues/issues/113), [#115](https://github.com/OHF-Voice/backlog-issues/issues/115), [#116](https://github.com/OHF-Voice/backlog-issues/issues/116), [#117](https://github.com/OHF-Voice/backlog-issues/issues/117)

| Today | Wanted |
|---|---|
| One transcript at the end | Partial text confirms the wake word while you speak |

## Details

**Today:** the satellite detects the wake word; optionally Voice Support verifies it with its own models. Speech-to-text delivers one text at the end.

**Proposed:** speech-to-text sends partial text while the user speaks, and the wake phrase in it confirms the detection.

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  S[Satellite] --> HA[Assist pipeline]
  HA --> STT["Speech-to-text with partial text"]
  STT -. "partial: okay" .-> HA
  STT -. "partial: okay nabu (confirmed)" .-> HA
  STT -. "partial: okay nabu turn on" .-> HA
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class S,HA now
  class STT wip
```

| Step | Issue | State |
|---|---|---|
| Speech-to-text entity can send partials | [#114](https://github.com/OHF-Voice/backlog-issues/issues/114) | done |
| Pipeline passes them on (`stt-progress`) | [#115](https://github.com/OHF-Voice/backlog-issues/issues/115) | open |
| Wyoming | [#116](https://github.com/OHF-Voice/backlog-issues/issues/116) | open |
| HA Link | [#117](https://github.com/OHF-Voice/backlog-issues/issues/117) | open |

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-wake-word)
