# Timers and announcements move into the voice app

🟣 idea · Epic: ⏱️ Timers · Idea by florian-asche · Raised in a [comment on voice-pe#676](https://github.com/esphome/home-assistant-voice-pe/issues/676#issuecomment-7857703536)

| Today | Wanted |
|---|---|
| Timers and announcements live in Home Assistant Core, the device rings | They live in the voice app and are synchronized with Core |

## 1. Current state

Timers created by voice belong to Home Assistant Core. The satellite gets every change as an event, keeps a copy and rings. Announcements go from Core straight to the satellite. The [Voice Incubator](../../components/voice-incubator/behavior.md) already has its own timers and announcements in an app.

```mermaid
flowchart LR
  A["Automation"] --> C["Home Assistant Core<br/>timers, announcements"]
  C -->|timer events, announcement| S["Satellite"]
  S --> R["Rings"]
```

## 2. What changes

| Part | Change |
|---|---|
| Timers | Move out of Core into the voice app and are synchronized with Core; this could replace today's handling completely |
| Announcements | Move out of Core into the app as well |
| Voice app | Acts as a kind of proxy for Home Assistant, so it controls what the satellite plays |
| Finished timer | Instead of the device's own ringtone, the announcement pipeline plays a chime (it can already play one before an announcement) |

The interface for the synchronization already exists, in the maintainer's view. Open:

- Rules for who may synchronize what, and how.
- The ringing logic, for example: announcement with the first ring, then only ringing, another announcement after a minute.

Timers could be one of the first parts to move out of Core.

Related: [Say which timer finished](name-the-timer.md), [Stop the ringing from anywhere](stop-ringing.md), [Voice V2 alpha](../architecture/voice-v2-alpha.md), [A leaner pipeline](../architecture/leaner-pipeline.md).

## 3. Target state

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  A["Automation"]:::now --> C["Home Assistant Core"]:::now
  C <-->|synchronize timers| V["Voice app:<br/>timers, announcements"]:::idea
  V -->|chime and announcement| S["Satellite"]:::now
  C -.-> X["Timer handling and announcements in Core"]:::gone
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef idea fill:#e9d5ff,stroke:#7e22ce,stroke-width:2px,stroke-dasharray:5 3,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

One place decides what a timer does and what the satellite says.

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-timers)
