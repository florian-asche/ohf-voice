# ohf-voice

Documentation of **Home Assistant Voice**: the applications, how they are connected and how each one works.

`main` describes the **current state**. What should change is on [its own branch](#-where-it-should-go).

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

## 🎯 Where it should go

Everything that does not exist yet lives on [`proposals`](https://github.com/florian-asche/ohf-voice/tree/proposals). Start with the [overview of all improvements](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/README.md) or the [suggestions](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/suggestions.md).

| Epic | Goal | Backlog issues | Read more |
|---|---|---|---|
| [⏱️ Timers](#epic-timers) | Timers visible and controllable in Home Assistant | [#66](https://github.com/OHF-Voice/backlog-issues/issues/66), [#135](https://github.com/OHF-Voice/backlog-issues/issues/135), [#137](https://github.com/OHF-Voice/backlog-issues/issues/137), [#138](https://github.com/OHF-Voice/backlog-issues/issues/138) | [today → proposed](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/timers.md) |
| [🗣️ Wake word and transcripts](#epic-wake-word) | Fewer false and missed wakes, custom wake words | [#87](https://github.com/OHF-Voice/backlog-issues/issues/87), [#113](https://github.com/OHF-Voice/backlog-issues/issues/113), [#124](https://github.com/OHF-Voice/backlog-issues/issues/124), [#125](https://github.com/OHF-Voice/backlog-issues/issues/125) | [today → proposed](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/wake-word.md) |
| [🧑 Voice ID](#epic-voice-id) | Voice knows who is speaking | [#128](https://github.com/OHF-Voice/backlog-issues/issues/128), [#129](https://github.com/OHF-Voice/backlog-issues/issues/129), [#130](https://github.com/OHF-Voice/backlog-issues/issues/130), [#131](https://github.com/OHF-Voice/backlog-issues/issues/131) | [today → proposed](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/voice-id.md) |
| [💬 Conversation](#epic-conversation) | Follow-ups and better local understanding | [#2](https://github.com/OHF-Voice/backlog-issues/issues/2), [#11](https://github.com/OHF-Voice/backlog-issues/issues/11), [#85](https://github.com/OHF-Voice/backlog-issues/issues/85), [#92](https://github.com/OHF-Voice/backlog-issues/issues/92), [#133](https://github.com/OHF-Voice/backlog-issues/issues/133) | [today → proposed](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/conversation.md) |
| [🏗️ Architecture and media](#epic-architecture) | Voice in an app, media separate from the satellite | [#84](https://github.com/OHF-Voice/backlog-issues/issues/84), [#132](https://github.com/OHF-Voice/backlog-issues/issues/132), [#144](https://github.com/OHF-Voice/backlog-issues/issues/144) | [today → proposed](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/architecture.md) |
| [🎚️ Audio and speech-to-text](#epic-audio) | Better captured audio and recognition | [#86](https://github.com/OHF-Voice/backlog-issues/issues/86), [#88](https://github.com/OHF-Voice/backlog-issues/issues/88), [#145](https://github.com/OHF-Voice/backlog-issues/issues/145) | [today → proposed](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/audio.md) |
| [📡 Audio transport](#epic-transport) | Decide how answer audio reaches the satellite | [#139](https://github.com/OHF-Voice/backlog-issues/issues/139) | [today → proposed](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/suggestions.md#streaming-answer-audio) |
| [🔧 Device setup](#epic-setup) | A satellite that sets itself up well | [#140](https://github.com/OHF-Voice/backlog-issues/issues/140) | [today → proposed](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/suggestions.md#automatic-device-setup) |

🟡 in progress · 🔵 filed as issue · ⚪ idea

<a name="epic-timers"></a>

### ⏱️ Timers

| | Topic | Today | Wanted |
|:-:|---|---|---|
| 🟡 | **[Timers on dashboards](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/timers.md#timers-visible-in-home-assistant)** | ESPHome and Wyoming timers are in Home Assistant | Also VoIP and the mobile app |
| 🔵 | **[Stop the ringing from anywhere](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/timers.md#stop-a-ringing-timer-from-the-ui-138)** | Only the device knows and stops the ringing | ✕ in Home Assistant stops it, and Home Assistant sees when it stopped |
| ⚪ | **[Timers survive a restart](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/timers.md#voice-pe-loads-its-timers-at-start-suggestion)** | Voice PE forgets its timers | Loads them at start and rings again, like LVA |

<a name="epic-wake-word"></a>

### 🗣️ Wake word and transcripts

| | Topic | Today | Wanted |
|:-:|---|---|---|
| 🟡 | **[Second check by transcript](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/wake-word.md#second-check-through-partial-transcripts-113)** | One transcript at the end | Partial text confirms the wake word while you speak |
| 🟡 | **[Wake word verification for everyone](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/wake-word.md#voice-support-rollout)** | Voice Support as a preview feature | Tested with Voice PE firmware and rolled out |
| 🔵 | **[Your own wake word](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/wake-word.md#wake-word-epic-87)** | A fixed set of words | Custom words, verification, streaming detection |

<a name="epic-voice-id"></a>

### 🧑 Voice ID

| | Topic | Today | Wanted |
|:-:|---|---|---|
| 🔵 | **[Set up your voice](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/voice-id.md)** | The pipeline does not know who speaks | Each person sets up Voice ID, data stays local |
| 🔵 | **[See who spoke](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/voice-id.md)** | Activity shows what happened | Activity also shows who asked for it |
| 🔵 | **[Personal commands](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/voice-id.md)** | The same for everyone | Sentences and automations depend on the speaker |

<a name="epic-conversation"></a>

### 💬 Conversation

| | Topic | Today | Wanted |
|:-:|---|---|---|
| 🟡 | **[Follow-up conversations](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/conversation.md)** | Follow-up after a question | Talk and listen at the same time |
| 🔵 | **[Ask for missing details](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/conversation.md)** | "Set a timer" has no duration | Assist asks "For how long?" |
| 🔵 | **[Smarter local understanding](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/conversation.md)** | Sentence templates | Local models matching the hardware |
| 🔵 | **[Flexible sentence triggers](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/conversation.md)** | Triggers match their sentences | The agent also understands similar wording |

<a name="epic-architecture"></a>

### 🏗️ Architecture and media

| | Topic | Today | Wanted |
|:-:|---|---|---|
| 🟡 | **[A leaner pipeline](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/architecture.md#fewer-pipeline-parts-in-home-assistant-144)** | Home Assistant processes audio itself | Audio work moves into the voice app |
| 🔵 | **[Music independent of the satellite](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/architecture.md#media-player-separate-from-the-satellite-132)** | Each satellite plays and ducks on its own | Sendspin plays and ducks the whole room |
| 🔵 | **[Voice V2 alpha](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/architecture.md#voice-v2-alpha-84)** | Reworks happen in the existing parts | A separate app to try them |

<a name="epic-audio"></a>

### 🎚️ Audio and speech-to-text

| | Topic | Today | Wanted |
|:-:|---|---|---|
| 🟡 | **[Better Voice PE audio](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/audio.md#voice-pe-audio-fixes-145)** | "stop", echo and gain problems | Fixes in XMOS and ESPHome |
| 🔵 | **[Audio processing in the app](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/audio.md#epics)** | Fixed in firmware or per device | Gain and noise filtering, later speaker direction |
| 🔵 | **[Built-in speech-to-text](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/audio.md#epics)** | Separate speech apps | Embedded recognition and speech detection |

<a name="epic-transport"></a>

### 📡 Audio transport

| | Topic | Today | Wanted |
|:-:|---|---|---|
| 🟡 | **[Reachable answer audio](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/suggestions.md#streaming-answer-audio)** | Satellite may get an unreachable URL and stays silent | The internal URL is preferred |
| ⚪ | **[Stream the answer](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/suggestions.md#streaming-answer-audio)** | The device fetches a URL | Audio comes over the open connection |

<a name="epic-setup"></a>

### 🔧 Device setup

| | Topic | Today | Wanted |
|:-:|---|---|---|
| 🔵 | **[A better setup wizard](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/suggestions.md#automatic-device-setup)** | Wizard lags behind ESPHome | Matches the current experience |
| ⚪ | **[Audio settings set themselves](https://github.com/florian-asche/ohf-voice/blob/proposals/docs/improvements/suggestions.md#automatic-device-setup)** | Gain and filters chosen by hand | Setup measures and sets gain, echo cancellation and more |

## Start here

| I want to know… | Page |
|---|---|
| who talks to whom, over which protocol and port | [Applications and their connections](docs/architecture/connections.md) |
| what happens from the wake word to the answer | [Flows](docs/architecture/flows.md) |
| how one application works | [Applications](#applications) below |
| what should change | [Where it should go](#-where-it-should-go) |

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
