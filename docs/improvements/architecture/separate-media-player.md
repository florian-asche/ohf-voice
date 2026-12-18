# Music independent of the satellite

🔵 filed as issue · Epic: 🏗️ Architecture and media · Issues: [#132](https://github.com/OHF-Voice/backlog-issues/issues/132)

| Today | Wanted |
|---|---|
| Each satellite plays and ducks on its own | Sendspin plays and ducks the whole room |

## Details

⬜ exists today · 🟡 in progress · 🔵 filed as issue · 🟣 idea

```mermaid
flowchart LR
  subgraph Today
    S1[Satellite] --> M1["Media player, ducking"]
    SS1[Sendspin app] -. workaround .- S1
  end
  subgraph Proposed
    S2[Satellite] -->|voice activity| SS2["Sendspin: playback, volume, ducking"]
    SS2 --> R[All players in the room]
  end
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class S1,M1,SS1,S2,R now
  class SS2 filed
```

Open: how the satellite tells Sendspin, how rooms are grouped, whether a fallback player stays.

[← All improvements](../../../README.md#epic-architecture)
