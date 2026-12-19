# A leaner pipeline

🟡 in progress · Epic: 🏗️ Architecture and media · Issues: [#144](https://github.com/OHF-Voice/backlog-issues/issues/144)

| Today | Wanted |
|---|---|
| Home Assistant processes audio itself | Audio work moves into the voice app |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  S["Satellite"] --> HA["Assist pipeline"] --> STT["Speech-to-text"]
  S -.-> VS["Voice app: split, clean-up, end of speech"] -.-> HA
  S -.-> A2A["Audio-to-audio agents"]
  UDP["ESPHome UDP audio"]
  SPK["Answer audio for speaker:"]
  CL["Audio processing and streaming wake word in Home Assistant"]
  WY["Wyoming satellites"]
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class S,HA,STT now
  class VS,A2A wip
  class UDP,SPK,CL,WY gone
```

## Details

| Today | Proposed | PR |
|---|---|---|
| ESPHome audio over API or UDP | UDP deprecated | [core#197777](https://github.com/home-assistant/core/pull/197777) |
| ESPHome answers through speaker or media player | Speaker streaming deprecated, media player only | [core#197780](https://github.com/home-assistant/core/pull/197780) |
| Home Assistant splits and cleans audio and detects speech end | Voice Support required, or the speech-to-text engine detects the end; noise suppression, auto gain and volume settings go away | – |
| Wyoming satellites | Deprecated | [core#197779](https://github.com/home-assistant/core/pull/197779) |
| Streaming wake word detection in Home Assistant | Removed; only verification stays | – |
| "Prefer handling commands locally" for LLM agents | Set the LLM as fallback agent of the Voice Support app | – |
| Pipelines are used with text stages | Pipelines state whether they take voice and speak (audio-to-audio agents) | [core#197781](https://github.com/home-assistant/core/pull/197781) |

All listed PRs are open.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-architecture)
