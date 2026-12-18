# Timers survive a restart

⚪ idea · Epic: ⏱️ Timers · Idea by florian-asche

| Today | Wanted |
|---|---|
| Voice PE forgets its timers | Loads them at start and rings again, like LVA |

## Details

Idea by florian-asche: like LVA, a Voice PE should get its timers from Home Assistant when it starts, and ring again.

| | Today, from the code (not tested on a device) |
|---|---|
| [LVA](../../components/linux-voice-assistant/behavior.md) | Stores its timers; after every connect asks Home Assistant for the list (`timer_list.get_timers`, needs the option to perform Home Assistant actions) and rings again |
| [ESPHome](../../components/esphome/behavior.md) / [Voice PE](../../components/voice-pe/behavior.md) | Keeps timers in memory only and does not ask for them; Home Assistant sends changes only, none on connect. After a restart the device has no timers |

To do: confirm on a device.

[← All improvements](../../../README.md#epic-timers)
