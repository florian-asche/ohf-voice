<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/components/speech-to-phrase/behavior.md">🎯 Target (proposals)</a></p>

# Speech-to-Phrase

Speech-to-text that only recognizes sentences known in advance.

| | |
|---|---|
| App repository | [OHF-Voice/apps](https://github.com/OHF-Voice/apps/tree/main/speech-to-phrase), version 2.2.0 |
| Library repository | [OHF-Voice/speech-to-phrase](https://github.com/OHF-Voice/speech-to-phrase), release v1.4.3 (2026-04-03) |

## Connections

| With | How | Data |
|---|---|---|
| Home Assistant (pipeline) | Wyoming, port 10300 | audio in, text out |
| Home Assistant API | Supervisor access | entity, area and floor names, sentence triggers, question answers |
| Browser | web UI through ingress | choose commands, debug |

## Inside

```mermaid
flowchart LR
  subgraph Training["Training (on saving)"]
    B[Built-in commands] --> G[Grammar]
    C[Own sentences] --> G
    N[Names] --> G
    HS[Home Assistant sentences] --> G
  end
  subgraph Recognition
    A[Audio] --> D["Decoder<br/>(NeMo CTC or Coqui)"]
    G --> D
    D --> Q{Score good enough?}
    Q -->|yes| T[Text]
    Q -->|no| E[Empty result]
  end
```

## Behavior

- It can only return a sentence that is in the grammar. A smaller grammar is faster and more accurate.
- **STT only:** what the command means is decided by the pipeline's conversation agent.
- **Score gate** ("Max score", lower is stricter): unsure results are returned as nothing.
- **End of command:** Home Assistant by default; optionally its own voice activity detection (`vad_enabled`, 0.7 s silence).
- **Languages:** ca, cs, de, en, es, fr, it, nl; one at a time. English uses Parakeet TDT-CTC 110M, included in the image.
- **Debug mode** shows what was heard and the score, and returns empty text so nothing is executed.

## Status

How far this page is documented and checked: deep dive [#76](https://github.com/florian-asche/ohf-voice/issues/76).
