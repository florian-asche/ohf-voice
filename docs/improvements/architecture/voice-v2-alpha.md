# Voice V2 alpha

🔵 filed as issue · Epic: 🏗️ Architecture and media · Issues: [#84](https://github.com/OHF-Voice/backlog-issues/issues/84)

| Today | Wanted |
|---|---|
| Reworks happen in the existing parts | A separate app to try them |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  VPE["Voice PE"]:::now --> P["Current voice pipeline"]:::now
  VPE -.-> V2["Separate alpha app"]:::filed
  V2 -.-> R["Reworked conversation, speech-to-text, wake word, audio"]:::filed
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

A separate app to try reworks of conversation, speech-to-text, wake word and audio pipeline; it has to work with Voice PE. The [Voice Incubator](../../components/voice-incubator/behavior.md) is an experimental app of this kind, and prototyping happens there.

The way out of Labs goes through a [new ESPHome voice component](new-esphome-voice-component.md) ([status of 2026-12-16](https://github.com/orgs/OHF-Voice/projects/2/views/1?pane=info&statusUpdateId=380327)).

## Documented device behavior

🟣 idea by florian-asche ([comment on #84](https://github.com/OHF-Voice/backlog-issues/issues/84))

Develop and maintain the logic of the devices at the end of the chain too: a simple documentation of how a device should react would help everyone who builds similar products for Home Assistant.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-architecture)
