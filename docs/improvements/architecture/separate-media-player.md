# Music independent of the satellite

🔵 filed as issue · Epic: 🏗️ Architecture and media · Issues: [#132](https://github.com/OHF-Voice/backlog-issues/issues/132)

| Today | Wanted |
|---|---|
| Each satellite plays and ducks on its own | Sendspin plays and ducks the whole room |

## 1. Current state

The satellite exposes the media player and owns playback, ducking and pausing. Sendspin runs beside it: LVA needs a control socket to duck it. A room with several devices has no common control.

```mermaid
flowchart LR
  W[Wake word] --> S1["Satellite"]
  S1 --> M1["Own media player, ducking"]
  S1 -. control socket .-> SS["Sendspin app"]
  OTHER["Other player in the same room"]
```

## 2. What changes

| Part | Change |
|---|---|
| Voice satellite | No longer owns the media player, only reports voice activity |
| Sendspin | Owns playback, volume, ducking and pausing |
| ESPHome `media_player` | Moves into the Sendspin local media player app |
| Room | A wake word on any device ducks all players of the room |

Open: how the satellite tells Sendspin, how rooms are grouped, whether a fallback player stays for setups without Sendspin.

A step already there: the [Local Audio app](../../components/local-audio/behavior.md) shares its control socket, so a voice satellite on the same host can duck and control the player.

## 3. Target state

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  W[Wake word]:::now --> S2["Satellite"]:::now
  S2 -->|voice activity| SS2["Sendspin: playback, volume, ducking"]:::filed
  SS2 --> P1["Player of the satellite"]:::filed
  SS2 --> P2["Other players in the room"]:::filed
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

Satellite and music are independent, and the whole room gets quiet when someone speaks.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-architecture)
