<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/README.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

<img src="docs/assets/welcome-start.svg" alt="Welcome" width="100%">

> [!WARNING]
> # ohf-voice: target state
>
> > **You are on the branch `proposals`.** It describes how Home Assistant Voice **should** work. Nothing under [Improvements](docs/improvements/README.md) exists unless its status says so. The current state is on [`main`](https://github.com/florian-asche/ohf-voice/tree/main).
>
> Documentation of **Home Assistant Voice**: the applications, how they are connected and how each one works.
>
> **Snapshot: 2026-12-19.** Written from the documentation and the default branches of the upstream repositories ([sources](docs/sources.md)). Nothing here was verified on hardware.
>
> This is a private documentation project, not an official Open Home Foundation repository.
>
> ## Two branches, two questions
>
> | Branch | Question | Contains | State |
> |---|---|---|---|
> | **[`main`](https://github.com/florian-asche/ohf-voice/tree/main)** | How does it work **today**? | Applications, connections, flows | maintained |
> | **[`proposals`](https://github.com/florian-asche/ohf-voice/tree/proposals)** (you are here) | How **should** it work? | Improvement issues, suggestions, today vs. proposed | maintained |
>
> ```mermaid
> flowchart LR
>   M["main<br/>today"] --> P["proposals<br/>target state, step by step"]
> ```

<img src="docs/assets/welcome-end.svg" alt="Next: the target state" width="100%">

## 🎯 Where it should go

<img src="docs/assets/target-start.svg" alt="Target state" width="100%">

> [!IMPORTANT]
> 💡 **[Suggestions by florian-asche](docs/improvements/florian-asche.md):** my own ideas and filed issues on one page.
>
> Everything that does not exist yet is on this branch. Start with the [overview of all improvements](docs/improvements/README.md) or the [suggestions](docs/improvements/suggestions.md).
>
> 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away
>
> <a name="epic-timers"></a>
>
> ### ⏱️ Timers
>
> 🎯 *Timers visible and controllable in Home Assistant*
>
> | | Topic | Today | Wanted | Backlog issues |
> |:-:|---|---|---|---|
> | 🟡 | **[Timers on dashboards](docs/improvements/timers/on-dashboards.md)** | ESPHome and Wyoming timers are in Home Assistant | Also VoIP and the mobile app | [#66](https://github.com/OHF-Voice/backlog-issues/issues/66), [#135](https://github.com/OHF-Voice/backlog-issues/issues/135), [#137](https://github.com/OHF-Voice/backlog-issues/issues/137) |
> | 🔵 | **[Stop the ringing from anywhere](docs/improvements/timers/stop-ringing.md)** | Only the device knows and stops the ringing | ✕ in Home Assistant stops it, and Home Assistant sees when it stopped | [#138](https://github.com/OHF-Voice/backlog-issues/issues/138) |
> | 🟣 | **[Timers survive a restart](docs/improvements/timers/survive-restart.md)** | After a restart Voice PE does not know its timers | Loads them at start and rings again, like LVA | – |
> | 🔵 | **[Say which timer finished](docs/improvements/timers/name-the-timer.md)** | A finished timer only plays a sound | The device says the timer's name | [voice-pe#676](https://github.com/esphome/home-assistant-voice-pe/issues/676) |
>
> <a name="epic-wake-word"></a>
>
> ### 🗣️ Wake word and transcripts
>
> 🎯 *Fewer false and missed wakes, custom wake words*
>
> | | Topic | Today | Wanted | Backlog issues |
> |:-:|---|---|---|---|
> | 🟡 | **[Second check by transcript](docs/improvements/wake-word/check-by-transcript.md)** | One transcript at the end | Partial text confirms the wake word while you speak | [#113](https://github.com/OHF-Voice/backlog-issues/issues/113), [#115](https://github.com/OHF-Voice/backlog-issues/issues/115), [#116](https://github.com/OHF-Voice/backlog-issues/issues/116), [#117](https://github.com/OHF-Voice/backlog-issues/issues/117) |
> | 🟡 | **[Wake word verification for everyone](docs/improvements/wake-word/verification-rollout.md)** | Voice Support as a preview feature | Tested with Voice PE firmware and rolled out | [#124](https://github.com/OHF-Voice/backlog-issues/issues/124), [#125](https://github.com/OHF-Voice/backlog-issues/issues/125) |
> | 🔵 | **[Your own wake word](docs/improvements/wake-word/own-wake-word.md)** | A fixed set of words | Custom words, verification, streaming detection | [#87](https://github.com/OHF-Voice/backlog-issues/issues/87) |
>
> <a name="epic-voice-id"></a>
>
> ### 🧑 Voice ID
>
> 🎯 *Voice knows who is speaking*
>
> | | Topic | Today | Wanted | Backlog issues |
> |:-:|---|---|---|---|
> | 🔵 | **[Set up your voice](docs/improvements/voice-id/set-up-your-voice.md)** | The pipeline does not know who speaks | Each person sets up Voice ID, data stays local | [#128](https://github.com/OHF-Voice/backlog-issues/issues/128) |
> | 🔵 | **[See who spoke](docs/improvements/voice-id/see-who-spoke.md)** | Activity shows what happened | Activity also shows who asked for it | [#129](https://github.com/OHF-Voice/backlog-issues/issues/129) |
> | 🔵 | **[Personal commands](docs/improvements/voice-id/personal-commands.md)** | The same for everyone | Sentences and automations depend on the speaker | [#130](https://github.com/OHF-Voice/backlog-issues/issues/130), [#131](https://github.com/OHF-Voice/backlog-issues/issues/131) |
>
> <a name="epic-conversation"></a>
>
> ### 💬 Conversation
>
> 🎯 *Follow-ups and better local understanding*
>
> | | Topic | Today | Wanted | Backlog issues |
> |:-:|---|---|---|---|
> | 🟡 | **[Follow-up conversations](docs/improvements/conversation/follow-ups.md)** | Follow-up after a question | Talk and listen at the same time | [#2](https://github.com/OHF-Voice/backlog-issues/issues/2) |
> | 🔵 | **[Ask for missing details](docs/improvements/conversation/missing-details.md)** | "Set a timer" has no duration | Assist asks "For how long?" | [#11](https://github.com/OHF-Voice/backlog-issues/issues/11) |
> | 🔵 | **[Smarter local understanding](docs/improvements/conversation/local-understanding.md)** | Sentence templates | Local models matching the hardware | [#85](https://github.com/OHF-Voice/backlog-issues/issues/85), [#92](https://github.com/OHF-Voice/backlog-issues/issues/92) |
> | 🔵 | **[Flexible sentence triggers](docs/improvements/conversation/sentence-triggers.md)** | Triggers match their sentences | The agent also understands similar wording | [#133](https://github.com/OHF-Voice/backlog-issues/issues/133) |
>
> <a name="epic-architecture"></a>
>
> ### 🏗️ Architecture and media
>
> 🎯 *Voice in an app, media separate from the satellite*
>
> | | Topic | Today | Wanted | Backlog issues |
> |:-:|---|---|---|---|
> | 🟡 | **[A leaner pipeline](docs/improvements/architecture/leaner-pipeline.md)** | Home Assistant processes audio itself | Audio work moves into the voice app | [#144](https://github.com/OHF-Voice/backlog-issues/issues/144) |
> | 🔵 | **[Music independent of the satellite](docs/improvements/architecture/separate-media-player.md)** | Each satellite plays and ducks on its own | Sendspin plays and ducks the whole room | [#132](https://github.com/OHF-Voice/backlog-issues/issues/132) |
> | 🔵 | **[Voice V2 alpha](docs/improvements/architecture/voice-v2-alpha.md)** | Reworks happen in the existing parts | A separate app to try them | [#84](https://github.com/OHF-Voice/backlog-issues/issues/84) |
>
> <a name="epic-audio"></a>
>
> ### 🎚️ Audio and speech-to-text
>
> 🎯 *Better captured audio and recognition*
>
> | | Topic | Today | Wanted | Backlog issues |
> |:-:|---|---|---|---|
> | 🟡 | **[Better Voice PE audio](docs/improvements/audio/voice-pe-audio.md)** | "stop", echo and gain problems | Fixes in XMOS and ESPHome | [#145](https://github.com/OHF-Voice/backlog-issues/issues/145) |
> | 🔵 | **[Audio processing in the app](docs/improvements/audio/processing-in-app.md)** | Fixed in firmware or per device | Gain and noise filtering, later speaker direction | [#88](https://github.com/OHF-Voice/backlog-issues/issues/88), [#42](https://github.com/OHF-Voice/backlog-issues/issues/42) |
> | 🔵 | **[Built-in speech-to-text](docs/improvements/audio/built-in-speech-to-text.md)** | Separate speech apps | Embedded recognition and speech detection | [#86](https://github.com/OHF-Voice/backlog-issues/issues/86) |
>
> <a name="epic-transport"></a>
>
> ### 📡 Audio transport
>
> 🎯 *Decide how answer audio reaches the satellite*
>
> | | Topic | Today | Wanted | Backlog issues |
> |:-:|---|---|---|---|
> | 🟡 | **[Reachable answer audio](docs/improvements/transport/reachable-answer-audio.md)** | Satellite may get an unreachable URL and stays silent | The internal URL is preferred | [#139](https://github.com/OHF-Voice/backlog-issues/issues/139) |
> | 🟣 | **[Stream the answer](docs/improvements/transport/stream-the-answer.md)** | The device fetches a URL | Audio comes over the open connection | [#139](https://github.com/OHF-Voice/backlog-issues/issues/139) |
>
> <a name="epic-setup"></a>
>
> ### 🔧 Device setup
>
> 🎯 *A satellite that sets itself up well*
>
> | | Topic | Today | Wanted | Backlog issues |
> |:-:|---|---|---|---|
> | 🔵 | **[A better setup wizard](docs/improvements/setup/setup-wizard.md)** | Wizard lags behind ESPHome | Matches the current experience | [#140](https://github.com/OHF-Voice/backlog-issues/issues/140) |
> | 🟣 | **[Audio settings set themselves](docs/improvements/setup/automatic-audio-settings.md)** | Gain and filters chosen by hand | Setup measures and sets gain, echo cancellation and more | – |
>
> <a name="epic-other"></a>
>
> ### 🧰 Other
>
> 🎯 *Smaller improvements around voice*
>
> | | Topic | Today | Wanted | Backlog issues |
> |:-:|---|---|---|---|
> | 🟡 | **[Clean up debug recordings](docs/improvements/other/debug-recordings.md)** | Assist debug recordings stay on disk | Old recordings are cleaned up | [#96](https://github.com/OHF-Voice/backlog-issues/issues/96), [core#183621](https://github.com/home-assistant/core/pull/183621) |
> | 🔵 | **[Template function for exposed entities](docs/improvements/other/exposed-entities.md)** | Templates cannot list what is exposed to voice | `exposed_entities` template function (an earlier pull request was closed unmerged) | [#83](https://github.com/OHF-Voice/backlog-issues/issues/83) |
> | 🔵 | **[Name the Open Home Foundation](docs/improvements/other/open-home-naming.md)** | Repositories do not say they belong to the Open Home Foundation | Organization and repositories say so | [#78](https://github.com/OHF-Voice/backlog-issues/issues/78) |

<img src="docs/assets/target-end.svg" alt="End of the target state" width="100%">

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
> | what should change | [Where it should go](#-where-it-should-go) |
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
