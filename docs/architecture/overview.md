# Overview

## Building blocks

A voice interaction always needs the same jobs. The three pipelines differ in **where** each job runs.

| Job | Meaning |
|---|---|
| Capture and playback | Microphone, speaker, LEDs, buttons |
| Wake word detection | Notice "Okay Nabu" |
| Verification | Check again that it was the wake word |
| Endpointing | Decide where the command starts and ends |
| Speech-to-text (STT) | Audio to text |
| Intent | Understand and execute |
| Text-to-speech (TTS) | Answer as audio |

The **satellite** is the device in the room. The rest runs in Home Assistant or in apps next to it.

## Who talks to whom (standard and verification)

```mermaid
flowchart LR
  subgraph Room
    S["Satellite<br/>Voice PE / ESPHome / LVA"]
    P["LPC<br/>LEDs, buttons"]
  end
  subgraph HA["Home Assistant"]
    A["Assist pipeline"]
    I["Intents / conversation agent"]
  end
  subgraph Apps
    VS["Voice Support<br/>(beta only)"]
    WW["openWakeWord / microWakeWord"]
    STT["Whisper / Speech-to-Phrase"]
    TTS["Piper"]
  end
  S <-- "ESPHome native API" --> A
  P <-- "peripheral API v2" --> S
  P -- "ESPHome API" --> HA
  A <-- "websocket /run" --> VS
  A <-- Wyoming --> WW
  A <-- Wyoming --> STT
  A <-- Wyoming --> TTS
  A --> I
```

STT, TTS and the conversation agent can also be Home Assistant Cloud or any other integration.

## The three pipelines

| | [Standard](standard-pipeline.md) | [Verification (beta)](verification-pipeline.md) | [Incubator](incubator-pipeline.md) |
|---|---|---|---|
| Status | Stable | Preview feature `next_generation_voice` | Experimental, not supported |
| Orchestrator | Home Assistant | Home Assistant | Voice Incubator app |
| Audio path | Satellite → Home Assistant | Satellite → Home Assistant → Voice Support | Satellite → app, not through Home Assistant |
| Satellite protocol | ESPHome API | ESPHome API with wake word audio | Own TCP protocol |
| Wake word | Satellite or Home Assistant | Satellite, verified by the app | Satellite (models pushed by the app), verified by the app |
| End of command | Home Assistant VAD or the STT engine | Voice Support app | The app |
| Intent | Conversation agent | Conversation agent | The app's own commands, then fallbacks |
| Satellites | Any Assist satellite | Devices that can send wake word audio | Voice PE with incubator firmware (others only via Wyoming, without these extras) |

The verification pipeline is the standard pipeline plus one app. The incubator replaces the pipeline.
