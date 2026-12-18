# Assist Satellite app

Runs LVA on a Home Assistant OS machine with a USB microphone and speaker.

| | |
|---|---|
| App repository | [OHF-Voice/apps](https://github.com/OHF-Voice/apps/tree/main/assist_satellite) |
| Runtime | [Linux Voice Assistant](../linux-voice-assistant/behavior.md) |
| Version | 2.2.2 |

## Connections

| With | How |
|---|---|
| Home Assistant | ESPHome API, port 6053, Supervisor discovery |
| Peripherals | websocket, port 6055, on **all addresses** by default, without authentication |
| Local Audio (Sendspin) app | control socket under `/run/sendspin-cli` |

## Behavior

- Audio devices must be available to the machine (pass-through in a VM).
- The app options are LVA's settings; how it works inside is on the LVA page.
- Wake words live in `/share/assist_satellite/wakewords` (`internal`, `downloaded`, `custom`).
- The app repository has to be added manually for now.
