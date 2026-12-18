# Architecture and media

Issues: [#84](https://github.com/OHF-Voice/backlog-issues/issues/84), [#132](https://github.com/OHF-Voice/backlog-issues/issues/132), [#144](https://github.com/OHF-Voice/backlog-issues/issues/144). Today: [connections](../architecture/connections.md).

## Fewer pipeline parts in Home Assistant ([#144](https://github.com/OHF-Voice/backlog-issues/issues/144))

| Today | Proposed | PR |
|---|---|---|
| ESPHome audio over API or UDP | UDP deprecated | [core#197777](https://github.com/home-assistant/core/pull/197777) |
| ESPHome answers through speaker or media player | Speaker streaming deprecated, media player only | [core#197780](https://github.com/home-assistant/core/pull/197780) |
| Home Assistant splits and cleans audio and detects speech end | Voice Support required, or the speech-to-text engine detects the end; noise suppression, auto gain and volume settings go away | – |
| Wyoming satellites | Deprecated | [core#197779](https://github.com/home-assistant/core/pull/197779) |
| Streaming wake word detection in Home Assistant | Removed; only verification stays | – |
| "Prefer handling commands locally" for LLM agents | Set the LLM as fallback agent of the Voice Support app | – |
| Pipelines are used with text stages | Pipelines state whether they take voice and speak (audio-to-audio agents) | [core#197781](https://github.com/home-assistant/core/pull/197781) |

All listed PRs are open.

## Media player separate from the satellite ([#132](https://github.com/OHF-Voice/backlog-issues/issues/132))

```mermaid
flowchart LR
  subgraph Today
    S1[Satellite] --> M1["Media player, ducking"]
    SS1[Sendspin app] -. workaround .- S1
  end
  subgraph Proposed
    S2[Satellite] -->|voice activity| SS2["Sendspin: playback, volume, ducking"]
    SS2 --> R[All players in the room]
  end
```

Open: how the satellite tells Sendspin, how rooms are grouped, whether a fallback player stays.

## Voice V2 alpha ([#84](https://github.com/OHF-Voice/backlog-issues/issues/84))

A separate app to try reworks of conversation, speech-to-text, wake word and audio pipeline; it has to work with Voice PE. The [Voice Incubator](../components/voice-incubator/behavior.md) is an experimental app of this kind.
