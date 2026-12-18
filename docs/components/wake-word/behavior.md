# Wake word engines

microWakeWord (small, on devices) and openWakeWord (on a server).

| | |
|---|---|
| microWakeWord training | [OHF-Voice/micro-wake-word](https://github.com/OHF-Voice/micro-wake-word) |
| Python runtime | [OHF-Voice/pymicro-wakeword](https://github.com/OHF-Voice/pymicro-wakeword) v2.5.0; [rhasspy/pyopen-wakeword](https://github.com/rhasspy/pyopen-wakeword) v1.1.0 |
| Wyoming servers | [wyoming-microwakeword](https://github.com/rhasspy/wyoming-microwakeword) v2.1.0, [wyoming-openwakeword](https://github.com/rhasspy/wyoming-openwakeword) v2.1.0 |
| App repository | [openWakeWord app](https://github.com/home-assistant/addons/tree/master/openwakeword) 2.1.1 |

## Behavior

- **microWakeWord:** tiny streaming model on spectrogram features (40 per 10 ms); detection when the probability stays above a cutoff over a window. Runs on ESP32 devices and in LVA.
- **openWakeWord:** larger models on a server or a Linux satellite. In the app: `threshold` and `trigger_level` control how easily it fires; own models go to `/share/openwakeword`.
- Both can serve Home Assistant's `wake_word` stage over Wyoming, when the satellite does not detect itself.
- Voice Support knows only microWakeWord phrases; an active openWakeWord turns verification off.
