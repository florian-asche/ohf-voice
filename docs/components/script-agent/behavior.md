<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/components/script-agent/behavior.md">🎯 Target (proposals)</a></p>

# Script Agent

Local conversation agent that runs your scripts, powered by an LLM.

| | |
|---|---|
| App repository | [OHF-Voice/apps](https://github.com/OHF-Voice/apps/tree/main/script-agent) |
| Version | 1.1.0 |

## Behavior

- Conversation agent (over Wyoming) that maps a sentence to one of your Home Assistant scripts using Gemma 4 locally.
- Selected as the pipeline's agent, optionally with *prefer handling commands locally*.
- First start downloads about 4 GB; needs ARMv8.2 on ARM (Raspberry Pi 5, not 4).
- Recognized sentences are cached.

## Status

How far this page is documented and checked: deep dive [#79](https://github.com/florian-asche/ohf-voice/issues/79).
