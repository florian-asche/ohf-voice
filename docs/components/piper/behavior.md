<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/piper/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Piper

> **What changes here:** nothing planned.


Local text-to-speech.

| | |
|---|---|
| Engine | [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl), v1.9.2 (2026-12-15) |
| Wyoming server | [OHF-Voice/wyoming-piper](https://github.com/OHF-Voice/wyoming-piper), v2.5.7 (2026-12-15) |
| App repository | [home-assistant/addons](https://github.com/home-assistant/addons/tree/master/piper), version 2.5.7 |

## Connections

| With | How | Data |
|---|---|---|
| Home Assistant (pipeline) | Wyoming, port 10200 | text in, audio out |
| Browser | web UI through ingress | manage own voices |

## Inside

```mermaid
flowchart LR
  T["Text (whole or in chunks)"] --> S[Split into sentences] --> P["espeak-ng: phonemes"] --> V[Voice model] --> A[Audio]
```

## Behavior

- **Streaming:** text can arrive in pieces; each finished sentence is spoken while the rest is still being written, so long LLM answers start early.
- Voices per language, downloaded on demand.
- Experimental backend `omnivoice`: more languages and voice cloning, much slower; downloaded when selected.
- The Voice Incubator brings its own Piper.

## Status

How far this page is documented and checked: deep dive [#73](https://github.com/florian-asche/ohf-voice/issues/73).
