# Stop the ringing from anywhere

🔵 filed as issue · Epic: ⏱️ Timers · Issues: [#138](https://github.com/OHF-Voice/backlog-issues/issues/138)

| Today | Wanted |
|---|---|
| Only the device knows and stops the ringing | ✕ in Home Assistant stops it, and Home Assistant sees when it stopped |

## Details

**Today:** a finished timer rings. `finished` is final, there is no "ringing" state, and cancelling a finished timer does nothing. Only the device can stop it (stop word, wake word, button).

```mermaid
sequenceDiagram
  participant D as Dashboard or automation
  participant HA as Home Assistant
  participant S as Satellite
  HA-->>S: timer finished
  S->>S: rings
  D->>HA: cancel timer
  Note over HA: ignored, timer is finished
  S->>S: stopped only on the device
```

**Proposed:** two things, nothing else.

⬜ exists today · 🟡 in progress · 🔵 filed as issue · 🟣 idea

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

Cancelling a running timer already works. Synchronizing after a reconnect is not part of this.

**Already there:**

- Voice PE: a "Timer ringing" switch in Home Assistant ([voice-pe#677](https://github.com/esphome/home-assistant-voice-pe/pull/677), merged 2026-12-03). One switch for the device, not per timer.
- [LVA](../../components/linux-voice-assistant/behavior.md) has a "Timer ringing" switch too.
- The [Incubator integration](../../components/voice-incubator-integration/behavior.md) has a "Timer ringing" switch per area.

Related: announcing the timer's name when it finishes ([voice-pe#676](https://github.com/esphome/home-assistant-voice-pe/issues/676)).

[← All improvements](../../../README.md#epic-timers)
