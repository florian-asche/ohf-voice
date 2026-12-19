<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/tree/proposals">🎯 Target (proposals)</a></p>

<img src="docs/assets/welcome-start.svg" alt="Welcome" width="100%">

> [!WARNING]
> # ohf-voice
>
> Documentation of **Home Assistant Voice**: the applications, how they are connected and how each one works.
>
> `main` describes the **current state**. What should change is on the branch [`proposals`](https://github.com/florian-asche/ohf-voice/tree/proposals).
>
> **Snapshot: 2026-12-19.** Written from the documentation and the default branches of the upstream repositories ([sources](docs/sources.md)). Nothing here was verified on hardware.
>
> This is a private documentation project, not an official Open Home Foundation repository.
>
> ## Two branches, two questions
>
> | Branch | Question | Contains | State |
> |---|---|---|---|
> | **[`main`](https://github.com/florian-asche/ohf-voice/tree/main)** (you are here) | How does it work **today**? | Applications, connections, flows | maintained |
> | **[`proposals`](https://github.com/florian-asche/ohf-voice/tree/proposals)** | How **should** it work? | Improvement issues, suggestions, today vs. proposed | maintained |
>
> ```mermaid
> flowchart LR
>   M["main<br/>today"] --> P["proposals<br/>target state, step by step"]
> ```

<img src="docs/assets/welcome-end-main.svg" alt="Next: the documentation" width="100%">

<img src="docs/assets/docs-start.svg" alt="Documentation" width="100%">

> [!NOTE]
> ## Start here
>
> | I want to know… | Page |
> |---|---|
> | who talks to whom, over which protocol and port | [Applications and their connections](docs/architecture/connections.md) |
> | which voice pipeline does what | [Pipelines](docs/architecture/pipelines.md) |
> | what happens from the wake word to the answer | [Flows](docs/architecture/flows.md) |
> | how one application works | [Applications](#applications) below |
> | what should change | [Branch `proposals`](https://github.com/florian-asche/ohf-voice/tree/proposals) |
>
> ## Three voice pipelines
>
> | Pipeline | Who checks the wake word | Who runs the command | Satellite firmware |
> |---|---|---|---|
> | [Standard](docs/architecture/pipelines.md#standard) | the satellite | Home Assistant | Voice PE firmware, LVA |
> | [Second wake word verification](docs/architecture/pipelines.md#second-wake-word-verification) | the satellite, then the Voice Support app | Home Assistant | Voice PE firmware 26.12.0 pre-release, LVA |
> | [Incubator](docs/architecture/pipelines.md#incubator) | the satellite, then the Voice Incubator app | Voice Incubator app, using Home Assistant | Voice Incubator firmware |
>
> ## Applications
>
> Each page starts with links and latest version, followed by connections and how it works.
>
> | Application | Role | Latest version |
> |---|---|---|
> | [Home Assistant](docs/components/home-assistant/behavior.md) | Hub | 2026.12.2 |
> | [ESPHome voice assistant](docs/components/esphome/behavior.md) | Satellite firmware components | 2026.12.1 |
> | [Linux Voice Assistant](docs/components/linux-voice-assistant/behavior.md), incl. [Assist Satellite app](docs/components/linux-voice-assistant/behavior.md#assist-satellite-app) and [Peripheral Controller](docs/components/linux-voice-assistant/behavior.md#peripheral-controller) | Satellite on Linux | v2.2.1 (app 2.2.2, controller v0.0.3) |
> | [Voice Support app](docs/components/voice-support/behavior.md) | Wake word verification, command boundaries | 0.4.0 |
> | [Voice Incubator app](docs/components/voice-incubator/behavior.md) | Experimental all-in-one voice app | 0.3.12 |
> | [Voice Incubator integration](docs/components/voice-incubator-integration/behavior.md) | Home Assistant side of the incubator | 0.3.2 |
> | [Voice PE firmware](docs/components/voice-pe/behavior.md) | Standard firmware of the Voice Preview Edition | 26.9.0 (26.12.0 pre-release) |
> | [Voice Incubator firmware](docs/components/voice-incubator-firmware/behavior.md) | Incubator satellite | no versioned release |
> | [Local Audio app](docs/components/local-audio/behavior.md) | Sendspin player for Music Assistant | 0.3.4 |
> | [Speech-to-Phrase](docs/components/speech-to-phrase/behavior.md) | Constrained speech-to-text | app 2.2.0 |
> | [Whisper](docs/components/whisper/behavior.md) | Speech-to-text | app 3.10.0 |
> | [Piper](docs/components/piper/behavior.md) | Text-to-speech | app 2.5.7 |
> | [Script Agent](docs/components/script-agent/behavior.md) | LLM conversation agent for scripts | app 1.1.0 |
> | [Wyoming Satellite](docs/components/wyoming-satellite/behavior.md) | Former Linux satellite (archived) | v1.4.1 |
>
> ## Building blocks
>
> | Page | Role |
> |---|---|
> | [Wake word engines](docs/components/wake-word/behavior.md) | microWakeWord, openWakeWord (and its app) |
> | [Intents and HassIL](docs/components/intents/behavior.md) | Local intent recognition |
> | [Wyoming protocol](docs/components/wyoming/behavior.md) | Protocol of the speech services |

<img src="docs/assets/docs-end.svg" alt="End of the documentation" width="100%">
