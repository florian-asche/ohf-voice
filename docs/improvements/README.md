# Improvements

Improvements already filed as issues, and what they change compared to today. The other pages describe what exists; nothing here does unless the status says so.

**Status: 2026-12-19.** Source: open issues of [OHF-Voice/backlog-issues](https://github.com/OHF-Voice/backlog-issues/issues); issues of other repositories are not collected.

## Epics

Top-level view. The plan is ordered as epic → issue → sub-issue; only the epic level is planned so far.

| Epic | Goal | Backlog issues | [Suggestions](suggestions.md) | Details |
|---|---|---|---|---|
| Timers | Timers visible and controllable in Home Assistant | [#66](https://github.com/OHF-Voice/backlog-issues/issues/66), [#135](https://github.com/OHF-Voice/backlog-issues/issues/135), [#137](https://github.com/OHF-Voice/backlog-issues/issues/137), [#138](https://github.com/OHF-Voice/backlog-issues/issues/138) | [timers at start](timers/survive-restart.md) | [topics](../../README.md#epic-timers) |
| Wake word and transcripts | Fewer false and missed wakes, custom wake words | [#87](https://github.com/OHF-Voice/backlog-issues/issues/87), [#113](https://github.com/OHF-Voice/backlog-issues/issues/113), [#124](https://github.com/OHF-Voice/backlog-issues/issues/124), [#125](https://github.com/OHF-Voice/backlog-issues/issues/125) | – | [topics](../../README.md#epic-wake-word) |
| Voice ID | Voice knows who is speaking | [#128](https://github.com/OHF-Voice/backlog-issues/issues/128), [#129](https://github.com/OHF-Voice/backlog-issues/issues/129), [#130](https://github.com/OHF-Voice/backlog-issues/issues/130), [#131](https://github.com/OHF-Voice/backlog-issues/issues/131) | – | [topics](../../README.md#epic-voice-id) |
| Conversation | Follow-ups and better local understanding | [#2](https://github.com/OHF-Voice/backlog-issues/issues/2), [#11](https://github.com/OHF-Voice/backlog-issues/issues/11), [#85](https://github.com/OHF-Voice/backlog-issues/issues/85), [#92](https://github.com/OHF-Voice/backlog-issues/issues/92), [#133](https://github.com/OHF-Voice/backlog-issues/issues/133) | – | [topics](../../README.md#epic-conversation) |
| Architecture and media | Voice in an app, media separate from the satellite | [#84](https://github.com/OHF-Voice/backlog-issues/issues/84), [#132](https://github.com/OHF-Voice/backlog-issues/issues/132), [#144](https://github.com/OHF-Voice/backlog-issues/issues/144) | – | [topics](../../README.md#epic-architecture) |
| Audio and speech-to-text | Better captured audio and recognition | [#86](https://github.com/OHF-Voice/backlog-issues/issues/86), [#88](https://github.com/OHF-Voice/backlog-issues/issues/88), [#145](https://github.com/OHF-Voice/backlog-issues/issues/145) | – | [topics](../../README.md#epic-audio) |
| Audio transport | Decide how answer audio reaches the satellite | [#139](https://github.com/OHF-Voice/backlog-issues/issues/139) | [streaming](transport/stream-the-answer.md) | [suggestions](suggestions.md) |
| Device setup | A satellite that sets itself up well | [#140](https://github.com/OHF-Voice/backlog-issues/issues/140) | [automatic audio setup](setup/automatic-audio-settings.md) | [suggestions](suggestions.md) |

## Open issues

"Idea by" is the GitHub account that opened the issue.

### Timers

| Issue | Improvement | Idea by | Affects | Opened | Status |
|---|---|---|---|---|---|
| [#66](https://github.com/OHF-Voice/backlog-issues/issues/66) | Voice timers in the UI and API | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md) | 2025-09-23 | In progress: timer lists exist, ESPHome and Wyoming use them ([core#193494](https://github.com/home-assistant/core/pull/193494), [core#193495](https://github.com/home-assistant/core/pull/193495) merged) |
| [#135](https://github.com/OHF-Voice/backlog-issues/issues/135) | Move satellite integrations to `timer_list` | synesthesiam | [ESPHome](../components/esphome/behavior.md), [Wyoming](../components/wyoming/behavior.md) | 2026-11-19 | ESPHome and Wyoming merged, VoIP open ([core#193496](https://github.com/home-assistant/core/pull/193496)) |
| [#137](https://github.com/OHF-Voice/backlog-issues/issues/137) | Move mobile app to timer lists | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md) | 2026-11-19 | PR open ([core#193497](https://github.com/home-assistant/core/pull/193497)) |
| [#138](https://github.com/OHF-Voice/backlog-issues/issues/138) | Stop a ringing timer from Home Assistant, report when it was stopped | florian-asche | [Home Assistant](../components/home-assistant/behavior.md), [ESPHome](../components/esphome/behavior.md), [Voice PE](../components/voice-pe/behavior.md), [LVA](../components/linux-voice-assistant/behavior.md) | 2026-11-28 | Proposal; a single on/off switch exists on Voice PE |

### Wake word and transcripts

| Issue | Improvement | Idea by | Affects | Opened | Status |
|---|---|---|---|---|---|
| [#87](https://github.com/OHF-Voice/backlog-issues/issues/87) | Wake word epic: custom words, verification, streaming | laupalombi | [Wake word engines](../components/wake-word/behavior.md), [Voice Support](../components/voice-support/behavior.md) | 2026-05-14 | Epic open |
| [#113](https://github.com/OHF-Voice/backlog-issues/issues/113) | Partial transcripts from speech-to-text | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md), [Voice Support](../components/voice-support/behavior.md) | 2026-10-05 | Entity extension done ([#114](https://github.com/OHF-Voice/backlog-issues/issues/114)) |
| [#115](https://github.com/OHF-Voice/backlog-issues/issues/115) | Partial transcripts in the Assist pipeline | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md) | 2026-10-05 | Open |
| [#116](https://github.com/OHF-Voice/backlog-issues/issues/116) | Partial transcripts over Wyoming | synesthesiam | [Wyoming](../components/wyoming/behavior.md) | 2026-10-05 | Open |
| [#117](https://github.com/OHF-Voice/backlog-issues/issues/117) | Partial transcripts over HA Link (cloud) | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md) | 2026-10-05 | Open |
| [#124](https://github.com/OHF-Voice/backlog-issues/issues/124) | App protocol and discovery | synesthesiam | [Voice Support](../components/voice-support/behavior.md) | 2026-11-04 | Issue open; Voice Support 0.4.0 has both |
| [#125](https://github.com/OHF-Voice/backlog-issues/issues/125) | Labs toggle, test with Voice PE beta firmware | synesthesiam | [Voice Support](../components/voice-support/behavior.md), [Voice PE](../components/voice-pe/behavior.md) | 2026-11-04 | Issue open; preview feature `next_generation_voice` exists |

### Voice ID

| Issue | Improvement | Idea by | Affects | Opened | Status |
|---|---|---|---|---|---|
| [#128](https://github.com/OHF-Voice/backlog-issues/issues/128) | Every person can set up Voice ID | jlpouffier | [Home Assistant](../components/home-assistant/behavior.md), [Voice Support](../components/voice-support/behavior.md) | 2026-11-06 | Epic open |
| [#129](https://github.com/OHF-Voice/backlog-issues/issues/129) | See who spoke in Activity | jlpouffier | [Home Assistant](../components/home-assistant/behavior.md) | 2026-11-06 | Epic open |
| [#130](https://github.com/OHF-Voice/backlog-issues/issues/130) | Custom sentences that react to the speaker | jlpouffier | [Home Assistant](../components/home-assistant/behavior.md), [Intents](../components/intents/behavior.md) | 2026-11-06 | Epic open |
| [#131](https://github.com/OHF-Voice/backlog-issues/issues/131) | Automations that react to the speaker | jlpouffier | [Home Assistant](../components/home-assistant/behavior.md) | 2026-11-06 | Epic open |

### Conversation

| Issue | Improvement | Idea by | Affects | Opened | Status |
|---|---|---|---|---|---|
| [#2](https://github.com/OHF-Voice/backlog-issues/issues/2) | Make Assist more conversational | jlpouffier | [Home Assistant](../components/home-assistant/behavior.md) | 2025-04-24 | Partly: follow-ups and `ask_question` exist ([core#145233](https://github.com/home-assistant/core/pull/145233)) |
| [#11](https://github.com/OHF-Voice/backlog-issues/issues/11) | Ask for missing details | jlpouffier | [Intents](../components/intents/behavior.md) | 2025-04-30 | Idea with proof of concept |
| [#85](https://github.com/OHF-Voice/backlog-issues/issues/85) | Conversation epic: local engines by hardware class | laupalombi | [Intents](../components/intents/behavior.md) | 2026-05-14 | Epic open |
| [#92](https://github.com/OHF-Voice/backlog-issues/issues/92) | Fine-tune a small language model as local intent engine | chrisuthe | [Home Assistant](../components/home-assistant/behavior.md) | 2026-09-16 | Research |
| [#133](https://github.com/OHF-Voice/backlog-issues/issues/133) | Sentence triggers handled by the conversation agent | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md), [Intents](../components/intents/behavior.md) | 2026-11-19 | Open |

### Architecture and media

| Issue | Improvement | Idea by | Affects | Opened | Status |
|---|---|---|---|---|---|
| [#84](https://github.com/OHF-Voice/backlog-issues/issues/84) | Voice V2 alpha: separate app for reworks | laupalombi | [Incubator](../components/voice-incubator/behavior.md), [Voice PE](../components/voice-pe/behavior.md) | 2026-05-14 | Open |
| [#132](https://github.com/OHF-Voice/backlog-issues/issues/132) | Separate the media player from the satellite | florian-asche | [LVA](../components/linux-voice-assistant/behavior.md), [ESPHome](../components/esphome/behavior.md), [Voice PE](../components/voice-pe/behavior.md) | 2026-11-19 | Proposal |
| [#144](https://github.com/OHF-Voice/backlog-issues/issues/144) | Deprecate and transform parts of voice pipelines | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md), [ESPHome](../components/esphome/behavior.md), [Wyoming](../components/wyoming/behavior.md), [Voice Support](../components/voice-support/behavior.md) | 2026-12-10 | PRs open ([core#197777](https://github.com/home-assistant/core/pull/197777), [core#197779](https://github.com/home-assistant/core/pull/197779), [core#197780](https://github.com/home-assistant/core/pull/197780), [core#197781](https://github.com/home-assistant/core/pull/197781)) |

### Audio and speech-to-text

| Issue | Improvement | Idea by | Affects | Opened | Status |
|---|---|---|---|---|---|
| [#42](https://github.com/OHF-Voice/backlog-issues/issues/42) | Investigate XMOS XVF3800 | jlpouffier | [Voice PE](../components/voice-pe/behavior.md) | 2025-06-25 | Research |
| [#86](https://github.com/OHF-Voice/backlog-issues/issues/86) | Speech-to-text epic: embedded recognition, VAD | laupalombi | [Speech-to-Phrase](../components/speech-to-phrase/behavior.md) | 2026-05-14 | Epic open |
| [#88](https://github.com/OHF-Voice/backlog-issues/issues/88) | Audio pipeline epic: gain, noise suppression | laupalombi | [LVA](../components/linux-voice-assistant/behavior.md), [Voice PE](../components/voice-pe/behavior.md) | 2026-05-14 | Epic open |
| [#145](https://github.com/OHF-Voice/backlog-issues/issues/145) | Fixes for XMOS audio processing on Voice PE | synesthesiam | [Voice PE](../components/voice-pe/behavior.md), [ESPHome](../components/esphome/behavior.md) | 2026-12-14 | Partly merged, see page |

### Other

| Issue | Improvement | Idea by | Affects | Opened | Status |
|---|---|---|---|---|---|
| [#78](https://github.com/OHF-Voice/backlog-issues/issues/78) | Name the Open Home Foundation in OHF-Voice repositories | Hedda | – | 2026-01-19 | Open |
| [#83](https://github.com/OHF-Voice/backlog-issues/issues/83) | Template function `exposed_entities` | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md) | 2026-05-12 | Open; [core#170456](https://github.com/home-assistant/core/pull/170456) closed unmerged |
| [#96](https://github.com/OHF-Voice/backlog-issues/issues/96) | Clean up Assist debug recordings | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md) | 2026-09-29 | PR open ([core#183621](https://github.com/home-assistant/core/pull/183621)) |
| [#139](https://github.com/OHF-Voice/backlog-issues/issues/139) | Prefer the internal URL for ESPHome TTS | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md), [ESPHome](../components/esphome/behavior.md) | 2026-12-01 | PR open ([core#195855](https://github.com/home-assistant/core/pull/195855)); [streaming question](transport/stream-the-answer.md) |
| [#140](https://github.com/OHF-Voice/backlog-issues/issues/140) | Better voice setup wizard | synesthesiam | [Home Assistant](../components/home-assistant/behavior.md) | 2026-12-02 | Epic open |
