# Timers survive a restart

🟣 idea · Epic: ⏱️ Timers · Idea by florian-asche

| Today | Wanted |
|---|---|
| After a restart Voice PE does not know its timers | Loads them at start and rings again, like LVA |

## 1. Current state

Voice PE keeps timers in memory only. Home Assistant sends changes, but no list on connect. After a restart the device does not show running timers until Home Assistant sends an event for them. It rings if it is connected when the timer ends; a timer that ends while it is away does not ring. (From the code, not tested on a device.)

```mermaid
sequenceDiagram
  participant V as Voice PE
  participant HA as Home Assistant
  HA-->>V: timer started
  V->>V: restarts, timer is gone
  V->>HA: connects
  Note over V,HA: no timer list is sent or asked for
  V->>V: running timer is not shown
  HA-->>V: timer finished
  V->>V: rings, only if connected at that moment
```

[LVA](../../components/linux-voice-assistant/behavior.md) already does it: it stores its timers and asks Home Assistant for the list after every connect (`timer_list.get_timers`, needs the option to perform Home Assistant actions).

## 2. What changes

| Where | Change |
|---|---|
| [ESPHome](../../components/esphome/behavior.md) / [Voice PE](../../components/voice-pe/behavior.md) | After connecting, ask Home Assistant for the device's timers and take them over |
| Voice PE | A timer whose time ran out in the meantime rings |

Reference: the [flow "sync with Home Assistant" in linux-voice-assistant#590](https://github.com/OHF-Voice/linux-voice-assistant/issues/590#issuecomment-7206768689) shows step by step how LVA loads and merges the list.

Open: whether the device asks, as LVA does, or Home Assistant sends the list on connect. To do: confirm the current state on a device.

## 3. Target state

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
sequenceDiagram
  participant V as Voice PE
  participant HA as Home Assistant
  V->>V: restarts
  V->>HA: connects
  rect rgba(147, 51, 234, 0.25)
  V->>HA: get my timers (new)
  HA-->>V: timer list (new)
  V->>V: counts down again, rings what is due (new)
  end
```

After a restart the running timers are shown again, and none is missed, on Voice PE as on LVA.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-timers)
