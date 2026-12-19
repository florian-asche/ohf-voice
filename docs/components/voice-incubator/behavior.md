<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/voice-incubator/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Voice Incubator app

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🔵 | A separate Voice V2 alpha app; the incubator is an experimental app of this kind | [Voice V2 alpha](../../improvements/architecture/voice-v2-alpha.md) |
> | 🟣 | Its app timers and announcements would become the normal way | [Timers and announcements move into the voice app](../../improvements/timers/timers-in-the-voice-app.md) |
> | 🟣 | Onboarding for new users | [Onboarding for new Voice Incubator users](../../improvements/setup/incubator-onboarding.md) |
> | 🔵 | Could include the fallback Sendspin server as a library | [Media player independent from voice](../../improvements/architecture/separate-media-player.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


Experimental app that recognizes and answers voice commands itself. Not supported. Predecessor: *Voice Labs*.

| | |
|---|---|
| Repository | [OHF-Voice/voice-incubator](https://github.com/OHF-Voice/voice-incubator) |
| App repository | [OHF-Voice/app-voice-incubator](https://github.com/OHF-Voice/app-voice-incubator) |
| Latest release | 0.3.12 (2026-12-16), app and source |

## Connections

| With | How | Data |
|---|---|---|
| [Incubator satellites](../voice-incubator-firmware/behavior.md) | app connects to port 6055, found by mDNS | wake word models out; call audio in; playback and events out |
| Home Assistant | one long-lived websocket | names, scripts, scenes, actions, STT/TTS engines, conversation agent |
| [Integration](../voice-incubator-integration/behavior.md) | app subscribes through that websocket | requests from automations, streamed conversation and TTS, timers |
| Other satellites, via Home Assistant | Wyoming, port 10800 | STT, TTS, conversation agent |
| Browser | web UI through ingress | commands, names, people, wake words, sessions |

## Inside

```mermaid
flowchart TD
  D[Discovery] --> SRV["Server:<br/>one call per satellite"]
  SRV --> ARB[Arbitration]
  ARB --> WAKE[Wake word check]
  WAKE --> END[Endpointing]
  WAKE --> SPK[Speaker identification]
  END --> ENG[Command recognition]
  ENG -->|match| ACT[Action]
  ENG -->|no match| FB["Skills, meaning, GLiNER,<br/>conversation agent"]
  FB --> ACT
  ACT --> TTS[Answer: Piper or HA TTS]
  ACT --> HASS[Home Assistant]
  STORE["Store: commands,<br/>satellites, settings"] --> ENG
  WEB[Web UI] --> STORE
  WY[Wyoming server] --> ENG
```

## One call, step by step

1. **Arbitration:** if several satellites heard one utterance, one answers.
2. **Verification** with Kaldi plus a Parakeet second opinion; yields where the command starts.
3. **Endpointing** with Silero VAD and/or microVAD; 8 s without speech ends the call.
4. **Speaker** recognized from the echo-cancelled capture.
5. **Recognition** of the user's commands on Parakeet's output, against area and device names; examples and keywords as further tries.
6. **When nothing matches:** skills, meaning (embeddings), GLiNER, conversation agent, closest command.
7. **Action** in Home Assistant (script, scene, action, intent).
8. **Answer:** template per outcome, spoken sentence by sentence.
9. **Follow-up:** the microphone opens again for a confirmation or a question of the agent.

## Features

- **Commands:** made by the user or from a library; for the whole home or one area; optionally with a confirmation.
- **Areas:** an area's own command wins over the whole home's.
- **People:** enrolled voices make "my list" or "remind me" personal.
- **Music** on Music Assistant players: search and play, pause, skip, volume, move to another room. The app controls the players, it does not stream the music.
- **Timers and alarms** per area, also reminders, announcements, intercom (audio relayed between two satellites).
- **Night mode and do not disturb** per area.
- **Sessions:** every call with each step and its duration.
- **Languages:** one of nine, set in the app configuration (app docs; the source README on `main` still says English).
- With a signed-in Home Assistant Cloud its STT and TTS are used by default.
- Satellites over Wyoming get no verification, speaker identification or app timers.
- First start downloads about 530 MB of models (English).

Design and measurements: [DESIGN.md](https://github.com/OHF-Voice/voice-incubator/blob/main/DESIGN.md).

## Status

How far this page is documented and checked: deep dive [#58](https://github.com/florian-asche/ohf-voice/issues/58).
