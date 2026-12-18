# Standard pipeline (Assist)

Home Assistant orchestrates the run (`assist_pipeline`). Stages: `wake_word` → `stt` → `intent` → `tts`. A run can start and end at any stage.

## Sequence with an on-device wake word

```mermaid
sequenceDiagram
  participant S as Satellite
  participant HA as Assist pipeline
  participant STT
  participant C as Conversation agent
  participant TTS
  S->>S: Wake word detected
  S->>HA: VoiceAssistantRequest (start, wake_word_phrase)
  HA-->>S: run-start
  S->>HA: VoiceAssistantAudio (16 kHz mono)
  HA->>STT: audio stream
  HA-->>S: stt-start, stt-vad-start
  Note over HA: silence ends the command
  HA-->>S: stt-vad-end
  STT->>HA: transcript
  HA-->>S: stt-end, intent-start
  HA->>C: text
  C->>HA: response
  HA-->>S: intent-end, tts-start
  HA->>TTS: response text
  HA-->>S: tts-end (audio URL), run-end
  S->>S: Plays the reply
```

## Stage by stage

**1. Wake word.** Two variants:
- *On the satellite* (default on Voice PE and LVA): the run starts at `stt` and carries the wake word phrase.
- *In Home Assistant*: the satellite streams continuously with the flag `USE_WAKE_WORD`; the run starts at `wake_word` and uses a wake word engine over Wyoming.

The phrase selects the assistant (language, engines, agent) when two wake words are active. If several satellites hear the same wake word, the first one wins and the others get `duplicate_wake_up_detected`.

**2. Speech-to-text.** Audio goes to the pipeline's STT engine. The end of the command is found by Home Assistant's own voice activity detection (silence length from the satellite's sensitivity setting), unless the engine says it does this itself. A command is capped at 15 s.

**3. Intent.** The text goes to the conversation agent. The built-in agent matches sentences with [HassIL and intents](../components/intents/behavior.md). With another agent (LLM) and *prefer handling commands locally*, the built-in agent is tried first.

**4. Text-to-speech.** The response becomes audio. The satellite gets a URL, and with streaming TTS can start playing before the text is complete.

**Follow-up.** If the agent asks a question, the satellite listens again without a wake word.

## Satellite to Home Assistant

See [protocols](protocols.md#esphome-native-api). Audio goes over the API connection (`API_AUDIO`) or, for devices without it, over UDP. Devices with two microphone channels can offer an unprocessed one, which is used for STT engines that prefer it.

## Limits that motivate the other pipelines

- A small on-device wake word model alone decides whether a run starts.
- The end of the command is a few thresholds on voice activity.
- The command boundary is where the detector fired, not where the wake word ended.
