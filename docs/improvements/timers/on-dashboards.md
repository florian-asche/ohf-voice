# Timers on dashboards

🟡 in progress · Epic: ⏱️ Timers · Issues: [#66](https://github.com/OHF-Voice/backlog-issues/issues/66), [#135](https://github.com/OHF-Voice/backlog-issues/issues/135), [#137](https://github.com/OHF-Voice/backlog-issues/issues/137)

| Today | Wanted |
|---|---|
| ESPHome and Wyoming timers are in Home Assistant | Also VoIP and the mobile app |

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  ESP["ESPHome timers"]:::now --> TL["timer_list in Home Assistant"]:::now
  WY["Wyoming timers"]:::now --> TL
  VOIP["VoIP timers"]:::wip -.-> TL
  MOB["Mobile app timers"]:::wip -.-> TL
  TL --> UI["Dashboards and automations"]:::now
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

| Before | Now / proposed |
|---|---|
| Timers live inside the `intent` integration; UI and API cannot see them | Timers are items of a `timer_list`; dashboards and automations can use them |

Done: in-memory timer list ([#134](https://github.com/OHF-Voice/backlog-issues/issues/134)), list property on assist satellites ([#136](https://github.com/OHF-Voice/backlog-issues/issues/136)), voice intents ([core#193493](https://github.com/home-assistant/core/pull/193493)), ESPHome ([core#193495](https://github.com/home-assistant/core/pull/193495)), Wyoming ([core#193494](https://github.com/home-assistant/core/pull/193494)).
Open: VoIP ([core#193496](https://github.com/home-assistant/core/pull/193496)), mobile app ([core#193497](https://github.com/home-assistant/core/pull/193497)).

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-timers)
