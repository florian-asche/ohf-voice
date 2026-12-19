# Media player independent from voice

🔵 filed as issue · Epic: 🏗️ Architecture and media · Issues: [#132](https://github.com/OHF-Voice/backlog-issues/issues/132)

| Today | Wanted |
|---|---|
| Each satellite plays and ducks on its own | The Sendspin team owns the media player; Sendspin plays and ducks the room and the whole home |

## 1. Current state

The satellite exposes the media player and owns playback, ducking and pausing. Music playback is a topic of its own, though: today it is almost entirely about Sendspin, and voice only needs to interact with it. In the overall architecture, two concerns are coupled: every kind of satellite has to handle music playback itself, and a room or home with several devices has no common ducking.

```mermaid
flowchart TB
  HA["Home Assistant"]
  MA["Music Assistant"]
  subgraph VPE["Voice PE (one firmware)"]
    VA["Voice assistant"] -->|"duck / unduck"| MIX["Media player: music,<br/>announcements, timer sound"]
    SSC["Sendspin client"] --> MIX
    MIX --> SPK1["Speaker / jack"]
  end
  subgraph LVA["Linux Voice Assistant host"]
    A["Assistant"] -->|"duck / unduck<br/>music and alarm"| OWN["Own players: music,<br/>announcements, alarm"]
    OWN --> SPK2["Speaker"]
    A -->|"control socket: status,<br/>play, pause, volume, ducking"| SP["Sendspin player<br/>(separate app)"]
    SP --> SPK2
  end
  HA <-->|"ESPHome API: voice,<br/>media player"| VA
  HA <-->|"ESPHome API: voice,<br/>media player"| A
  MA -->|Sendspin| SSC
  MA -->|Sendspin| SP
  OTHER["Other players in the room and home:<br/>not ducked"]
```

Ducking and unducking today, each device only for itself:

```mermaid
sequenceDiagram
  participant U as User
  participant S as Satellite
  participant P as Music on the same device
  participant O as Other players
  U->>S: wake word (or a timer rings)
  S->>P: duck
  S->>S: listens, answers, plays the announcement or timer sound
  S->>P: unduck
  Note over O: keep playing at full volume
```

| | Voice PE | Linux Voice Assistant |
|---|---|---|
| Music from Home Assistant (URL) | Media player of the firmware | Own player |
| Music from Music Assistant (Sendspin) | Sendspin client in the firmware | Separate Sendspin player app |
| Ducking | Inside the firmware, music is lowered by 20 dB | Own music to 50 % (or paused); Sendspin to 50 % |
| How Sendspin is ducked | Same mixer as above | Lowers its stream in PulseAudio/PipeWire (default), or over the control socket: lowers the group volume, or stops and restarts it |\n| Alarm during an announcement | Timer sound and announcements share one pipeline, the alarm is not ducked under the announcement | Alarm is ducked and restored afterwards |
| Common ducking for a room or home | None | None |

Read from Voice PE `2d48808` and LVA `1c13f99`, not tested on hardware.

The [Voice Incubator](../../components/voice-incubator/behavior.md) already streams (read from the code of firmware `4769443`, not tested): the app streams voice responses to the satellite, Music Assistant streams music to it via Sendspin, and the [firmware](../../components/voice-incubator-firmware/behavior.md) ducks the music on the device. Home Assistant TTS is still fetched by URL, some device sounds are local files. Its app also has voice commands that pause or change the volume of Music Assistant players by room.

## 2. What changes

The idea and the implementation in the Voice Incubator, streaming speech and music, are a good base. It also makes live communication in both directions possible later, see [backlog#103](https://github.com/OHF-Voice/backlog-issues/issues/103).

| Part | Change |
|---|---|
| Ownership | The Sendspin team also takes over the normal media player and develops it independently from voice |
| Own player for voice | Voice has its own player, independent from Sendspin, but with the same controls and behavior |
| Ducking | Sendspin provides ducking and unducking per device, per room and for the whole home. This is needed, for example, when an alarm is ringing and an announcement comes in: the alarm is ducked during the announcement and unducked afterwards |
| Volume | Controlled consistently across both players |
| Integration | Voice reports voice activity and keeps a connection to playback |

### One protocol, with and without Music Assistant

The media player looks for a Music Assistant server. If there is none, it switches to a fallback mode and uses the same Sendspin protocol to connect to a minimal fallback Sendspin server, which provides control through an API. This avoids developing everything twice, and music playback can be removed from the ESPHome protocol.

The alternative player would be a library that is included in the [Voice Incubator](../../components/voice-incubator/behavior.md), the [voice support app](../../components/voice-support/behavior.md) or [Home Assistant](../../components/home-assistant/behavior.md). Because the music is streamed, playback is expected to start much faster: the whole file does not have to be downloaded first (not verified).

## 3. Target state

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart TB
  subgraph SS["Sendspin: one protocol"]
    MA["Music Assistant"]:::now
    FB["Fallback Sendspin server<br/>(library)"]:::filed
    MP["Media player"]:::filed
    CTL["Ducking and volume:<br/>device, room, home"]:::filed
    MA -->|"either"| MP
    FB -->|"or, without MA"| MP
    CTL --> MP
  end
  subgraph V["Voice"]
    APP["Voice side"]:::now
    VP["Own voice player:<br/>speech, announcements, alarm"]:::filed
    APP <-->|"streamed"| VP
  end
  APP -->|"voice activity"| CTL
  CTL -->|"same controls"| VP
  ESP["Music playback in the<br/>ESPHome protocol"]:::gone
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
  classDef gone fill:#fecaca,stroke:#b91c1c,stroke-width:2px,stroke-dasharray:5 3,color:#111827
```

## Open questions

- How are devices grouped into rooms and homes?
- What does the fallback Sendspin server need to support?

## Discussion

Concerns raised on [#132](https://github.com/OHF-Voice/backlog-issues/issues/132#issuecomment-7867522738), and the [reply](https://github.com/OHF-Voice/backlog-issues/issues/132#issuecomment-7869703187):

| Concern | Answer |
|---|---|
| Satellite and media player share one volume | Separate players can still share the same controls |
| Ducking would not work anymore | It becomes part of the Sendspin player, also across a room or the home |
| No fallback when Music Assistant is offline | Fallback mode with a minimal Sendspin server, same protocol |

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-architecture)
