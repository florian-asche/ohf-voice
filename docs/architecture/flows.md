<p align="right">🔀 <b>📍 Today (main)</b> · <a href="https://github.com/florian-asche/ohf-voice/blob/proposals/docs/architecture/flows.md">🎯 Target (proposals)</a></p>

# Flows

Step by step what happens between the applications. Ports and protocols: [connections.md](connections.md).

## 0. Voice command at a glance

```mermaid
flowchart TD
  A[Satellite hears wake word or button] --> B{Which satellite?}
  B -->|ESPHome or LVA| C{Home Assistant asked for<br/>wake word audio?}
  B -->|Incubator firmware| I[Voice Incubator app<br/>does everything, flow 4]
  C -->|no| D[Home Assistant runs the command, flow 2]
  C -->|yes| E[Voice Support checks the wake word, flow 3]
  E -->|accepted| D
  E -->|rejected| F[Ends silently]
```

## 1. Startup and discovery

```mermaid
sequenceDiagram
  participant S as Satellite
  participant HA as Home Assistant
  participant Sup as Supervisor
  participant App as Speech apps
  Sup->>App: start
  App-->>Sup: discovery (wyoming, voice_support)
  Sup-->>HA: discovery
  HA->>App: describe / GET info
  S-->>HA: announces itself (mDNS)
  HA->>S: connect (ESPHome API)
  HA->>S: subscribe voice assistant (with or without wake word audio)
  HA->>S: ask for wake words, set the active ones
  Note over S: wake word detection runs
```

The LVA Peripheral Controller connects to LVA on its own and is a second ESPHome device. Incubator satellites are found by the Voice Incubator app, not by Home Assistant.

## 2. Voice command

```mermaid
sequenceDiagram
  actor U as User
  participant S as Satellite
  participant HA as Home Assistant
  participant STT as Speech-to-text app
  participant C as Conversation agent
  participant TTS as Piper
  U->>S: "Okay Nabu, turn on the light"
  S->>S: wake word detected, music ducked, wake sound
  S->>HA: start run (wake word phrase)
  S->>HA: microphone audio
  HA->>STT: audio (Wyoming)
  HA-->>S: speech started
  HA->>HA: silence: command ended
  HA-->>S: speech ended
  STT->>HA: text
  HA->>C: text
  C->>HA: action done, answer text
  HA->>TTS: answer text
  HA-->>S: audio URL
  S->>U: plays answer
  HA-->>S: run end
  S->>S: music restored, wake word detection again
```

| Step fails | What happens |
|---|---|
| Another satellite heard the same wake word first | run ends with `duplicate_wake_up_detected` |
| Nobody speaks or nothing is recognized | error `stt-no-text-recognized`, no answer |
| A new wake word or button during the run | the satellite stops or ignores it, depending on its firmware |
| Connection to Home Assistant lost | the satellite drops the run |

## 3. With wake word check (Voice Support)

```mermaid
sequenceDiagram
  participant S as Satellite
  participant HA as Home Assistant
  participant V as Voice Support
  S->>S: wake word detected, no wake sound
  S->>HA: start run + 1.5 s before the wake word
  S->>HA: live audio
  HA->>V: open websocket, run-start, audio
  V->>V: verify, compare with other satellites
  alt accepted
    V->>HA: wake word ok, where the command begins
    HA-->>S: accepted (music ducked now)
    V->>HA: speech start, speech end
    Note over HA: continues like flow 2 from speech-to-text
  else rejected
    V->>HA: rejected
    HA-->>S: rejected
    S->>S: back to idle, nothing is played
  end
```

The satellite gives up after 2 s without a verdict. Home Assistant and the app otherwise fail open: the detection counts.

## 4. Voice command with the Voice Incubator

```mermaid
sequenceDiagram
  actor U as User
  participant S as Incubator satellite
  participant A as Voice Incubator app
  participant HA as Home Assistant
  A->>S: connect, push wake word models
  U->>S: wake word + command
  S->>A: call start, pre-roll, audio (two captures)
  A->>A: verify wake word
  alt not the wake word
    A-->>S: wake rejected, hang up
  else accepted
    A-->>S: listening
    A->>A: end of command, speaker, recognition
    A-->>S: processing, recognized
    A->>HA: script, scene, action or intent
    A-->>S: answer audio
    S->>A: playback finished
    A->>S: hang up
  end
```

## 5. Follow-up question

```mermaid
sequenceDiagram
  participant S as Satellite
  participant HA as Home Assistant or Incubator app
  HA-->>S: answer is a question
  S->>S: plays it completely
  S->>HA: new run without wake word
  HA->>HA: same conversation
```

On ESPHome the microphone stays closed while the answer plays, so the device does not hear itself.

## 6. Announcement from an automation

```mermaid
sequenceDiagram
  participant Au as Automation
  participant HA as Home Assistant
  participant TTS as Piper
  participant S as Satellite
  Au->>HA: assist_satellite.announce or start_conversation
  HA->>TTS: text
  HA->>S: announce (audio URL, optional pre-sound)
  S->>S: ducks music, plays
  S-->>HA: announcement finished
  Note over S,HA: start_conversation: flow 5 follows
```

## 7. Timer

```mermaid
sequenceDiagram
  participant S as Satellite
  participant HA as Home Assistant
  S->>HA: "set a timer for 5 minutes" (flow 2)
  HA-->>S: timer started (updates, cancel)
  S->>S: counts down, shows it
  HA-->>S: timer finished
  S->>S: rings until "stop", button or time limit
```

LVA keeps its own timer list and rings without Home Assistant. With the Voice Incubator, timers belong to the app and the integration, and every satellite in the area rings.

## 8. Button and LEDs on Linux

```mermaid
sequenceDiagram
  participant B as Button / LEDs
  participant P as Peripheral Controller
  participant L as LVA
  participant HA as Home Assistant
  B->>P: press
  P->>HA: button event
  P->>L: listening_start
  L-->>P: state listening, thinking, tts, idle
  P->>B: LED pattern per state
```
