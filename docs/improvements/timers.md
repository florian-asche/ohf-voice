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

**Proposed:**

```mermaid
sequenceDiagram
  participant D as Dashboard or automation
  participant HA as Home Assistant
  participant S as Satellite
  HA-->>S: timer finished
  S->>S: rings
  D->>HA: acknowledge_timer (new)
  HA->>HA: stores acknowledged_at (new)
  HA-->>S: stop ringing
  HA-->>D: trigger and event (new)
  Note over HA,S: stopped while offline: satellite reports it after reconnecting
```

Open questions: how the stop reaches the satellite, and whether an unattended timer stops by itself (and who sets the time).

**Already there:**

- Voice PE: a "Timer ringing" switch in Home Assistant ([voice-pe#677](https://github.com/esphome/home-assistant-voice-pe/pull/677), merged 2026-12-03). One switch for the device, not per timer.
- [LVA](../components/linux-voice-assistant/behavior.md) has a "Timer ringing" switch too.
- The [Incubator integration](../components/voice-incubator-integration/behavior.md) has a "Timer ringing" switch per area.

Related: announcing the timer's name when it finishes ([voice-pe#676](https://github.com/esphome/home-assistant-voice-pe/issues/676)).
