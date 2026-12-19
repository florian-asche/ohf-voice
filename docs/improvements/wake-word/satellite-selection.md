# The nearest satellite answers

🟣 idea · Epic: 🗣️ Wake word and transcripts · Idea by: florian-asche · Not filed as a backlog issue · Earlier request: [core#157762](https://github.com/home-assistant/core/issues/157762) (closed as not planned)

| Today | Wanted |
|---|---|
| Without a voice app, the first satellite that reaches Home Assistant answers | The satellite that heard the wake word best answers, with every pipeline |

## Today

| Pipeline | Who answers when several satellites hear the wake word |
|---|---|
| Standard | The **first** run. Home Assistant refuses the same wake word phrase for 2 s with `duplicate_wake_up_detected` |
| With Voice Support | The satellite that heard the wake word furthest above its background noise. The app groups runs that arrive within 1 s |
| Voice Incubator | The app chooses one satellite |

Limits of the standard pipeline:

- The first run is not always the nearest satellite. The Voice Support README reports a test with two Voice PEs: the farther one arrived first 3 times in 7.
- A satellite plays its wake sound before it asks Home Assistant. Thus satellites that lose can also beep. Voice PE and LVA then go back to idle without an error.
- The 2 s block applies to the whole home. Two people in different rooms who say the same wake word at the same time get one answer.

ESPHome sends the wake word probability with a run that includes wake word audio. The ESPHome integration of Home Assistant does not read it. A probability is also not a measure of distance.

## Wanted

⬜ exists today · 🟣 idea

```mermaid
flowchart LR
  A["Satellite A<br/>wake word + score"]:::idea --> HA["Home Assistant<br/>collects for a set time, picks the nearest"]:::idea
  B["Satellite B<br/>wake word + score"]:::idea --> HA
  HA --> W["Best satellite listens"]:::now
  HA --> L["Others go back to idle, silently"]:::now
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

- Each satellite sends a score with its run. The score is how far the wake word is above the background noise, as in Voice Support. Plain volume is not enough, because microphone gain differs between devices.
- Home Assistant or the voice app waits for a time window, for example 1 s. The user can set its length. It collects all satellites that report within this window. It picks the nearest one and rejects all others.
- Home Assistant decides. It already gets every run, so satellites do not have to find or talk to each other. This is a proposal by Claude; the original idea is that the satellites communicate during wake word detection.

## Open

- The default length of the window. A full wait of 1 s delays every wake word, also in a home with one satellite. Voice Support also groups runs within 1 s, but does not hold the first run.
- The wake sound must wait for the decision, or all satellites still beep.
- Whether scores from different hardware are comparable.
- Whether the block should apply per area instead of the whole home.

## Sources

Read from code and documentation on 2026-12-19, not tested on hardware.

- [home-assistant/core](https://github.com/home-assistant/core) `896961c`: `assist_pipeline/run.py` (`accept_wake_word`), `const.py` (`WAKE_WORD_COOLDOWN`)
- [esphome/home-assistant-voice-pe](https://github.com/esphome/home-assistant-voice-pe) `2d48808`: `home-assistant-voice.yaml`
- [esphome/esphome](https://github.com/esphome/esphome) `163df15`: `voice_assistant.cpp`
- [OHF-Voice/app-voice-support](https://github.com/OHF-Voice/app-voice-support) `f0f3797`: `voice/arbitration.py`, README
- [home-assistant/core#157762](https://github.com/home-assistant/core/issues/157762): the same request, closed as not planned

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-wake-word)
