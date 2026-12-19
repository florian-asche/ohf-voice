<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/components/intents/behavior.md">🎯 Target (proposals)</a></p>

# Intents and HassIL

Sentences and matcher of the built-in conversation agent.

| | |
|---|---|
| Sentences | [OHF-Voice/intents](https://github.com/OHF-Voice/intents), 2026.12.1 (2026-12-01) |
| Parser | [OHF-Voice/hassil](https://github.com/OHF-Voice/hassil), v3.13.1 (2026-11-30) |
| Python package | [OHF-Voice/intents-package](https://github.com/OHF-Voice/intents-package) |

## Behavior

- `intents` holds sentence templates, lists and responses per language.
- `HassIL` matches a text against them and returns intent and slots (name, area, …); Home Assistant then runs the intent.
- Only what matches a template is understood; for free phrasing another conversation agent is needed.

## Status

How far this page is documented and checked: deep dive [#82](https://github.com/florian-asche/ohf-voice/issues/82).
