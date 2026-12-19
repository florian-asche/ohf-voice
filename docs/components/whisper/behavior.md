<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/whisper/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Whisper

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟡 | Partial transcripts over Wyoming, if the engine supports them | [Second check by transcript](../../improvements/wake-word/check-by-transcript.md) |
> | 🟡 | Without the voice app the engine has to detect the end of speech itself | [A leaner pipeline](../../improvements/architecture/leaner-pipeline.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


General speech-to-text.

| | |
|---|---|
| Repository | [OHF-Voice/wyoming-faster-whisper](https://github.com/OHF-Voice/wyoming-faster-whisper), v3.13.0 (2026-12-15) |
| App repository | [home-assistant/addons](https://github.com/home-assistant/addons/tree/master/whisper), version 3.10.0 |

## Connections

| With | How | Data |
|---|---|---|
| Home Assistant (pipeline) | Wyoming, port 10300 | `transcribe` and audio in, `transcript` out |
| Home Assistant API (optional) | websocket, admin token | names of the home, as a hint for the model |

## Inside

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  A[Audio] --> E["Endpointing<br/>(optional)"] --> B{Backend by language}
  N[Home names] -.-> B
  B --> F[Filter unsure segments] --> T[Text]
  B -.-> PT["Partial text while you speak"]
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class A,B,N,F,T now
  class E,PT wip
```

The name "Whisper" is broader than the model: with `auto` the backend depends on the language.

| Language | Backend (`auto`, if installed) |
|---|---|
| en, de, es, fr, hu, it, nl, pl, pt, ro | Fluid Speech Pro (sherpa) |
| bg, sk | Canary (needs 5 GiB), else Fluid Speech Pro |
| ru | GigaAM |
| lt | LT_ausys |
| zh, yue, ja, ko | SenseVoice |
| all others | faster-whisper: `tiny-int8` on ARM, `base-int8` otherwise |

## Behavior

- By default the whole audio is transcribed after it ends; Home Assistant finds the end of the command. With server-side endpointing the server does.
- **Name biasing** and `initial_prompt` work only for Whisper backends and some others, not for every model in the table.
- With faster-whisper, segments with low probability can be dropped to avoid invented sentences from noise.

## Status

How far this page is documented and checked: deep dive [#70](https://github.com/florian-asche/ohf-voice/issues/70).
