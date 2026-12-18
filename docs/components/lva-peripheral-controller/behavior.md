# LVA Peripheral Controller (LPC)

Drives LEDs, buttons and sensors of a satellite.

| | |
|---|---|
| Repository | [OHF-Voice/lva-peripheral-controller](https://github.com/OHF-Voice/lva-peripheral-controller) |
| Latest release | v0.0.3 (2026-12-08) |
| Upstream docs | [behavior.md](https://github.com/OHF-Voice/lva-peripheral-controller/blob/main/docs/behavior.md) |

## Behavior

- Its own ESPHome device in Home Assistant (port 6054): LEDs, button presses, child lock, sensors. Works without LVA.
- Bridge to LVA over peripheral API v2 (websocket): assistant state comes in and drives the LEDs; button actions go back as commands.
- Both connections are independent; what cannot be delivered is dropped, not queued.
- A **device type** (ReSpeaker HATs and USB array, Jabra Speak 410, Satellite1 HAT) says how the hardware is driven; a TOML device configuration overrides pins, actions, colors and patterns.
- Upstream notes that the drivers were largely not yet tried on hardware.
