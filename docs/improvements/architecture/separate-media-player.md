# Music independent of the satellite

🔵 filed as issue · Epic: 🏗️ Architecture and media · Issues: [#132](https://github.com/OHF-Voice/backlog-issues/issues/132)

| Today | Wanted |
|---|---|
| Each satellite plays and ducks on its own | Sendspin plays and ducks the whole room |

## Details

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
```

Open: how the satellite tells Sendspin, how rooms are grouped, whether a fallback player stays.

[← All improvements](../../../README.md#epic-architecture)
