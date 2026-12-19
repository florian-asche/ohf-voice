<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/architecture/pipelines.md">🎯 Target (proposals)</a></p>

# Voice pipelines

Three ways from the wake word to the answer. Step by step: [flows](flows.md). Ports and protocols: [connections](connections.md).

## Standard

The satellite's wake word detection decides alone. Home Assistant runs speech-to-text, conversation and text-to-speech.

```mermaid
flowchart LR
  S["Satellite<br/>Voice PE firmware or LVA<br/>wake word"] -->|ESPHome API| HA[Home Assistant Assist pipeline]
  HA --> STT[Speech-to-text] --> C[Conversation agent] --> TTS[Text-to-speech]
  TTS -->|answer| S
```

Details: [flow 2](flows.md#2-voice-command).

## Second wake word verification

The satellite also sends the 1.5 s before the wake word. The [Voice Support app](../components/voice-support/behavior.md) checks it and finds where the command begins and ends. The rest is the standard pipeline.

```mermaid
flowchart LR
  S["Satellite<br/>Voice PE firmware or LVA<br/>wake word"] -->|audio incl. 1.5 s before| HA[Home Assistant Assist pipeline]
  HA <-->|websocket| V["Voice Support app<br/>verifies wake word, command boundaries"]
  HA --> STT[Speech-to-text] --> C[Conversation agent] --> TTS[Text-to-speech]
  TTS -->|answer| S
```

Needs Home Assistant 2026.12 with the preview feature `next_generation_voice`. Voice PE firmware: not in 26.9.0, in the 26.12.0 pre-release. Details: [flow 3](flows.md#3-with-wake-word-check-voice-support).

## Incubator

Own firmware and own protocol. The [Voice Incubator app](../components/voice-incubator/behavior.md) talks to the satellite directly, verifies the wake word, recognizes speaker and command, and uses Home Assistant to act. Home Assistant's Assist pipeline is not in between.

```mermaid
flowchart LR
  S["Satellite<br/>Voice Incubator firmware<br/>wake word"] <-->|own protocol, port 6055| A["Voice Incubator app<br/>verification, speaker, recognition, speech"]
  A <-->|websocket API| HA["Home Assistant<br/>actions, intents, conversation"]
```

Details: [flow 4](flows.md#4-voice-command-with-the-voice-incubator), [firmware](../components/voice-incubator-firmware/behavior.md).
