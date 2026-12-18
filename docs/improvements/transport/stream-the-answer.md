# Stream the answer

🟣 idea · Epic: 📡 Audio transport · Idea by florian-asche · Issues: [#139](https://github.com/OHF-Voice/backlog-issues/issues/139)

| Today | Wanted |
|---|---|
| The device fetches a URL | Audio comes over the open connection |

⬜ exists today · 🟡 in progress · 🔵 filed as issue · 🟣 idea

```mermaid
flowchart LR
  HA["Home Assistant"]:::now -->|URL| S["Satellite"]:::now
  S -->|HTTP fetch| HA
  HA -.-> ST["Audio over the open connection"]:::idea -.-> S
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

Comment on [backlog#139](https://github.com/OHF-Voice/backlog-issues/issues/139) (2026-12-18), by florian-asche:

> If you work on this, just want you to think about the following: The incubator is streaming its audio. This one is downloading file and playing it. I hope that we can get an answer to if we want to change that in the future or not.

The issue itself is about which URL a satellite gets: with TLS in Home Assistant it may receive the external URL, cannot reach it and stays silent ([core#195855](https://github.com/home-assistant/core/pull/195855), open).

| | ESPHome media player today | [Voice Incubator](../../components/voice-incubator/behavior.md) |
|---|---|---|
| Answer audio | Home Assistant sends a URL, the device fetches it over HTTP | The app pushes `AUDIO_OUT` over the satellite's existing connection, played as it arrives |
| Needs | A URL the device can reach and whose certificate it trusts | Only the connection that is already open |
| Long answers | The URL can deliver audio while it is still being synthesized | Spoken sentence by sentence |

So the difference is mainly the second connection, not waiting for the whole file. Streaming over the existing connection would make the problem of #139 disappear for answers.

To consider: [core#197780](https://github.com/home-assistant/core/pull/197780) (part of [backlog#144](https://github.com/OHF-Voice/backlog-issues/issues/144)) goes the other way and deprecates streamed answer audio for the ESPHome `speaker:` in favor of a media player.

Open question: should satellites get answer audio as a stream over their connection in the future, or stay with URLs?

[← All improvements](../../../README.md#epic-transport)
