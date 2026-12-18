# ohf-voice: target state

> **You are on the branch `proposals`.** It describes how Home Assistant Voice **should** work. Nothing under [Improvements](docs/improvements/README.md) exists unless its status says so. The current state is on [`main`](https://github.com/florian-asche/ohf-voice/tree/main).

Documentation of **Home Assistant Voice**: the applications, how they are connected and how each one works.

**Snapshot: 2026-12-19.** Written from the documentation and the default branches of the upstream repositories ([sources](docs/sources.md)). Nothing here was verified on hardware.

This is a private documentation project, not an official Open Home Foundation repository.

## Start here

- [Applications and their connections](docs/architecture/connections.md): who talks to whom, over which protocol and port.
- [Flows](docs/architecture/flows.md): what happens step by step, from the wake word to the answer.
- [Improvements](docs/improvements/README.md): table of open improvement issues, and what they change compared to today.
- [Suggestions](docs/improvements/suggestions.md): further ideas and who had them.

## Applications

Each page starts with links and latest version, followed by connections and how it works.

| Application | Role | Latest version |
|---|---|---|
| [Home Assistant](docs/components/home-assistant/behavior.md) | Hub | 2026.12.2 |
| [ESPHome voice assistant](docs/components/esphome/behavior.md) | Satellite firmware components | 2026.12.1 |
| [Voice Preview Edition](docs/components/voice-pe/behavior.md) | Reference satellite | 26.9.0 (26.12.0 pre-release) |
| [Linux Voice Assistant](docs/components/linux-voice-assistant/behavior.md) | Satellite on Linux | v2.2.1 |
| [LVA Peripheral Controller](docs/components/lva-peripheral-controller/behavior.md) | LEDs, buttons, sensors for LVA | v0.0.3 |
| [Assist Satellite app](docs/components/assist-satellite-app/behavior.md) | LVA as a Home Assistant app | 2.2.2 |
| [Voice Support app](docs/components/voice-support/behavior.md) | Wake word verification, command boundaries | 0.4.0 |
| [Voice Incubator app](docs/components/voice-incubator/behavior.md) | Experimental all-in-one voice app | 0.3.12 |
| [Voice Incubator integration](docs/components/voice-incubator-integration/behavior.md) | Home Assistant side of the incubator | 0.3.2 |
| [Voice Incubator firmware](docs/components/voice-incubator-firmware/behavior.md) | Incubator satellite | no versioned release |
| [Speech-to-Phrase](docs/components/speech-to-phrase/behavior.md) | Constrained speech-to-text | app 2.2.0 |
| [Whisper](docs/components/whisper/behavior.md) | Speech-to-text | app 3.10.0 |
| [Piper](docs/components/piper/behavior.md) | Text-to-speech | app 2.5.7 |
| [Script Agent](docs/components/script-agent/behavior.md) | LLM conversation agent for scripts | app 1.1.0 |
| [Wyoming Satellite](docs/components/wyoming-satellite/behavior.md) | Former Linux satellite (archived) | v1.4.1 |

## Building blocks

| Page | Role |
|---|---|
| [Wake word engines](docs/components/wake-word/behavior.md) | microWakeWord, openWakeWord (and its app) |
| [Intents and HassIL](docs/components/intents/behavior.md) | Local intent recognition |
| [Wyoming protocol](docs/components/wyoming/behavior.md) | Protocol of the speech services |
