# ohf-voice

Documentation of **Home Assistant Voice**: every part of it, how each app works, and how the parts together form a voice pipeline.

`main` describes the **current state**. The design of a future architecture happens on the branch `design/future-architecture`, see [TODO.md](TODO.md).

**Snapshot: 2026-12-18.** Written from the documentation and the default branches of the upstream repositories ([sources](docs/sources.md)). Nothing here was verified on hardware.

This is a private documentation project, not an official Open Home Foundation repository.

## Architecture

| Page | Content |
|---|---|
| [Overview](docs/architecture/overview.md) | Building blocks, who talks to whom, the three pipelines compared |
| [Standard pipeline](docs/architecture/standard-pipeline.md) | Assist: wake word, speech-to-text, intent, text-to-speech |
| [Verification pipeline (beta)](docs/architecture/verification-pipeline.md) | Second wake word verification with the Voice Support app |
| [Incubator pipeline](docs/architecture/incubator-pipeline.md) | Own app, firmware and protocol |
| [Protocols](docs/architecture/protocols.md) | ESPHome API, Wyoming, Voice Support, incubator, peripheral API |

## Components

Each `behavior.md` starts with the brief facts (links, latest version), followed by how the component works.

| Component | Role | Latest version |
|---|---|---|
| [Home Assistant](docs/components/home-assistant/behavior.md) | Runs the Assist pipeline | 2026.12.2 |
| [ESPHome voice assistant](docs/components/esphome/behavior.md) | Satellite side of Assist | 2026.12.1 |
| [Voice Preview Edition](docs/components/voice-pe/behavior.md) | Reference satellite hardware and firmware | 26.9.0 (26.12.0 pre-release) |
| [Linux Voice Assistant](docs/components/linux-voice-assistant/behavior.md) | Satellite on Linux | v2.2.1 |
| [LVA Peripheral Controller](docs/components/lva-peripheral-controller/behavior.md) | LEDs, buttons, sensors for LVA | v0.0.3 |
| [Assist Satellite app](docs/components/assist-satellite-app/behavior.md) | LVA as a Home Assistant app | 2.2.2 |
| [Voice Support app](docs/components/voice-support/behavior.md) | Wake word verification and endpointing | 0.4.0 |
| [Voice Incubator app](docs/components/voice-incubator/behavior.md) | Experimental all-in-one voice app | 0.3.12 |
| [Voice Incubator integration](docs/components/voice-incubator-integration/behavior.md) | Home Assistant side of the incubator | 0.3.2 |
| [Voice Incubator firmware](docs/components/voice-incubator-firmware/behavior.md) | Satellite firmware of the incubator | no versioned release |
| [Wake word engines](docs/components/wake-word/behavior.md) | microWakeWord, openWakeWord | see page |
| [Speech-to-Phrase](docs/components/speech-to-phrase/behavior.md) | Constrained speech-to-text | app 2.2.0 |
| [Whisper](docs/components/whisper/behavior.md) | Speech-to-text | app 3.10.0 |
| [Piper](docs/components/piper/behavior.md) | Text-to-speech | app 2.5.7 |
| [Intents and HassIL](docs/components/intents/behavior.md) | Local intent recognition | intents 2026.12.1 |
| [Script Agent](docs/components/script-agent/behavior.md) | LLM conversation agent for scripts | app 1.1.0 |
| [Wyoming protocol](docs/components/wyoming/behavior.md) | Protocol of the speech services | v1.12.0 |
| [Wyoming Satellite](docs/components/wyoming-satellite/behavior.md) | Former Linux satellite (archived) | v1.4.1 |
