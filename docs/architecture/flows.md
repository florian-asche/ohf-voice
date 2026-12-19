<p align="right">🔀 <a href="https://github.com/florian-asche/ohf-voice/blob/main/docs/architecture/flows.md">📍 Today (main)</a> · <b>🎯 Target (proposals)</b></p>

# Flows

> **What changes here**
>
> | | Change | Topic |
> |:-:|---|---|
> | 🟡 | Voice Support rollout, partial transcripts (flows 2 and 3) | [Wake word verification for everyone](../improvements/wake-word/verification-rollout.md) |
> | 🟡 | End of speech and audio clean-up move out of Home Assistant (flow 2) | [A leaner pipeline](../improvements/architecture/leaner-pipeline.md) |
> | 🟡 | Internal URL for answers and announcements (flows 2 and 6) | [Reachable answer audio](../improvements/transport/reachable-answer-audio.md) |
> | 🟡 | Longer conversations (flow 5) | [Follow-up conversations](../improvements/conversation/follow-ups.md) |
> | 🟢 | Audio straight to the conversation agent (flow 2) | [Audio in and out for conversation agents](../improvements/conversation/audio-in-audio-out.md) |
> | 🔵 | Stop a ringing timer from Home Assistant (flow 7) | [Stop the ringing from anywhere](../improvements/timers/stop-ringing.md) |
> | 🔵 | Sendspin ducks the room (flows 2 and 6) | [Media player independent from voice](../improvements/architecture/separate-media-player.md) |
> | 🔵 | Recognize the speaker (flow 2) | [Set up your voice](../improvements/voice-id/set-up-your-voice.md) |
> | 🔵 | Ask for missing details (flow 2) | [Ask for missing details](../improvements/conversation/missing-details.md) |
> | 🟣 | Voice app handles announcements and timers (flows 6 and 7) | [Timers and announcements move into the voice app](../improvements/timers/timers-in-the-voice-app.md) |
> | 🔵 | Stream the answer (flow 2) | [Stream the answer](../improvements/transport/stream-the-answer.md) |
> | 🔵 | Keep talking after the wake word (flow 2) | [New ESPHome voice component](../improvements/architecture/new-esphome-voice-component.md) |
> | 🟣 | Timers loaded at start (flow 1) | [Timers survive a restart](../improvements/timers/survive-restart.md) |
>
> ⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away


Step by step what happens between the applications. Ports and protocols: [connections.md](connections.md).

## 0. Voice command at a glance

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart TD
  A[Satellite hears wake word or button] --> B{Which satellite?}
  B -->|ESPHome or LVA| C{Home Assistant asked for<br/>wake word audio?}
  B -->|Incubator firmware| I[Voice Incubator app<br/>does everything, flow 4]
  C -->|no| D[Home Assistant runs the command, flow 2]
  C -->|yes| E[Voice Support checks the wake word, flow 3]
  E -->|accepted| D
  E -->|rejected| F[Ends silently]
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef wip fill:#fde68a,stroke:#b45309,stroke-width:2px,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  class A,B,C,I,D,F now
  class E wip
```

## 1. Startup and discovery

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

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
  rect rgba(147, 51, 234, 0.25)
  S->>HA: idea: get my timers (Voice PE, LVA does it today)
  HA-->>S: timer list
  end
  Note over S: wake word detection runs
```

The LVA Peripheral Controller connects to LVA on its own and is a second ESPHome device. Incubator satellites are found by the Voice Incubator app, not by Home Assistant.

## 2. Voice command

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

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
  rect rgba(59, 130, 246, 0.25)
  Note over S,HA: filed: Sendspin ducks the whole room
  end
  S->>HA: start run (wake word phrase)
  S->>HA: microphone audio
  HA->>STT: audio (Wyoming)
  HA-->>S: speech started
  rect rgba(245, 158, 11, 0.30)
  HA->>HA: silence: command ended (moves to the voice app)
  STT-->>HA: in progress: partial text
  end
  HA-->>S: speech ended
  STT->>HA: text
  rect rgba(59, 130, 246, 0.25)
  Note over HA: filed: recognize who speaks
  HA->>C: text
  Note over C: filed: ask for missing details, better local understanding
  end
  C->>HA: action done, answer text
  HA->>TTS: answer text
  rect rgba(245, 158, 11, 0.30)
  HA-->>S: audio URL (in progress: internal URL preferred)
  end
  rect rgba(59, 130, 246, 0.25)
  Note over S,HA: filed: stream the answer over the open connection
  end
  S->>U: plays answer
  HA-->>S: run end
  S->>S: music restored, wake word detection again
  rect rgba(59, 130, 246, 0.25)
  Note over S,HA: filed: keep talking after the wake word, no beep (new voice component)
  end
  rect rgba(34, 197, 94, 0.30)
  Note over S,HA: done: agents that hear and speak get the audio directly
  end
```

| Step fails | What happens |
|---|---|
| Another satellite heard the same wake word first | run ends with `duplicate_wake_up_detected`, see [the nearest satellite answers](../improvements/wake-word/satellite-selection.md) |
| Nobody speaks or nothing is recognized | error `stt-no-text-recognized`, no answer |
| A new wake word or button during the run | the satellite stops or ignores it, depending on its firmware |
| Connection to Home Assistant lost | the satellite drops the run |

## 3. With wake word check (Voice Support)

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
sequenceDiagram
  participant S as Satellite
  participant HA as Home Assistant
  participant V as Voice Support
  S->>S: wake word detected, no wake sound
  S->>HA: start run + 1.5 s before the wake word
  S->>HA: live audio
  HA->>V: open websocket, run-start, audio
  rect rgba(245, 158, 11, 0.30)
  Note over HA,V: in progress: rollout out of preview
  V->>V: verify, compare with other satellites
  end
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
  rect rgba(245, 158, 11, 0.30)
  Note over HA,V: in progress: partial transcripts as a second check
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

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
sequenceDiagram
  participant S as Satellite
  participant HA as Home Assistant or Incubator app
  HA-->>S: answer is a question
  S->>S: plays it completely
  S->>HA: new run without wake word
  HA->>HA: same conversation
  rect rgba(245, 158, 11, 0.30)
  Note over S,HA: long term: talk and listen at the same time
  end
```

On ESPHome the microphone stays closed while the answer plays, so the device does not hear itself.

## 6. Announcement from an automation

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
sequenceDiagram
  participant Au as Automation
  participant HA as Home Assistant
  participant TTS as Piper
  participant S as Satellite
  Au->>HA: assist_satellite.announce or start_conversation
  HA->>TTS: text
  rect rgba(245, 158, 11, 0.30)
  HA->>S: announce (audio URL, in progress: internal URL preferred)
  end
  S->>S: ducks music, plays
  rect rgba(59, 130, 246, 0.25)
  Note over S: filed: Sendspin ducks instead of the satellite
  end
  S-->>HA: announcement finished
  rect rgba(147, 51, 234, 0.25)
  Note over HA,S: idea: announcements go through the voice app
  end
  Note over S,HA: start_conversation: flow 5 follows
```

## 7. Timer

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
sequenceDiagram
  participant U as Home Assistant UI
  participant S as Satellite
  participant HA as Home Assistant
  S->>HA: "set a timer for 5 minutes" (flow 2)
  HA-->>S: timer started (updates, cancel)
  rect rgba(245, 158, 11, 0.30)
  HA-->>U: in progress: timers on dashboards
  end
  S->>S: counts down, shows it
  HA-->>S: timer finished
  S->>S: rings until "stop", button or time limit
  rect rgba(59, 130, 246, 0.25)
  Note over S: filed: say the timer's name
  S->>HA: filed: ringing stopped
  U->>HA: filed: X on the ringing timer
  HA->>S: filed: stop ringing
  end
  rect rgba(147, 51, 234, 0.25)
  Note over S,HA: idea: the voice app holds the timers, synced with Core, and plays chime and announcement
  end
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
