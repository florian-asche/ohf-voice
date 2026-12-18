# Timers

Issues: [#66](https://github.com/OHF-Voice/backlog-issues/issues/66), [#135](https://github.com/OHF-Voice/backlog-issues/issues/135), [#137](https://github.com/OHF-Voice/backlog-issues/issues/137), [#138](https://github.com/OHF-Voice/backlog-issues/issues/138). Today: [flow 7](../architecture/flows.md#7-timer).

## Timers visible in Home Assistant

| Before | Now / proposed |
|---|---|
| Timers live inside the `intent` integration; UI and API cannot see them | Timers are items of a `timer_list`; dashboards and automations can use them |

Done: in-memory timer list ([#134](https://github.com/OHF-Voice/backlog-issues/issues/134)), list property on assist satellites ([#136](https://github.com/OHF-Voice/backlog-issues/issues/136)), voice intents ([core#193493](https://github.com/home-assistant/core/pull/193493)), ESPHome ([core#193495](https://github.com/home-assistant/core/pull/193495)), Wyoming ([core#193494](https://github.com/home-assistant/core/pull/193494)).
Open: VoIP ([core#193496](https://github.com/home-assistant/core/pull/193496)), mobile app ([core#193497](https://github.com/home-assistant/core/pull/193497)).

## Stop a ringing timer from the UI ([#138](https://github.com/OHF-Voice/backlog-issues/issues/138))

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

```mermaid
sequenceDiagram
  participant U as Home Assistant UI
  participant HA as Home Assistant
  participant S as Satellite
  HA-->>S: timer finished
  S->>S: rings
  alt stopped on the device
    S->>HA: ringing stopped (new)
    HA-->>U: timer no longer ringing
  else stopped in Home Assistant
    U->>HA: X on the ringing timer
    HA->>S: stop ringing (new)
    S->>S: stops
  end
```

Cancelling a running timer already works. Synchronizing after a reconnect is not part of this. The issue text goes further than that, see the [draft for a new text](drafts/backlog-138.md).

**Already there:**

- Voice PE: a "Timer ringing" switch in Home Assistant ([voice-pe#677](https://github.com/esphome/home-assistant-voice-pe/pull/677), merged 2026-12-03). One switch for the device, not per timer.
- [LVA](../components/linux-voice-assistant/behavior.md) has a "Timer ringing" switch too.
- The [Incubator integration](../components/voice-incubator-integration/behavior.md) has a "Timer ringing" switch per area.

Related: announcing the timer's name when it finishes ([voice-pe#676](https://github.com/esphome/home-assistant-voice-pe/issues/676)).

## Voice PE loads its timers at start (suggestion)

Idea by florian-asche: like LVA, a Voice PE should get its timers from Home Assistant when it starts, and ring again.

| | Today, from the code (not tested on a device) |
|---|---|
| [LVA](../components/linux-voice-assistant/behavior.md) | Stores its timers; after every connect asks Home Assistant for the list (`timer_list.get_timers`, needs the option to perform Home Assistant actions) and rings again |
| [ESPHome](../components/esphome/behavior.md) / [Voice PE](../components/voice-pe/behavior.md) | Keeps timers in memory only and does not ask for them; Home Assistant sends changes only, none on connect. After a restart the device has no timers |

To do: confirm on a device.
