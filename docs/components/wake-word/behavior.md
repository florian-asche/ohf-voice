<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/wake-word/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Wake word engines

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟡 | Verification for everyone | [Wake word verification for everyone](../../improvements/wake-word/verification-rollout.md) |
> | 🔴 | Streaming detection in Home Assistant goes away | [A leaner pipeline](../../improvements/architecture/leaner-pipeline.md) |
> | 🔵 | Your own wake word | [Your own wake word](../../improvements/wake-word/own-wake-word.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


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

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  A[16 kHz audio] --> F[Features] --> M[Streaming model] --> P[Probability] --> D{Above threshold<br/>long enough?}
  D -->|yes| W[Detection]
  CW["Your own wake word"] -.-> M
  W -.-> V["Verification"]
  HS["Streaming detection in Home Assistant"]
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class A,F,M,P,D,W now
  class CW filed
  class V wip
  class HS gone
```

- **microWakeWord:** 40 spectrogram features per 10 ms; detection when the average over a sliding window reaches the cutoff. Models are trained from synthetic samples.
- **openWakeWord app:** `threshold` (higher: fewer activations) and `trigger_level` (activations needed); own models in `/share/openwakeword`.
- Voice Support knows only microWakeWord phrases; an active openWakeWord turns verification off.

## Status

How far this page is documented and checked: deep dive [#67](https://github.com/florian-asche/ohf-voice/issues/67).
