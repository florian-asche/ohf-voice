<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/speech-to-phrase/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Speech-to-Phrase

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🔵 | Built-in speech-to-text | [Built-in speech-to-text](../../improvements/audio/built-in-speech-to-text.md) |
> | 🟣 | Commands like "stop" handled by context | [Commands depend on the context](../../improvements/conversation/stop-by-context.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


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

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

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
  D -.-> EMB["Embedded in the voice app"]
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class B,G,C,N,HS,A,D,Q,T,E now
  class EMB filed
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
