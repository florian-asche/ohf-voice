# ohf-voice

Documentation of **Home Assistant Voice**: the applications, how they are connected and how each one works.

`main` describes the **current state**. What should change is on the branch [`proposals`](https://github.com/florian-asche/ohf-voice/tree/proposals).

**Snapshot: 2026-12-19.** Written from the documentation and the default branches of the upstream repositories ([sources](docs/sources.md)). Nothing here was verified on hardware.

This is a private documentation project, not an official Open Home Foundation repository.

## Three branches, three questions

| Branch | Question | Contains | State |
|---|---|---|---|
| **[`main`](https://github.com/florian-asche/ohf-voice/tree/main)** (you are here) | How does it work **today**? | Applications, connections, flows | maintained |
| **[`proposals`](https://github.com/florian-asche/ohf-voice/tree/proposals)** | How **should** it work? | Improvement issues, suggestions, today vs. proposed | maintained |
| **[`design/future-architecture`](https://github.com/florian-asche/ohf-voice/tree/design/future-architecture)** | What does the **architecture of the future** look like? | Overall design | not started |

```mermaid
flowchart LR
  M["main<br/>today"] --> P["proposals<br/>target state, step by step"]
  P --> D["design/future-architecture<br/>the big picture"]
```

## Start here

| I want to know… | Page |
|---|---|
| who talks to whom, over which protocol and port | [Applications and their connections](docs/architecture/connections.md) |
| what happens from the wake word to the answer | [Flows](docs/architecture/flows.md) |
| how one application works | [Applications](#applications) below |
| what should change | [Branch `proposals`](https://github.com/florian-asche/ohf-voice/tree/proposals) |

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
