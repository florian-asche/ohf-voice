<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/local-audio/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Local Audio app (Sendspin player)

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟡 | Compose runs the published image by default | [Standalone Compose project as the default](../../improvements/architecture/standalone-compose.md) |
> | 🔵 | Sendspin plays and ducks the whole room | [Media player independent from voice](../../improvements/architecture/separate-media-player.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

Plays Music Assistant audio on the machine it runs on, through ALSA, PulseAudio or PipeWire. It is packaging around the player [sendspin-cpp-cli](https://github.com/Sendspin/sendspin-cpp-cli). Read from the repository's documentation, not tested.

| | |
|---|---|
| Repository | [music-assistant/local-audio-addon](https://github.com/music-assistant/local-audio-addon) |
| Latest release | 0.3.4 (2026-12-06), Home Assistant app marked experimental |
| Runs as | Home Assistant app or Docker Compose |

## Connections

| With | How | Direction of data |
|---|---|---|
| Music Assistant | Sendspin on port 8928 (`port` / `SENDSPIN_PORT`), announced by mDNS; encrypted, paired once | audio in |
| [LVA](../linux-voice-assistant/behavior.md) | Unix control socket `control.sock` | state, play/pause, volume; ducking |
| Sound server or ALSA of the host | PulseAudio, PipeWire or ALSA | audio out |

```mermaid
flowchart LR
  MA["Music Assistant"] <-->|Sendspin| P["Local Audio<br/>player"]
  LVA["Linux Voice Assistant"] <-->|control.sock| P
  P --> S["ALSA / PulseAudio / PipeWire"]
```

## Behavior

- With a `server` set, the player dials out instead of being discovered.
- The control socket is in its own directory, `/run/sendspin-cli/socket`, apart from the rendered configuration. The Home Assistant app maps its own config folder there, so another app such as [Assist Satellite](../linux-voice-assistant/behavior.md#assist-satellite-app) can reach it ([#67](https://github.com/music-assistant/local-audio-addon/pull/67)).
- Whoever reaches the socket controls the player, including pairing.
- The listening port is configurable, 1024-65535 ([#66](https://github.com/music-assistant/local-audio-addon/pull/66)).
- Under Compose the player can run as a regular user (`SENDSPIN_USER_ID`); the container still starts as root ([#68](https://github.com/music-assistant/local-audio-addon/pull/68)). With the bundled Avahi, a user id other than 1000 cannot register over mDNS.
- Optional: hook commands at start and stop of a stream, and a capture device as a source for Music Assistant.

## Status

How far this page is documented and checked: deep dive [#115](https://github.com/florian-asche/ohf-voice/issues/115).
