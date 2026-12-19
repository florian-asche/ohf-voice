# Stop the ringing from anywhere

🔵 filed as issue · Epic: ⏱️ Timers · Issues: [#138](https://github.com/OHF-Voice/backlog-issues/issues/138)

| Today | Wanted |
|---|---|
| Only the device knows and stops the ringing | ✕ in Home Assistant stops it, and Home Assistant sees when it stopped |

## 1. Current state

A finished timer rings. `finished` is final, there is no "ringing" state, and cancelling a finished timer does nothing. Only the device can stop it (stop word, wake word, button).

```mermaid
sequenceDiagram
  participant U as Home Assistant UI
  participant HA as Home Assistant
  participant S as Satellite
  HA-->>S: timer finished
  S->>S: rings
  U->>HA: cancel timer
  Note over HA: ignored, timer is finished
  S->>S: stopped only on the device
```

The "Timer ringing" switch of Voice PE ([voice-pe#677](https://github.com/esphome/home-assistant-voice-pe/pull/677)) and [LVA](../../components/linux-voice-assistant/behavior.md) stops the ringing from Home Assistant, but it belongs to the device, not to a timer. The [Incubator integration](../../components/voice-incubator-integration/behavior.md) has such a switch per area. The maintainer sees the switch as a temporary solution ([comment on backlog#138](https://github.com/OHF-Voice/backlog-issues/issues/138)); the goal is a ringing state per timer and a command that sets it to stopped.

## 2. What changes

Two things, nothing else:

| # | Direction | Change |
|---|---|---|
| 1 | Satellite → Home Assistant | When the ringing is stopped on the device, the timer in Home Assistant shows that |
| 2 | Home Assistant → satellite | ✕ on a ringing timer stops the ringing on the device |

Cancelling a running timer already works. Synchronizing after a reconnect is not part of this. How the two messages are transported is open.

## 3. Target state

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
sequenceDiagram
  participant U as Home Assistant UI
  participant HA as Home Assistant
  participant S as Satellite
  HA-->>S: timer finished
  S->>S: rings
  rect rgba(59, 130, 246, 0.25)
  alt stopped on the device
    S->>HA: ringing stopped (new)
    HA-->>U: timer no longer ringing
  else stopped in Home Assistant
    U->>HA: X on the ringing timer
    HA->>S: stop ringing (new)
    S->>S: stops
  end
  end
```

Home Assistant always knows whether a timer is still ringing, and the ringing can be stopped from both sides.

Related: announcing the timer's name when it finishes ([voice-pe#676](https://github.com/esphome/home-assistant-voice-pe/issues/676)).

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-timers)
