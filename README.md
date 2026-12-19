<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/tree/main">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

<img src="docs/assets/welcome-start.svg" alt="Welcome" width="100%">

> [!WARNING]
> # ohf-voice: target state
>
> > **You are on the branch `proposals`.** It describes how Home Assistant Voice **should** work. Nothing under [Where it should go](#-where-it-should-go) exists unless its state says so. The current state is on [`main`](https://github.com/florian-asche/ohf-voice/tree/main).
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

> [!TIP]
> ## 💡 Suggestions by florian-asche
> **[→ My own ideas and filed issues on one page](docs/improvements/florian-asche.md)**

> [!IMPORTANT]
> 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away
>
> ---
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
> | 🟣 | **[Timers and announcements move into the voice app](docs/improvements/timers/timers-in-the-voice-app.md)** | Core handles timers and announcements | The voice app does, synchronized with Core | [comment on voice-pe#676](https://github.com/esphome/home-assistant-voice-pe/issues/676#issuecomment-7857703536) |
>
> <details>
> <summary>All 4 backlog issues of this epic: who, what it affects, state</summary>
>
> | Issue | Improvement | Idea by | Affects | Opened | Status |
> |---|---|---|---|---|---|
> | [#66](https://github.com/OHF-Voice/backlog-issues/issues/66) | Voice timers in the UI and API | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md) | 2025-09-23 | In progress: timer lists exist, ESPHome and Wyoming use them ([core#193494](https://github.com/home-assistant/core/pull/193494), [core#193495](https://github.com/home-assistant/core/pull/193495) merged) |
> | [#135](https://github.com/OHF-Voice/backlog-issues/issues/135) | Move satellite integrations to `timer_list` | synesthesiam | [ESPHome](docs/components/esphome/behavior.md), [Wyoming](docs/components/wyoming/behavior.md) | 2026-11-19 | ESPHome and Wyoming merged, VoIP open ([core#193496](https://github.com/home-assistant/core/pull/193496)) |
> | [#137](https://github.com/OHF-Voice/backlog-issues/issues/137) | Move mobile app to timer lists | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md) | 2026-11-19 | PR open ([core#193497](https://github.com/home-assistant/core/pull/193497)) |
> | [#138](https://github.com/OHF-Voice/backlog-issues/issues/138) | Stop a ringing timer from Home Assistant, report when it was stopped | florian-asche | [Home Assistant](docs/components/home-assistant/behavior.md), [ESPHome](docs/components/esphome/behavior.md), [Voice PE](docs/components/voice-pe/behavior.md), [LVA](docs/components/linux-voice-assistant/behavior.md) | 2026-11-28 | Proposal; a single on/off switch exists on Voice PE |
>
> </details>
>
> ---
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
> | 🟣 | **[The nearest satellite answers](docs/improvements/wake-word/satellite-selection.md)** | The first satellite answers, except with a voice app | The satellite that heard you best answers | not filed |
>
> <details>
> <summary>All 7 backlog issues of this epic: who, what it affects, state</summary>
>
> | Issue | Improvement | Idea by | Affects | Opened | Status |
> |---|---|---|---|---|---|
> | [#87](https://github.com/OHF-Voice/backlog-issues/issues/87) | Wake word epic: custom words, verification, streaming | laupalombi | [Wake word engines](docs/components/wake-word/behavior.md), [Voice Support](docs/components/voice-support/behavior.md) | 2026-05-14 | Epic open |
> | [#113](https://github.com/OHF-Voice/backlog-issues/issues/113) | Partial transcripts from speech-to-text | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md), [Voice Support](docs/components/voice-support/behavior.md) | 2026-10-05 | Entity extension done ([#114](https://github.com/OHF-Voice/backlog-issues/issues/114)) |
> | [#115](https://github.com/OHF-Voice/backlog-issues/issues/115) | Partial transcripts in the Assist pipeline | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md) | 2026-10-05 | Open |
> | [#116](https://github.com/OHF-Voice/backlog-issues/issues/116) | Partial transcripts over Wyoming | synesthesiam | [Wyoming](docs/components/wyoming/behavior.md) | 2026-10-05 | Open |
> | [#117](https://github.com/OHF-Voice/backlog-issues/issues/117) | Partial transcripts over HA Link (cloud) | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md) | 2026-10-05 | Open |
> | [#124](https://github.com/OHF-Voice/backlog-issues/issues/124) | App protocol and discovery | synesthesiam | [Voice Support](docs/components/voice-support/behavior.md) | 2026-11-04 | Issue open; Voice Support 0.4.0 has both |
> | [#125](https://github.com/OHF-Voice/backlog-issues/issues/125) | Labs toggle, test with Voice PE beta firmware | synesthesiam | [Voice Support](docs/components/voice-support/behavior.md), [Voice PE](docs/components/voice-pe/behavior.md) | 2026-11-04 | Issue open; preview feature `next_generation_voice` exists |
>
> </details>
>
> ---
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
> <details>
> <summary>All 4 backlog issues of this epic: who, what it affects, state</summary>
>
> | Issue | Improvement | Idea by | Affects | Opened | Status |
> |---|---|---|---|---|---|
> | [#128](https://github.com/OHF-Voice/backlog-issues/issues/128) | Every person can set up Voice ID | jlpouffier | [Home Assistant](docs/components/home-assistant/behavior.md), [Voice Support](docs/components/voice-support/behavior.md) | 2026-11-06 | Epic open |
> | [#129](https://github.com/OHF-Voice/backlog-issues/issues/129) | See who spoke in Activity | jlpouffier | [Home Assistant](docs/components/home-assistant/behavior.md) | 2026-11-06 | Epic open |
> | [#130](https://github.com/OHF-Voice/backlog-issues/issues/130) | Custom sentences that react to the speaker | jlpouffier | [Home Assistant](docs/components/home-assistant/behavior.md), [Intents](docs/components/intents/behavior.md) | 2026-11-06 | Epic open |
> | [#131](https://github.com/OHF-Voice/backlog-issues/issues/131) | Automations that react to the speaker | jlpouffier | [Home Assistant](docs/components/home-assistant/behavior.md) | 2026-11-06 | Epic open |
>
> </details>
>
> ---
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
> | 🟢 | **[Audio in and out for conversation agents](docs/improvements/conversation/audio-in-audio-out.md)** | Agents work with text only | Agents hear and speak | [#119](https://github.com/OHF-Voice/backlog-issues/issues/119), [core#188283](https://github.com/home-assistant/core/pull/188283) |
> | 🟣 | **[Commands depend on the context](docs/improvements/conversation/stop-by-context.md)** | "stop" or "weiter" always mean the same | The situation decides, for example whether something is playing | [intents#4289](https://github.com/OHF-Voice/intents/pull/4289) |
>
> <details>
> <summary>All 6 backlog issues of this epic: who, what it affects, state</summary>
>
> | Issue | Improvement | Idea by | Affects | Opened | Status |
> |---|---|---|---|---|---|
> | [#2](https://github.com/OHF-Voice/backlog-issues/issues/2) | Make Assist more conversational | jlpouffier | [Home Assistant](docs/components/home-assistant/behavior.md) | 2025-04-24 | Partly: follow-ups and `ask_question` exist ([core#145233](https://github.com/home-assistant/core/pull/145233)) |
> | [#11](https://github.com/OHF-Voice/backlog-issues/issues/11) | Ask for missing details | jlpouffier | [Intents](docs/components/intents/behavior.md) | 2025-04-30 | Idea with proof of concept |
> | [#85](https://github.com/OHF-Voice/backlog-issues/issues/85) | Conversation epic: local engines by hardware class | laupalombi | [Intents](docs/components/intents/behavior.md) | 2026-05-14 | Epic open |
> | [#92](https://github.com/OHF-Voice/backlog-issues/issues/92) | Fine-tune a small language model as local intent engine | chrisuthe | [Home Assistant](docs/components/home-assistant/behavior.md) | 2026-09-16 | Research |
> | [#119](https://github.com/OHF-Voice/backlog-issues/issues/119) | Audio input and output for conversation agents | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md) | 2026-10-26 | Closed, merged ([core#188283](https://github.com/home-assistant/core/pull/188283)), not released |
> | [#133](https://github.com/OHF-Voice/backlog-issues/issues/133) | Sentence triggers handled by the conversation agent | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md), [Intents](docs/components/intents/behavior.md) | 2026-11-19 | Open |
>
> </details>
>
> ---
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
> | 🔵 | **[Media player independent from voice](docs/improvements/architecture/separate-media-player.md)** | Each satellite plays and ducks on its own | Sendspin plays and ducks the room and the whole home | [#132](https://github.com/OHF-Voice/backlog-issues/issues/132) |
> | 🔵 | **[Voice V2 alpha](docs/improvements/architecture/voice-v2-alpha.md)** | Reworks happen in the existing parts | A separate app to try them | [#84](https://github.com/OHF-Voice/backlog-issues/issues/84) |
> | 🔵 | **[New ESPHome voice component](docs/improvements/architecture/new-esphome-voice-component.md)** | One turn at a time, wait for the beep | Audio streams both ways, then leaves Labs | [#84](https://github.com/OHF-Voice/backlog-issues/issues/84) |
> | 🟡 | **[Standalone Compose project as the default](docs/improvements/architecture/standalone-compose.md)** | Compose builds from source | Ready-to-use project with the published image | [local-audio-addon#69](https://github.com/music-assistant/local-audio-addon/pull/69) |
>
> <details>
> <summary>All 3 backlog issues of this epic: who, what it affects, state</summary>
>
> | Issue | Improvement | Idea by | Affects | Opened | Status |
> |---|---|---|---|---|---|
> | [#84](https://github.com/OHF-Voice/backlog-issues/issues/84) | Voice V2 alpha: separate app for reworks | laupalombi | [Incubator](docs/components/voice-incubator/behavior.md), [Voice PE](docs/components/voice-pe/behavior.md) | 2026-05-14 | Open |
> | [#132](https://github.com/OHF-Voice/backlog-issues/issues/132) | Develop the media player independently from voice | florian-asche | [LVA](docs/components/linux-voice-assistant/behavior.md), [ESPHome](docs/components/esphome/behavior.md), [Voice PE](docs/components/voice-pe/behavior.md) | 2026-11-19 | Proposal |
> | [#144](https://github.com/OHF-Voice/backlog-issues/issues/144) | Deprecate and transform parts of voice pipelines | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md), [ESPHome](docs/components/esphome/behavior.md), [Wyoming](docs/components/wyoming/behavior.md), [Voice Support](docs/components/voice-support/behavior.md) | 2026-12-10 | PRs open ([core#197777](https://github.com/home-assistant/core/pull/197777), [core#197779](https://github.com/home-assistant/core/pull/197779), [core#197780](https://github.com/home-assistant/core/pull/197780), [core#197781](https://github.com/home-assistant/core/pull/197781)) |
>
> </details>
>
> ---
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
> <details>
> <summary>All 4 backlog issues of this epic: who, what it affects, state</summary>
>
> | Issue | Improvement | Idea by | Affects | Opened | Status |
> |---|---|---|---|---|---|
> | [#42](https://github.com/OHF-Voice/backlog-issues/issues/42) | Investigate XMOS XVF3800 | jlpouffier | [Voice PE](docs/components/voice-pe/behavior.md) | 2025-06-25 | Research |
> | [#86](https://github.com/OHF-Voice/backlog-issues/issues/86) | Speech-to-text epic: embedded recognition, VAD | laupalombi | [Speech-to-Phrase](docs/components/speech-to-phrase/behavior.md) | 2026-05-14 | Epic open |
> | [#88](https://github.com/OHF-Voice/backlog-issues/issues/88) | Audio pipeline epic: gain, noise suppression | laupalombi | [LVA](docs/components/linux-voice-assistant/behavior.md), [Voice PE](docs/components/voice-pe/behavior.md) | 2026-05-14 | Epic open |
> | [#145](https://github.com/OHF-Voice/backlog-issues/issues/145) | Fixes for XMOS audio processing on Voice PE | synesthesiam | [Voice PE](docs/components/voice-pe/behavior.md), [ESPHome](docs/components/esphome/behavior.md) | 2026-12-14 | Partly merged, see page |
>
> </details>
>
> ---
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
> | 🔵 | **[Stream the answer](docs/improvements/transport/stream-the-answer.md)** | The device fetches a URL | Audio comes over the open connection | [#139](https://github.com/OHF-Voice/backlog-issues/issues/139) |
>
> <details>
> <summary>All 1 backlog issues of this epic: who, what it affects, state</summary>
>
> | Issue | Improvement | Idea by | Affects | Opened | Status |
> |---|---|---|---|---|---|
> | [#139](https://github.com/OHF-Voice/backlog-issues/issues/139) | Prefer the internal URL for ESPHome TTS | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md), [ESPHome](docs/components/esphome/behavior.md) | 2026-12-01 | PR open ([core#195855](https://github.com/home-assistant/core/pull/195855)); [streaming question](docs/improvements/transport/stream-the-answer.md) |
>
> </details>
>
> ---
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
> | 🔵 | **[Audio settings set themselves](docs/improvements/setup/automatic-audio-settings.md)** | Gain, filters and thresholds chosen by hand | Setup measures and sets gain, echo cancellation, sensitivity and more | [LVA#474](https://github.com/OHF-Voice/linux-voice-assistant/issues/474), [LVA#475](https://github.com/OHF-Voice/linux-voice-assistant/issues/475), [LVA#551](https://github.com/OHF-Voice/linux-voice-assistant/issues/551) |
> | 🟣 | **[Onboarding for new Voice Incubator users](docs/improvements/setup/incubator-onboarding.md)** | Written steps, done by hand | Onboarding in Voice Incubator | – |
>
> <details>
> <summary>All 4 issues of this epic: who, what it affects, state</summary>
>
> | Issue | Improvement | Idea by | Affects | Opened | Status |
> |---|---|---|---|---|---|
> | [#140](https://github.com/OHF-Voice/backlog-issues/issues/140) | Better voice setup wizard | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md) | 2026-12-02 | Epic open |
> | [LVA#474](https://github.com/OHF-Voice/linux-voice-assistant/issues/474) | Guided wake word calibration | florian-asche | [LVA](docs/components/linux-voice-assistant/behavior.md) | 2026-10-25 | Open |
> | [LVA#475](https://github.com/OHF-Voice/linux-voice-assistant/issues/475) | Simple sensitivity slider with expert settings | florian-asche | [LVA](docs/components/linux-voice-assistant/behavior.md) | 2026-10-25 | Open |
> | [LVA#551](https://github.com/OHF-Voice/linux-voice-assistant/issues/551) | Beamforming for multi-microphone hardware | florian-asche | [LVA](docs/components/linux-voice-assistant/behavior.md) | 2026-11-18 | Open |
>
> </details>
>
> ---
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
>
> <details>
> <summary>All 2 backlog issues of this epic: who, what it affects, state</summary>
>
> | Issue | Improvement | Idea by | Affects | Opened | Status |
> |---|---|---|---|---|---|
> | [#83](https://github.com/OHF-Voice/backlog-issues/issues/83) | Template function `exposed_entities` | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md) | 2026-05-12 | Open; [core#170456](https://github.com/home-assistant/core/pull/170456) closed unmerged |
> | [#96](https://github.com/OHF-Voice/backlog-issues/issues/96) | Clean up Assist debug recordings | synesthesiam | [Home Assistant](docs/components/home-assistant/behavior.md) | 2026-09-29 | PR open ([core#183621](https://github.com/home-assistant/core/pull/183621)) |
>
> </details>
>
> ---
>
> <sub>Ordered as epic → issue → sub-issue; only the epic level is planned so far. Issues: open ones of [OHF-Voice/backlog-issues](https://github.com/OHF-Voice/backlog-issues/issues), state of 2026-12-19; "Idea by" is the account that opened the issue. Ideas that are not filed there: [suggestions](docs/improvements/suggestions.md).</sub>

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
