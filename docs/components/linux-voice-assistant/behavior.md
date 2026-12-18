# Linux Voice Assistant (LVA)

Voice satellite for Linux that speaks the ESPHome protocol.

| | |
|---|---|
| Repository | [OHF-Voice/linux-voice-assistant](https://github.com/OHF-Voice/linux-voice-assistant) |
| Latest release | v2.2.1 (2026-12-10) |

## Behavior

Short version of the [upstream behavior guide](https://github.com/OHF-Voice/linux-voice-assistant/blob/main/docs/behavior.md), which is authoritative.

- Appears in Home Assistant as an ESPHome device; no Wyoming.
- Wake words (microWakeWord or openWakeWord) run locally; up to two, each with its own sensitivity and assistant.
- Three players: music, assistant sounds and replies, alarm. Music is ducked (or paused) during a conversation, never ended by the assistant.
- The stop word is only listened for while a reply, announcement or timer is audible.
- Timers are kept and rung locally, also without Home Assistant.
- Select **Voice pipeline**: *Standard*, *Second-verification* (keeps 1.5 s of audio, no wake sound, only while Home Assistant asks for it), *Incubator* (placeholder, runs standard). A diagnostic sensor shows which one really runs.
- Hardware such as LEDs and buttons is attached through the peripheral API, usually with [LPC](../lva-peripheral-controller/behavior.md).
