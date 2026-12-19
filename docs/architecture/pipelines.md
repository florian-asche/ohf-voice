<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/architecture/pipelines.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Voice pipelines

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟡 | Standard: audio processing moves into a voice app | [A leaner pipeline](../improvements/architecture/leaner-pipeline.md) |
> | 🟡 | Second verification: out of preview, second check by transcript | [Wake word verification for everyone](../improvements/wake-word/verification-rollout.md) |
> | 🟢 | Agents that hear and speak replace speech-to-text and text-to-speech | [Audio in and out for conversation agents](../improvements/conversation/audio-in-audio-out.md) |
> | 🔵 | Voice ID | [Set up your voice](../improvements/voice-id/set-up-your-voice.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


Three ways from the wake word to the answer. Step by step: [flows](flows.md). Ports and protocols: [connections](connections.md).

## Standard

The satellite's wake word detection decides alone. Home Assistant runs speech-to-text, conversation and text-to-speech.

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  S["Satellite<br/>Voice PE firmware or LVA<br/>wake word"] -->|ESPHome API| HA[Home Assistant Assist pipeline]
  HA --> STT[Speech-to-text] --> C[Conversation agent] --> TTS[Text-to-speech]
  TTS -->|answer| S
  HA -.->|split, clean-up, end of speech| VA["Voice app"]
  HA -.-> CL["Audio processing in Home Assistant"]
  STT -.-> P["Partial transcripts"]
  S -.-> ID["Who is speaking"]
  HA -.-> AG["Agent that hears and speaks,<br/>no speech-to-text and text-to-speech"]
  classDef done fill:#bbf7d0,stroke:#15803d,stroke-width:2px,color:#111827
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class S,HA,STT,C,TTS now
  class VA,P wip
  class AG done
  class ID filed
  class CL gone
```

Details: [flow 2](flows.md#2-voice-command).

## Second wake word verification

The satellite also sends the 1.5 s before the wake word. The [Voice Support app](../components/voice-support/behavior.md) checks it and finds where the command begins and ends. The rest is the standard pipeline.

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  S["Satellite<br/>Voice PE firmware or LVA<br/>wake word"] -->|audio incl. 1.5 s before| HA[Home Assistant Assist pipeline]
  HA <-->|websocket| V["Voice Support app<br/>verifies wake word, command boundaries"]
  HA --> STT[Speech-to-text] --> C[Conversation agent] --> TTS[Text-to-speech]
  TTS -->|answer| S
  STT -.-> P["Partial transcripts as second check"]
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class S,HA,STT,C,TTS now
  class V,P wip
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
