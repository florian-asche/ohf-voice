# Reachable answer audio

🟡 in progress · Epic: 📡 Audio transport · Issues: [#139](https://github.com/OHF-Voice/backlog-issues/issues/139)

| Today | Wanted |
|---|---|
| Satellite may get an unreachable URL and stays silent | The internal URL is preferred |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  HA["Home Assistant"]:::now -->|external URL| X["Satellite cannot reach it"]:::now
  HA -.->|internal URL| S["Satellite plays the answer"]:::wip
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

With TLS in Home Assistant a satellite may receive the external URL, cannot reach it and stays silent. Pull request: [core#195855](https://github.com/home-assistant/core/pull/195855), open.

Related: [Stream the answer](stream-the-answer.md).

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-transport)
