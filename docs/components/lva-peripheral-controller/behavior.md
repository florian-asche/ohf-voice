# LVA Peripheral Controller (LPC)

Drives LEDs, buttons and sensors of a satellite.

| | |
|---|---|
| Repository | [OHF-Voice/lva-peripheral-controller](https://github.com/OHF-Voice/lva-peripheral-controller) |
| Latest release | v0.0.3 (2026-12-08) |
| Upstream docs | [behavior.md](https://github.com/OHF-Voice/lva-peripheral-controller/blob/main/docs/behavior.md) |

## Connections

| With | How | Data |
|---|---|---|
| LVA | websocket client to `/v2` of the peripheral API | in: `lva_status`, `state`, `mute_status`, `volume_status`, timer events, `media_player_status`; out: `listening_start`/`_stop`, `muted_on`/`_off`, `volume_*`, `timer_stop`, its own status |
| Home Assistant | own ESPHome device, port 6054 | LED light, button presses, child lock, sensors |
| Hardware | per device type | LEDs, GPIO or USB buttons, sensors, hardware mute |

Both connections are independent: LPC works without LVA, and what cannot be delivered is dropped, not queued. After a reconnect to LVA it gets the current state.

## Inside

- **Device setup** layers built-in defaults, the device type and the user's TOML configuration; the most specific wins.
- **Press detection** turns button edges into single, double, triple, long and repeat; **button actions** decide what a press does.
- **LVA bridge** keeps the websocket and translates the protocol.
- **Display** picks the function to show (for example listening or timer ringing), **appearance** and **animation** give color and pattern, **LED output** draws it.
- **State store** keeps child lock and light across restarts.

## Behavior

- Device types: ReSpeaker 2mic and 4mic HATs, ReSpeaker USB Mic Array, Jabra Speak 410, Satellite1 HAT.
- With the child lock on, nothing is sent to LVA; presses are still reported to Home Assistant.
- Upstream notes that the drivers were largely not yet tried on hardware.
