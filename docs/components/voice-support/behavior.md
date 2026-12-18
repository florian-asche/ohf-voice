# Voice Support app

A second opinion on what satellites hear: verification and endpointing.

| | |
|---|---|
| Repository and app source | [OHF-Voice/app-voice-support](https://github.com/OHF-Voice/app-voice-support) |
| Installed from | official Home Assistant app repository |
| Latest release | 0.4.0 (2026-12-15) |
| Integration | `voice_support` in Home Assistant core |

## Behavior

One websocket per run; the app gets the audio of every run and answers with Home Assistant's own event names.

- **Verification:** Kaldi decodes the 1.4 s before the detection four ways (wake phrase, free speech, phrase without its last word, confusables). A refusal gets a second opinion from Parakeet, which can overturn it; for Okay Nabu and Hey Jarvis it can also veto an acceptance.
- **Sensitivity:** *Fewer false wakes*, *Balanced* (default), *Fewer misses*, also per wake word.
- **Command start:** Parakeet places the end of the wake phrase.
- **Command end:** Silero VAD and microVAD, the louder one is believed; the user's silence setting plus a constant.
- **Several satellites:** runs within 1 s are one utterance; the clearest one is verified and answers.
- **Debugging:** its web page can record what satellites heard, tag it and export it.
- **Deadlines:** answers within 1.5 s; on any failure the detection stands.
- First start downloads about 174 MB of model.
- Runs as app or standalone container (port 10900).

Details and measurements: [upstream README](https://github.com/OHF-Voice/app-voice-support/blob/main/voice_support/README.md).
