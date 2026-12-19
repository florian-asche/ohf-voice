<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/components/voice-pe/behavior.md">🎯 Target (proposals)</a></p>

# Home Assistant Voice Preview Edition firmware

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
```

- The XMOS chip has its own firmware (1.3.1), which the ESP32 updates.
- The media player mixes music and announcements; music is lowered by 20 dB during interactions.
- Announcements and the timer sound share one announcement pipeline; only the music pipeline (URL and Sendspin) is ducked.

## Wake words

- Okay Nabu, Hey Jarvis, Hey Mycroft; "stop" (internal) and a voice activity model.
- **Sensitivity** has three steps. While Home Assistant verifies wake words the cutoffs are lowered (to 0.30–0.50), except while a timer rings.
- "stop" is only enabled while a timer rings or a reply plays longer than about a second.

## What happens on a wake word

```mermaid
flowchart TD
  W[Wake word] --> M{Muted?}
  M -->|yes| N[Nothing]
  M -->|no| T{Timer ringing?}
  T -->|yes| T1[Stop timer]
  T -->|no| R{Run active?}
  R -->|yes| R1[Stop run]
  R -->|no| A{Announcement playing?}
  A -->|yes| A1[Stop it]
  A -->|no| S["Start run<br/>(wake sound, unless verification)"]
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

```mermaid
sequenceDiagram
  actor U as User
  participant V as Voice PE
  participant HA as Home Assistant
  U->>V: "Set a timer for 5 minutes"
  V->>HA: voice command
  HA-->>V: timer started
  V->>V: counts down every second, LED ring shows it
  HA-->>V: timer updated or cancelled
  HA-->>V: timer finished
  V->>V: "Timer ringing" on, repeats the sound
  U->>V: "stop", wake word or center button
  V->>V: "Timer ringing" off
  V-->>HA: state of the "Timer ringing" switch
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
