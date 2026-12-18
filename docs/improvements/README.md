# Improvements

Improvements already filed as issues, and what they change compared to today. The other pages describe what exists; nothing here does unless the status says so.

**Status: 2026-12-19.** Source: open issues of [OHF-Voice/backlog-issues](https://github.com/OHF-Voice/backlog-issues/issues); issues of other repositories are not collected.

| Topic | Today and proposed |
|---|---|
| Timers | [timers.md](timers.md) |
| Wake word and transcripts | [wake-word.md](wake-word.md) |
| Voice ID | [voice-id.md](voice-id.md) |
| Conversation | [conversation.md](conversation.md) |
| Architecture and media | [architecture.md](architecture.md) |
| Audio and speech-to-text | [audio.md](audio.md) |

## Open issues

### Timers

| Issue | Improvement | Affects | Opened | Status |
|---|---|---|---|---|
| [#66](https://github.com/OHF-Voice/backlog-issues/issues/66) | Voice timers in the UI and API | [Home Assistant](../components/home-assistant/behavior.md) | 2025-09-23 | In progress: timer lists exist, ESPHome and Wyoming use them ([core#193494](https://github.com/home-assistant/core/pull/193494), [core#193495](https://github.com/home-assistant/core/pull/193495) merged) |
| [#135](https://github.com/OHF-Voice/backlog-issues/issues/135) | Move satellite integrations to `timer_list` | [ESPHome](../components/esphome/behavior.md), [Wyoming](../components/wyoming/behavior.md) | 2026-11-19 | ESPHome and Wyoming merged, VoIP open ([core#193496](https://github.com/home-assistant/core/pull/193496)) |
| [#137](https://github.com/OHF-Voice/backlog-issues/issues/137) | Move mobile app to timer lists | [Home Assistant](../components/home-assistant/behavior.md) | 2026-11-19 | PR open ([core#193497](https://github.com/home-assistant/core/pull/193497)) |
| [#138](https://github.com/OHF-Voice/backlog-issues/issues/138) | Stop a ringing timer from the UI | [Home Assistant](../components/home-assistant/behavior.md), [ESPHome](../components/esphome/behavior.md), [Voice PE](../components/voice-pe/behavior.md), [LVA](../components/linux-voice-assistant/behavior.md) | 2026-11-28 | Proposal; a single on/off switch exists on Voice PE |

### Wake word and transcripts

| Issue | Improvement | Affects | Opened | Status |
|---|---|---|---|---|
| [#87](https://github.com/OHF-Voice/backlog-issues/issues/87) | Wake word epic: custom words, verification, streaming | [Wake word engines](../components/wake-word/behavior.md), [Voice Support](../components/voice-support/behavior.md) | 2026-05-14 | Epic open |
| [#113](https://github.com/OHF-Voice/backlog-issues/issues/113) | Partial transcripts from speech-to-text | [Home Assistant](../components/home-assistant/behavior.md), [Voice Support](../components/voice-support/behavior.md) | 2026-10-05 | Entity extension done ([#114](https://github.com/OHF-Voice/backlog-issues/issues/114)) |
| [#115](https://github.com/OHF-Voice/backlog-issues/issues/115) | Partial transcripts in the Assist pipeline | [Home Assistant](../components/home-assistant/behavior.md) | 2026-10-05 | Open |
| [#116](https://github.com/OHF-Voice/backlog-issues/issues/116) | Partial transcripts over Wyoming | [Wyoming](../components/wyoming/behavior.md) | 2026-10-05 | Open |
| [#117](https://github.com/OHF-Voice/backlog-issues/issues/117) | Partial transcripts over HA Link (cloud) | [Home Assistant](../components/home-assistant/behavior.md) | 2026-10-05 | Open |
| [#124](https://github.com/OHF-Voice/backlog-issues/issues/124) | App protocol and discovery | [Voice Support](../components/voice-support/behavior.md) | 2026-11-04 | Issue open; Voice Support 0.4.0 has both |
| [#125](https://github.com/OHF-Voice/backlog-issues/issues/125) | Labs toggle, test with Voice PE beta firmware | [Voice Support](../components/voice-support/behavior.md), [Voice PE](../components/voice-pe/behavior.md) | 2026-11-04 | Issue open; preview feature `next_generation_voice` exists |

### Voice ID

| Issue | Improvement | Affects | Opened | Status |
|---|---|---|---|---|
| [#128](https://github.com/OHF-Voice/backlog-issues/issues/128) | Every person can set up Voice ID | [Home Assistant](../components/home-assistant/behavior.md), [Voice Support](../components/voice-support/behavior.md) | 2026-11-06 | Epic open |
| [#129](https://github.com/OHF-Voice/backlog-issues/issues/129) | See who spoke in Activity | [Home Assistant](../components/home-assistant/behavior.md) | 2026-11-06 | Epic open |
| [#130](https://github.com/OHF-Voice/backlog-issues/issues/130) | Custom sentences that react to the speaker | [Home Assistant](../components/home-assistant/behavior.md), [Intents](../components/intents/behavior.md) | 2026-11-06 | Epic open |
| [#131](https://github.com/OHF-Voice/backlog-issues/issues/131) | Automations that react to the speaker | [Home Assistant](../components/home-assistant/behavior.md) | 2026-11-06 | Epic open |

### Conversation

| Issue | Improvement | Affects | Opened | Status |
|---|---|---|---|---|
| [#2](https://github.com/OHF-Voice/backlog-issues/issues/2) | Make Assist more conversational | [Home Assistant](../components/home-assistant/behavior.md) | 2025-04-24 | Partly: follow-ups and `ask_question` exist ([core#145233](https://github.com/home-assistant/core/pull/145233)) |
| [#11](https://github.com/OHF-Voice/backlog-issues/issues/11) | Ask for missing details | [Intents](../components/intents/behavior.md) | 2025-04-30 | Idea with proof of concept |
| [#85](https://github.com/OHF-Voice/backlog-issues/issues/85) | Conversation epic: local engines by hardware class | [Intents](../components/intents/behavior.md) | 2026-05-14 | Epic open |
| [#92](https://github.com/OHF-Voice/backlog-issues/issues/92) | Fine-tune a small language model as local intent engine | [Home Assistant](../components/home-assistant/behavior.md) | 2026-09-16 | Research |
| [#133](https://github.com/OHF-Voice/backlog-issues/issues/133) | Sentence triggers handled by the conversation agent | [Home Assistant](../components/home-assistant/behavior.md), [Intents](../components/intents/behavior.md) | 2026-11-19 | Open |

### Architecture and media

| Issue | Improvement | Affects | Opened | Status |
|---|---|---|---|---|
| [#84](https://github.com/OHF-Voice/backlog-issues/issues/84) | Voice V2 alpha: separate app for reworks | [Incubator](../components/voice-incubator/behavior.md), [Voice PE](../components/voice-pe/behavior.md) | 2026-05-14 | Open |
| [#132](https://github.com/OHF-Voice/backlog-issues/issues/132) | Separate the media player from the satellite | [LVA](../components/linux-voice-assistant/behavior.md), [ESPHome](../components/esphome/behavior.md), [Voice PE](../components/voice-pe/behavior.md) | 2026-11-19 | Proposal |
| [#144](https://github.com/OHF-Voice/backlog-issues/issues/144) | Deprecate and transform parts of voice pipelines | [Home Assistant](../components/home-assistant/behavior.md), [ESPHome](../components/esphome/behavior.md), [Wyoming](../components/wyoming/behavior.md), [Voice Support](../components/voice-support/behavior.md) | 2026-12-10 | PRs open ([core#197777](https://github.com/home-assistant/core/pull/197777), [core#197779](https://github.com/home-assistant/core/pull/197779), [core#197780](https://github.com/home-assistant/core/pull/197780), [core#197781](https://github.com/home-assistant/core/pull/197781)) |

### Audio and speech-to-text

| Issue | Improvement | Affects | Opened | Status |
|---|---|---|---|---|
| [#42](https://github.com/OHF-Voice/backlog-issues/issues/42) | Investigate XMOS XVF3800 | [Voice PE](../components/voice-pe/behavior.md) | 2025-06-25 | Research |
| [#86](https://github.com/OHF-Voice/backlog-issues/issues/86) | Speech-to-text epic: embedded recognition, VAD | [Speech-to-Phrase](../components/speech-to-phrase/behavior.md) | 2026-05-14 | Epic open |
| [#88](https://github.com/OHF-Voice/backlog-issues/issues/88) | Audio pipeline epic: gain, noise suppression | [LVA](../components/linux-voice-assistant/behavior.md), [Voice PE](../components/voice-pe/behavior.md) | 2026-05-14 | Epic open |
| [#145](https://github.com/OHF-Voice/backlog-issues/issues/145) | Fixes for XMOS audio processing on Voice PE | [Voice PE](../components/voice-pe/behavior.md), [ESPHome](../components/esphome/behavior.md) | 2026-12-14 | Partly merged, see page |

### Other

| Issue | Improvement | Affects | Opened | Status |
|---|---|---|---|---|
| [#78](https://github.com/OHF-Voice/backlog-issues/issues/78) | Name the Open Home Foundation in OHF-Voice repositories | – | 2026-01-19 | Open |
| [#83](https://github.com/OHF-Voice/backlog-issues/issues/83) | Template function `exposed_entities` | [Home Assistant](../components/home-assistant/behavior.md) | 2026-05-12 | Open; [core#170456](https://github.com/home-assistant/core/pull/170456) closed unmerged |
| [#96](https://github.com/OHF-Voice/backlog-issues/issues/96) | Clean up Assist debug recordings | [Home Assistant](../components/home-assistant/behavior.md) | 2026-09-29 | PR open ([core#183621](https://github.com/home-assistant/core/pull/183621)) |
| [#139](https://github.com/OHF-Voice/backlog-issues/issues/139) | Prefer the internal URL for ESPHome TTS | [Home Assistant](../components/home-assistant/behavior.md), [ESPHome](../components/esphome/behavior.md) | 2026-12-01 | PR open ([core#195855](https://github.com/home-assistant/core/pull/195855)) |
| [#140](https://github.com/OHF-Voice/backlog-issues/issues/140) | Better voice setup wizard | [Home Assistant](../components/home-assistant/behavior.md) | 2026-12-02 | Epic open |
