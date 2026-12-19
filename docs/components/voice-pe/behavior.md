<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/voice-pe/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Home Assistant Voice Preview Edition firmware

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟡 | Fixes for echo, gain and own playback | [Better Voice PE audio](../../improvements/audio/voice-pe-audio.md) |
> | 🔵 | Stop a ringing timer, both directions | [Stop the ringing from anywhere](../../improvements/timers/stop-ringing.md) |
> | 🔵 | Say which timer finished | [Say which timer finished](../../improvements/timers/name-the-timer.md) |
> | 🔵 | Music player and ducking move to Sendspin | [Media player independent from voice](../../improvements/architecture/separate-media-player.md) |
> | 🟣 | Chime from the announcement pipeline instead of the own ringtone | [Timers and announcements move into the voice app](../../improvements/timers/timers-in-the-voice-app.md) |
> | 🟣 | Load timers at start | [Timers survive a restart](../../improvements/timers/survive-restart.md) |
> | 🔵 | Stream the answer | [Stream the answer](../../improvements/transport/stream-the-answer.md) |
> | 🔵 | New voice component, confirmation sound instead of waiting for a beep | [New ESPHome voice component](../../improvements/architecture/new-esphome-voice-component.md) |
> | 🟣 | Audio settings set themselves | [Audio settings set themselves](../../improvements/setup/automatic-audio-settings.md) |
> | 🟣 | Sends a score, wake sound after the decision | [The nearest satellite answers](../../improvements/wake-word/satellite-selection.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


Reference satellite: ESP32-S3 with an XMOS audio processor.

| | |
|---|---|
| Repository | [esphome/home-assistant-voice-pe](https://github.com/esphome/home-assistant-voice-pe) |
| Latest release | 26.9.0 (2026-09-17) |
| Pre-release | 26.12.0 (2026-12-18) |
| Alternative firmware | [OHF-Voice/voice-pe-alt-firmware](https://github.com/OHF-Voice/voice-pe-alt-firmware) (experimental) |

Described here: the default branch of the firmware.

## Connections

| With | How |
|---|---|
| Home Assistant | ESPHome API: voice assistant, media player, switches, events |
| Music Assistant | Sendspin player on the device |

## Inside

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  MIC[Microphones] --> X["XMOS (voice kit)<br/>echo, noise, gain"]
  X -->|channel 0| VA[voice_assistant]
  X -->|channel 1, raised| VA
  X --> WW[micro_wake_word]
  WW --> VA
  VA <--> HA[Home Assistant]
  VA --> MP["Media player:<br/>announcements, music"]
  MP --> SPK[Speaker / jack]
  VA --> LED[LED ring]
  VA -.->|voice activity| SS["Sendspin: playback and ducking"]
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class MIC,VA,HA,SPK,LED now
  class X,WW wip
  class MP,SS filed
```

- The XMOS chip has its own firmware (1.3.1), which the ESP32 updates.
- The media player mixes music and announcements; music is lowered by 20 dB during interactions.
- Announcements and the timer sound share one announcement pipeline; only the music pipeline (URL and Sendspin) is ducked.

## Wake words

- Okay Nabu, Hey Jarvis, Hey Mycroft; "stop" (internal) and a voice activity model.
- **Sensitivity** has three steps. While Home Assistant verifies wake words the cutoffs are lowered (to 0.30–0.50), except while a timer rings.
- "stop" is only enabled while a timer rings or a reply plays longer than about a second.

## What happens on a wake word

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart TD
  W[Wake word] --> M{Muted?}
  M -->|yes| N[Nothing]
  M -->|no| T{Timer ringing?}
  T -->|yes| T1["Stop timer<br/>and tell Home Assistant"]
  T -->|no| R{Run active?}
  R -->|yes| R1[Stop run]
  R -->|no| A{Announcement playing?}
  A -->|yes| A1[Stop it]
  A -->|no| S["Start run<br/>(wake sound, unless verification)"]
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class W,M,N,T,R,R1,A,A1,S now
  class T1 filed
```

## Center button

| Press | Effect |
|---|---|
| Single | stops in this order: timer, run, announcement, music (pause); otherwise starts a run |
| Double, triple, long | plays a sound and sends an event to Home Assistant for automations |
| 10 s and more | factory reset with warning |

**Dial:** volume. With the button held: LED color, or the group volume while Sendspin plays.
**Mute:** a hardware switch overrides the Home Assistant switch.

## LED phases

idle → waiting for command → listening → thinking → replying; also not ready (no Home Assistant), error, muted, timer.

## Timers

Timers are created by voice and belong to Home Assistant. The device gets every change as an event and keeps its own copy in memory, which is what it displays and rings.

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
sequenceDiagram
  actor U as User
  participant V as Voice PE
  participant HA as Home Assistant
  U->>V: "Set a timer for 5 minutes"
  V->>HA: voice command
  HA-->>V: timer started
  V->>V: counts down every second, LED ring shows it
  rect rgba(147, 51, 234, 0.25)
  V->>HA: idea: get my timers after a restart
  end
  HA-->>V: timer updated or cancelled
  HA-->>V: timer finished
  V->>V: "Timer ringing" on, repeats the sound
  rect rgba(59, 130, 246, 0.25)
  Note over V: filed: say the timer's name
  end
  U->>V: "stop", wake word or center button
  V->>V: "Timer ringing" off
  V-->>HA: state of the "Timer ringing" switch
  rect rgba(59, 130, 246, 0.25)
  V->>HA: filed: this timer stopped ringing
  HA->>V: filed: X in Home Assistant stops the ringing
  end
  rect rgba(147, 51, 234, 0.25)
  Note over V,HA: idea: the voice app holds the timers and plays chime and announcement
  end
```

**While running**

- The LED ring empties with the remaining time. With several timers it shows the active one with the least time left.
- A voice interaction or another LED state takes precedence over the timer display.
- The device counts down itself, but rings only when Home Assistant sends `finished`.

**While ringing**

- The finished sound repeats with a pause of 500 ms, music is lowered by 20 dB and the LED ring shows the ringing effect.
- The "stop" word is enabled, and the lowered wake word cutoffs for verification are not used.
- Stopped by "stop", a wake word, the center button, the "Timer ringing" switch, or after 15 minutes. Stopping it does not start a voice run.

**"Timer ringing" switch**

- One switch for the device, not one per timer: on while ringing.
- Turning it off in Home Assistant stops the ringing; turning it on makes the device ring.
- The finished timer is removed from the device's list at once, so ringing is only this switch.

**Restart and disconnect**

Timers are kept in memory only and are not loaded from Home Assistant at start, so after a restart the device does not show running timers. It still rings if it is connected when Home Assistant sends `finished`. Events sent while it is disconnected are not repeated: a timer that ends then does not ring.

All of this is read from the firmware code, not tested on a device.

## Status

How far this page is documented and checked: deep dive [#52](https://github.com/florian-asche/ohf-voice/issues/52).
