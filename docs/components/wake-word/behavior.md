<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/components/wake-word/behavior.md">🎯 Target (proposals)</a></p>

# Wake word engines

microWakeWord (small, on devices) and openWakeWord (on a server).

| | |
|---|---|
| microWakeWord training | [OHF-Voice/micro-wake-word](https://github.com/OHF-Voice/micro-wake-word) |
| Python runtime | [OHF-Voice/pymicro-wakeword](https://github.com/OHF-Voice/pymicro-wakeword) v2.5.0; [rhasspy/pyopen-wakeword](https://github.com/rhasspy/pyopen-wakeword) v1.1.0 |
| Wyoming servers | [wyoming-microwakeword](https://github.com/rhasspy/wyoming-microwakeword) v2.1.0, [wyoming-openwakeword](https://github.com/rhasspy/wyoming-openwakeword) v2.1.0 |
| App repository | [openWakeWord app](https://github.com/home-assistant/addons/tree/master/openwakeword) 2.1.1 |

## Where detection runs

| Place | Engine | Audio leaves the device |
|---|---|---|
| ESPHome device | microWakeWord | only after detection |
| LVA | microWakeWord or openWakeWord | only after detection |
| Server (openWakeWord app, Wyoming port 10400) | openWakeWord | all the time |

## How detection works

```mermaid
flowchart LR
  A[16 kHz audio] --> F[Features] --> M[Streaming model] --> P[Probability] --> D{Above threshold<br/>long enough?}
  D -->|yes| W[Detection]
```

- **microWakeWord:** 40 spectrogram features per 10 ms; detection when the average over a sliding window reaches the cutoff. Models are trained from synthetic samples.
- **openWakeWord app:** `threshold` (higher: fewer activations) and `trigger_level` (activations needed); own models in `/share/openwakeword`.
- Voice Support knows only microWakeWord phrases; an active openWakeWord turns verification off.

## Status

How far this page is documented and checked: deep dive [#67](https://github.com/florian-asche/ohf-voice/issues/67).
