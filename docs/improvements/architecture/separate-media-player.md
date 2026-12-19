# Media player independent from voice

🔵 filed as issue · Epic: 🏗️ Architecture and media · Issues: [#132](https://github.com/OHF-Voice/backlog-issues/issues/132)

| Today | Wanted |
|---|---|
| Each satellite plays and ducks on its own | The Sendspin team owns the media player; Sendspin plays and ducks the room and the whole home |

## 1. Current state

The satellite exposes the media player and owns playback, ducking and pausing. Music playback is a topic of its own, though: today it is almost entirely about Sendspin, and voice only needs to interact with it. In the overall architecture, two concerns are coupled: every kind of satellite has to handle music playback itself, and a room or home with several devices has no common control for ducking or volume.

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
    A["Assistant"] -->|"duck / unduck"| OWN["Own players: music,<br/>announcements, alarm"]
    OWN --> SPK2["Speaker"]
    A -->|"control socket:<br/>duck, play, pause, volume"| SP["Sendspin player<br/>(separate app)"]
    SP --> SPK2
  end
  HA <-->|"ESPHome API: voice,<br/>media player"| VA
  HA <-->|"ESPHome API: voice,<br/>media player"| A
  MA -->|Sendspin| SSC
  MA -->|Sendspin| SP
  OTHER["Other players in the room and home:<br/>no common control"]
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
| Ducking | Inside the firmware, music is lowered by 20 dB | Own music in LVA; Sendspin over the control socket |
| How Sendspin is ducked | Same mixer as above | Lowers the audio stream (default), lowers the player volume, or stops and restarts it |
| Common control for a room or home | None | None |

The [Voice Incubator](../../components/voice-incubator/behavior.md) already streams (read from the code of firmware `4769443`, not tested): the app streams voice responses to the satellite, Music Assistant streams music to it via Sendspin, and the [firmware](../../components/voice-incubator-firmware/behavior.md) ducks the music on the device. Home Assistant TTS is still fetched by URL, some device sounds are local files.

## 2. What changes

The idea and the implementation in the Voice Incubator, streaming speech and music, are a good base. It also makes live communication in both directions possible later, see [backlog#103](https://github.com/OHF-Voice/backlog-issues/issues/103).

| Part | Change |
|---|---|
| Ownership | The Sendspin team takes over the normal media player and develops it independently from voice |
| Voice | Has its own player, independent from Sendspin, with the same controls and behavior |
| Ducking | Sendspin ducks and unducks per device, per room and for the whole home. Example: an alarm rings and an announcement comes in; the alarm is ducked during the announcement and unducked afterwards |
| Volume | Controlled consistently across both players |
| Integration | The voice app reports voice activity to Home Assistant, which ducks and unducks through the server the media players are connected to (Music Assistant or fallback) |
| Local ducking | On its own device, the voice player ducks the media player right away on the wake word |

### With and without Music Assistant

One protocol for both cases. The media player looks for a Music Assistant server. If there is none, it switches to a fallback mode and uses the same Sendspin protocol to connect to a minimal fallback Sendspin server, which provides control through an API. Nothing has to be developed twice, and music playback can be removed from the ESPHome protocol.

- The fallback would be a library that is included in the [Voice Incubator](../../components/voice-incubator/behavior.md), the [voice support app](../../components/voice-support/behavior.md) or [Home Assistant](../../components/home-assistant/behavior.md).
- Because the music is streamed, playback is expected to start much faster: the whole file does not have to be downloaded first. Not verified, also not how much the current ESPHome player downloads before it starts.

## 3. Target state

⬜ exists today · 🟢 done · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
flowchart LR
  MA["Music Assistant"]:::now -->|"either"| P1["Media player"]:::filed
  FB["Fallback Sendspin server<br/>(library)"]:::filed -->|"or"| P1
  P2["Voice player"]:::filed <--> V["Voice app"]:::now
  P2 -->|"local ducking,<br/>same device"| P1
  V -->|voice activity| HA["Home Assistant:<br/>rooms and home"]:::now
  HA -->|"duck / unduck"| MA
  HA -->|"duck / unduck"| FB
  classDef now fill:#f3f4f6,stroke:#6b7280,color:#111827
  classDef filed fill:#bfdbfe,stroke:#1d4ed8,stroke-width:2px,color:#111827
```

Ducking across rooms goes through Home Assistant: it knows areas and floors, and the way stays the same with and without Music Assistant.

## Open questions

- Are the areas and floors of Home Assistant enough to group devices into rooms and homes?
- Which ducking interface do Music Assistant and the fallback server offer to Home Assistant? Not checked what Music Assistant has today.
- What does the fallback Sendspin server need to support? To play anything without Music Assistant, it has to stream the audio itself, not only control the player.

## Discussion

Concerns raised on [#132](https://github.com/OHF-Voice/backlog-issues/issues/132#issuecomment-7867522738), and the [reply](https://github.com/OHF-Voice/backlog-issues/issues/132#issuecomment-7869703187):

| Concern | Answer |
|---|---|
| Satellite and media player share one volume | Separate players can still share the same controls |
| Ducking would not work anymore | It becomes part of the Sendspin player, also across a room or the home |
| No fallback when Music Assistant is offline | Fallback mode with a minimal Sendspin server, same protocol |

[← All improvements](https://github.com/florian-asche/ohf-voice/tree/proposals#epic-architecture)
