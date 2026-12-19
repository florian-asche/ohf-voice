<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/components/voice-incubator-integration/behavior.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Voice Incubator integration

> **What changes here:** nothing planned.


Home Assistant side of the incubator.

| | |
|---|---|
| Repository | [OHF-Voice/integration-voice-incubator](https://github.com/OHF-Voice/integration-voice-incubator) |
| Latest release | 0.3.2 (2026-12-16) |
| User guide | [GUIDE.md](https://github.com/OHF-Voice/integration-voice-incubator/blob/main/GUIDE.md) |

## Connections

The app is a websocket **client** of Home Assistant, so Home Assistant cannot call it. The app subscribes to requests and answers them.

```mermaid
sequenceDiagram
  participant A as App
  participant I as Integration
  participant Au as Automation
  A->>I: subscribe requests
  Au->>I: voice_incubator.ask_question
  I->>A: request (event)
  A->>A: satellite asks, listens
  A->>I: result
  I-->>Au: matched answer
```

It looks up the satellite's player in Music Assistant (its Sendspin client); Music Assistant creates that player.

It also offers the app streaming commands for conversation agent answers and TTS on a media player.

## What it creates

- A device per satellite.
- A **timer list** per area (shared by its satellites), or per satellite without area.
- Per area three switches: **Timer ringing**, **Do not disturb**, **Night mode**.
- Triggers such as `voice_incubator.timer_finished`.
- The action `voice_incubator.ask_question`.

## Behavior

- Set up automatically when the app connects (single instance, nothing to enter).
- Runs Assist's intents for the app, so the app does not reimplement them.
- Depends on `conversation`, `intent`, `timer_list`, `tts`, `websocket_api`.

## Status

How far this page is documented and checked: deep dive [#61](https://github.com/florian-asche/ohf-voice/issues/61).
