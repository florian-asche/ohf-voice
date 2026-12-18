# A leaner pipeline

🟡 in progress · Epic: 🏗️ Architecture and media · Issues: [#144](https://github.com/OHF-Voice/backlog-issues/issues/144)

| Today | Wanted |
|---|---|
| Home Assistant processes audio itself | Audio work moves into the voice app |

## Details

| Today | Proposed | PR |
|---|---|---|
| ESPHome audio over API or UDP | UDP deprecated | [core#197777](https://github.com/home-assistant/core/pull/197777) |
| ESPHome answers through speaker or media player | Speaker streaming deprecated, media player only | [core#197780](https://github.com/home-assistant/core/pull/197780) |
| Home Assistant splits and cleans audio and detects speech end | Voice Support required, or the speech-to-text engine detects the end; noise suppression, auto gain and volume settings go away | – |
| Wyoming satellites | Deprecated | [core#197779](https://github.com/home-assistant/core/pull/197779) |
| Streaming wake word detection in Home Assistant | Removed; only verification stays | – |
| "Prefer handling commands locally" for LLM agents | Set the LLM as fallback agent of the Voice Support app | – |
| Pipelines are used with text stages | Pipelines state whether they take voice and speak (audio-to-audio agents) | [core#197781](https://github.com/home-assistant/core/pull/197781) |

All listed PRs are open.

[← All improvements](../../../README.md#epic-architecture)
