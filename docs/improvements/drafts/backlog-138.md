# Draft: new text for backlog#138

Proposed replacement for [backlog#138](https://github.com/OHF-Voice/backlog-issues/issues/138). Not applied to the issue.

**Title:** Stop a ringing timer from Home Assistant, and tell Home Assistant when it was stopped

---

## Problem

When a timer's time is up, the satellite rings. The timer in Home Assistant is `finished` and nothing more:

- Home Assistant does not know whether the satellite is still ringing or the ringing was stopped.
- The ringing can only be stopped on the device (stop word, wake word or button), not from the timer in the UI.

Cancelling a running timer already works and is not part of this.

## Wanted

1. **Satellite → Home Assistant:** when the ringing is stopped on the device, the timer in Home Assistant shows that.
2. **Home Assistant → satellite:** pressing ✕ on a ringing timer in Home Assistant stops the ringing on the device.

## Not part of this issue

Synchronizing timers after a reconnect or restart.

## Today

Voice PE and Linux Voice Assistant have a "Timer ringing" switch that stops the ringing from Home Assistant. It belongs to the device, not to a timer in the timer list.
