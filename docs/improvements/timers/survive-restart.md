# Timers survive a restart

🟣 idea · Epic: ⏱️ Timers · Idea by florian-asche

| Today | Wanted |
|---|---|
| Voice PE forgets its timers | Loads them at start and rings again, like LVA |

⬜ exists today · 🟡 in progress · 🔵 filed as issue · 🟣 idea

```mermaid
flowchart LR
  B["Voice PE restarts"]:::now --> C["connects to Home Assistant"]:::now
  C -.-> L["loads its timers"]:::idea
  L -.-> R["rings again"]:::idea
  TL["timer_list in Home Assistant"]:::now -.-> L
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Details

Idea by florian-asche: like LVA, a Voice PE should get its timers from Home Assistant when it starts, and ring again.

| | Today, from the code (not tested on a device) |
|---|---|
| [LVA](../../components/linux-voice-assistant/behavior.md) | Stores its timers; after every connect asks Home Assistant for the list (`timer_list.get_timers`, needs the option to perform Home Assistant actions) and rings again |
| [ESPHome](../../components/esphome/behavior.md) / [Voice PE](../../components/voice-pe/behavior.md) | Keeps timers in memory only and does not ask for them; Home Assistant sends changes only, none on connect. After a restart the device has no timers |

## Reference: how LVA does it

Linux Voice Assistant already solves this: the [flow \"sync with Home Assistant\" in linux-voice-assistant#590](https://github.com/OHF-Voice/linux-voice-assistant/issues/590#issuecomment-7206768689) shows step by step how the timer list is loaded after every connect, also at start, and merged with the own list.

To do: confirm on a device.

[← All improvements](../../../README.md#epic-timers)
