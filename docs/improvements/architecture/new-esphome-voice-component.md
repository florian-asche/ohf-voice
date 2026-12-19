# New ESPHome voice component

🔵 filed as issue · Epic: 🏗️ Architecture and media · Issues: [#84](https://github.com/OHF-Voice/backlog-issues/issues/84)

| Today | Wanted |
|---|---|
| One ESPHome voice component; wait for the beep, one turn at a time | A second component next to it: audio streams both ways, just keep talking |

This is the way next-generation voice leaves Labs, as agreed in the [project status of 2026-12-16](https://github.com/orgs/OHF-Voice/projects/2/views/1?pane=info&statusUpdateId=380327). Work on the component had not started at that date.

## The steps

1. A new ESPHome voice component that runs next to the current one, streams audio both ways and uses a more flexible set of events.
2. No beep to wait for any more: you keep talking after the wake word.
3. A short confirmation sound, like "uh-huh", for when Voice PE hears the wake word but no command follows.
4. Once both are done, it leaves Labs.

```mermaid
flowchart LR
  W["Wake word"]:::now --> O["Current voice component"]:::now
  W -.-> N["New voice component<br/>runs next to the current one"]:::filed
  N <-->|audio both ways, flexible events| HA["Home Assistant"]:::now
  O <-->|ESPHome API| HA
  N -.-> C["Confirmation sound if no command follows"]:::filed
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
```

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

## What it touches

- [Stream the answer](../transport/stream-the-answer.md): audio that streams both ways is what that question asks for.
- [Audio in and out for conversation agents](../conversation/audio-in-audio-out.md): a continuous (full duplex) audio mode for satellites was proposed as a follow-up there.
- [ESPHome](../../components/esphome/behavior.md) and [Voice PE](../../components/voice-pe/behavior.md) get the component.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-architecture)
