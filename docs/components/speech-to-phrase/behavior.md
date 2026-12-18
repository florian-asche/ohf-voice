# Speech-to-Phrase

Speech-to-text that only recognizes sentences known in advance.

| | |
|---|---|
| App repository | [OHF-Voice/apps](https://github.com/OHF-Voice/apps/tree/main/speech-to-phrase), version 2.2.0 |
| Library repository | [OHF-Voice/speech-to-phrase](https://github.com/OHF-Voice/speech-to-phrase), release v1.4.3 (2026-04-03) |

## Behavior

- Compiles the enabled sentences into a grammar; it can only return something in it. Fast on small hardware.
- Sentence sources: built-in commands, your own sentences, entity/area/floor names, and phrases Home Assistant already listens for (sentence triggers, `ask_question` answers).
- **STT only:** the text goes to the pipeline's conversation agent.
- Web UI to choose commands; saving retrains. A confidence limit returns nothing for unsure results, so another STT can take over.
- Speaks Wyoming.
