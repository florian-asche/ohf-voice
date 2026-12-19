# Suggestions

Ideas that go beyond the text of the filed backlog issues. None of them is decided or implemented. Ordered by the [epics](https://github.com/florian-asche/ohf-voice/tree/proposals#-where-it-should-go); issues and sub-issues are not planned yet.

| Epic | Suggestion | Idea by | Where raised | Affects | Status |
|---|---|---|---|---|---|
| Wake word | [The nearest satellite answers](wake-word/satellite-selection.md) | florian-asche | this repository | Home Assistant, ESPHome, all satellites | Idea |
| Timers | [Voice PE loads its timers at start, like LVA](timers/survive-restart.md) | florian-asche | this repository | ESPHome, Voice PE | Gap seen in the code, not tested |
| Timers | [Timers and announcements move into the voice app](timers/timers-in-the-voice-app.md) | florian-asche | [comment on voice-pe#676](https://github.com/esphome/home-assistant-voice-pe/issues/676#issuecomment-7857703536) | Home Assistant, voice app, all satellites | Idea |
| Audio transport | [Stream the answer audio instead of fetching and playing a file](transport/stream-the-answer.md) | florian-asche | [comment on backlog#139](https://github.com/OHF-Voice/backlog-issues/issues/139#issuecomment-7856233367) | ESPHome, Voice PE, Home Assistant | Planned with the new ESPHome voice component |
| Device setup | [Device setup that sets gain, echo cancellation and more automatically](setup/automatic-audio-settings.md) | florian-asche | [LVA#474](https://github.com/OHF-Voice/linux-voice-assistant/issues/474), [LVA#475](https://github.com/OHF-Voice/linux-voice-assistant/issues/475), [LVA#551](https://github.com/OHF-Voice/linux-voice-assistant/issues/551) | Satellites, setup wizard | Filed for calibration, slider and beamforming; the rest is an idea |
| Conversation | [Commands depend on the context](conversation/stop-by-context.md) | florian-asche | [intents#4289](https://github.com/OHF-Voice/intents/pull/4289) | Intents, Speech-to-Phrase, Home Assistant | Not filed as an issue |
| Architecture and media | [Documented device behavior](architecture/voice-v2-alpha.md#documented-device-behavior) | florian-asche | [comment on backlog#84](https://github.com/OHF-Voice/backlog-issues/issues/84) | Satellites | Idea |
| Device setup | [Onboarding for new Voice Incubator users](setup/incubator-onboarding.md) | florian-asche | this repository | Voice Incubator | Idea |
| Architecture and media | [Standalone Compose project as the default](architecture/standalone-compose.md) | florian-asche | [local-audio-addon#69](https://github.com/music-assistant/local-audio-addon/pull/69) | Local Audio, later other apps | Pull request open |
