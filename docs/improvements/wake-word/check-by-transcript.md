# Second check by transcript

🟡 in progress · Epic: 🗣️ Wake word and transcripts · Issues: [#113](https://github.com/OHF-Voice/backlog-issues/issues/113), [#115](https://github.com/OHF-Voice/backlog-issues/issues/115), [#116](https://github.com/OHF-Voice/backlog-issues/issues/116), [#117](https://github.com/OHF-Voice/backlog-issues/issues/117)

| Today | Wanted |
|---|---|
| One transcript at the end | Partial text confirms the wake word while you speak |

## Details

**Today:** the satellite detects the wake word; optionally Voice Support verifies it with its own models. Speech-to-text delivers one text at the end.

**Proposed:** speech-to-text sends partial text while the user speaks, and the wake phrase in it confirms the detection.

```mermaid
flowchart LR
  S[Satellite] --> HA[Assist pipeline]
  HA --> STT[Speech-to-text]
  STT -. "partial: okay" .-> HA
  STT -. "partial: okay nabu (confirmed)" .-> HA
  STT -. "partial: okay nabu turn on" .-> HA
```

| Step | Issue | State |
|---|---|---|
| Speech-to-text entity can send partials | [#114](https://github.com/OHF-Voice/backlog-issues/issues/114) | done |
| Pipeline passes them on (`stt-progress`) | [#115](https://github.com/OHF-Voice/backlog-issues/issues/115) | open |
| Wyoming | [#116](https://github.com/OHF-Voice/backlog-issues/issues/116) | open |
| HA Link | [#117](https://github.com/OHF-Voice/backlog-issues/issues/117) | open |

[← All improvements](../../../README.md#epic-wake-word)
