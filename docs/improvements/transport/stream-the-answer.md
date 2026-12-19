# Stream the answer

🟣 idea · Epic: 📡 Audio transport · Idea by florian-asche · Issues: [#139](https://github.com/OHF-Voice/backlog-issues/issues/139)

| Today | Wanted |
|---|---|
| The device fetches a URL | Audio comes over the open connection |

## 1. Current state

Home Assistant sends a URL and the media player fetches the answer over HTTP, a second connection next to the ESPHome API.

```mermaid
sequenceDiagram
  participant S as Voice PE
  participant HA as Home Assistant
  HA-->>S: URL of the answer (ESPHome API)
  S->>HA: fetch it (HTTP)
  HA-->>S: audio
  Note over S,HA: fails if the device cannot reach or trust the URL
```

The URL can already deliver audio while it is still being synthesized. The [Voice Incubator](../../components/voice-incubator/behavior.md) pushes the audio over the existing connection instead.

## 2. What changes

| Part | Change |
|---|---|
| Home Assistant | Sends the answer audio over the satellite's existing connection |
| [Voice PE](../../components/voice-pe/behavior.md) firmware | Plays that audio as it arrives, instead of fetching a URL |

This is a question, not a decision. From the [comment on backlog#139](https://github.com/OHF-Voice/backlog-issues/issues/139#issuecomment-7856233367):

> If you work on this, just want you to think about the following: The incubator is streaming its audio. This one is downloading file and playing it. I hope that we can get an answer to if we want to change that in the future or not.

To consider: ESPHome's `speaker:` can receive answer audio over the API today, and [core#197780](https://github.com/home-assistant/core/pull/197780) (part of [backlog#144](https://github.com/OHF-Voice/backlog-issues/issues/144)) deprecates that in favor of a media player.

## 3. Target state

⬜ exists today · 🟡 in progress · 🔵 filed as issue · 🟣 idea · 🔴 goes away

```mermaid
sequenceDiagram
  participant S as Voice PE
  participant HA as Home Assistant
  rect rgba(147, 51, 234, 0.25)
  HA-->>S: answer audio over the ESPHome API, played as it arrives (new)
  end
```

One connection, no URL the device has to reach: the problem of [backlog#139](https://github.com/OHF-Voice/backlog-issues/issues/139) cannot occur for answers.

[← All improvements](../../../README.md#epic-transport)
