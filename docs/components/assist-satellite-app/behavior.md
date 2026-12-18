# Assist Satellite app

Runs LVA on a Home Assistant OS machine with a USB microphone and speaker.

| | |
|---|---|
| App repository | [OHF-Voice/apps](https://github.com/OHF-Voice/apps/tree/main/assist_satellite) |
| Runtime | [Linux Voice Assistant](../linux-voice-assistant/behavior.md) |
| Version | 2.2.2 |

## Behavior

- LVA packaged as a Home Assistant app for the machine Home Assistant runs on; audio devices must be available to it (pass-through in a VM).
- Discovered by the ESPHome integration (otherwise added by IP, port 6053).
- Exposes media player, two assistants with their own wake words, mute, thinking sound, microphone volume, noise suppression, auto gain and sensitivities.
- Wake words live in `/share/assist_satellite/wakewords` (`internal`, `downloaded`, `custom`).
- Can duck a Music Assistant Local Audio (Sendspin) player on the same speaker.
- The app repository has to be added manually for now.
