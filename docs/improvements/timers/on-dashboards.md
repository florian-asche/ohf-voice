# Timers on dashboards

🟡 in progress · Epic: ⏱️ Timers · Issues: [#66](https://github.com/OHF-Voice/backlog-issues/issues/66), [#135](https://github.com/OHF-Voice/backlog-issues/issues/135), [#137](https://github.com/OHF-Voice/backlog-issues/issues/137)

| Today | Wanted |
|---|---|
| ESPHome and Wyoming timers are in Home Assistant | Also VoIP and the mobile app |

## Details

| Before | Now / proposed |
|---|---|
| Timers live inside the `intent` integration; UI and API cannot see them | Timers are items of a `timer_list`; dashboards and automations can use them |

Done: in-memory timer list ([#134](https://github.com/OHF-Voice/backlog-issues/issues/134)), list property on assist satellites ([#136](https://github.com/OHF-Voice/backlog-issues/issues/136)), voice intents ([core#193493](https://github.com/home-assistant/core/pull/193493)), ESPHome ([core#193495](https://github.com/home-assistant/core/pull/193495)), Wyoming ([core#193494](https://github.com/home-assistant/core/pull/193494)).
Open: VoIP ([core#193496](https://github.com/home-assistant/core/pull/193496)), mobile app ([core#193497](https://github.com/home-assistant/core/pull/193497)).

[← All improvements](../../../README.md#epic-timers)
