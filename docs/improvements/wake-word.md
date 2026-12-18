# Wake word and transcripts

Issues: [#87](https://github.com/OHF-Voice/backlog-issues/issues/87), [#113](https://github.com/OHF-Voice/backlog-issues/issues/113), [#115](https://github.com/OHF-Voice/backlog-issues/issues/115), [#116](https://github.com/OHF-Voice/backlog-issues/issues/116), [#117](https://github.com/OHF-Voice/backlog-issues/issues/117), [#124](https://github.com/OHF-Voice/backlog-issues/issues/124), [#125](https://github.com/OHF-Voice/backlog-issues/issues/125). Today: [flow 3](../architecture/flows.md#3-with-wake-word-check-voice-support), [Voice Support](../components/voice-support/behavior.md), [wake word engines](../components/wake-word/behavior.md).

## Second check through partial transcripts ([#113](https://github.com/OHF-Voice/backlog-issues/issues/113))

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

## Voice Support rollout

[#124](https://github.com/OHF-Voice/backlog-issues/issues/124) (protocol, discovery) and [#125](https://github.com/OHF-Voice/backlog-issues/issues/125) (Labs toggle, Voice PE beta) are still open although the app already has a protocol, discovery and the preview feature.

## Wake word epic ([#87](https://github.com/OHF-Voice/backlog-issues/issues/87))

Custom wake words, verification and streaming detection for Voice V2. Not worked on immediately. Note that [#144](https://github.com/OHF-Voice/backlog-issues/issues/144) removes streaming detection in Home Assistant, see [architecture](architecture.md).
