# Audio in and out for conversation agents

🟢 done (merged, comes with the next Home Assistant release) · Epic: 💬 Conversation · Issues: [#119](https://github.com/OHF-Voice/backlog-issues/issues/119) (closed)

| Today | Wanted |
|---|---|
| Speech is turned into text, the agent answers in text, text is turned into speech | A model that hears and speaks gets the audio and answers with its own voice |

Sources: [core#188283](https://github.com/home-assistant/core/pull/188283), [architecture discussion](https://github.com/home-assistant/architecture/discussions/1540).

## Today

```mermaid
flowchart LR
  S["Satellite"] --> STT["Speech-to-text"] --> C["Conversation agent"] --> TTS["Text-to-speech"] --> S
```

## With such an agent

```mermaid
flowchart LR
  S["Satellite"]:::now --> VS["Wake word verification (Voice Support)"]:::now
  VS --> C["Agent that hears and speaks<br/>finds the end of the command itself"]:::done
  C -->|own voice| S
  C --> L["Chat log: transcript and tool calls"]:::done
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef done fill:#bbf7d0,stroke:#15803d,stroke-width:2px,color:#111827
```

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

- The pipeline has no speech-to-text, no text-to-speech engine for the answer and no voice activity detection.
- Sentence triggers and local intents are skipped, because there is no text to match first.
- Replies without audio, such as errors, are spoken by the default text-to-speech engine.

## Not included yet

- Agents that only hear or only speak.
- Wake word detection in Home Assistant and questions from automations (`ask_question`).
- Announcements and `start_conversation` still use the default text-to-speech engine.
- ESPHome satellites with `speaker:` start playing only when the answer is complete.
- Sentence triggers and local intents for these agents.
- A continuous (full duplex) audio mode for satellites.

Related: [Flexible sentence triggers](sentence-triggers.md), [New ESPHome voice component](../architecture/new-esphome-voice-component.md).

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-conversation)
