<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/linux-voice-assistant/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Linux Voice Assistant (LVA)

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🔵 | Stop a ringing timer, both directions | [Stop the ringing from anywhere](../../improvements/timers/stop-ringing.md) |
> | 🔵 | Music player and ducking move to Sendspin | [Media player independent from voice](../../improvements/architecture/separate-media-player.md) |
> | 🔵 | Calibration, sensitivity slider and beamforming | [Audio settings set themselves](../../improvements/setup/automatic-audio-settings.md) |
> | 🟣 | Timers come from the voice app, chime from the announcement pipeline | [Timers and announcements move into the voice app](../../improvements/timers/timers-in-the-voice-app.md) |
> | 🟣 | Sends a score, wake sound after the decision | [The nearest satellite answers](../../improvements/wake-word/satellite-selection.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


Voice satellite for Linux that speaks the ESPHome protocol. It comes as a program or container, as the [Assist Satellite app](#assist-satellite-app) for Home Assistant, and with the [Peripheral Controller](#peripheral-controller) for LEDs and buttons.

| | |
|---|---|
| Repository | [OHF-Voice/linux-voice-assistant](https://github.com/OHF-Voice/linux-voice-assistant) |
| Latest release | v2.2.1 (2026-12-10) |
| Upstream behavior guide | [docs/behavior.md](https://github.com/OHF-Voice/linux-voice-assistant/blob/main/docs/behavior.md), authoritative for details |

## Connections

| With | How | Direction of data |
|---|---|---|
| Home Assistant | ESPHome API server on port 6053, announced by mDNS | microphone audio out; events, replies, media, timers in |
| Peripherals (usually [Peripheral Controller](#peripheral-controller)) | websocket server on 6055, localhost by default | state out; commands in |
| Sound server (PulseAudio/PipeWire) | microphone and three players | audio |
| Sendspin player | Unix control socket | play, pause, volume, status |

## Inside

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  M[Microphone] --> V[Mic volume] --> P["Noise suppression /<br/>auto gain (optional)"]
  P --> W[Wake word models]
  P --> S[Stop word]
  P --> C[Conversation handling]
  W --> C
  C <--> A["ESPHome API server<br/>stop ringing, both directions"] <--> HA[Home Assistant]
  C --> O["Players: music,<br/>assistant, alarm"]
  C <--> X[Peripheral API]
  C -.->|voice activity| SS["Sendspin: playback and ducking"]
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class M,V,W,S,C,HA,X now
  class P idea
  class A,O,SS filed
```

- One **audio loop** records blocks of 1024 samples, applies mic volume and optionally WebRTC noise suppression and gain, then feeds conversation handling, wake words and stop word.
- **Wake word models** run only while no conversation is active and are reset afterwards.
- **Conversation handling** is one of several variants: standard, one that also sends the last 1.5 s before the wake word so Home Assistant can verify it, and a not yet implemented incubator variant that falls back to standard.
- **Satellite** code translates between ESPHome messages and these parts, including entities (media player, mute, sensitivities, wake word selection).
- **Timers** are an own list, stored on disk, merged with Home Assistant's after a reconnect.
- **State** that survives restarts is in `preferences.json`: volume, mute, wake words, sensitivities, timers.

## Behavior

- Appears in Home Assistant as an ESPHome device.
- Up to two wake words (microWakeWord or openWakeWord), each with its own sensitivity and assistant.
- Music is ducked to 50 % (or paused) during a conversation, announcement or ringing timer, never ended by the assistant. A ringing timer is ducked too during a conversation or announcement.
- A Sendspin player next to it is ducked through its PulseAudio/PipeWire stream (default), or over the control socket (group volume, or stop and restart).
- The stop word counts only while a reply, announcement or timer is audible.
- Timers ring also without Home Assistant.
- If the microphone fails or stalls, LVA tries to reopen it or exits so Docker or systemd restarts it.

## Assist Satellite app

Runs LVA on a Home Assistant OS machine with a USB microphone and speaker.

| | |
|---|---|
| App repository | [OHF-Voice/apps](https://github.com/OHF-Voice/apps/tree/main/assist_satellite) |
| Runtime | [Linux Voice Assistant](#linux-voice-assistant-lva) |
| Version | 2.2.2 |

### Connections

| With | How |
|---|---|
| Home Assistant | ESPHome API, port 6053, Supervisor discovery |
| Peripherals | websocket, port 6055, on **all addresses** by default, without authentication |
| [Local Audio (Sendspin) app](../local-audio/behavior.md) | control socket `control.sock`; the app reads it through the config folders of other apps |

### Behavior

- Audio devices must be available to the machine (pass-through in a VM).
- The app options are LVA's settings; how it works inside is on the LVA page.
- Wake words live in `/share/assist_satellite/wakewords` (`internal`, `downloaded`, `custom`).
- The app repository has to be added manually for now.

## Peripheral Controller

Drives LEDs, buttons and sensors of a satellite.

| | |
|---|---|
| Repository | [OHF-Voice/lva-peripheral-controller](https://github.com/OHF-Voice/lva-peripheral-controller) |
| Latest release | v0.0.3 (2026-12-08) |
| Upstream docs | [behavior.md](https://github.com/OHF-Voice/lva-peripheral-controller/blob/main/docs/behavior.md) |

### Connections

| With | How | Data |
|---|---|---|
| LVA | websocket client to `/v2` of the peripheral API | in: `lva_status`, `state`, `mute_status`, `volume_status`, timer events, `media_player_status`; out: `listening_start`/`_stop`, `muted_on`/`_off`, `volume_*`, `timer_stop`, its own status |
| Home Assistant | own ESPHome device, port 6054 | LED light, button presses, child lock, sensors |
| Hardware | per device type | LEDs, GPIO or USB buttons, sensors, hardware mute |

Both connections are independent: LPC works without LVA, and what cannot be delivered is dropped, not queued. After a reconnect to LVA it gets the current state.

### Inside

- **Device setup** layers built-in defaults, the device type and the user's TOML configuration; the most specific wins.
- **Press detection** turns button edges into single, double, triple, long and repeat; **button actions** decide what a press does.
- **LVA bridge** keeps the websocket and translates the protocol.
- **Display** picks the function to show (for example listening or timer ringing), **appearance** and **animation** give color and pattern, **LED output** draws it.
- **State store** keeps child lock and light across restarts.

### Behavior

- Device types: ReSpeaker 2mic and 4mic HATs, ReSpeaker USB Mic Array, Jabra Speak 410, Satellite1 HAT.
- With the child lock on, nothing is sent to LVA; presses are still reported to Home Assistant.
- Upstream notes that the drivers were largely not yet tried on hardware.

## Status

How far this page is documented and checked: deep dive [#49](https://github.com/florian-asche/ohf-voice/issues/49), Peripheral API [#94](https://github.com/florian-asche/ohf-voice/issues/94).
