# Voice Incubator app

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
| Home Assistant | websocket API | names, scripts, scenes, actions, STT/TTS engines, conversation agent |
| [Integration](../voice-incubator-integration/behavior.md) | app subscribes through the websocket API | requests for intents, streamed conversation and TTS |
| Other satellites, via Home Assistant | Wyoming, port 10800 | STT, TTS, conversation agent |
| Browser | web UI through ingress | commands, names, people, wake words, sessions |

## Inside: one call

```mermaid
sequenceDiagram
  participant S as Satellite
  participant A as App
  participant HA as Home Assistant
  S->>A: call start, 1.5 s pre-roll, audio
  A->>A: verify wake word
  A-->>S: listening
  A->>A: detect end, identify speaker, recognize
  A-->>S: processing, recognized
  A->>HA: script, scene or action
  A-->>S: spoken answer
  A->>S: hang up (or listen again)
```

1. **Verification** with Kaldi plus a Parakeet second opinion; yields where the command starts.
2. **Endpointing** with Silero VAD and/or microVAD; 8 s without speech ends the call.
3. **Recognition** of the user's commands on Parakeet's output, against area and device names.
4. **When nothing matches:** skills, meaning (embeddings), GLiNER, conversation agent, closest command.
5. **Action** in Home Assistant, **answer** with its own Piper or a Home Assistant TTS.

## Behavior

- Commands are made by the user or taken from a library (lights, timers, music, climate, lists, announcements, intercom and more), for the home or an area.
- Enrolled voices make "my list" or "remind me" personal.
- One of nine languages, set in the app configuration (app docs; the source README on `main` still says English).
- With a signed-in Home Assistant Cloud its STT and TTS are used by default.
- Every call can be inspected step by step.
- Satellites over Wyoming get no verification, speaker identification or app timers.
- First start downloads about 530 MB of models (English).

Design and measurements: [DESIGN.md](https://github.com/OHF-Voice/voice-incubator/blob/main/DESIGN.md).
