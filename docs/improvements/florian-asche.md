# Suggestions by florian-asche

My own suggestions for Home Assistant Voice in one place. Each links to its page with the details.

🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

| | Suggestion | In short | Raised in |
|:-:|---|---|---|
| 🟣 | **[The nearest satellite answers](wake-word/satellite-selection.md)** | The satellite that heard the wake word best answers, also without a voice app | this repository |
| 🔵 | **[Stop a ringing timer from Home Assistant](timers/stop-ringing.md)** | ✕ in Home Assistant stops the ringing, and Home Assistant sees when it stopped | [backlog#138](https://github.com/OHF-Voice/backlog-issues/issues/138) |
| 🔵 | **[Media player independent from voice](architecture/separate-media-player.md)** | Sendspin plays and ducks the room and the whole home | [backlog#132](https://github.com/OHF-Voice/backlog-issues/issues/132) |
| 🟣 | **[Timers survive a restart](timers/survive-restart.md)** | Voice PE loads its timers at start and rings again, like LVA | this repository |
| 🔵 | **[Stream the answer](transport/stream-the-answer.md)** | Answer audio comes over the open connection instead of a URL | [comment on backlog#139](https://github.com/OHF-Voice/backlog-issues/issues/139#issuecomment-7856233367) |
| 🔵 | **[Audio settings set themselves](setup/automatic-audio-settings.md)** | The setup sets gain, echo cancellation, wake word sensitivity and more | [LVA#474](https://github.com/OHF-Voice/linux-voice-assistant/issues/474), [LVA#475](https://github.com/OHF-Voice/linux-voice-assistant/issues/475), [LVA#551](https://github.com/OHF-Voice/linux-voice-assistant/issues/551) |
| 🟣 | **[Timers and announcements move into the voice app](timers/timers-in-the-voice-app.md)** | Core synchronizes, the app handles timers, announcements and chimes | [comment on voice-pe#676](https://github.com/esphome/home-assistant-voice-pe/issues/676#issuecomment-7857703536) |
| 🟣 | **[Commands depend on the context](conversation/stop-by-context.md)** | "stop" and similar commands act by context, for example whether something is playing | [intents#4289](https://github.com/OHF-Voice/intents/pull/4289) |
| 🟣 | **[Documented device behavior](architecture/voice-v2-alpha.md#documented-device-behavior)** | How a device should react, documented for everyone who builds one | [comment on backlog#84](https://github.com/OHF-Voice/backlog-issues/issues/84) |
| 🟣 | **[Onboarding for new Voice Incubator users](setup/incubator-onboarding.md)** | New users are onboarded in Voice Incubator | this repository |
| 🟡 | **[Standalone Compose project as the default](architecture/standalone-compose.md)** | Local Audio runs from the published image; the same layout for all apps | [local-audio-addon#69](https://github.com/music-assistant/local-audio-addon/pull/69) |
