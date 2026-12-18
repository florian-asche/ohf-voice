# Incubator pipeline

Experimental and not supported. The [Voice Incubator app](../components/voice-incubator/behavior.md) does everything itself; the satellite is only microphone, speaker and display. Predecessor: *Voice Labs*.

## Parts

```mermaid
flowchart LR
  F["Satellite<br/>Voice PE with incubator firmware"] <-- "TCP 6055, own protocol" --> A["Voice Incubator app"]
  A <-- "websocket API, actions" --> HA["Home Assistant<br/>+ Voice Incubator integration"]
  O["Other satellites"] <-- "Assist pipeline" --> HA
  HA <-- "Wyoming 10800" --> A
```

| Part | Job |
|---|---|
| [Firmware](../components/voice-incubator-firmware/behavior.md) | Runs wake word models pushed by the app, streams calls, plays audio, shows events |
| [App](../components/voice-incubator/behavior.md) | Verification, endpointing, recognition, speaker identification, actions, answers, web UI |
| [Integration](../components/voice-incubator-integration/behavior.md) | A device and timers per satellite, runs Assist intents for the app |

## A call

```mermaid
sequenceDiagram
  participant S as Satellite
  participant A as App
  participant HA as Home Assistant
  A->>S: connect, push wake word models
  S->>A: CALL_START, 1.5 s pre-roll, AUDIO_IN (+ AEC capture)
  A->>A: verify wake word, find its end
  A-->>S: EVENT listening
  A->>A: endpointing, speaker ID, recognition while you speak
  A-->>S: EVENT processing, recognized
  A->>HA: script, scene or action
  A-->>S: AUDIO_OUT, AUDIO_OUT_END
  S->>A: PLAYBACK_DRAINED
  A->>S: HANGUP (listen: true for a follow-up)
```

## Stages in the app

1. **Model push:** the app lowers each `.tflite` wake word model and sends it to the satellite, which has none compiled in.
2. **Detection** on the satellite, deliberately generous.
3. **Verification** with Kaldi, plus a second opinion (Parakeet) that can overturn or veto. Yields the point where the command starts.
4. **Endpointing** with Silero VAD and/or microVAD; without speech for 8 s the call ends.
5. **Recognition** of the user's own commands on Parakeet's CTC output, against the names of areas and devices.
6. **When nothing matches:** skills, meaning (embeddings), GLiNER, the conversation agent, then the closest command.
7. **Action** in Home Assistant and **speech** with Piper or a Home Assistant TTS.

With a signed-in Home Assistant Cloud, its STT and TTS are used by default. Command matching stays in the app; an external STT only provides text.

## Relation to the other pipelines

- The Assist pipeline is **not** involved for incubator satellites.
- Other satellites reach the app through Wyoming as STT, TTS and conversation agent of a normal Assist pipeline, without verification, speaker identification or the app's timers.
- Linux Voice Assistant has a menu entry *Incubator*, but it is a placeholder and runs the standard pipeline.
- The Voice Support app's verifier and arbitration come from the incubator's code.
