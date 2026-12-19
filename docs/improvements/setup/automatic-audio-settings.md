# Audio settings set themselves

🔵 filed as issue · Epic: 🔧 Device setup · Idea by florian-asche

| Today | Wanted |
|---|---|
| Gain, filters and wake word thresholds chosen by hand | Setup measures and sets gain, echo cancellation, wake word sensitivity and more |

| Issue | Part | State |
|---|---|---|
| [LVA#474](https://github.com/OHF-Voice/linux-voice-assistant/issues/474) | Guided wake word calibration, later together with microphone gain | Open |
| [LVA#475](https://github.com/OHF-Voice/linux-voice-assistant/issues/475) | Simple sensitivity slider (0-10) with expert settings | Open, builds on the calibration |
| [LVA#551](https://github.com/OHF-Voice/linux-voice-assistant/issues/551) | Beamforming for multi-microphone hardware | Open, to be investigated |
| [LVA#473](https://github.com/OHF-Voice/linux-voice-assistant/issues/473) | Detection scores exposed, the base for calibration and slider | 🟢 done ([pull request](https://github.com/OHF-Voice/linux-voice-assistant/pull/504)) |

## 1. Current state

Audio settings are chosen by hand or fixed: [LVA](../../components/linux-voice-assistant/behavior.md) has mic volume, noise suppression, auto gain and a sensitivity per wake word as settings; on [Voice PE](../../components/voice-pe/behavior.md) the XMOS chip processes audio in fixed firmware and the sensitivity has three steps. The number of capture channels in LVA is a manual setting.

```mermaid
flowchart LR
  N["New satellite"] --> W["Setup wizard"] --> D["Done, default audio settings"]
  D -.-> M["User adjusts gain, filters and thresholds by hand"]
```

## 2. What changes

### Calibration ([LVA#474](https://github.com/OHF-Voice/linux-voice-assistant/issues/474))

- A "Calibrate" button in Home Assistant, guided by spoken instructions.
- The user says the wake word 3-5 times; the threshold is derived from the scores, with limits and outlier rejection.
- Gain is adjusted along with it: first the input volume without gain, then gain, then wake word sensitivity. Echo cancellation is on where possible.
- At least one test close to the device and one far away.
- The calculation lives in a small standalone library, so another application can use it.

Raised in the comments, not decided: check for clipping, test from each usual position and with each user, keep the recordings to replay and compare them with and without filters.

### Sensitivity slider ([LVA#475](https://github.com/OHF-Voice/linux-voice-assistant/issues/475))

- A level from 0 to 10 (default 5) maps to a threshold, based on the calibrated value or a fixed default.
- The existing threshold settings stay for fine tuning.

### Beamforming ([LVA#551](https://github.com/OHF-Voice/linux-voice-assistant/issues/551))

1. Detect the microphone channels automatically.
2. Refactor capture and processing for several microphones, separate from the echo reference channel.
3. Then decide where beamforming runs: hardware, audio middleware or LVA, and how it works with echo cancellation and gain.

The detected microphone could also be sent to the peripheral controller, so LEDs show the direction.

### Related

Setup wizard ([backlog#140](https://github.com/OHF-Voice/backlog-issues/issues/140)), audio pipeline ([backlog#88](https://github.com/OHF-Voice/backlog-issues/issues/88)), Voice PE audio fixes ([backlog#145](https://github.com/OHF-Voice/backlog-issues/issues/145)).

To consider: [backlog#144](https://github.com/OHF-Voice/backlog-issues/issues/144) removes the gain and noise suppression settings in Home Assistant, so this would live on the device or in a voice app.

## 3. Target state

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  N["New satellite"]:::now --> W["Setup wizard"]:::now
  W --> H["Detects microphone channels"]:::filed
  H --> C["Calibrates: wake word spoken near and far"]:::filed
  C --> S["Sets input volume, gain and wake word threshold"]:::filed
  S --> O["Sets echo cancellation, noise suppression"]:::idea
  O --> D["Done"]:::now
  S -.-> F["Fine tuning: slider 0-10"]:::filed
  H -.-> B["Beamforming, speaker direction on LEDs"]:::filed
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

A new satellite sounds right and reacts reliably without manual tuning.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-setup)
