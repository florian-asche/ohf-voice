# Voice Incubator app

Experimental app that recognizes and answers voice commands itself. Not supported.

| | |
|---|---|
| Repository | [OHF-Voice/voice-incubator](https://github.com/OHF-Voice/voice-incubator) |
| App repository | [OHF-Voice/app-voice-incubator](https://github.com/OHF-Voice/app-voice-incubator) |
| Latest release | 0.3.12 (2026-12-16), app and source |

## Behavior

The call flow is described in the [incubator pipeline](../../architecture/incubator-pipeline.md).

- **Commands:** made by the user or taken from a library (lights, timers, alarms, music, weather, climate, covers, locks, lists, reminders, announcements, intercom). Each says what to listen for, where (home or area) and what happens.
- **Names** of areas and devices are part of recognition.
- **Wake words:** checked twice; upload or train your own; up to five per satellite.
- **Speakers:** enrolled voices make "my list" or "remind me" personal.
- **Languages:** one of nine, chosen in the app configuration (app docs; the source README on `main` still says English).
- **Sessions:** every call can be inspected step by step.
- **Wyoming** (port 10800): STT, TTS and conversation agent for other satellites.
- First start downloads about 530 MB of models (English).
- Standalone, web UI (8099) and Wyoming have no authentication.

Design and measurements: [DESIGN.md](https://github.com/OHF-Voice/voice-incubator/blob/main/DESIGN.md).
